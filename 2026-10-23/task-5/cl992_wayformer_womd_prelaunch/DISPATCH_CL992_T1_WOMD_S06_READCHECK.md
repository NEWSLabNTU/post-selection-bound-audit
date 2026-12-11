# Dispatch CL992-T1: Wayformer WOMD seed 20261006, configs, launch scripts and the segment data read check on 142 GPU1; formal training NOT started by this dispatch [C01][C02]

Tier 1 - if this is wrong we lose about one hour of GPU1 and the configs are rewritten; recovered by: the read check trains nothing, writes no checkpoint and uses its own output root; the formal run is a separate release by the coordinator and the owner [N01].
Action: run [C03]

Written 2026-12-08 23:47, session 「科研（6）」 (coordinator), skills release `T5\cl635_skills_release_active`, reviewer tools v6.
Recipient: 「Wayformer WOMD 缓存构建执行」, the session that delivered `T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PLACE_142_RECORD.txt` [C04].

- Inputs: section 2. Write targets: the access block. Downstream use: the coordinator checks the configs, the read check and the scripts, writes the launch WALK r2 and EVIDENCE r2, and the owner releases the formal seed-06 run. Possible spend: GPU1 for the read check (minutes), CPU and disk on 142.
- The owner's words: "空着，可以写派发" (GPU1 is free) [C05]. GPU1 is assigned to WOMD seed 06 by the S2 final [C06].

## 0 Step 0

Check that the CLAIMS file beside this dispatch ends in `RESULT: PASS` and records the digest of the bytes you received; otherwise stop. For each fact this dispatch rests on, name any file or observed state that contradicts it; stop on a contradiction backed by a file or raw output.

## 1 What this serves

The paper's claims must hold on a second dataset. This dispatch prepares the first Wayformer WOMD training run exactly as the frozen training registration v1.0 [C07] says, and runs the read check its section 3 requires before each seed [C08], so that the formal launch is a single release.

## 2 Basis (verify each digest with your own script; stop on a mismatch)

- Training registration v1.0 frozen: `T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md` 205bfbf986db38dfd77ea5f9fbe9acb9466c451878379b4732dd44af9ca3b53a [C07]
- S2 device final: `T5\cl992_wayformer_womd_training_package\S2_WAYFORMER_WOMD_GPU_FINAL_20261206.md` 2479fc899a7a381f9a5c05dc2d7612571c7afbccce33b7c6b6b3c9c5c8fe644f [C06]
- Binding table r2 (checked; on 142): `s3_exec\phase_b\root_record\PRETRAIN_BINDING_TABLE_WAYFORMER_WOMD_20261208_FOR_CHECK_r2.md` d20b954031c9bcb6eafb4efe9adaa25f9d679f5a1200346b9a1949cb33581d6e [C09]
- Root record v2 (on 142): `s3_exec\phase_b\root_record\ROOT_RECORD_WOMD_LZF_v2.json` 7ae5385b62eda772748e4eb21315edbbf546c1d257528d4b4f779187fbe2c350 [C10]
- Training entry PC copy (13 files equal to 142): `T5\cl471_wayformer_training\entry\train_entry.py` 84f288925bb5565264219f56bbede594c452479e16afd097768961cbc20a8955 [C03]
- Check discipline: `T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd [C11]. Follow it from the line `---` to the end.

## 3 Scientific constraints (stop and report if any would have to change)

1. Configs: each WOMD config is its same-seed nuPlan baseline with only the keys the registration allows changed: raw keys `cache_path`, `exp_name`, `h5_path_map`, `output_dir`, `run_identity`, `train_roots`, `write_domain` [C12]; categories data root list, per-root `max_data_num`, `starting_frame`, run identity and directories, CUDA device [C13]. `frozen_root_record` and `frozen_h_manifest` belong to the data root list (binding table r2). Every other key, value and nested value equals the baseline. Precision, batch, workers, epochs, optimizer and schedule are never edited.
2. Seed: `seed`, `data_order_seed` and `PYTHONHASHSEED` all equal the seed [C14]; `PYTHONHASHSEED=0` from the cache build is not carried into training.
3. Data: `train_roots`, `frozen_root_record`, `frozen_h_manifest`, `cache_path`, `h5_path_map`, `max_data_num`, `starting_frame` take the values of binding table r2, and are identical between the read-check config and the formal config of a seed [C15].
4. The read check runs the same entry with `--mode segment --stop-after data`, its own output root and run identity, and the segment values of binding table r2 [C08]. It trains nothing and writes no checkpoint [C16].
5. Device: seed 06 on GPU1, one seed per device, no other job on it [C06]. Before the read check, read on 142 (read-only) which UUID and PCI bus id GPU1 has, that it is not a MIG instance, and that no process holds it; set `CUDA_VISIBLE_DEVICES` and `gpu_bus_id` from that reading. If anything holds GPU1, stop.

## 4 What to do

1. Find how the nuPlan formal runs were launched (`/tmp3/thsxw_wf/formal_v3_2`: the launcher, its environment, the command line, the output layout) by reading the files there; write what you found with paths and digests. Reuse that launcher unchanged; if it cannot take a WOMD config without code changes, stop and report.
2. Write three formal WOMD configs (`womd-s20261006-v1`, `womd-s20261007-v1`, `womd-s20261008-v1`) and the seed-06 read-check config (`womd-s20261006-v1-readcheck`) under `/tmp3/thsxw_wf/womd_v1/configs/`. Output roots under `/tmp3/thsxw_wf/womd_v1/train/<run identity>`. Seeds 07 and 08 take the device S2 expects now (07: the MIG instance; 08: GPU1); when either is launched on another device, write a new config version in which the device keys alone are changed, and record that diff [N01].
3. A diff script compares each WOMD config with its same-seed nuPlan baseline key by key (nested), prints every difference, and exits non-zero on any difference outside constraint 1; a second check compares the seed-06 read-check config with the seed-06 formal config on the data keys of constraint 3. Run each first on a config with one field changed outside constraint 1 and report its exit code, then on the real configs [N01]. Record script digests before the first run.
4. Device reading (constraint 5), saved as a record.
5. Run the seed-06 read check on GPU1 through the launcher of step 1. Save the full output, the exit code and the lineage `run_start` of the read-check root.
6. Write, do not run: the formal seed-06 launch script; a status script (process by /proc, device by nvidia-smi listing every process on GPU1, free space of `/tmp3`, last checkpoint and lineage row) [N01]; and a script that reads the formal run's `run_start` `manifest_sha256` and compares it with the read check's [C17]. Test the compare script on the read check's own `run_start` against itself (equal) and against a copy with one character changed (unequal).
7. Deliver and stop. Do not start the formal run.

## 5 Rules that the formal run will follow (write them into the launch and status scripts; the coordinator checks them)

- Restart identity: after an external interruption confirmed by logs (registration item 10 [C18]), the same seed and config restart from step 0 under `womd-s<seed>-v1-r2` (then `-r3`); the old root is kept, not resumed, and a file `VOID_<old identity>.txt` beside it states the cause and the log lines.
- A process other than ours found on GPU1 during the run: record it and report to the coordinator; do not kill it.
- Disk: the entry's `local_budget` keeps the nuPlan baseline value; the status script reports `/tmp3` free space each read, and a reading under 2 x `free_floor_bytes` is reported at once.

## 6 Failure modes to guard against

- Never edit a failing diff or check until it passes; a failing check is reported.
- Never hand-copy a digest or value: scripts read them from the files.
- Never start the formal run; never touch CL807 07 on the MIG instance; delete nothing; status by /proc, not kill; polling output is not sent to /dev/null.
- If something is unclear, stop and ask; do not guess.

## 7 Delivery

A report with: the launcher findings (step 1), the four configs with digests, both checks (violation run and real run), the device record, the read-check output, exit code and `run_start` `manifest_sha256`, the three written scripts with digests, and the compare-script test. Send to 「科研（6）」.

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
READ   | pc  | T5\cl992_wayformer_womd_prelaunch
READ   | pc  | T5\cl471_wayformer_training\entry
READ   | pc  | T5\cl635_skills_release_active
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
READ   | 142 | /home/thsxw/cl464
READ   | 142 | /home/thsxw/wf_train/entry
READ   | 142 | /tmp3/thsxw_wf/formal_v3_2
READ   | 142 | /tmp3/thsxw_wf/womd_v1
WRITE  | 142 | /tmp3/thsxw_wf/womd_v1/configs
WRITE  | 142 | /tmp3/thsxw_wf/womd_v1/train
WRITE  | 142 | /tmp3/thsxw_wf/womd_v1/launch
WRITE  | 142 | /tmp3/thsxw_wf/womd_v1/logs
```

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 205bfbf986db38dfd77ea5f9fbe9acb9466c451878379b4732dd44af9ca3b53a
C02 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_P10.md | 6b00b536712726fcf7743c8e1543edf52652cd7f3e3388e5937afba07f5be69a
C03 | exec | T5\cl471_wayformer_training\entry\train_entry.py | 84f288925bb5565264219f56bbede594c452479e16afd097768961cbc20a8955
C04 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PLACE_142_RECORD.txt | ce2b41ad42477c11d271ac5087ec213dd1f9eebe96faa0a3e1bd10be6f142544
C05 | ruling | T5\cl992_wayformer_womd_prelaunch\OWNER_MESSAGE_2026-12-08_2344_GPU1_FREE.txt | 2 | contains "空着，可以写派发"
C06 | line | T5\cl992_wayformer_womd_training_package\S2_WAYFORMER_WOMD_GPU_FINAL_20261206.md | 21 | contains "GPU1 先空出就先开 06"
C07 | sha | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 205bfbf986db38dfd77ea5f9fbe9acb9466c451878379b4732dd44af9ca3b53a
C08 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 64 | contains "--mode segment --stop-after data"
C09 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\root_record\PRETRAIN_BINDING_TABLE_WAYFORMER_WOMD_20261208_FOR_CHECK_r2.md | d20b954031c9bcb6eafb4efe9adaa25f9d679f5a1200346b9a1949cb33581d6e
C10 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\root_record\ROOT_RECORD_WOMD_LZF_v2.json | 7ae5385b62eda772748e4eb21315edbbf546c1d257528d4b4f779187fbe2c350
C11 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C12 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 36 | contains "`cache_path`、`exp_name`、`h5_path_map`、`output_dir`、`run_identity`、`train_roots`、`write_domain`"
C13 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 48 | contains "允许的差异只限第 1.2 节标“配置改键”的五项"
C14 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 49 | contains "`seed`、`PYTHONHASHSEED`、`data_order_seed` 同号"
C15 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 66 | contains "不得不同"
C16 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 67 | contains "不训练，不写 checkpoint"
C17 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 67 | contains "manifest_sha256"
C18 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 51 | contains "旧目录标废保留，不续训"
N01 | nocode | dispatch for WOMD seed-06 configs, scripts and the segment read check; formal training not started
```
