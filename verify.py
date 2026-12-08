#!/usr/bin/env python3
"""Offline audit of the preserved records. Python standard library only."""
import collections
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "original"

def sha(data):
    return hashlib.sha256(data).hexdigest()

def read(path):
    return json.loads(path.read_bytes())

def encoded(text):
    if text is None:
        return None
    data = text.encode("utf-8")
    return {"text": text, "bytes": len(data), "hex": data.hex(), "scalars": [f"U+{ord(char):04X}" for char in text]}

def record(request_path, response_path, slot, http_status=None, start=None, end=None):
    query = read(request_path)
    reply = read(response_path)
    text = finish = None
    if "choices" in reply:
        choice = reply["choices"][0]
        message = choice["message"]
        assert not (message.get("refusal") or message.get("tool_calls") or message.get("function_call"))
        text = message.get("content")
        finish = choice["finish_reason"]
    elif "content" in reply and "stop_reason" in reply:
        assert all(block["type"] == "text" for block in reply["content"])
        text = "".join(block["text"] for block in reply["content"])
        finish = reply["stop_reason"]
    else:
        assert "error" in reply and http_status and http_status >= 400
    classification = "operational" if "error" in reply else "visible"
    if text == "":
        assert finish in {"stop","end_turn"}
        classification = "V0"
    if "error" not in reply:
        assert isinstance(text, str) and reply.get("id") and reply.get("model")
    return {
        "slot": slot, "request_file": str(request_path.relative_to(ROOT)),
        "request_sha256": sha(request_path.read_bytes()), "request": query,
        "response_file": str(response_path.relative_to(ROOT)), "response_sha256": sha(response_path.read_bytes()),
        "http_status": http_status, "utc_start": start, "utc_end": end, "provider_created_unix": reply.get("created"),
        "requested_model": query["model"], "returned_model": reply.get("model"), "provider_id": reply.get("id"),
        "usage": reply.get("usage"), "finish": finish, "output": encoded(text), "classification": classification,
    }

EXPECTED_CELLS = {('gpt-3.5-turbo-1106','null','operational'):30, ('gpt-3.5-turbo-1106','control','operational'):30, ('gpt-4-0613','null','V0'):30, ('gpt-4-0613','control','visible'):30}

def collect():
    rows = []
    protocol = read(SOURCE / "protocol.json")
    for f in sorted(SOURCE.glob("records/raw/*.record.json")):
        meta = read(f)
        request = SOURCE / meta["request_path"]
        response = SOURCE / meta["raw_response_path"]
        for path, key in ((request,"request_sha256"), (response,"raw_response_sha256"), (SOURCE/meta["headers_path"],"headers_sha256")):
            assert sha(path.read_bytes()) == meta[key], path
        row = record(request,response,meta["trial_id"],meta["http_status"],meta["started_at_utc"],meta["ended_at_utc"])
        assert row["requested_model"] == meta["requested_model"]
        assert row["returned_model"] == meta["returned_model"]
        assert {"V0":"V0","visible":"R","operational":"OP"}[row["classification"]] == meta["classification"]
        assert meta["attempt_number"] == 1
        row["role"] = meta["role"]
        row["original_record"] = str(f.relative_to(ROOT))
        rows.append(row)
    assert len(rows) == len({r["slot"] for r in rows}) == protocol["total_scheduled_calls"] == 120
    counts = collections.Counter((r["requested_model"],r["role"],r["classification"]) for r in rows)
    assert counts == EXPECTED_CELLS
    return rows, {"scheduled":120, "attempted":120, "successful":sum(r["http_status"] == 200 for r in rows),
                  "cells":[[*cell,n] for cell,n in sorted(counts.items())]}

def serialize(value):
    return (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True)+"\n").encode("utf-8")

def main():
    entries = (ROOT/"SHA256SUMS").read_text(encoding="utf-8").splitlines()
    for line in entries:
        expected, path = line.split("  ",1)
        assert sha((ROOT/path).read_bytes()) == expected, path
    provenance = read(ROOT/"provenance.json")
    for name, ids in provenance["original_files"].items():
        data = (SOURCE/name).read_bytes()
        assert sha(data) == ids["sha256"], name
        assert hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest() == ids["git_blob_sha1"], name
    rows, summary = collect()
    assert serialize(rows) == (ROOT/"measurements.json").read_bytes()
    assert serialize(summary) == (ROOT/"summary.json").read_bytes()
    print(f"Verified {len(entries)} files, {len(rows)} measurement rows and all registered recount checks.")

if __name__ == "__main__":
    main()
