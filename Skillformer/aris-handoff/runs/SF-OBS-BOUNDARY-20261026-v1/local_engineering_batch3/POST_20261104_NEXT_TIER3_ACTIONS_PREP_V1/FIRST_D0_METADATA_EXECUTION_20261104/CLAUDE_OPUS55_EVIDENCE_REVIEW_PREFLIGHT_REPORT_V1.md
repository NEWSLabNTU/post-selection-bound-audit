# First D0 metadata receipt: Claude Opus 5.5 evidence-review preflight

Status: `PREPARED_NOT_CALLED / USER_API_APPROVAL_REQUIRED`.

## Prepared package

- Model: `claude-opus-5-5`.
- Fresh single-turn review, requested as cross-family evidence review.
- Max output tokens: `16,000`.
- Final spec v3 SHA-256: `2554523444f76ff97ec7c8d01ce87a6f3c471a75bac9831e12f200db16d604f5`.
- Review request SHA-256: `5a77c17502307e7cd607e91e9f12263342e2839532c1e98c41c8c0f8723f4af5`.
- Source files: `16`; total source bytes: `42,016`.
- Constructed prompt UTF-8 bytes: `48,562`.
- No API request has been sent. No token charge has been incurred.

The first two local preflight specs were refused before any API call: v1 contained `.bin` suffixes forbidden by the reviewed caller; v2 omitted the review request from the whitelist. Both are preserved. V3 replaces the raw stdout `.bin` with a text derivative containing all non-base64 transport lines and supplies the separately decoded `parent_receipt.json`; it also includes the review request exactly once.

## Cost estimate before approval

Anthropic's published standard API price for Opus 5.5 is USD 4 per million input tokens and USD 20 per million output tokens. The provider tokenizer has not been called because that would transmit the package before user authorization.

For this 48,562-byte prompt, a conservative planning range is 12,000–25,000 input tokens. With an expected 4,000–8,000 output tokens, estimated cost is approximately USD 0.13–0.26. At the configured maximum of 16,000 output tokens and the high input estimate, the conservative ceiling is approximately USD 0.42. Actual cost can differ with provider tokenization and returned output length.

## Gate after review

Only a completed, scope-complete `PASS` with zero blocking findings permits the already-defined local `record-result PASS` and hold release. A BLOCK, incomplete response, API failure or ambiguous state leaves the policy result pending and keeps `first-d0-metadata-hold-20261104` active. No automatic retry is authorized.
