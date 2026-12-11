# CL807 种子 20261007 生产启动报告：签署放行 r2，三项对照之后上线（2026-12-07）

Tier 2 - 若有错，07 生产会依据与签署候选不一致的放行单、失真的批准记录，或在对照之前启动；本报告只读回启动回执与进度的 launcher、MTR 准入、份额计数，不读窗口预测文件 [C04]
Action: none（报告 07 生产已按负责人签字启动；本文件不启动任何东西）
写于 2026-12-07 15:02（台北时间），会话「CL462 接续」（执行方）。
依据：负责人 13:53 签字存档 [C01]；候选 r2 [C05]；审查（6）把关记录 [C06]；负责人 11:03 裁定 [C03]；启动验收计划 [C04]。

## 1 结果

- 07 生产于 14:44:45 提交，ssh 记录 #2294；六个文件摘要核对 OK，提交前检查通过 [C21][C22][C23][C25]。
- 目的地 /tmp3/thsxw_wf/cl807/production_s20261007_r1 [C24]。
- 读数 01（#2295）：launcher 在跑（pid 2516534）；MTR 基线于 14:44:45 取定，MTR pid 632320，中位批时 0.9515294632874429 秒 [C26][C28][C29]。
- 读数 01 的首个 MTR 准入比 1.0547534949333703，低于阈值 1.1，guard_exceeded 为 false，只记录 [C27]。
- 读数 02（#2296，15:01:22）：launcher 在跑（pid 2516534）；已完成份额 0 / 20 [C30][C31][C32]。
- 读数 02 的份额：N1_a0_R 已提交 271 窗 [C31]。
- 读数 02 共 1 条 MTR 准入记录，比值 1.0547534949333703，没有一条 guard_exceeded 为 true [C33]。

## 2 次序

负责人签字原话：“次序不变：08 链退出后，先跑 07 对照、08 对照、CL137 写回比较，再上 07 生产。” [C02]
- 08 链 14:08:43 退出，八份门回执全部通过 [C35]。
- 07 对照 14:25:08–14:30:43 [C42]；08 对照 14:31:53–14:34:18，准入 OK [C43]；CL137 写回比较 14:35:06–14:42:41 [C44]；每项都做了读回和核对 [C34]。
- 07 生产在 CL137 退出之后 14:44:45 提交，与上述次序一致（计划行 L3）[C23][C04]。

## 3 计划行

| 行 | 结果 | 依据 |
|---|---|---|
| A1 | 批准放行单与候选 r2 只在 approval_record、approval_record_sha256、status 三个键不同 | [C09][C08][C05] |
| A2 | r2 入口的 validate_release 接受批准放行单（执行），拒绝候选（应失败情形如期拒绝） | [C10][C11] |
| A3 | 批准记录逐字载入签字存档中的原话，含加写的一句（83 字符），点名候选、把关记录与 r2 包装 | [C12][C07][C01] |
| G1 重跑 | 输出已存在，按设计拒绝 | [C13][C14] |
| L1 | 启动脚本由 06 的脚本逐项计数替换而来，无 06 残留，bash -n 通过；差异文件已存 | [C15][C16][C17][C18][C19] |
| G4 | 两个新文件一次上传到 r2 文件夹，rc 0 | [C20] |
| L2 | 六个摘要 OK，提交前检查通过（MIG、MTR 进程、目的地、无其他生产父进程） | [C21][C22] |
| L3 | 08 链退出与三项对照之后才启动 | [C42][C44][C23] |

## 4 对照交付与 CL137 结果

- 补充 01 第 1 节四份回执均过 v6 门：07 T3 [C38]、08 T3 [C39]、07 换批 [C40]、08 换批 [C41]。
- 第 2 节报告过 v6 门 [C36]。
- CL137 写回比较的状态为 outside_tolerance：原位写回与压缩形式在大多数动作上超出容差，模型输出依赖智能体槽位顺序；按补充 01 第 2 节如实记录，主线仍为压缩 [C37][C36]。
- 该运行通过了自身全部核对，因此不属于“对照未过自身核对”的情形；无论哪种情形都不阻 07 生产 [C48]。

## 5 偏差与失误

- 读数 01 在提交后约 1.4 分钟发出，而计划写的是约 5 分钟；只读，不影响运行；下一次读数据此顺延至 15 分钟之后 [C47]。
- 读数 01 取字段时一次把该行管道给了 python -m json.tool（head -0，无输出，未据其作任何判断），违反“不写内联检查”的规矩，已记入运行日志 [C45]。

## 6 之后

- 状态读数间隔不少于 15 分钟，用 read_s07_production_progress_142.sh [C46]。
- 若 MTR 写出结束记录之前某份额以 75 退出，按负责人加写的一句与 11:03 第 4 条，用续跑文件续跑剩余份额，不另行请示；续跑文件只在停下时按 06 的格式生成 [C07][C03]。

```claims
C01 | sha | T5\cl807_wayformer_noise_production\records\OWNER_SIGNATURE_S07_RELEASE_R2_20261207_1353.txt | 607cf595e7f77276ef3bb2c0f49550f3bc8641bf939971e67665005f348ef6fb
C02 | output | T5\cl807_wayformer_noise_production\records\OWNER_SIGNATURE_S07_RELEASE_R2_20261207_1353.txt | regex 次序不变：08 链退出后，先跑 07 对照、08 对照、CL137 写回比较，再上 07 生产。 | exactly 1
C03 | sha | T5\cl807_wayformer_noise_production\records\OWNER_RULINGS_S07_S08_SUPP01_20261207_1103.txt | ce5e5bf925ec6abf4c4cc26290d87e912983b30f61700cbb441184b8bb607fe8
C04 | sha | T5\cl807_wayformer_noise_production\ACCEPTANCE_PLAN_CL807_S07_PRODUCTION_LAUNCH_r1.md | 6d66922e0b3e22deb5e0d8275ce3e83579fd0a618700ad581afb2dcbe370ba8a
C05 | sha | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r2.json | 5569ad7d1aa4566a3ee9523fdeface2364fd87c609158d4c559e462e3e174308
C06 | sha | T5\cl807_wayformer_noise_production\GATE_CL807_S07_RELEASE_R2_20261207.md | f097bc3e6170a62a5d8d10c722dcb50648548586982ef72f2eac95f5160e9d23
C07 | sha | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\APPROVAL_RECORD_CL807_S07_RELEASE_R2.txt | 31dbdd2b4e6ebd57abdb38b8c3b3bc4277d63ba5c711c91f34ade79a85e08d5a
C08 | sha | T5\cl807_wayformer_noise_production\records\s07_production_prep_r2\PRODUCTION_RELEASE_APPROVED_CL807_S07_r2.json | 35c620da1937faa031db288f9bfe3fde323bb6b91ba42b4ece241dcccb3955df
C09 | output | T5\cl807_wayformer_noise_production\records\PREPARE_S07_APPROVED_R2_OUTPUT.txt | regex APPROVED_RELEASE\ PRODUCTION_RELEASE_APPROVED_CL807_S07_r2\.json\ [0-9a-f]{64}\ changed\ \['approval_record',\ 'approval_record_sha256',\ 'status'\] | exactly 1
C10 | output | T5\cl807_wayformer_noise_production\records\PREPARE_S07_APPROVED_R2_OUTPUT.txt | regex ^VALIDATE approved execute=True PASS$ | exactly 1
C11 | output | T5\cl807_wayformer_noise_production\records\PREPARE_S07_APPROVED_R2_OUTPUT.txt | regex ^VALIDATE candidate execute=True REFUSED separate production approval is required$ | exactly 1
C12 | output | T5\cl807_wayformer_noise_production\records\PREPARE_S07_APPROVED_R2_OUTPUT.txt | regex ^ADDED_SENTENCE_CHARS 83$ | exactly 1
C13 | output | T5\cl807_wayformer_noise_production\records\PREPARE_S07_APPROVED_R2_OUTPUT.txt | regex ^PREPARE_APPROVED_RESULT PASS$ | exactly 1
C14 | output | T5\cl807_wayformer_noise_production\records\PREPARE_S07_APPROVED_R2_RERUN_MUSTFAIL_OUTPUT.txt | regex ^STOP output exists: APPROVAL_RECORD_CL807_S07_RELEASE_R2\.txt$ | exactly 1
C15 | output | T5\cl807_wayformer_noise_production\records\DERIVE_S07_PRODUCTION_START_R2_OUTPUT.txt | regex ^LEFTOVER_06_TOKENS \[\]$ | exactly 1
C16 | output | T5\cl807_wayformer_noise_production\records\DERIVE_S07_PRODUCTION_START_R2_OUTPUT.txt | regex ^BASH_N rc 0 | exactly 1
C17 | output | T5\cl807_wayformer_noise_production\records\DERIVE_S07_PRODUCTION_START_R2_OUTPUT.txt | regex ^DERIVE_START_RESULT PASS$ | exactly 1
C18 | sha | T5\cl807_wayformer_noise_production\records\start_s07_production_r2_142.sh | 9338db3482112941ab6c8763de0cf06c958ba3ec31ea34aca0fbf865bac01da8
C19 | sha | T5\cl807_wayformer_noise_production\records\DIFF_START_S06_TO_S07_PRODUCTION.txt | 4881c619826f1829189ebb32dd33b0cd2217225d261f42041493a75122408eaf
C20 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_APPROVED_UPLOAD_RAW.txt | regex ^rc=0$ | exactly 1
C21 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PRODUCTION_LAUNCH_RAW.txt | regex ^/tmp3/thsxw_wf/cl807/s07_production_prep_r2/[A-Za-z0-9_.]+: OK$ | exactly 6
C22 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PRODUCTION_LAUNCH_RAW.txt | regex ^CL807_S07_SUBMISSION_PREFLIGHT_PASS$ | exactly 1
C23 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PRODUCTION_LAUNCH_RAW.txt | regex CL807_S07_PRODUCTION_SUBMITTED\ \{.*"at":\ "2026\-12\-07T14:44:45\.730\+08:00" | exactly 1
C24 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PRODUCTION_LAUNCH_RAW.txt | regex "destination":\ "/tmp3/thsxw_wf/cl807/production_s20261007_r1" | exactly 1
C25 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PRODUCTION_LAUNCH_RAW.txt | regex ^\[ssh_log\] #2294 host=10\.2\.15\.142 rc=0$ | exactly 1
C26 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PRODUCTION_PROGRESS_01_RAW.txt | regex "fixed_MTR_baseline":\ \{"baseline":\ \{"begin_offset":\ 53061679,\ "end_epoch":\ 36,\ "end_offset":\ 53069747,\ "median_batch_s":\ 0\.9515294632874429,.*"captured_at":\ "2026\-12\-07T14:44:45\.800\+08:00",\ "pid":\ 632320, | exactly 1
C27 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PRODUCTION_PROGRESS_01_RAW.txt | regex "guard_exceeded":\ false,.*"ratio":\ 1\.0547534949333703,.*"threshold":\ 1\.1\} | exactly 1
C28 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PRODUCTION_PROGRESS_01_RAW.txt | regex "launcher_alive":\ true,\ "launcher_pid":\ 2516534,.*"shares":\ \[\{"committed_windows":\ 7,\ "name":\ "N1_a0_R", | exactly 1
C29 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PRODUCTION_PROGRESS_01_RAW.txt | regex ^\[ssh_log\] #2295 host=10\.2\.15\.142 rc=0$ | exactly 1
C30 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PRODUCTION_PROGRESS_02_RAW.txt | regex "launcher_alive":\ true,\ "launcher_pid":\ 2516534, | exactly 1
C31 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PRODUCTION_PROGRESS_02_RAW.txt | regex "finished_shares":\ 0,.*"total_shares":\ 20\} | exactly 1
C32 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PRODUCTION_PROGRESS_02_RAW.txt | regex ^\[ssh_log\] #2296 host=10\.2\.15\.142 rc=0$ | exactly 1
C33 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_PRODUCTION_PROGRESS_02_RAW.txt | regex "guard_exceeded":\ true | exactly 0
C34 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\RUN_LOG.md | regex Launch 3 of 3 done; 07 production next. | exactly 1
C35 | sha | T5\cl807_wayformer_noise_production\REPORT_CL807_S08_GPU_SEGMENT_20261207.md | 422e14372a24f36722a58d27fd9ef0fd3a3111b2e4444b91ea48370e57c632a3
C36 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\REPORT_CL137WF_S07_WRITEBACK_20261207.md | 4050a1363c55252c8acd5288755ae823044091566edb4b50f145e2bc250403da
C37 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\cl137wf\records\run_01\run\CL137WF_RECEIPT.json | regex "status":"outside_tolerance" | exactly 1
C38 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\RECEIPT_T3_S07_20261207.md | c13a5c083bcc9733e726a64bd92829bc229ed6090f3c4704ddd46e9014eff20d
C39 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\RECEIPT_T3_S08_20261207.md | f33da5ec7081efe0b39dfb0a7db0117eef92817c0f7e1bae72202add198c96bb
C40 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\RECEIPT_CHANGED_BATCH_S07_20261207.md | 8ddf8792d22188a335de2acceda32f77cc12a06290c17752b605837bcf59bede
C41 | sha | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\RECEIPT_CHANGED_BATCH_S08_20261207.md | 8445f2818e99fe39541e9fdb04c23047bd7ec7fec7535a00d1cc9243962794e2
C42 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\LAUNCH_S07_CONTROLS_A1_RAW.txt | regex ^=== local end 2026-12-07 14:30:43$ | exactly 1
C43 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\records\LAUNCH_S08_CONTROLS_A1_RAW.txt | regex ^A1_VERDICT OK$ | exactly 1
C44 | output | T5\cl788_wayformer_ledger_stage_b\s07_s08_controls_20261207\cl137wf\records\LAUNCH_CL137WF_A1_RAW.txt | regex ^=== local end 2026-12-07 14:42:41$ | exactly 1
C45 | output | T5\cl807_wayformer_noise_production\records\RUN_LOG_S07_PRODUCTION_LAUNCH.md | regex SLIP 2: while extracting fields from this raw | exactly 1
C46 | output | T5\cl807_wayformer_noise_production\records\RUN_LOG_S07_PRODUCTION_LAUNCH.md | regex Next read not before 15:16:22. | exactly 1
C47 | output | T5\cl807_wayformer_noise_production\records\RUN_LOG_S07_PRODUCTION_LAUNCH.md | regex SLIP 1: progress read 01 was sent at 14:46:09 | exactly 1
C48 | line | T5\cl807_wayformer_noise_production\SUPPLEMENT_03_CL807_S07_STEP6_MTR_END_AND_CONTROLS_FIRST.md | 37 | contains "A control that fails its own checks is handled under supplement 01 and does not hold 07 production"
```
