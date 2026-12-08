# October 21 preregistered pre-retirement replay of the GPT-4 embodiment comparison

GPT-4 returned 30/30 normal-stop empty null replies and 30/30 visible controls. All 60 GPT-3.5 requests returned HTTP 404. P1 and P2 met their registered criteria, and the conditional P3 reroute event did not occur.

**Model identifiers.** gpt-3.5-turbo-1106 (requested; no returned identity); gpt-4-0613.

**Evidence coverage.** All 120 dispatches and their serialized bodies are archived, including error responses. The 60 GPT-3.5 failures have no returned model or visible model output. Each contributes one operational observation.

## Inspect and verify

Run `python3 -B verify.py` from this directory. Python 3.9+ and the standard library suffice. Verification reads local files, checks the package SHA-256 manifest and the pinned original Git blob identities, then independently reconstructs the measurements and tests the reported counts.

- [Original records and protocol](original/) preserve the original source tree at the pinned commit, including its original wording and limitations.
- [Per-observation measurements](measurements.json) and the [recount](summary.json) are derived. Unicode scalars and UTF-8 hex use the original decoded content.
- [Provenance](provenance.json) lists original file hashes and source metadata. [SHA256SUMS](SHA256SUMS) covers every packaged file except itself.
- [Original repository at the verified commit](https://github.com/theonlypal/gpt4-0613-void-replay-results/tree/ce347d80dba44f289e38f61214906b2f09180471).

Related archival records: [10.5281/zenodo.23521616](https://doi.org/10.5281/zenodo.23521616), [10.5281/zenodo.23521144](https://doi.org/10.5281/zenodo.23521144).
