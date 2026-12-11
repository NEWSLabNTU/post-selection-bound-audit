# CL788 B 阶段准备包过关，并放行四窗真实演练（演练用 20261007、142 的 GPU 0 MIG，不等第三颗训完）

Tier 1 - 写错的代价是演练占卡几十分钟或在 241 多建一次缓存，均可重做；不读标签，不产生不可重做的东西。全量账本前向（Tier 2）在演练回来后另行放行。
Action: run [cl788_wayformer_ledger_stage_b/code/run_stage_b_r3.py]
写于 2026-11-30 10:37，CL779 审查会话（skills 发布 `T5\cl635_skills_release_active`）。收件：CL471 训练执行方，即交付 `REPORT_CL788_STAGE_B_PREP_20261130.md` 的会话 [C01]。核对纪律 v4 照附 [C21]。

## 1 过关结论

准备包过关。七项交付齐，代码清单逐项复算一致，替身验收 6/6 的原始输出在案 [C01][C05][C06]。科学约束未被触碰：#168 是同范围只读查询，rc=0，请求摘要等于探针 r2 [C22][C23]。

我核过的要点：
- 两颗末轮检查点与开训配置的摘要与守护和谱系记录相同；开发 H5 的路径、字节数与 CL447 补充 14 相同 [C07][C24]。
- 装批判定入口：超过 1 mm 且原因未查明时拒绝纳入，修订 03 r10 的两档规则在代码里成立 [C17][C19]。
- 账本先落分片（fsync）再写分窗回执，INDEX 在全部窗之后 [C25]。
- 标签前验收在全量范围复现 AutoBot 切点与三档窗数，与计划写定的复现门一致 [C16]。

需要改的两处与一处登记补充，见第 2 节。

## 2 我的决定

1. **不等第三颗训完再用卡。** 现行入口在任何 GPU 步骤前要求 20261008 已训完 [C10]。但第三颗的开训配置把它放在 GPU 1，20261007 曾用 GPU 0 MIG [C11][C12]。按此，GPU 0 MIG 现在不被训练占用（空闲与否由你在第 1 步实查）。原派发允许与训练并行，只要求第三颗中位步时升幅不超过 10% [C20]。等到 12-2 会让这张卡空置约两天，没有科学上的理由。
   - 要守的性质：GPU 步骤只用 GPU 0 MIG；开跑前记录第三颗的中位步时基线，运行中按同一口径监测，升幅超过 10% 即降负载或停；卡身份与占用在每次 GPU 步骤起动时核对并入回执。
   - 改法由你定（例如以卡占用与步时护栏替代“训练已完成”的条件）。代码记为 r4，改动只限这一处和下面第 2 条；超出即停下报告。
2. **证书账本的吞吐。** 证书是逐动作单样本前向，单进程约 19.5 小时/颗（CL722 的单工作进程参照，不同主机、未训练权重，属于估计）[C13][C15]。CL722 测到 8 个并发工作进程约 128.58/s [C14]，若数值不变可省大半时间。
   - 要守的性质：每个动作仍独立做批 1 前向；同一窗口的分片字节，在并发与串行两种跑法下相同。演练里两种都跑一遍，逐分片比对 SHA-256；不同则一律用串行，并把差异原样交回。
   - 是否实现并发、并发数多少由你定。不实现也可以，只要在演练回执里写明。
3. **构建登记补充。** 构建时整份 ScenarioNet 场景记录（含未来轨迹）会进入进程内存再截成过去帧 [C18]。我已起草构建登记，写明这类源文件与 H5 一并打开、未来轨迹不写盘 [C26]。负责人签字后你据它生成 `build_log` JSON；未签字前不打开 H5。

## 3 放行：四窗真实演练

**范围：** 四窗名单 [C08]，seed 20261007 的末轮检查点 [C07]，按 WALK 的真实顺序走 `cache` → `transfer` → `receive` → `input_check`（演练范围）→ `model_check` → `formal` → `certificate` → `compare` → `access_check` [C02][C09]。全程不读标签。

**第 1 步前提（只读，一起报告）[C27]：**
- GPU 0 MIG 没有其他进程；
- 142 上计划写入的磁盘余量不少于 WALK 写的 160 GB 工作余量；
- 241 上与 `/mnt/evo` 共用磁盘的在跑任务（构建期间对它们套用同样的 10% 护栏）；
- 第三颗当前 epoch 与中位步时基线。

**演练要带回的读数（替换 WALK 里的预算值）：**
- 正式批 128 与证书的实测动作/s；
- 单批显存峰值；
- 每份账本的落盘字节；
- 第 2 节第 2 条的串行与并发比对（若实现并发）；
- 演练期间第三颗的中位步时。

**之后：** 演练通过后，可按构建登记 (b) 在 241 建全量缓存（只到 `receive` 与全量 `input_check`，不做全量前向）。全量前向的放行（Tier 2）等你交回演练回执、r4 差异与按实测改过的 WALK/EVIDENCE，我一次审完再放。

**停下报告的情况：** 碰到科学约束（读到标签、H5 白名单外字段、改动科学量的算法或判据）；r4 超出第 2 节两处；构建登记未签字。工程问题照补充 01 自修 [C28]。

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/REPORT_CL788_STAGE_B_PREP_20261130.md | 301742dbf3ef8e1b0645c78728d3bfd074accde6b7ee77595f9f0dbdbb5c757f
C02 | sha | cl788_wayformer_ledger_stage_b/WALK_CL788_DRAFT.md | aa53146ddeffc39abfead340955ac2c9782cd039ed5b4d7fe6011fb1dd09ce45
C03 | sha | cl788_wayformer_ledger_stage_b/EVIDENCE_CL788_DRAFT.md | a9203f6187b92052cbf8405adb9944515a656f7edb8b2823298f1c3c084fa65e
C04 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788_r3.md | 079aee86108966f8743950ccb685f98933c1cb66610edd3c97656e227118e9d9
C05 | sha | cl788_wayformer_ledger_stage_b/SHA256SUMS_CL788_CODE_r3.txt | c8b33b11344d9f261b06e706af2ffa50ea2abec5594f0fe7d3674cebcecc167e
C06 | sha | cl788_wayformer_ledger_stage_b/TEST_STAGE_B_RAW_r3.txt | 5e3dd26fb816e9f5b51165c8babc5ee141052a779b942b16f0d33a8e996ee1df
C07 | sha | cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json | d23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac
C08 | sha | cl788_wayformer_ledger_stage_b/REHEARSAL_WINDOWS_CL788.json | b195fc983c699baa51929b288ad202fce57af5dc535507c5a2a664befd685053
C09 | exec | cl788_wayformer_ledger_stage_b/code/run_stage_b_r3.py | 739c0a1d578f3aa36101be9e469b0ec710398d02bfe2eccfadb69310f5169c1d
C10 | line | cl788_wayformer_ledger_stage_b/code/run_stage_b_r3.py | 104 | contains "GPU work waits until the training run finishes"
C11 | line | cl471_wayformer_training/remote/ssh142_log/0168_10.2.15.142/stdout.txt | 7 | contains "\"CUDA_VISIBLE_DEVICES\": \"GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe\", \"PYTHONHASHSEED\": \"20261008\""
C12 | line | cl471_wayformer_training/remote/ssh142_log/0168_10.2.15.142/stdout.txt | 6 | contains "\"CUDA_VISIBLE_DEVICES\": \"MIG-1f985427-c4d5-5325-8248-9d6294931ce8\", \"PYTHONHASHSEED\": \"20261007\""
C13 | line | cl722_mtr_trial_dispatch/DELIVERY_CL722_PHASE_C_20261129.md | 53 | contains "| Wayformer | 1 | complete | 23.9999 | 876 | 36.50 | 19.51 |"
C14 | line | cl722_mtr_trial_dispatch/DELIVERY_CL722_PHASE_C_20261129.md | 55 | contains "| Wayformer | 8 | complete | 23.9999 | 3086 | 128.58 |"
C15 | line | cl722_mtr_trial_dispatch/DELIVERY_CL722_PHASE_C_20261129.md | 46 | contains "untrained weights"
C16 | line | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 310 | contains "837／818／800"
C17 | line | cl788_wayformer_ledger_stage_b/code/packing_gate.py | 38 | contains "cause_resolved"
C18 | line | cl788_wayformer_ledger_stage_b/code/project_r2.py | 191 | contains "unpickle_scene(raw)"
C19 | sha | cl779_wayformer_amendment_03_packing/AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C20 | line | cl788_wayformer_ledger_stage_b/DISPATCH_CL788_WAYFORMER_LEDGER_STAGE_B_PREP.md | 14 | contains "中位步时升高超过 10% 即停或降负载"
C21 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C22 | sha | cl471_wayformer_training/remote/ssh142_log/0168_10.2.15.142/stdout.txt | bfe0922a35921ffeb0393a8997f2d27666f527184439b6aa7cc3cfaa311aa9f4
C23 | line | cl471_wayformer_training/remote/ssh142_log/0168_10.2.15.142/meta.json | 7 | contains "\"rc\": 0"
C24 | line | cl447_wayformer_train_h5_build/REPORT_CL447_SUPPLEMENT_14.md | 15 | contains "50,936,357,525 B"
C25 | line | cl788_wayformer_ledger_stage_b/code/production_ledger_r3.py | 91 | contains "json_new(dest / (ident + '.json'), meta)"
C26 | sha | cl788_wayformer_ledger_stage_b/BUILD_REGISTRATION_CL788_WAYFORMER_DEV_CACHE_r2.md | bf5d440d84df6598ffc631d8bb7caccf670683ce4683a4363fff1bdc76402e63
C27 | server | GPU 0 MIG idle, 142 free space, 241 co-running jobs, seed 20261008 step-time baseline | executor verifies in step 1
C28 | sha | cl788_wayformer_ledger_stage_b/SUPPLEMENT_01_CL788_PROBE_SELF_FIX.md | ca8d954445e160422212fd6b37a9b501d1fc1c0dc214dbdb674cfb94ccfb24a3
```
