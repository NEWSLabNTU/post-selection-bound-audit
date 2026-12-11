# CL770 B1 registration and access plan

Each arm has one registration per purpose. Bind the exact reviewed registration bytes, arm and native run ID, epoch-100 checkpoint SHA, cache/ledger SHA, scope of window IDs, allowed H5 fields, tool SHA, output and authorized execution window.

| Arm | Purpose | Scope |
|---|---|---|
| M_X | minimum_usability_gate | Matched, minimum usability check |
| M_X | scoring | Full, after the same arm passes F3 |
| M_Y | minimum_usability_gate | Matched, minimum usability check |
| M_Y | scoring | Full, after the same arm passes F3 |

At separately approved activation, the bound tool expects a JSON object with `purpose`, `registration_sha256`, `registration_path` and `phrase`. Its phrase has the form `DEV-UNBLIND:<purpose>:<registration_sha256>`. Verify the existing registration bytes before constructing the object. F3 uses `--unlock-json`. The full scorer uses `--dev-unlock-json`. Keep each request and output in its arm and purpose directory under the restricted root.

The access log row to append only during authorized access records Taipei time, arm and native run ID, purpose, split, registration SHA, checkpoint and H5/cache provenance, allowed fields, expected and actual window counts, result, and restricted output path. The registered log is `T5/cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md`. No example contains a live value or creates a log entry.

Synthetic uses the existing open split and receives no unlock. Only `center_gt_trajs` and `center_gt_trajs_mask` from the generated H5 are made available for synthetic truth. The real pipeline's activation still requires independent review and approval.
