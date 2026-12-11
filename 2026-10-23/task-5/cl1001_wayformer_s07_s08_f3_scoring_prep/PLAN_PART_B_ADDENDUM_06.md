# CL1001 plan part B — addendum 06: real F3 of seed 20261007 (recorded before the prelaunch check runs)

Basis: the owner signed the F3 and scoring sections of `p5_s07/UNSIGNED_CL1001_S07_F3_AND_SCORING_r3.md` (a3784ab9…) and of the 08 r2 document; record `records/OWNER_SIGNATURE_P5_S07_R3_S08_R2_20261207.txt`; coordinator gate `GATE_CL1001_P5_S07_R3_S08_R2_20261207.md` (bd6260c1…, receipt _2 PASS). Order from the signature: P6 synthetic passed my four checks (records/EXTRACT_P6_SYNTH_OUTPUT_01.txt) → seed 07 F3 → after its receipt passes and the log reconciles, seed 07 scoring. Each section opens once.

| Row | Step | Tool | Passing case | Stop |
|---|---|---|---|---|
| R07-F3-0 | files | `exec/gen_real_f3.py` ef29b3e0… → `records/real_f3_s07_01/` | request differs from the signed draft only in run_root, unlocks, destination, backup, log; unlock differs from its draft only in filled and signature fields (asserted) | any other difference |
| R07-F3-1 | prelaunch, read only | `prelaunch_s07_241.sh` eb47c688… | RUN_ROOT_ABSENT, NO_OTHER_SCORING_PROCESS, PINS_OK 46 (registration, A1, groups, S03, RANK, B10, manifest and its 32 members, seven CL131 modules), IMPORTS_OK 7, H5 stat only | any STOP line or missing OK line |
| R07-F3-2 | stage + detached launch | `stage_launch_s07_241.sh` 626ba5bb… | four files written with their digests, the F3 process seen after 3 s | STOP line; then nothing further without the owner |
| R07-F3-3 | collect, read only, at least 15 minutes after the previous read | `collect_s07_241.sh` 682153ff… | f3.rc present; COLLECT_JSON line | process still running → next read after 15 minutes |
| R07-F3-4 | reconcile on the PC | `exec/reconcile_real_f3.py` 48be03d1… | PC log equal to the base, suffix appended (one reservation, closed), primary = backup, ACCESS opened and usable with the expected H5 digest, bindings, read counts | PC log conflict, missing results, open_failed, digest mismatch, rc ≠ 0 → stop and report to the owner |

- F3 decision (carried from seed 06): F3.json passed is true; each computable comparison has mean and two-sided 95% upper endpoint strictly below zero. A failed or uncomputable F3 returns to the owner and scoring does not start.
- Writes: 241 only under /home/thsxw/cl812_s07_rehearsal_01/real_f3_07_01 (new); PC only the task folder and the one suffix append to `cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md` that the signed one-use rule requires.
- Launch environment identical to seed 06's launch.sh (thread variables, no GPU), detached with setsid nohup so that an ssh client timeout cannot cut the process; exit code in f3.rc.
- Custodian and sole launcher: this session; exclusive from the generation time in release_fields.json until PC log reconciliation; PC log base 023464df…, 378269 bytes.
