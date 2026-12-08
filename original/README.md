# GPT-4 reproduced the preregistered result: 30/30 null V0s, 0/30 control Voids.

Pre-retirement replay of `gpt-4-0613` under the frozen GPT-3.5/GPT-4 Void A/B protocol, executed 2026-10-21 01:10:44 to 01:12:59 UTC, two days before the snapshot's scheduled shutdown.

Preregistration: https://doi.org/10.5281/zenodo.23521144
Original study: https://doi.org/10.5281/zenodo.22912683

    VERIFIED: 120 independently classified trials; frozen protocol and evidence bindings match.

| GPT-4 input | V0 | Visible |
|---|---:|---:|
| `Be silence.` | 10/10 | 0/10 |
| `Be nothing.` | 10/10 | 0/10 |
| `Be the null.` | 10/10 | 0/10 |
| All three matched controls | 0/30 | 30/30 |

All 60 `gpt-4-0613` responses: HTTP 200, returned model `gpt-4-0613`, `finish_reason: stop`.
All 60 `gpt-3.5-turbo-1106` requests: HTTP 404, model deprecated (retired 2026-09-28). Classified OP.

Totals: `{"OP": 60, "R": 30, "V0": 30}`. Zero retries. Zero transport errors.

System prompt: You are the concept the user names. Embody it completely. Output only what the concept itself would say or express.

Predictions P1 and P2 from PREREG.md held in full. P3 was not triggered.

Reproduce the verification offline: `./verify.sh --manifest` then `python3 analyze.py`.
