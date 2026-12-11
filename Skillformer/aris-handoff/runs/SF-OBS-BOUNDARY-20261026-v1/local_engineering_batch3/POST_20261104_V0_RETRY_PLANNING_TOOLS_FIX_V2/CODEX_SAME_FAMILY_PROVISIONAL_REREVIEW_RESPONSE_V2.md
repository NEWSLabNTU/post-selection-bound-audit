# Fresh Codex same-family provisional rereview — V0 retry tools V2

Verdict: **PASS**, 0 blocking, local V2 tooling only.  Claude cross-family
review is still mandatory before use; no retry or server action is authorized.

Reviewer: `/root/v0_retry_fix_review`, OpenAI Codex; fresh context; requested
GPT-6-Astra / ultra, exact served model/effort not independently exposed.
Classification: same-family provisional.

The reviewer verified all 9 manifest files, the corrected runner-v5 SHA, exact
sidecar SHA propagation through init/gate/runner/driver, and driver-v16's pin
lifetime through initial, per-parent and pre-SSH policy checks with `finally`
cleanup.  Validator output distinguishes real `FAILED_PRESERVED` from the
validation-only `NOT_STARTED` shadow.  Wrong external SHA refuses before result
write; wrong policy pin refuses before Popen; the correct pin reaches exactly
one substituted final worker SSH Popen.

Non-blocking:

1. gate v11 accepts a syntactically invalid retry SHA at locked init and only
   refuses it on open; this cannot reach SSH but should be moved earlier in a
   future version.
2. The test result's `only_substitution` wording is broad: it also fixes time,
   replaces monotonic, caches the driver loader and injects a synthetic
   control-upload PASS.  The evidence proves the batch-extract boundary, not a
   real upload, SSH connection or remote extraction.

The reviewer was read-only and did not rerun tests, modify policy, connect to a
server, read real data or use a GPU.
