# 策略流程代码 v1.3 冻结记录候选（CL739；未冻结）

- 状态：**候选**，不是冻结版。冻结要：审查方把关、GPT 一侧最终差异审阅一次、负责人签字、与补充说明 05 一起推送外部时间戳（派发 CL739 r2 第 8 节所列次序）。本文件写成后不原地改；改动另存新名。
- 依据：补充说明 05 冻结版（dcd7b4bc…）；补充说明 06 冻结版（866ddea8…；正文与草稿 v0.2 d61a8b9e… 相同，代码按 v0.2 写，两份摘要都记在 `planted.py`）；推导 v1.2（ab928e37…）；派发 CL739 r2（90f46493…）与补充 01（c11a4306…）；负责人 21:22 更正一。
- 底：v1.2 部署包 `deploy_v1_2_cl224.tar`（50755974…）。v1.2 的代码与 241 部署目录没有改；v1.3 是新目录 `T5\cl739_v1_3_and_stage0_dispatch\v1_3\code\`，部署包与逐文件 SHA 见 `SHA256SUMS_CL739.txt` 与 `V1_3_FILE_SHA.txt`。
- 与 v1.2 的差别：`core.py` 只在 `nested()` 加了默认关闭的参数 `keep_del_scores`（只保存本来就算出的外折预测分）；新增 `planted.py`、`run_planted.py`、`stage0.py`、`object_ids.py`、`readout.py`、`driver_planted.py`、`tests/test_cl739_r2.py`；`inputs/` 新增补充说明 05 冻结版副本与两份机时依据文件。其余 v1.2 文件逐字节相同。

行号指本候选所列 SHA 的文件（由 `tools/locate_lines.py` 从最终字节生成，输出 `records/locate_lines_final.out`）；“证据”指 `tests/test_cl739_r2.py` 的检查编号（本机与 241 的运行输出见报告）。

## 补充说明 05 第 7 节逐项

文件 SHA 前 8 位：`run_planted.py` eccbdbde、`planted.py` ecec6b75、`stage0.py` a1da2dc2、`readout.py` 092f2c96、`driver_planted.py` 2b9c5ceb、`core.py` ba43d12e（全长见 `V1_3_FILE_SHA.txt`）。行号由 `tools/locate_lines.py` 生成（`records/locate_lines_final.out`）。证据列的编号是 `tests/test_cl739_r2.py`（P01–P16）与 `tests/test_cl739_p17_r3.py`（P17）的检查；本机与 241 的输出见报告第 4 节。

| 第 7 节所列 | 实现位置 | 合成证据 |
|---|---|---|
| 派生只在读表入口之后、在内存里进行，派生表不带合成标记 | `run_planted.py:128` `pre_checks`（表头读一次，解锁、可行性、注入检查都在读数组之前），`:240` 调用；`:103` `open_real`；`:259` 在内存里派生；`:271` 派生表头 = 打开的表头（真实表无合成标记）；派生数组从不写盘 | P01（v1 解锁在读数组前拒绝；真实格式表 `synthetic` = false、`delta_source` = 登记 Δ；合成表仍合成；`--out` 无派生字节，检出器对写盘的派生 D 报出） |
| 抽次 0 的派生数组与原数组逐字节相同 | `planted.py:223` `family1_window`、`:235` `family2_successor` 的抽次 0 分支；`:313` `derive`（零档不加任何量） | P02（两族 × 两策略逐字节相同；改一个元素即不等） |
| 两族各一个已知映射的合成例子（含删除表与三系统共用），第二族的例子含对象集合不变的相邻窗口；两角色独立（2×2 同时互换 1/4）；删去一个对象至多一个换替身（06 §1） | 第一族 `planted.py:223`；第二族 `:235`、`:248` `substitutes`；`Permutations.index_arrays` 一组源行用于三系统、三指标与删除表 | P03（共用映射；均匀独立）、P04（对象集合不变的相邻窗口映射相同；按窗口重抽即变；删去一个对象至多 1 个换替身，05 原构造 13 个；同时互换 0.2459 对 1/4，共用 σ 0.291 对 7/24；7 取 4 的 24 个双射均匀） |
| 派生标签到达训练、内层选择与外折打分三处 | `run_planted.py:298` 把派生表交给 `core.nested`（训练目标 `core.py:455`，内层候选 `core.py:703`），`:264` 报告器用派生表 | P07（训练表摘要、内层所选 U、外折 U 都等于派生表上的值，不等于原表的） |
| 大小的线性缩放与阶段 0 的停止条件 | `planted.py:117` `size_swap`，`:101` a_k，`:103` 负对照系数 a₈，`:135` `plant`（A 非正有限 → `LadderNotRun`）；`driver_planted.py:83` 阶段 1 清单跳过该阶梯 | P06 |
| V、V_ref 在各植入面上的计算 | `planted.py:351` `V_of`；`readout.py` `Reader.cell`（V_ref = 同族同抽次零档动作在同一面上） | P09（手算已知答案） |
| 门、符号与第二族置换的规则 | `planted.py:159` `gate_of`（第 7 型、严格大于），`:167` `sign_of`，`:75` z（`labels._z`），`:77`–`:78` 两个公式，`:109` 窗内中心化 | P05（公式与独立重算；门与 numpy linear 相同；构造数上“≥”与其他分位算法给出不同结果；符号）。**P05.gate 一项在 r2 夹具上失败**：夹具在分位数处没有并列（报告第 4 节，待裁） |
| 阶段 3 的组由驱动在阶段 2 之后算出 | `driver_planted.py:106` `plan_stage3`，`:501` `run` 中阶段 2 之后调用 `readout.Reader.l1_decisions` | P13（`plan_stage3` 逐项等于条文推出的 8 组；不可行策略无第二族组；整链） |
| 失败的解锁、缺抽次、全弃权、没有 L₁ 各分支在真实读取前跑过 | 解锁 `run_planted.py:72`；读数 `readout.py:97`、`:179`、`:206`、`:224`、`:281`、`:315`、`:386` | P11（12 种单字段改动全部拒绝）；P15（缺抽次 NA、全弃权、无 L₁、非单调、边界不一致、负对照两款、优先次序、触发、第二族“未判定”） |
| `own` 与两个变体路径在合成表上的输出与 v1.2 逐字节相同 | 见下一节 | P03（202 个文件） |
| （06 / 推导 v1.2 / 补充 01–02）阶段 0 的计数、整数式、重合分布与期望核对 | `stage0.py:33` 相邻对，`:97` 重合，`:133` 期望核对，`:214` 整数式，`:271` 真实编号的闸门 | P16、P17 r3 |

## 种子表

- 第一族：每个可替换窗口 widx = w、抽次 j ≥ 1：`numpy.random.Generator(PCG64(SeedSequence([739, 1, j, w])))`，先 `permutation(14)` 得 π，再 `permutation(L_w)` 得 ρ；抽次 0 为恒等。派生 D'(w, p, i) = D(w, π[p], ρ[i])，删除表 G'(w, p) = G(w, π[p])，三个系统、三个指标共用。
- 第二族：抽次 j ≥ 1、录制序号 r（`Dev.rec_names`，按 UTF-8 字节排序）、角色（0 槽位、1 候选）：`Generator(PCG64(SeedSequence([739, 2, j, r, 角色])))`，`p = permutation(n)` 作用在该录制该角色出现过的对象编号（UTF-8 字节排序）上，σ(obj[k]) = obj[p[k]]；抽次 0 为恒等。窗口里对象 o 拿沿 σ 从 o 往后第一个同角色在场对象的收益。
- 被取代的 05 原构造（只用于阶段 0 的披露）：`SeedSequence([739, 5, j, r])`，`random((n, 2))` 给录制内两角色并集上的 (k₁, k₂)。
- 随机流不含策略、系统、档位、形式（P12）。
- 逐抽次的置换摘要（第一族抽次 0–19，特征表绑定）在阶段 0 输出 `stage0.json` 的 `permutation_digests.family1`；第二族的摘要依赖对象编号表，真实对象编号的那一份随真实输入的阶段 0 一起产出（在第 63 次推送与起始时间字段的裁定之后）。

## `own` 与两个变体路径与 v1.2 逐字节相同

- 检查 P03（`test_own_and_variants_identical_to_v12`）：同一合成夹具、同一参数，v1.2（`deploy_v1_2_cl224.tar` 解包）与 v1.3 的 `cl162.run_pipeline` 分别在 `own`、`additive`、`loso_mean --policies G_direct` 下运行，`--out` 与 `--diag-out` 的文件列表与字节全同：75 + 75 + 11 + 30 + 11 = 202 个文件。v1.3 没有给 `run_pipeline.py`、`label_variants.py`、`labels.py`、`report.py` 改一个字节（逐文件 SHA 与 v1.2 相同），新存盘只在 `run_planted.py`。

## 真实运行的前提与必须遵守的事项（在 v1.2 冻结记录同名一节之上）

1. 补充说明 05、06、推导 v1.2 与本记录的冻结版都取得外部时间戳；阶段 0 在真实输入上已经运行（第 63 次推送完成记录核到之后），可行性按推导 v1.2 第 4 节分策略签字。
2. 解锁文件格式 `cl739-planted-derivation-unlock-v1`，键：`accept_real_labels` = true、`label_header_sha256`、`slice_header_sha256`（三项，系统顺序）、`addendum05_sha256`（= dcd7b4bc…）、`freeze_record_v1_3_sha256`、`feasibility_record_sha256`；派生入口同时要求 `--addendum05`、`--freeze-record`、`--feasibility-record` 三个文件，逐个按 SHA 核对。v1 格式的解锁与 `CL162_REAL_LABEL_UNLOCK` 环境变量一律不认。
3. **签字的可行性记录要含两行机器可读的字（请审查方确认这个格式）**：`CL739-FAMILY2 G_direct: 可行` 或 `…: 不可行`，`CL739-FAMILY2 P_del: …`，各恰好一行。驱动与派生入口按这两行排第二族的组，“不可行”的策略的第二族组被拒绝。
4. 驱动以真实模式运行：配置里不得有 `budgets` 与 `rehearsal`（驱动拒绝）；Δ 只接受 3.1852250056378315；首轮的恒等参照目录（`actions/`、`selection/`）与 `report_P7.json`、`report_P8.json` 由运行派发点名。
5. 驱动的选择记录（`driver/selection_record.json`）、标准输出、进度行与 `readout/` 在阶段 3 结束前不读（补充说明 05 第 3 节）。
