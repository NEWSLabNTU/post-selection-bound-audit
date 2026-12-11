# CL176 code binding

This record was written 2026-11-14 at 14:21 (+08:00), for dispatch step 1. It is written **before any store file is opened**: up to this point no store has been opened or hashed in this task. Windows and labels have been read only from synthetic tables.

## Bound files

| File | SHA-256 | Role |
|---|---|---|
| `cl176_cross.py` | `20dabc5ac06602f08116a4d72be4981822ed92b9020c1e6b46f78057f0abfc0d` | this task's code |
| `tests/test_cl176.py` | `62cd811874a0dd4f61b9884fd2854369a59424a94c01c16de34525d4c1cc5be4` | synthetic tests |
| `cl172_analysis.py` | `60965bf642cfe674b2268a7f3ab4c124f09b9b0658bae2557cbe2172f7ee6b0f` | CL172, unchanged copy (`full_fit`, `window_tables`, `spearman`) |
| `cl172_sampler.py` | `e4afc1bb0156cb2c395bb818ec3bb036c5ed1d3eedc1bf063f015c3712399d08` | CL172, unchanged copy (imported by `cl172_analysis.py`; not used for sampling here) |

The following are used in place on 241, read only and SHA-checked by the code:
- `cl152_desc.py` `072fa085…`: three-level aggregation `agg` and nominal band `band`;
- `stat_inference.py` `f102a34b…`;
- the city table `8998cbaa…`;
- `ego_scorer.py` `2c422b83…`.

## Tests (6, synthetic)

1. **Same additive table for both seeds:** in every window r_out = r_in = 1 and d = 0.
2. **Independent effects for the two seeds:** the window-equal mean of r_out and of r_in lies within 4·SD/√N of 0. N = 400, L_w = 20. The rule was written in the test file before the run.
3. **A constant vector:** a window with a constant α̂ is excluded and counted. Its r_out, r_in and d are NA, not 0.
4. **Split, same additive table:** μ, α̂(o*) and β̂(i*) equal the hand values, the interaction residual is 0, and the total equals the table maximum.
5. **Split identity and special windows:** μ + out + in + residual = D_dst(a*_src) per window within 1e-9 mm. Windows with L_w = 1 give only the fifth term; windows with L_w = 0 or an abstaining source give 0.
6. **End to end:** synthetic stores, window tables and CL172-format B7 and CL168-format table 3 files. Reconciliation passes, two runs are byte-identical, and a wrong target or a wrong same-oracle count gives rc 3 with only `RUN_CHECKS.json` written.

| Where | Result |
|---|---|
| Local (numpy 2.0.2, Python 3.9; bands skipped because `stat_inference.py` needs Python ≥ 3.10) | 6 / 6 OK |
| 241 `/home/thsxw/cl131/cl176_cross_seed/tests_stage/` (numpy 2.2.6, Python 3.10.22, bands enabled; ssh_log #161) | 6 / 6 OK |

From here on these files are not changed. The run script checks their SHA before running.
