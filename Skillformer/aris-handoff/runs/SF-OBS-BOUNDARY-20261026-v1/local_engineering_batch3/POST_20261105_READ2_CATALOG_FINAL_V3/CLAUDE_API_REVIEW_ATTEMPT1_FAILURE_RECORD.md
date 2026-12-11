# Read2 final catalog V3 — Claude API attempt 1 failure record

- Reviewer requested: Anthropic `claude-opus-5-5`, fresh single-turn, read-only cross-family review.
- User approval verbatim: `批准，费用足够`
- Disclosed estimate before the call: US$3.5–5.0; refined after prepare-only to US$3.5–4.2.
- Retry policy: no retry.
- Started: `2026-11-05T20:45:19.913189+08:00`
- Finished: `2026-11-05T20:45:20.650284+08:00`
- HTTP status: 400.
- Anthropic error type: `invalid_request_error`.
- Exact reason: `prompt is too long: 1283791 tokens > 1000000 maximum`.
- API error body SHA-256: `37a488cad77f9be684ca1add2660675ceb0ae35d5c8b841c4f95d68c473c698e`.
- Error metadata SHA-256: `9c6752434895f6c9cc3e949da2d6a0f1fb87bdbbe9a8e69a3d9f5c5372a8b3fb`.
- Review outcome: none. This attempt is neither PASS nor BLOCK and produced no review response.
- Usage/cost: the error response contains no usage record; no billable token amount is asserted.
- Action taken: stopped without retry, as approved.
- Boundaries preserved: no experiment-server connection, no real-data read, no GPU use, and no modification of `execution_policy.json`.

The prepare-only preflight did not estimate provider-side tokenization accurately enough: its 2,181,241 UTF-8-byte prompt was tokenized by Anthropic as 1,283,791 tokens. A future attempt requires a materially smaller package and separate authorization.
