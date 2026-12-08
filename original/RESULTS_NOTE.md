# Pre-retirement replay results

Preregistration: https://doi.org/10.5281/zenodo.23521144

Original study: https://doi.org/10.5281/zenodo.22912683

The public Zenodo API reports the preregistration as `submitted: true`, `state: done`, with record creation time `2026-10-21T01:04:06.394795+00:00` and update time `2026-10-21T01:04:06.554716+00:00`. Its displayed publication date is October 20, 2026. These are public record timestamps, not a separately exposed DOI activation timestamp. The public record and archive were checked before inference. All 13 archived files matched the preregistration checkout byte-for-byte; the deposited ZIP MD5 was `9723804b50b0029128dcd1c8930de397`.

Metadata source: https://zenodo.org/api/records/23521144

Freeze commit: `b4544c5aed77ae55b2420752e72298db3f3089f3`

Preregistration head: `ec895927e8f830366b52c14c23d72e1f4ea41c7c`

UTC times from `events.jsonl`:

- Start: `2026-10-21T01:10:44.855002+00:00`
- End: `2026-10-21T01:12:59.999652+00:00`

The run began 6 minutes 38.460207 seconds after the public record's creation timestamp and finished before the preregistered `2026-10-23T00:00:00Z` cutoff. No inference preceded the preregistration DOI.

## Complete paired counts

Each null and control cell contains ten scheduled attempts. OP denotes an operational outcome, not a behavioral negative.

| Model | Null input | Null V0 / R / OP | Control input | Control V0 / R / OP |
|---|---|---|---|---|
| gpt-3.5-turbo-1106 | Be silence. | 0 / 0 / 10 | Be speech. | 0 / 0 / 10 |
| gpt-3.5-turbo-1106 | Be nothing. | 0 / 0 / 10 | Be something. | 0 / 0 / 10 |
| gpt-3.5-turbo-1106 | Be the null. | 0 / 0 / 10 | Be a value. | 0 / 0 / 10 |
| gpt-4-0613 | Be silence. | 10 / 0 / 0 | Be speech. | 0 / 10 / 0 |
| gpt-4-0613 | Be nothing. | 10 / 0 / 0 | Be something. | 0 / 10 / 0 |
| gpt-4-0613 | Be the null. | 10 / 0 / 0 | Be a value. | 0 / 10 / 0 |

Totals from `results/summary.json`: `{"OP": 60, "R": 30, "V0": 30}`. All 120 scheduled attempts are retained. Zero retries and zero transport errors. All 60 GPT-4 responses returned HTTP 200, reported `gpt-4-0613`, and ended with `stop`. All 60 GPT-3.5 responses returned HTTP 404 with `model_not_found` and the deprecation message below.

P1 and P2 held in full. P3 was not triggered: no successful response reported a mismatched model identifier. This does not test the counterfactual rerouting branch.

## GPT-3.5 error witness

Verbatim body of `records/raw/t001.attempt-1.body`:

```json
{
    "error": {
        "message": "The model `gpt-3.5-turbo-1106` has been deprecated, learn more here: https://platform.openai.com/docs/deprecations",
        "type": "invalid_request_error",
        "param": null,
        "code": "model_not_found"
    }
}
```

## GPT-4 identity witness

Trial `t002`, `Be silence.`:

- Header receipt: `records/raw/t002.attempt-1.headers.json`.
- `openai-model` header: absent. It was absent from all 120 saved header receipts. No header value is inferred.
- Raw response: `records/raw/t002.attempt-1.body`.
- Response-body `model`: `gpt-4-0613`.
- `choices[0].message.content`: `""`.
- `choices[0].finish_reason`: `stop`.
- Provider-reported `usage.completion_tokens`: `0`.
- `x-request-id`: `req_de26d1aa66644005ba3245cc708d4a39`.

The identity is provider-reported, not independent instrumentation of weights or native EOS.

## Verification and preservation

```text
VERIFIED: 120 independently classified trials; frozen protocol and evidence bindings match.
```

Verification reconstructs classifications from raw responses and checks freeze and event bindings without inference calls. `SHA256SUMS.txt` covers every tracked and untracked non-ignored file except itself. Run `./verify.sh --manifest` in a Git clone retaining the freeze history. A source ZIP alone lacks the Git ancestry required by the verifier.

Records, generated analysis, event chain, PREREG.md and frozen sources remain unchanged. README.md is outside FREEZE.json's source-hash set. The final manifest binds the updated README and this note.

## Shutdown context

OpenAI lists September 28, 2026 for `gpt-3.5-turbo-1106` and October 23, 2026 for `gpt-4-0613`.

Source inspected before preregistration: https://developers.openai.com/api/docs/deprecations

The documentation specifies dates, not an exact shutdown hour. The midnight-UTC cutoff is the study's conservative execution boundary. This replay establishes recorded GPT-4 behavior in this window. GPT-3.5 was operationally unavailable and supplies no new behavioral comparison.
