# Acceptance plan: CL829 WOMD label-free ledger throughput (r1)

Tier 1 - if this is wrong we lose a throughput reading credited under a property it does not have; recovered by rerunning the checks on the stored outputs.
Action: run tools/derived/verify_throughput.py [C03]

Dispatch: `cl858_handoff_wayformer_review_4/schedule_20261206/DISPATCH_CL829_FIRST_CHECKPOINT_LABELFREE_THROUGHPUT.md` [C01]. Measurement moved by the owner to after MTR WOMD seed 08 [C15]. This plan is recorded before the first check run on 241; its digest goes into `records/PLAN_DIGEST_RECORD_r1.txt`.

## Scope

The dispatch names four properties, T1 to T4, and asks for no new counterexample test matrix [C02]. Rows T1a to T4 split those four; X1 and X2 are the two extra rows this plan adds. Each row has one case that has to pass (a real or dry run output) and one single-field violation that has to fail. The violation is applied by the same check script to an in-memory copy (`--negative`); there is no separate test suite.

Check script: `tools/derived/verify_throughput.py` [C03]. Checked outputs come from `tools/derived/womd_throughput.py` [C04] and `tools/derived/build_womd_inputs.py` [C05]. The unchanged C04/C05 copies used by both are entry.py [C16], editor.py [C17] and mtr_adapter.py [C18]. Server scripts: deploy and build [C08], CPU dry checks [C07], real measurement template [C06]. The filled copy of the template gets its own digest before the real run, and the digest of its inner script becomes the X2 value.

Where each row runs:
- format-check dry run (CPU, latest completed checkpoint of the running attempt): T1a, T1b.
- synthetic dry run (CPU, C05 stand-in decoder on the built inputs): T1b (NMS source alone), T1c, T2a, T2b, T2c, T3, X1.
- real run (241 GPU1, seed-06 epoch-40 weights, after seed 08): all ten rows.

## Rows

| Row | Property | Loss it prevents | Required value and its source | Case that has to pass | Single-field case that has to fail |
|---|---|---|---|---|---|
| T1a | Correct weights: the seed-06 attempt a0010 checkpoint of completed epoch 40, resolved from its terminal record, lineage chain, file digest, tensor digests and NAS receipts [C11] | wrong or intermediate weights credited as epoch 40 | run config digest from the launch-bound parse receipt [C09]; terminal finished with 40 of 40 epochs and chain 1..40, as the driver's own completion check [C19]; checkpoint file digest recomputed by the check equal to the lineage and run_end_record digest; ledger header names the same digest | real run; format-check on the latest completed epoch k (chain 1..k) | `identity.checkpoint.checkpoint_sha256` last hex digit changed |
| T1b | Model built through the training route: bound sources, strict load, FP32, training matmul precision and determinism [C11] | a different model or precision timed | read from the bound run config at check time: MTR.py and motion_utils.py digests, count of bound sources, float32 matmul precision, deterministic and benchmark flags, anchors digest; strict load true; parameters float32; 60 future frames [C20] | real run; format-check; synthetic checks the NMS source alone | `identity.model.nms_source_sha256` last hex digit changed |
| T1c | Label-free inputs: input shards hold the history/map members of the entry contract and come from the registered window list; in the real run, S4(b): another synthetic future set leaves the output bitwise unchanged | future or label data in the inputs; a forward that depends on future placeholders | member set of the entry contract [C16][C21]; window list digest [C10]; S4(b) verdict pass | synthetic and real runs on inputs_r1 | first input shard's member list gains `obj_trajs_future_state.npy` |
| T2a | Formal packing: consecutive 128-action groups within each window with the real tail and no companion rows; action order of the editor; output read back through the entry's readback [C12] | packing changed for speed; wrong action set | per window, batches equal to the 128-groups plus tail from SELECTION; readback gives one summary per saved window | synthetic and real runs | formal first shard `side.batches[-1] + 1` |
| T2b | Certificate: one action per input on the same windows and actions [C12] | certificate rate converted from the batch rate | every batch of size 1 | synthetic and real runs | certificate first shard `side.batches[-1] + 1` |
| T2c | Noise: the registered construction with MTR's 31 slots [C13][C14]; amplitudes fixed before the run, N1 and N1b at 0.1 m and N2 at 0.1 m [C22][C23]; stream words (20261117, experiment, amplitude index, window index) [C14]; N1 and N1b 31·L tries per window, N2 the full ledger, 128-groups with tail; construction check: untouched rows bitwise, moved x/y equal to the drawn vector, vector length equal to the amplitude, zero amplitude bitwise equal to S0 [C24] | another path renamed as noise; wrong amplitude or stream | stream amplitude index 0 for N1 and N1b, 1 for N2; rows per window from SELECTION; construction checks pass | synthetic and real runs | n1 first shard `side.stream` amplitude index 0 to 1 |
| T3 | Count unit and wall clock: r is saved input rows divided by segment wall seconds; the wall covers load, edit, forward and write; index files and readback lie outside [C25] | batch or query counts passed off as inputs; writes left out of the wall | saved rows equal to the LEDGER, TIMING and shard row counts; shard digests equal to LEDGER; sum of timed parts not above the wall; r recomputed | synthetic and real runs | `THROUGHPUT.segments[0].saved_rows + 1` |
| T4 | Total card time within 2700 s, no new batch after 2400 s, process ended, card handed back [C26][C27] | the queue held past the budget; card not released | handback end minus start not above 2700 s; stop-new at 2400 s; GPU process end not above 2640 s (wrapper timeout); exit code 0; no GPU1 compute process of the measurement session after exit | real run | handback gains one GPU1 compute line marked as ours |
| X1 | Every saved window's MTR natives match one label-free cache row each, which gives the physical identities behind the outside candidates [C28] | candidates taken from the wrong objects | zero prefix windows not uniquely matched; the population action count beside the documentary 3,150,786 is reported, not gated [C29] | synthetic and real runs | first prefix window `match_multi` 0 to 1 |
| X2 | Queue non-interference: launched after the serial driver exited, by the inner script whose bytes the filled template binds [C15] | signalling or racing the formal queue | driver alive at launch: no; inner script digest equal to the value recorded before the real run | real run | `HB_DRIVER_ALIVE_AT_LAUNCH` no to yes [C32] |

## Not covered by the dry runs

- Real forward speed: the dry runs time the CPU path with a stand-in decoder; their rates are not throughput readings.
- S4(b), T4 and X2 run in the real run alone.
- The format check loads a completed checkpoint of epoch k of the running attempt, not epoch 40; it covers the route build and container format.
- Probe 04 (`tools/probe_04_identity_match.sh`) is a read-only diagnostic before the build [C30], not an acceptance row.

## Access of the check runs

The check script runs on 241 inside the task root, on the outputs of the dry and real runs; it reads the checkpoint and the training run directory named in RUN_IDENTITY.json [C31][C33][C34] and writes its `--record` file, refusing an existing one [C35].

```access
RUN    | 241 | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\tools\derived\verify_throughput.py
READ   | 241 | /home/thsxw/mtr_formal_241/throughput06_20261206
WRITE  | 241 | /home/thsxw/mtr_formal_241/throughput06_20261206
READ   | 241 | /home/thsxw/mtr_formal_241/evo_nas_cuda_recovery10
READ   | 241 | /home/thsxw/mtr_formal_241/runs
READ   | 241 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/20261006
FORBID | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/converted
```

```claims
C01 | sha | cl858_handoff_wayformer_review_4/schedule_20261206/DISPATCH_CL829_FIRST_CHECKPOINT_LABELFREE_THROUGHPUT.md | 9b8671ff4480568bd95f50f3dd45e557bd7b67a46820896bf1238af096bd0694
C02 | line | cl858_handoff_wayformer_review_4/schedule_20261206/DISPATCH_CL829_FIRST_CHECKPOINT_LABELFREE_THROUGHPUT.md | 65 | contains "不新增反例测试矩阵"
C03 | exec | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/womd/tools/derived/verify_throughput.py | 68bceb3080c2c8bf3b10142db51138b81245eee4e9b3364d6725303698fdcbde
C04 | sha | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/womd/tools/derived/womd_throughput.py | 8cf38d3d187a0ac6f4bd7b2fab302c581eeeae61e125f54773a3bdb2e7443f05
C05 | sha | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/womd/tools/derived/build_womd_inputs.py | 0641dd3c2d844e014056aaff01d499a7e35a68324590a61867fcc6ec1df1e3a0
C06 | sha | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/womd/tools/s9_measure.template.sh | c0413c86c9e2801897fdf4c7c0ae3e3187f72449547b7299a73ec905ebf6ba00
C07 | sha | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/womd/tools/s2_dry_check_r1.sh | 0355802801c48b6b0dffadba5f12e95141ba82baee51f6c4abeb658436a0a032
C08 | sha | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/womd/tools/deploy_r4/s1_deploy_build.sh | cc95f90428c2b725b55bfe5fbcaca7abe8cb361d6a643edef9444cd49273fba4
C09 | line | cl829_mtr_formal_training_entry/exec/handoff_20261206/recovery10/observed/6117/TARGET_NAS_PARSE_RECEIPT.json | 8 | contains "4b6ce37aaded1449e9021c867f1d333578436b9a0ae3c4f3a074b73e5f347e68"
C10 | line | cl722_mtr_trial_dispatch/supp06_womd_eval_history_241.py | 25 | contains "cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f"
C11 | line | cl858_handoff_wayformer_review_4/schedule_20261206/DISPATCH_CL829_FIRST_CHECKPOINT_LABELFREE_THROUGHPUT.md | 35 | contains "保持FP32、现行矩阵乘法精度"
C12 | line | cl858_handoff_wayformer_review_4/schedule_20261206/DISPATCH_CL829_FIRST_CHECKPOINT_LABELFREE_THROUGHPUT.md | 49 | contains "窗内连续128动作，包含真实末尾不足128批"
C13 | line | cl858_handoff_wayformer_review_4/schedule_20261206/DISPATCH_CL829_FIRST_CHECKPOINT_LABELFREE_THROUGHPUT.md | 51 | contains "用既定N1、N1b、N2各一路的无标签实际构造"
C14 | line | cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 30 | contains "Generator(PCG64(SeedSequence([20261117, 实验号, 幅度序号, 窗口序号])))"
C15 | ruling | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/womd/records/OWNER_RULING_20261206_1718_WOMD_QUEUE.md | 7 | contains "实测改为：MTR WOMD 08 训完后、正式账本生产前"
C16 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/entry.py | 3ac8dca533cb1f5c0b17ca900ca479c870d4d0a81e86f6aceab4a7369a4352fe
C17 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/editor.py | 048ba2c38c652fc1e8ce23ba72e2594c576ed708fa1e25d197759cdd0df8b259
C18 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/mtr_adapter.py | 34b715e81106429b8c3f8a6889498f34c764d974a24ee30910a39f416ea461b5
C19 | line | cl829_mtr_formal_training_entry/exec/handoff_20261206/recovery10/run_three_seeds_nas.py | 66 | contains "end['completed_epochs'] == 40"
C20 | line | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/womd/records/entry_evo_6124/mtr_runtime.py | 18 | contains "'future_len': 60"
C21 | line | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/entry.py | 25 | contains "INPUT_FIELDS = {prefix + f for prefix in ('s0_', 'cand_')"
C22 | line | cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | contains "δ ∈ {0.1, 0.3, 1.0, 3.0} m"
C23 | line | cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 54 | contains "ε ∈ {0.01, 0.1} m"
C24 | line | cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 34 | contains "输入张量与预测须与该窗口的正式 S0 逐位一致"
C25 | line | cl858_handoff_wayformer_review_4/schedule_20261206/DISPATCH_CL829_FIRST_CHECKPOINT_LABELFREE_THROUGHPUT.md | 53 | contains "按已完成并按既定路径保存的动作输入行数计"
C26 | line | cl858_handoff_wayformer_review_4/schedule_20261206/DISPATCH_CL829_FIRST_CHECKPOINT_LABELFREE_THROUGHPUT.md | 25 | contains "总占卡上限45分钟（2700秒）"
C27 | line | cl858_handoff_wayformer_review_4/schedule_20261206/DISPATCH_CL829_FIRST_CHECKPOINT_LABELFREE_THROUGHPUT.md | 27 | contains "到总预算第40分钟停止接收新测量批次"
C28 | line | cl858_handoff_wayformer_review_4/schedule_20261206/DISPATCH_CL829_FIRST_CHECKPOINT_LABELFREE_THROUGHPUT.md | 39 | contains "可从点名的历史cache按原物理身份接续"
C29 | line | cl858_handoff_wayformer_review_4/schedule_20261206/DISPATCH_CL829_FIRST_CHECKPOINT_LABELFREE_THROUGHPUT.md | 61 | contains "WOMD3150786动作/颗"
C30 | sha | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/womd/tools/probe_04_identity_match.sh | ff92e7509bb0e0f11a8bbb4d9f319c6c206d9a223bbaa5fb2a96c0bdb1da4038
C31 | line | cl829_mtr_formal_training_entry/exec/handoff_20261206/recovery10/observed/6117/application_nas.json | 19 | contains "/home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261006-a0010"
C32 | line | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/womd/tools/s9_measure.template.sh | 32 | contains "HB_DRIVER_ALIVE_AT_LAUNCH=no"
C33 | line | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/womd/tools/derived/verify_throughput.py | 125 | contains "ctx['_ckpt_sha'] = sha_file(ck['checkpoint_path'])"
C34 | line | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/womd/tools/derived/verify_throughput.py | 133 | contains "jload(Path(ck['run_dir']) / 'run_end_record.json')"
C35 | line | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/womd/tools/derived/verify_throughput.py | 415 | contains "if record.exists():"
```
