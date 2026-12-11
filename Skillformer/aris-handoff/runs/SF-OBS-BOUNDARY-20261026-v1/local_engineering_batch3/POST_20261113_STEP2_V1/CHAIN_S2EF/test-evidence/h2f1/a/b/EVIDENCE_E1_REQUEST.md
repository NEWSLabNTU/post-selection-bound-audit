# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2e_b99548f5_b2_e1
- action: task-evidence-readback
- plan SHA-256: df773c0d610772efb119d4247aa651350ef9c1b4bc4f283bad06d6721a10b8cf
- limits: {"action_seconds": 1800, "gate_overhead_seconds": 60, "output_bytes": null, "return_bytes": 1610612736}

Scopes (word for word):
- evidence readback (read-only): for the listed runs only, the files in artifacts v8 RETURNED_PATHS (prefix curve, failure record, rescale log, provenance, recorder steps/diagnostics/TRUNCATED) that the supervisor pinned, each equal to its pinned size and SHA; never checkpoints, prefix checkpoints, snapshots or completion.json; no writes, no signals, no process census

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.
