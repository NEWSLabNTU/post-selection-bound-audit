# First D0 metadata receipt request — T8 coexistence v1

Status: local draft only; no server action is authorized by this document.

The unchanged first-D0 metadata action may run only after a separate approval opens its one-shot gate. The approval must bind the other-mainline job name `T8`, the SHA-256 of `USER_T8_COEXISTENCE_DECISION.md`, and the SHA-256 of `REPLY_SKILLFORMER_DURING_T8.md`. The runner remains CPU-only, reads only the already-defined metadata scope, uses the existing limits and timeout, and must record action start and end times. It must not use a GPU or write the T8 deployment directory, write domain, or data root.

This request does not initialize the real execution policy and does not authorize SSH.
