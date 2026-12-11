# CL807 seed 07, step 6: supplement 01 to STEP6_CANDIDATE_SCOPE_NOTE_S07_20261207.md

Extends `records/STEP6_CANDIDATE_SCOPE_NOTE_S07_20261207.md` (2161349735721bd692f9a907534846a70d9fcc432d13e8e7f39437ad58460371). That note stays as delivered.

Written 2026-12-07 after the owner's ruling for option 1. So far I have only read the seed-06 files and run one inspection script, `records/s07_prep_tools/inspect_s07_prep_inputs.py` (writes nothing). No seed-07 file has been derived and nothing has been sent to 142.

## 1. A seed-06 dependency in the MTR control module that the scope note missed (outside the owner's list)

- **Where:** `code/cl807_mtr_record_r4.py` (4ad6e0452aacd8f3a5121f2e8c836d312cf8c8f6269d02c12160e9a71d498ce1), line 103, inside `gpu_context()`:
  `from run_cl807_r2 import BINDINGS_SHA,SEED,local_path`
- **What it does:** at line 124 that `SEED` goes into `production_adapter(json_verified(source, BINDINGS_SHA), SEED, 'cuda:0')`.
- **Why that matters:** in the bundle's `cl788_wayformer_ledger_stage_b/code/model.py`, `production_adapter` picks `bindings['launch'][str(seed)]` (line 32) and `bindings['checkpoints'][str(seed)]` (line 37). `run_cl807_r2.SEED` is 20261006.
- **Consequence:** with line 103 unchanged, a seed-07 share would load seed 06's launch environment and checkpoint. Line 126 would then stop it ("actual checkpoint differs"). So the candidate would fail safely, but it could never produce a share.
- **Not visible in the requested checks:** `gpu_context` is called only in `share_worker`, not in the template check or the plan check.

**Change needed:** line 103 `run_cl807_r2` → `run_cl807_s07` (the same kind of change as the entry's line 65, which the owner allowed). It is not in the ruling's MTR list ("only the seed and 07's folder"), so I stop and ask.

I searched the PC copy of `code/` for other modules on the production path that import `run_cl807_r2`. The only other one is the entry's line 65 (already allowed). The bundle modules the candidate imports (`cl807_gpu_admission`, `cl807_artifacts`, `cl807_forward`, `cl807_gates`, `model`) do not import it.

## 2. Where the plan check can run

The ruling says: stage only in `s07_production_prep_r1`, "不发 142、不运行", and run only the template check and the plan check.
- **Template check** (`op template-check`) reads only the release and the entry's own bytes, so it runs on the PC.
- **Plan check** (`op plan`) needs 142. It verifies the 07 gate root's bundle under `/tmp3/thsxw_wf/cl807/s07_gates_r1`, loads the NAS binding from the staging folder, checks the NAS mount, and reads the five rehearsal windows from the NAS cache.
- `s07_production_prep_r1` is a 142 path (`/tmp3/thsxw_wf/cl807/s07_production_prep_r1`, dispatch access line 139).

So staging there and running the plan check means one upload to that folder plus one `op plan` call on 142. Neither writes anywhere else, and no production operation runs. I read "不发 142" as "do not launch production on 142", but I have not done either step.

## 3. Facts gathered so far (from the inspection script's output)

- **NAS copy receipt** `NAS_COPY_RECEIPT_S06.json` (0d68a41a…):
  - It has no seed and no timestamp. Its keys are cache_path, files (2916 entries), index_sha256 7f5ba0c4…, mount, schema `cl807-nas-copy-v1`, source, total_bytes 4,559,505,374, and windows 2915.
  - A seed-07 receipt with the same content is therefore byte-identical to 06's. It differs only in where it sits (the 07 folder) and in the binding that points at it.
- **NAS binding** `NAS_INPUT_BINDING_S06_r1.json` (623a916e…): `json.dumps(indent=2)` plus a newline reproduces it exactly. Only seed, `copy_receipt_path` and `copy_receipt_sha256` would change.
- **MTR binding** `MTR_WATCH_BINDING_S06_RECORD_r4.json` (830217cd…):
  - It binds MTR run `cl829-mtr-nuplan-s20261006-a0002`: pid 632320, run_id bb2dada5…, GPU-548f003a.
  - The latest 142 reading (#2256, 05:52) shows that same pid on that GPU and no `run_end_record`, so the run is still the one bound.
  - Its `at`, `baseline` and `baseline_age_s` fields are seed 06's capture from 12-03 22:30.
  - Building a fresh seed-07 binding (live pid identity, start ticks, config and producer digests) needs a read-only check on 142. Without it, the identity fields can only be carried over from 06's binding and marked as such.

## Rulings asked

1. May line 103 of the seed-07 MTR module change from `run_cl807_r2` to `run_cl807_s07`?
2. May I upload the staged files to `s07_production_prep_r1` on 142 and run one `op plan` there? A read-only check of the MTR process identity would go with it, for the MTR binding. The alternative is PC-only: template check only, with MTR identity fields carried over from 06's binding.
