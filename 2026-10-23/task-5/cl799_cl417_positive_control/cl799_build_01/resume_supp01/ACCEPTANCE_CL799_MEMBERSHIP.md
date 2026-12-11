# CL799 P2 manifest membership acceptance

Use `check_membership_241.py` SHA-256 `7040b83921e389402ba4d636023adaca8966c418d3f260070e321d390f213504`. Freeze the 241 request after verifying the completed 243 P1 readback, export and sample-list hashes. Only the CL799 241 root receives a copy of the selection and this membership receipt. The two frozen A4 manifest descriptors are read through the exact run-record path and SHA. Preserve the manifest digest, record count and selected hits in the raw receipt.

| Property | Positive check | Single-field challenge |
| --- | --- | --- |
| P2. Seen and unseen sample identity | Check `(root_id, artifact_sha256, h5_name, record_key)` for every selected window. X must be present in M_Y only and Y in M_X only. Check each original manifest against the A4 SHA and row count, and the selected totals against the P1 output. | Flip one Y window's block field on a separate in-memory copy. Both the local synthetic challenge and the live metadata challenge must fail at the original membership comparison. |

Failure stops before cache. A positive P2 receipt and both window hashes bind the later cache. The selection export is metadata from CL799 only and contains no labels or prediction errors.
