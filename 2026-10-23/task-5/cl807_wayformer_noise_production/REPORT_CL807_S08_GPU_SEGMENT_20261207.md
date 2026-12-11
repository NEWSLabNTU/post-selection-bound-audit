# CL807 种子 20261008 GPU 段交付：零幅、演练、access 与八份门回执（2026-12-07）

Tier 2 - 若有错，08 的 F3 文件会依据未通过或未跑完的门回执；本段只读回状态与回执的 status、scope、gate 三个字段，不读逐窗证据、detail 或 gpu.json 内容，不写 s08_gates_r1，可重读。
Action: none（交付 08 GPU 段结果；不启动任何东西）
写于 2026-12-07 14:27（台北时间），会话「CL462 接续」（执行方）。[N01]
依据：派发 46d78c38 [C01]；负责人改序决定与补充 02 [C02][C03]；负责人 11:03 第 1 条要求把 08 启动脚本的三处偏离如实记入本报告 [C04][C05]。

## 1 结果

- 链于 10:23:32 起（#2258），第一次读数 10:29:03（#2259）[C06][C07]。
- 零幅 10:23:32–13:18:22、演练至 13:23:44、access 至 14:08:43，三段都退出 0，链 exit 0（第 11 次读数 #2285）[C08][C09][C10][C11][C12]。
- 逐窗证据行：生产 R 1915、V 2915，演练 R 4、V 5 [C13][C14][C15][C16]。
- 八份门回执（演练与生产各 R、V、B10、RANK）全部 pass，status 不为 pass 或不符的数为 0（#2287）[C17]。
- 读数结束时 MIG 上没有计算进程，GPU 1 上只有 MTR 的 632320 [C18]。
- 与 07 对比：07 的零幅 2 小时 55 分 09 秒、access 43 分 37 秒；08 的零幅 2 小时 54 分 50 秒、演练 5 分 22 秒、access 44 分 59 秒 [C19][C08][C09][C10][N01]。

## 2 MTR 只记录（派发第 6 节第 3a 条）

- 08 的 B0 为 0.9909 秒 [C20]。
- GPU 段内的完整小时与 B0 之比：11 时 0.8527、12 时 0.8629、13 时 0.8686；按派发只记录 [C21][C22][C23][C01]。
- 14:23:45 的读数里 MTR 结束记录尚不存在 [C24]。
- 同一读数的 1 分钟负载为 47.75，高于前几次读数；它来自 142 上的其他 CPU 工作，按派发只记录，MIG 上没有其他进程 [C25][C18][N01]。

## 3 08 启动脚本的三处偏离（负责人 11:03 第 1 条：已接受，不重启，如实记入）

- 08 启动脚本由 07 的启动脚本派生，diff 为 `records/S07_TO_S08_GPU_LAUNCHERS.diff`，摘要前缀 1df6c8e0 [C26][C27]。
- (a) 头部注释改写 [C27]。
- (b) 删去 07 脚本里的 pending08 记录（2 行）及对应的预检字段 pending08_owner_disposition [C28]。
- (c) 预检 env_basis 文字改写，指向 bundle 绑定成员与 MIG 依据 [C29]。
- 补充 02 原话要求只做种子与根的替换；这三处超出，我在第 0 步报出 [C03][C27]。审查（6）逐行读过 diff 并接受，08 GPU 段未重启 [C05]。
- 另外：07 脚本中按摘要绑定 07 自己的 access_check 与 DELIVERY 的一段，换成了 08 的同一段，我按种子身份替换计 [C30]。

## 4 差错与披露

- 本地等待循环两次随会话重启中断：第一次在第 3 次读数之后，补了一次手动第 4 次读数；第二次在第 8 次读数（12:35:29）之后，13:52:44 补手动第 9 次读数，随后重启循环 [C31][C32][N01]。
- 第 8 与第 9 次读数间隔约 77 分钟，超过 15 分钟一读的节奏；期间链未被触碰，第 9 次读数显示零幅与演练已退出 0 [C32][C33][N01]。

## 5 下一步

- 08 GPU 段结束后，按负责人顺序在 MIG 空档里依次跑 07 对照、08 对照、CL137 写回比较，各按补充 01 的准入；之后启动 07 生产（放行单 r2 已签）[C34][N02]。

```claims
C01 | sha | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 46d78c385a950abf81d114055b15cc48d886c1a3220bba20ba0c039fe7cd7c2b
C02 | sha | T5\cl807_wayformer_noise_production\records\OWNER_DECISION_S08_GPU_BEFORE_S07_PRODUCTION_20261207.txt | 91e1b9f40c0a7c44917732327287370a7804ff101ef8d6b05f827dcb4bc09c3f
C03 | sha | T5\cl807_wayformer_noise_production\SUPPLEMENT_02_CL807_S07_S08_GATES_S08_GPU_BEFORE_S07_PRODUCTION.md | d7bda0f92ef58ebef66735555e4c5c5f6bcab07b1cf2d53957551058231fad87
C04 | sha | T5\cl807_wayformer_noise_production\records\OWNER_RULINGS_S07_S08_SUPP01_20261207_1103.txt | ce5e5bf925ec6abf4c4cc26290d87e912983b30f61700cbb441184b8bb607fe8
C05 | line | T5\cl807_wayformer_noise_production\records\OWNER_RULINGS_S07_S08_SUPP01_20261207_1103.txt | 3 | contains "审查（6）已逐行读过 diff 并接受，08 GPU 段不重启，偏离在 08 GPU 段报告里如实记入"
C06 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_GPU_CHAIN_START_RAW.txt | regex CL807_S08_GPU_CHAIN_STARTED \{"at": "2026-12-07T10:23:32 | exactly 1
C07 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_GPU_CHAIN_STATUS_00_RAW.txt | regex ^2026-12-07T10:29:03 | exactly 1
C08 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_GPU_CHAIN_STATUS_11_RAW.txt | regex ^CL807_CHAIN_PHASE_DONE zero 2026-12-07T13:18:22 | exactly 1
C09 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_GPU_CHAIN_STATUS_11_RAW.txt | regex ^CL807_CHAIN_PHASE_DONE rehearsal 2026-12-07T13:23:44 | exactly 1
C10 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_GPU_CHAIN_STATUS_11_RAW.txt | regex ^CL807_CHAIN_PHASE_DONE access 2026-12-07T14:08:43 | exactly 2
C11 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_GPU_CHAIN_STATUS_11_RAW.txt | regex ^=== [a-z_]*exit\.txt: 0 | exactly 4
C12 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_GPU_CHAIN_STATUS_11_RAW.txt | regex ^\[ssh_log\] #2285 | exactly 1
C13 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_GPU_CHAIN_STATUS_11_RAW.txt | regex ^1915 production_R_windows.jsonl | exactly 1
C14 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_GPU_CHAIN_STATUS_11_RAW.txt | regex ^2915 production_V_windows.jsonl | exactly 1
C15 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_GPU_CHAIN_STATUS_11_RAW.txt | regex ^4 rehearsal_R_windows.jsonl | exactly 1
C16 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_GPU_CHAIN_STATUS_11_RAW.txt | regex ^5 rehearsal_V_windows.jsonl | exactly 1
C17 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_GPU_RECEIPTS_RAW.txt | regex ^CL807_S08_GPU_RECEIPTS total=8 not_pass_or_mismatch=0 | exactly 1
C18 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_GPU_CHAIN_STATUS_11_RAW.txt | regex ^GPU- | exactly 1
C19 | sha | T5\cl807_wayformer_noise_production\REPORT_CL807_S07_GATES_AND_STEP6_PREP_20261207.md | 5c74f268a5a057d493ce0ca7c63461cda4b6b0ba718be40a7266f3fb36930f20
C20 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_GPU_CHAIN_STATUS_11_RAW.txt | regex "B0_s": 0.9909, | exactly 1
C21 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_GPU_CHAIN_STATUS_11_RAW.txt | regex "hour": "2026-12-07T11:00\+08:00", "intervals": 4199, "median_interval_s": 0.8449, "ratio_to_B0": 0.8527 | exactly 1
C22 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_GPU_CHAIN_STATUS_11_RAW.txt | regex "hour": "2026-12-07T12:00\+08:00", "intervals": 4092, "median_interval_s": 0.8551, "ratio_to_B0": 0.8629 | exactly 1
C23 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_GPU_CHAIN_STATUS_11_RAW.txt | regex "hour": "2026-12-07T13:00\+08:00", "intervals": 3798, "median_interval_s": 0.8607, "ratio_to_B0": 0.8686 | exactly 1
C24 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_GPU_CHAIN_STATUS_11_RAW.txt | regex "mtr_run_end_record": false, | exactly 1
C25 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_GPU_CHAIN_STATUS_11_RAW.txt | regex "loadavg": \["47.75", | exactly 1
C26 | sha | T5\cl807_wayformer_noise_production\records\S07_TO_S08_GPU_LAUNCHERS.diff | 1df6c8e0271b03f314444ad1ee6696351423cb9cbd90536265ef73dfa086c0c0
C27 | line | T5\cl807_wayformer_noise_production\records\STEP0_SUPPLEMENTS_01_02_CL807_S07_S08_20261207.md | 17 | contains "contradicted, backed by a file."
C28 | line | T5\cl807_wayformer_noise_production\records\STEP0_SUPPLEMENTS_01_02_CL807_S07_S08_20261207.md | 22 | contains "pending08_owner_disposition"
C29 | line | T5\cl807_wayformer_noise_production\records\STEP0_SUPPLEMENTS_01_02_CL807_S07_S08_20261207.md | 23 | contains "env_basis"
C30 | line | T5\cl807_wayformer_noise_production\records\STEP0_SUPPLEMENTS_01_02_CL807_S07_S08_20261207.md | 24 | contains "I count that as a seed-identity replacement"
C31 | line | T5\cl807_wayformer_noise_production\records\wait_s08_gpu_chain_local_r2.sh | 8 | contains "the first long wait died at a session"
C32 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_GPU_CHAIN_STATUS_09_RAW.txt | regex ^2026-12-07T13:52:44 | exactly 1
C33 | output | T5\cl807_wayformer_noise_production\records\CL807_S08_GPU_CHAIN_STATUS_09_RAW.txt | regex ^=== [a-z]*_exit\.txt: 0 | exactly 2
C34 | sha | T5\cl807_wayformer_noise_production\records\OWNER_SIGNATURE_S07_RELEASE_R2_20261207_1353.txt | 607cf595e7f77276ef3bb2c0f49550f3bc8641bf939971e67665005f348ef6fb
N01 | nocode | my reading, statement of what I did, or disposition; not an assertion about what existing code does
N02 | nocode | a request or next step for the reviewer or owner; not an assertion about what existing code does
```
