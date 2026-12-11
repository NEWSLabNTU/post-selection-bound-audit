# CL1001 plan part B — addendum 07: real registered scoring of seed 20261007 (recorded before its prelaunch check)

Basis: owner signature of the 07 r3 scoring section (records/OWNER_SIGNATURE_P5_S07_R3_S08_R2_20261207.txt); scoring condition 1 met: the real F3 receipt passed and its log transaction reconciled (records/RECONCILE_REAL_F3_S07_OUTPUT_01.txt, entry 73, PC log f1ed53d7…).

| Row | Step | Tool | Passing case | Stop |
|---|---|---|---|---|
| R07-S-0 | files | `exec/gen_real_score.py` 5fafb72a… → `records/real_score_s07_01/` | request differs from the signed draft only in the F3 receipt reference and the release fields (run_root, unlocks, destination, backup, log); unlock only in filled and signature fields (asserted); refuses unless F3 passed and the PC log equals the F3 reconciliation | any other difference |
| R07-S-1 | prelaunch, read only, at least 15 minutes after the previous read | `prelaunch_s07_241.sh` 790f4576… | RUN_ROOT_ABSENT, HOST_TMP3_ABSENT, NO_OTHER_SCORING_PROCESS, PINS_OK 49 (registration, F3 unlock, F3 primary and backup, A1, groups, S03, RANK, B10, disposition receipt, packing receipt, certificate INDEX, checker and its expectation, the three disposition copies, the bundle manifest members), df above the P4 paired output size | any STOP line or missing OK line |
| R07-S-2 | stage + detached launch | `stage_launch_s07_241.sh` 03c323f1…, driver.sh 27dd9a2c… | five files written with their digests; driver: disposition check before PASS, scoring in the bwrap view (three --ro-bind, nothing else remapped), score.rc, disposition check after PASS, /tmp3 absent | STOP line; then nothing further without the owner |
| R07-S-3 | status reads at least 15 minutes apart | `status_s07_241.sh` b8001e11… | DRIVER_DONE in SCORE.log | — |
| R07-S-4 | collect (receipts only; ACTIONS and WINDOWS stay on 241) and reconcile | `collect_s07_241.sh` 2b7f4912…, `exec/reconcile_real_score.py` 3328497b… | suffix appended to an unchanged PC log (one reservation, closed); score.rc 0, no failure files, access opened and usable, formal and certificate receipts passed with primary = backup, order, radii receipts, read counts, disposition before/after, /tmp3 absent | any FAIL, PC log conflict, ambiguous exit → stop and report to the owner |

- Launch environment of seed 06's launch.sh (thread variables, no GPU, no nice) inside the bwrap view of the 2026-12-07 ruling; the P4 rehearsal used the same view with nice/ionice added.
- Writes: 241 only under /home/thsxw/cl812_s07_rehearsal_01/real_score_07_01 (new); PC only the task folder and the one suffix append to the cl149 access log.
- The formal receipt digest from this run is the seed-07 input of the real Delta_WF lock config.
