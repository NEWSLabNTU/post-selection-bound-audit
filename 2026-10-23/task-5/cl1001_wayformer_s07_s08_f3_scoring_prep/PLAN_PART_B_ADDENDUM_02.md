# CL1001 plan part B, addendum 02: the 2026-12-07 ruling on the disposition files (bwrap private view)

Supplements `ACCEPTANCE_PLAN_CL1001_PART_B_r1.md` 8d749d91… and addendum 01 ab51e513…; both unchanged. Written before the first run of anything named here.

## Ruling

The ruling (user, in chat, 2026-12-07 after 13:01) agrees to the bwrap private view on these conditions:

1. 142 read access is widened to `/tmp3/thsxw_wf/cl788/full02_20261130_r6/continuation_20261206_01/`, for 07's decision, investigation and owner files. 08's three files are read from 142 only if the local copies are incomplete. Nothing on 142 is written.
2. The six files go unchanged into their seed roots. SHA-256 is computed before and after the copy, and must equal the digests the decision file names; otherwise stop.
3. Scoring runs in a bwrap private view in which only these files are mapped read-only at their original `/tmp3/...` paths. No other path is remapped or hidden: synthetic-target reads and access-log writes happen at their normal locations. After the run, check that `/tmp3` is still absent on the host.
4. Scoring code, check scripts and decision files stay byte-identical. The full bwrap command line and its version go into the delivery.
5. The direct-pipe deploy of the 2.25 MB script is known; state it in the delivery.

## Scripts

All write new files only. SHA-256 recorded before the first run is in `records/PLAN_PART_B_ADDENDUM_02_DIGEST.txt`.

- `exec/relay_disposition.py SEED`: items 1–2.
  - 07: SHA at the 142 source, tar stream 142 → PC memory → 241.
  - 08: from the complete local copies `T5\cl788_wayformer_ledger_stage_b\records\s08_disposition_records_20261206_02`, whose digests equal 08's DELIVERY (955b0788…, dfdcc552…, e41f56a6…).
  - Checks: the streamed digests, the decision's own investigation and owner references (path and digest), and the receiver SHA at 241.
  - Destination: `ROOT/pair_01/disposition/`.
  - Outputs: `records/RELAY_sNN_disposition_r1.txt` and `records/DISP_EXPECT_sNN_r1.json`.
- `exec/check_disposition_241.py`: read-only, on the 241 host, before and after scoring.
  - The copies equal DELIVERY.
  - The decision references are unchanged.
  - The decision binds this seed's packing, formal and certificate, with comparison include.
  - access_check carries the decision digest.
  - `/tmp3` is absent on the host.
- `exec/p4_score_r2.py`: the scoring request is `run/base.json` plus `decision {path: original /tmp3 path, sha256}`.
  - Why: access_gate requires this decision when the compare status is not `ready` (packing_gate.py lines 20–22).
  - It replaces the held `p4_fixture.py score` mode; `p4_fixture.py` itself is unchanged.
  - The launch receipt has the same shape.
- `exec/gen_score_241.py`: writes the driver `records/score_run_<TAG>.sh` and its launcher.
  - Driver order:
    1. disposition check (before);
    2. scoring inside bwrap;
    3. disposition check (after);
    4. `check_seed_241.py rehearsal`.
  - bwrap view: a tmpfs root on which every host top-level entry is bound at its own path (directories read-write and recursive, `/dev` dev-bound, `/proc` bound, symlinks re-created). Only the three disposition files are bound read-only at their `/tmp3` paths.
  - The argv goes to `BWRAP_CMD_<TAG>.txt`; the version goes to the log.

## Rows added

| Row | Check | Passing case | Single-field failing case |
|---|---|---|---|
| D-copy | `relay_disposition.py` asserts plus `check_disposition_241.py before` | all digests equal DELIVERY terminal decision / investigation / owner and the decision's references | a copy whose digest differs (the script stops before writing at 241, the checker reports FAIL) |
| D-host | `check_disposition_241.py after` | `/tmp3` absent on the host after the bwrap run | — |
| P4-score | now runs as in part B, through `p4_score_r2.py` in the view | part B rows | — |
