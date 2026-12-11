# D02: why t_check_r2.py replaces t_check.py (written before either was run)

Found by reading, before any SHA was fixed, before deployment, before any run.

- Where: `harness_issues`, the expected set of check names.
- Defect: `HARNESS_SKIPPED_NAMES` is meant for the real-file checks of class `Receipts/Scalar`, which `--standin-only` skips.
  It was applied to every class, so it also removed `Boundary: real_refused_absent_unverified_mismatched`, which does run.
  The check would then expect one check too few.
- Change: the pattern applies to class `Receipts/Scalar` only. One line. Nothing else changes.
- What is compared after the change: the same items as before, with that Boundary check now required as well. Stricter.
- `t_check.py` stays as written and is never run. `t_check_r2.py` is deployed under the remote name `t_check.py`.
