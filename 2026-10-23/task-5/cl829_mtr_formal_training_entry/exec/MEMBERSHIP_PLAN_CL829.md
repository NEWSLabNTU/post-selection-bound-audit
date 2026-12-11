# CL829 membership and seed-order checks

The membership join runs on CPU with nice 19, idle-class I/O and CUDA hidden. It opens the two identity datasets of each record. Expected populations come from r2 section 2.7 and Supplement 04. Existing records remain read-only.

| Property | Script, SHA-256 and governing expectation | Passing case | Single-field failure case |
|---|---|---|---|
| P4 nuPlan physical membership | `build_membership.py`, `05d7e7953f67e68d28e993f950fee272f5bfe1ddf2a839c69e827a45ef3ca665`. For every root the two physical sets match and each has unique pairs. The total is 705,832. | Same pairs with different record-group labels. | Replace one `center_objects_id` in the MTR index. |
| P4 WOMD membership | Exact bound `supp06_womd_train_extra_keys_241.py`, `d62cdc9a86c55a10b5af327587859481f41dc0f1baf5585065663a7384f643b3`. CL211-only pairs equal zero, and both indexes are unique. CL211 has 486,484 records. Extra MTR pairs are described and excluded from the frozen membership. | The MTR set contains the CL211 set. | Remove one CL211 physical pair from the MTR index. |
| P3 frozen mapping | `build_membership.py`, same digest. Every output group is reached through `(scenario_id, center_objects_id)` in the same reference root, with a complete one-to-one correspondence. | Group names shift while physical IDs match. | Substitute a second group for one physical target. |
| Seed order from Supplement 04 | `reference_order.py`, `6f9af198d47e779c835e5c9d24c0423ee4685836a9168d049e9d68c6c51f8eee`. Replay the bound reference root order, legacy NumPy shuffle per root, and the corresponding seed. Store one order per seed. Where a published actual-order digest exists, match that digest. | Use each reference config's seed and its own record list. | Change one replay seed. |
| Data binding | `prepare_nuplan_membership_spec.py`, `ce15b3aa85402b5652df04875fa6789e90bd1cf114f147302f71241e8bbf849a`. Bind the reference manifests to CL722 source records, and the MTR manifests and sizes to the completed CL722 packing receipts. | The current source manifest matches its stored digest. | Change one manifest byte. |

The deployed script, input spec and completed output digests are recorded before the downstream clustering step. Any real membership mismatch stops the affected task before clustering.
