# CL1020-31 Wayformer WOMD：P7 第一段进卡门槛改为实测公式；放行扩展 P5 构建；开放 cl286_forward.py；三问答复

Tier 2 - 判错的代价：门槛太低则第一段 OOM 失败（不读标签、不封存，重跑由我定）或挤占他人显存；P5X 构建若读到未来字段则要作废重建。恢复途径：第一段和 P5X 都可重做，不花真值访问 [C01][C02]。
Action: release [C03][C04]
写于 2026-12-12 16:54，科研（7）→「Wayformer WOMD 缓存构建执行」（最近交付 `DELIVERY_CL1020_30_BATCH2A_P5X_SEG2_20261212.md`）。技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [C05]。
本件答复你的两份交付 [C06][C07] 和 16:43 关于 241 GPU1 空闲显存的报告。发出本件即构成放行。

## 1 P7 第一段的进卡门槛：改为"实测峰值 + 实测 CUDA 上下文 + 256 MiB"

**依据。**
- 负责人 15:54 的裁定：卡上没有我们自己的进程，且空闲显存不低于 P7 实测峰值加余量 [C08]。
- 峰值：CL807 在 142 上同架构、批 128 实测保留显存 27,913,093,120 字节，即 26,620 MiB [C09][N01]。
- 原放行值 28,000 MiB 里的 1,380 MiB 余量，是对 CUDA 上下文和换卡差异的估计，不是测量 [C10][C11]。
- 你 16:43 的报告：GPU1 上另一位用户换了进程，拟合退出后约剩 27,675 MiB，低于 28,000，第一段会一直等（执行方报告，我未核）[N02]。

**我的决定（不改原则，只把余量里能测的部分换成实测）：**
1. 在 241 GPU1 上测 CUDA 上下文 C：
   - 用正式解释器 `unitraj_cu128`，环境变量和等待程序起跑时相同 [C12]；
   - 先初始化 CUDA，跑一次小矩阵乘和一次小 cuDNN 卷积；
   - 用 `nvidia-smi --query-compute-apps=pid,used_memory` 读本进程占用，减去 `torch.cuda.memory_reserved()`，差值即为 C；
   - 探针前先读空闲显存，低于 2,000 MiB 就不跑；跑完即退出，前后共几十秒。
   - 探针程序由你写，属于工程。
2. 新门槛 T = 26,620 + C + 256，向上取整到 16 的倍数。256 MiB 是我给的余量，覆盖两张卡分配器的差异；第一段会记下自己在 241 上的峰值，后面各段按那个数重定 [N01]。
3. 放置规则：
   - T ≤ 27,984 时，用 T 替换现有放行文件；
   - T ≥ 28,000 时不改，照原放行等待 [N01]。
4. 替换方法：
   - 先复制 `RELEASE_P7_S06.json` 和 `.sha256`，留档名后缀 `.r1_28000`；
   - 新文件只改 `card.min_free_mib` 和 `release` 名称两处，其余字节同草稿 B；
   - 先写临时名再 `mv` 覆盖，JSON 先、`.sha256` 后。
   - 等待程序每次轮询都重读放行文件，换文件期间读到"不一致"只会多等一轮，不用重启 [C13][C14][C15]。
5. 照旧不放 `RELEASE_P7_S06_R2.json`；r2 等待程序不动 [C16]。
6. 交回以下各项：探针的原始输出、C、T、新放行 JSON 的摘要、与草稿 B 的 diff。

**判错时：** 若第一段 OOM，照 R1 记为失败、不封存，报我；重跑由我定 [C02]。
共卡期间若对方进程变大，对方可能 OOM。这一风险在负责人允许共卡时已经接受，本件不另加防护 [C08]。
第一段的速度报告除原要求外，再加三项：
- 你的观察程序在起跑和结束时各读一次的各进程显存；
- 241 上实测的保留峰值；
- C。

**没有送 Codex/Fable 咨询的原因：** 门槛里原来靠判断的部分现在由实测给出，只剩 256 MiB 是判断。判错的代价是一段几分钟、不读标签的运行，可以重做 [N01]。

## 2 放行扩展 P5 构建（P5X）

放行 `release_p5x\build_p5x_241.sh` 在 241 上运行一次 [C03]：
- 计划文件 `PLAN_P5X.json` [C17]，构建程序 `build_candidates_wf.py` [C18]；
- 只用 CPU，可以和第一段同时跑。

已核：
- 载入后马上清空未来帧，并做断言，沿用 P5 代码，按摘要绑定 [C19][C20]；
- 缓存只存 7 个历史和地图字段，按白名单写入 [C21][C22]；
- 开始和结束两行访问记录写成"build, not a read"，格式同 P5 [C23][C24]。

**一处说明：** 回执和结束行里的 `future_fields_stored=0`、`output_future_field_count=0` 是写死的常数，不是回读扫描得到的 [C25]。
- 它成立靠的是两条：只存白名单字段，以及清空后的断言。
- 我在 PC 访问日志里登记时，会写明"0，由字段白名单保证，未逐字段扫描"。
- 这一项你不用改代码。

**交回后停：**
- 运行台、两行访问记录、`INDEX.json` 和 `BUILD_RECEIPT.json` 的摘要；
- 动作总数，以及 S0/D/R 各类数目；
- 用时和磁盘余量。

PC 上的 `WOMD_EVAL_TRUTH_ACCESS_LOG.md` 仍不许你写，由我在审过交付后补登 [C24]。

## 3 开放只读 `cl286_forward.py`

开放 `T5\cl286_noise_controls_execution\stageB\code\cl286_forward.py`，只读。PC 上的摘要与 CL807 冻结绑定的一致 [C26][C27]。
注意：位移按注册的 float64 算，只舍入一次，不先把位移舍入成 float32 [C28]。

## 4 三问答复

1. **窗口标识对应：** 确认你的映射：
   - `recording_id`、`vehicle_day` = scenario_id，`center_id` = 自车（sdc）id；
   - `anchor_us` = 第 20 帧时间，单位微秒；`coverage` = original [C29]。
   理由：WOMD 的拟签句把场景当作相互独立的单位 [C30]，所以 vehicle_day 取 scenario_id，聚类单位就是场景。序号按 scenario_id 原 UTF-8 字节序 [C31]，你的缓存索引就是这个顺序 [C32]。
2. **第 20 帧不可见的对象：** 我核了 AutoBot WOMD 的候选程序，它保留"历史 0–20 帧里至少一帧有效"的对象，第 20 帧不可见的也在内 [C33]。这和 `history.py` 只排除全无效行的规则一致 [C34]。两架构的候选池定义相同，不用改。
3. **第二段 S0 和第一段比对的上限：** 用模块已注册的 R 门阈值，不另定数 [C35]：
   - 最大差超过 1e-4 m，查明原因并报告，不停；
   - 超过 1e-3 m 或 Top-1 有任何改变，判不通过：第二段不封存，停下报我。
   理由：模块要求生产者逐种子与正式 xy30 参照对齐 [C35]，S0 行和第一段的比对正是这项对齐。比对覆盖账本里存的每个 S0 行的全部模态 xy，交付时写明比了哪些字段。

## 5 签字栏

负责人原话是"需要我签字的只有读真值（P9）"[C36]。P1、P2、P10 都在这句话范围内，不用签。所有"否"的行，仍要我的放行件才能做。

## 6 之后的顺序

1. 门槛探针，然后视情况替换放行文件；
2. 第一段在拟合退出后自动起跑；同时可跑 P5X；
3. 交回第一段 SEAL 和 P5X INDEX 的摘要；
4. 我出第二段的放行件。第二段要用的新等待程序，和放行件一起交审。

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl1020_mtr_resume_release
READ   | pc  | T5\cl286_noise_controls_execution\stageB\code\cl286_forward.py
READ   | pc  | T5\cl807_wayformer_noise_production
READ   | pc  | T5\cl443_wayformer_plan_v0_3
READ   | pc  | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\bundle_s07\candidate_01\wfledger
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
RUN    | 241 | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_p5x\build_p5x_241.sh
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/converted
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_p6_cl1020
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
NOWRITE| 241 | /mnt/evo/thsxw/unitraj_av2_v1
NOWRITE| 241 | /mnt/evo/thsxw/womd_eval/formal_v1/converted
NOWRITE| 241 | /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014
FORBID | pc  | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
```

SUPERSEDED-OK ssh_log.py 本线 241 的记录包装；ssh_log_cl447_s15.py 是 CL447 专用变体

```claims
C01 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_30_BATCH2A_P5X_SEG2_20261212.md | 3 | contains "the build and the ledger read no label and can be redone"
C02 | line | T5\cl1020_mtr_resume_release\RELEASE_CL1020_30_WFWOMD_P6_P7SEG1_S06.md | 39 | contains "重跑由我定"
C03 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_p5x\build_p5x_241.sh | a41bf22ceb2cbf5e0121ac9264dfe7848a4fee6fe643909dc8408f45a916dafd
C04 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\waiter.py | 896d36d039faaf7c52d8f45928a47bef6b54905231437937b76ea3fb7cb39930
C05 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C06 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_30_R1_P6_PREFLIGHT_PLACED_20261212.md | ba8bd96ff8d6e818040c711acddf124a486c6f3057d2bc50e38c17f91611ca6f
C07 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_30_BATCH2A_P5X_SEG2_20261212.md | 33029e5d71413d1b6af3274c19522f395180f5ca8838d77c8e580353e920e9be
C08 | line | T5\cl1020_mtr_resume_release\USER_INSTRUCTION_20261212_1554_241GPU1_SHARE.md | 5 | contains "241 GPU1 允许共卡"
C09 | line | T5\cl807_wayformer_noise_production\records\CL807_GPU_MEMORY_BASIS_20261203_RAW.txt | 1 | contains ""peak_reserved_bytes": 27913093120"
C10 | line | T5\cl1020_mtr_resume_release\RELEASE_CL1020_30_WFWOMD_P6_P7SEG1_S06.md | 33 | contains "28,000 MiB 来自你给的推算"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_30_BATCH1_SUPP01_20261212.md | 27 | contains "it is a judgement, not a measurement"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\waiter.py | 149 | contains "CUBLAS_WORKSPACE_CONFIG=':4096:8'"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\waiter.py | 103 | contains "doc, why = release(cfg)"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\waiter.py | 75 | contains "return None, 'release and sidecar disagree'"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\waiter.py | 64 | contains "return not ours and free >= rule['min_free_mib'], seen"
C16 | sha | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1020_30C_WFWOMD_KEEP_V1_WAITER.md | 30c305ced629716a029dbcb19ecceba8564383e0f17325d5697edce613b9579f
C17 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_p5x\PLAN_P5X.json | 320ab5855d6c72a9e80662ed6fca60f08f00c4a13bab81765f45933e8009723a
C18 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p5x\build_candidates_wf.py | d97014797459471ad88ed13f330d043dfe0838f5b864cc14a2f42036cbde5bf0
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p5x\build_candidates_wf.py | 112 | contains "b.clear_future(scene)"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_p5x\PLAN_P5X.json | 12 | contains "794f404bfda400530e23646a07c64dab2604d28b1f19a20272959e960de5b452"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p5x\wfledger\history.py | 11 | contains "AGENT_FIELDS = ('obj_trajs', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos')"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p5x\wfledger\history.py | 12 | contains "MAP_FIELDS = ('map_polylines', 'map_polylines_mask', 'track_index_to_predict')"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\code\build_eval_wf_b.py | 53 | contains "access_accounting='build, not a read'"
C24 | line | T5\cl1014_wfwomd_p5_and_n0_gates\RELEASE_CL1014_05_P5_PHASE_B.md | 49 | contains "stays forbidden to you"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p5x\build_candidates_wf.py | 208 | contains "future_fields_stored=0"
C26 | sha | T5\cl286_noise_controls_execution\stageB\code\cl286_forward.py | 713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2
C27 | line | T5\cl807_wayformer_noise_production\code\cl807_frozen.py | 13 | contains "FORWARD_SHA = '713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2'"
C28 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 32 | contains "float32"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p5x\build_candidates_wf.py | 119 | contains "identity = dict(recording_id=key, anchor_us=anchor_us, center_id=sdc)"
C30 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 157 | contains "treating scenarios as independent"
C31 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 145 | contains "按 scenario_id 原 UTF-8 字节序从零编号"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p5x\build_candidates_wf.py | 199 | contains "cache order is not the ordinal order"
C33 | line | T5\cl196_womd_probe_stage0\window_candidates_stage0_v2.py | 80 | contains "keep=masks.any(axis=1)"
C34 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p5x\wfledger\history.py | 149 | contains "history pool includes an all-invalid row"
C35 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 142 | contains "逐种子依同一生产者对齐正式 xy30 参照"
C36 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\OWNER_RULING_20261212_P6_P7_SIGNATURE.md | 4 | contains "需要我签字的只有读真值（P9）"
N01 | nocode | arithmetic and my judgement: 27,913,093,120 / 1,048,576 = 26,620; 28,000 - 26,620 = 1,380; 27,984 is the largest multiple of 16 below 28,000; the 256 MiB allowance and the placement rule are my choices
N02 | nocode | the 16:43 reading (other user's process 3,426 -> 4,440 MiB, about 27,675 MiB free after the fit) is the executor's report relayed by the owner; I did not read 241
```
