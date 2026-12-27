# Freeze record: projection–sign confirmatory addendum v0.10 with implementation specification v1

Written 2026-11-22 15:20 (UTC+08:00, clock checked 15:20:23). The freeze takes effect when this file is published in timestamped push 59. Publication of push 59 follows the lead's sending of the push-59 dispatch, which constitutes his approval of these exact bytes.

## Bound files

| File | SHA-256 |
|---|---|
| `cl486_projection_sign_v0_4/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md` (text approved by the lead 2026-11-22 14:46) | `3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b` |
| `cl488_projection_sign_core/IMPLEMENTATION_SPEC_v1.md` | `fa00ddd23e986c6e461349913ec178fdb1cf6310e7ef30309997e6386647aa3c` |
| `cl488_projection_sign_core/cl485_core.py` | `67a947f1ea1b63dbfa9531065381027d3f587f0ff3749eae3334b277743cc685` |
| `cl488_projection_sign_core/test_cl485_core.py` | `74cd5ee88a731fd9cc0ac480b7be99a894d515e13f213d56ea7f79a824631106` |
| `cl474_core.py` (imported unchanged) | `5998c8fea6c6321c06d7ebbfe775d28458dcb8f6d9c884dc8778f84e4e73a945` |
| `cl240_core.py` (imported unchanged) | `00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40` |
| `cl486_projection_sign_v0_4/DISPATCH_CHECK_DISCIPLINE_v1.md` | `cdb9750d97e0069113934a393bc3d03de4e661d32fe76d29e43bdb4b17822924` |

## State at freeze

- **Anchor step 1 (no truth) passed on host 241.** Report `REPORT_CL488.md`: 8 synthetic tests passed; 2,806 scalars compared against the original CL474 code on the dry run, with 0 differences; H5Truth, check_split and HDF5-open calls were all 0.
- **The reviewing lead re-ran the 8 tests independently.** On a separate machine with NumPy 2.2.6, all 8 passed. On 300 random synthetic windows, L and K counts recomputed directly from the definitions matched the module in every window.
- **Truth of S1, S2 and S3 has not been read for this analysis.**
- **Development truth.** No development-truth access has been made for this addendum. Only CL474's earlier accesses exist.

## Next, in order

1. **Anchor step 2:** three development-truth accesses, one per seed, approved 2026-11-22 12:31. A failure blocks all site reads.
2. **Site adapters (S1 WOMD hook; S2 held-out amendment; S3/S4 Wayformer plan revision).** Each adapter, with its specification, is bound in its site's release record before that site's read.
