# Rehearsal of the seed-07 recovery path, advance case (record, 2026-12-08 00:0x)

What was exercised: the stage and prepare of the case "07 stops after publishing a checkpoint" (for example a CUDA
launch timeout in epoch 2): a new attempt a0002 in mode resume from a0001's last archived checkpoint (stand-in: the live
root's last published checkpoint, epoch 1), and 08 in mode train after it. Rehearsal only: throwaway names; nothing
submitted or launched.

- Render: make_s0708_recovery_r2.py facts_s07_rh_adv_r2.json → s07_rh_adv_r2/ (prepare af4ca638…, run_seeds 3e58bd90…,
  stage 5abefa0d…2dc6); CHECK_RENDER_3 PASS 3/3.
- Precondition: 07 published epoch 1 (checkpoint mtime 23:25:06.67, nas_archive_complete event; #6364).
- Call #6365, 00:00:36–00:00:59, request_sha256 5abefa0d…2dc6 = the stage file, rc 0 (~22 s, including the
  qualification reads of the 784 MB-class checkpoint receipt and replica).
- Result for 07: mode resume, case advance, resolve / check_flow / mtr_check_options / application_loader PASS,
  resume origin = a0001 epoch 1, global_step 1901, checkpoint epoch=001-b6a6e619d7c534adf.ckpt sha 008afa3b…1f24,
  run 6a6e619d…; scientific_binding_equal_to_parent true (binding e104b3bc…9241 = a0001 run_start's; the prepare asserts
  it, then resolve_resume + qualify_row + check_structure + load_records ran without problems). Config e3ce96ea….
- Result for 08: mode train, all PASS, binding eb7eb811…4454 (same as in the zero rehearsal #6335).
- Receipt TARGET_NAS_PARSE_RECEIPT.json a17b3655…faabb.
- Config diff (compare_s0708_configs.py 6365 vs recovery16/observed/6252) → COMPARE_CONFIGS_6365_1.txt: RESULT PASS,
  unexpected 0. 07: run_identity/output_dir/controlled_stop/application/mount_status_path, parent_roots set to
  [a0001 root, lineage d4ec548e…], verification_roots [] (a0001 has no verification_records.jsonl), rule version
  cl94-crossroot-v1, mtr.restart → restart_s20261007_nas.json eaee3ce1…; mtr.registration unchanged (aca48872…), the
  continuation registration [a0001, a0002] is carried in the restart evidence. 08: application only.
- Launch script (step 6) rendered from this real stage output into the scratchpad only (never sent):
  launch_verify 13b7ac07…68da expects first row epoch 2 and global_step 1901, rng_restored at epoch 1, receipt a17b3655…,
  binding e104b3bc…, config e3ce96ea…; check_r3 PASS 4/4.
- Concurrent readings at 00:00:37: GPU1 20896 MiB used / 11255 free / 0 % at that instant (only 07's 3177161);
  GPU0 9995 used / 100 % (1054522, 1729349, not ours); vmstat bi 101980, load 11.70; /home 2195196514304 B free.
- Leftover on 241 (rehearsal, never launched, nothing deleted): nas_s07_rh_adv_r2/, evo_nas_s07_rh_adv_r2/.

Both branches of the 07 recovery path (zero → train a0002; advance → resume a0002) have now run their stage and
prepare on 241 against the live 07 files. Not exercised on 241: the submit step itself (launch_verify), which for 06
ran in the same form as recovery16/launch_verify16.sh.
