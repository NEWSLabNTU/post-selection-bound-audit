# P4 tool fix (discipline E), written before the fix

- First output: receipt #3045 (243), stdout lines 274-328 and stderr; copies in raw/s2_stdout_3045.txt and raw/s2_stderr_3045.txt.
- What failed: `p4_tools.py` (efaeecfe...) selftest. digest/compare behaved as specified (identical copy -> SAME; mutated copy -> DIFFERENT with center_gt_final_valid_idx byte_diff=1 and center_objects_type byte_diff=1). The crash is in `floatdiff`: `ValueError: Changing the dtype of a 0d array is only supported if the itemsize is unchanged` (stderr traceback, p4_tools.py line 109).
- Cause: the mutated float field is a 0-d array per sample; `a.view(np.uint8)` is not allowed on a 0-d array.
- It judges only my own tool (condition E1); the cause is shown by the raw traceback (E2).
- Fix: new file `p4_tools_v2.py`; floatdiff applies `np.atleast_1d` before the byte view. Nothing else changes: same comparison items, same verdict rules, no tolerance, same selftest mutations and expectations.
- Rerun once: (a) v2 floatdiff on the saved selftest arrays a.npz / b.npz from #3045 (same saved output); (b) v2 selftest in a new work dir selftest/p4_v2. Old outputs kept.
