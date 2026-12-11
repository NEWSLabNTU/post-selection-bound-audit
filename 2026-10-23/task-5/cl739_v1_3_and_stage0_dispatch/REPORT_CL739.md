# REPORT_CL739：策略流程代码 v1.3、阶段 0（合成与真实无标签输入）、演练；补充 01–04

- 派发：`PROMPT_CL739_v1_3_and_stage0_r2.md`（90f46493…）及补充 01（c11a4306…）、02 r2（2cf8fcc4…）、03 r2（29d9a6e8…）、04 r2（6a8eeaa8…）。每份旁的 CLAIMS 回执都以 `RESULT: PASS` 结尾、记的摘要等于收到的字节（本机 `sha256sum`）。执行方 Claude Code，2026-11-28 20:57–23:1x（+08:00）。没有用子代理或工作流。
- **没有读任何真实收益**：真实收益表所在目录没有被打开、列出、算摘要或作参数；241 上只写了新目录 `/home/thsxw/cl131/planted_signal_cl739/`（开工前 `test -e` 不存在，#3104）；本机只写本目录（另有 ssh 包装器自己的记录）。v1.2 代码与部署目录没有改（#3104：28 个文件 `sha256sum -c` 全部 OK）。
- 第二族：阶段 0 真实输入判两项策略都不可行，审查方签字（补充 04 第 0 节）；没有做任何第二族运行。v1.3 冻结记录候选**未定稿**，等补充 07（补充 03 第 0 节第 2 条）。

## 停下或待审查方定的事（先列）

1. **两项检查在我的夹具上失败，我没有第三次改检查**（派发 §8：不自己放宽）：
   - `P05.gate`：r2 夹具的门列取 0–19 整数，90% 分位数是插值 17.2，分位数处没有并列（观察 q = 17.2、开 10 窗、并列 0）。门的规则本身与 numpy `linear`（= 第 7 型）相同，“大于等于”与其他分位算法在构造数上的必须失败情形都通过（`P05.gate_must_fail` PASS）。失败原因是夹具没有造出并列，不是代码。r1 夹具（0–4 整数）有并列但门开 0 窗、无法判别算法，r2 改了夹具后变成这样——同一检查第二次失败，按纪律停在这里。真实输入上：分位数 10.737、开 246 窗、并列 0。
   - `P17` 的 r2 版（必须失败情形用 05 原构造）在候选角色上 z = −3.91 未越过 4。审查方在补充 02 r2 认定是条文的错，改用第一族作必须失败情形；**P17 r3 已按补充 02 r2 重跑一次，全部通过**（见第 4 节）。r2 版的失败输出保留。
2. **起始时间的口径**：用 `anchor_us`（补充 04 r2 第 0 节：审查方确认，不必重算）。
3. **签字的可行性记录要有机器可读的两行**（冻结记录候选“真实运行的前提”第 3 条）：`CL739-FAMILY2 G_direct: 可行|不可行` 与 `CL739-FAMILY2 P_del: …`。驱动与派生入口按这两行排或拒绝第二族的组。审查方签的页（`FEASIBILITY_PAGE_STAGE0_FAMILY2.md`）我没有打开核对是否含这两行；两项都“不可行”时，第二族组反正都不跑，但解锁要点名该页的摘要，派生入口会解析它——请确认格式，或指示改为解析别的形式。
4. **v1.3 定稿前该补的一处检查**（走查发现）：`planted.derive` 用 `row_off + π·L + ρ` 建源行，依赖 o 优先的完整 14 × L_w 网格；v1.2 的 `core.variant_binding_check`（`core.py:785–790`）在首轮变体真实运行里对同一特征表通过过，但 `run_planted` 没有调用它。建议在派生之前调用（不改判据）。没有改（补充 03 只读、补充 07 未定）。
5. **派发 §3 第 5 条与 §5 第 2 条的张力**（不是有据的矛盾，按“其他拿不准”处理）：整链演练要“真实无标签输入（特征表与缓存里的对象编号）”且从阶段 0 起，而 PUSH63 之前阶段 0 只能在合成输入上跑。演练开始时（21:38）PUSH63 不在，所以演练用真实特征表与**合成对象编号**；大小、门、符号这些只由特征算的量在演练里用的是真实特征（两组全配置的植入也要用它们）。真实对象编号上的保持率在 PUSH63 核到之后（22:14）才算。
6. 我自选、写进记录的几处（都可改，改时不影响已有结果的正确性，只影响口径）：
   - 植入只加在本策略自己的表上（G_direct 组加在 D，P_del 组加在 Gdel）；另一张表只置换。JS0 与 switch 是窗口级量，原样传入。
   - §4 第 2 项 P_del 的 Spearman 也只在 L_w ≥ 2 的窗口上算（条文这一限定写在整项上）。
   - 蒙特卡洛标准误用零档的样本标准差（ddof = 1）÷ √有效抽次。
   - 条件性后续的触发：真实值严格低于或严格高于全部**有效**零档（有零档拟合失败时只与有效者比，并记有效数）。
   - 负对照符号平衡：报 Σα_wσ_w（可替换窗口）、可替换窗口 α 之和与归一化值，以及 ±1 的窗口数。
   - 阶段 0 第二族实现核对的判定线 4 个抽样误差（`stage0.Z_LIMIT`），标准误 = 逐抽次总数的样本标准差 × √D。

## 1 第 0 步

- 第 0 节各文件逐个核 SHA，全部相符（C01–C28；`CLAIMS_*` 的 MATCH 行与本机 `sha256sum` 输出一致）。补充 02–04 的各条 line/sha 声明本机核过：`records/local_tests_run2.out:405`、`stage0.py:229`、`:88`、`core.py:460`、`STAGE0_REAL_NOTE.md` fa4b5119…、审查方覆盖输出 eb3db104…，都相符。
- 有据的矛盾：无。见上面第 5 条（张力）与第 2 条（起始时间，已确认）。冻结版 06（866ddea8…）正文与草稿 v0.2 相同（本机 `diff`：只差标题、状态行与 claims 三行），代码按 v0.2 写，两个摘要都记在 `planted.py`。

## 2 第 1 步：服务器前提（只读，#3104、#3105，2026-11-28 21:02–21:03）

| 项 | 观察 |
|---|---|
| 241 可连 | 是；首条命令 `nvidia-smi` |
| v1.2 部署目录 | `policy_pipeline_v1_2_cl224/supp01/code/deploy_v1_2_cl224.tar` = 50755974…；`logs/v12_supp01_sha256.txt` 所列 28 个文件 `sha256sum -c` 全部 OK |
| 特征目录 MANIFEST | 10 个文件的 SHA 与 `MANIFEST.json` 逐个相同（x_oi 9faa8ace…、x_o 82178858…、index_oi fed311e4…、windows_index 855d54eb…、eval_windows b28fda46… 等；MANIFEST 自身 9b52932d…） |
| 缓存路径与对象编号 | `formal_s20261007/cache_v2`，HEADER b3beef9b…（与 v1.0 特征构建所核相同）；WINDOWS.jsonl 2,915 行；逐窗 meta 含 `slot_ids`（第 0 位为 ego）与 `cand_ids`。2,915 个窗口全部读得到：`cl162.object_ids build` 在 241 上逐窗按 SHA 读 meta，problems = 0（#3107 记录的 `logs/ids_cache.out`；输出 35bab365…） |
| 窗口起始时间 | 没有名为起始时间的字段；用 `anchor_us`（文件 `cache_v2/<meta_file>`）；历史固定 21 帧 0.1 s，起始 = anchor − 2 s，排序等价（审查方已确认） |
| 空余磁盘 | `/home` 可用 4.35 TB（4,351,349,551,104 B） |
| 两张卡 | GPU0 空闲 31,413 MiB（一个本账号的 `cl131.ledger` 进程 710 MiB）；GPU1 空闲 21,863 MiB（本账号 CL417 训练 10,258 MiB）；MPS 进程 0 |
| 真实收益表目录 | 没有打开、列出、算摘要或作参数 |

## 3 v1.3 代码

- 新目录 `v1_3/code/`（由 v1.2 部署 tar 解包后修改）。与 v1.2 比（`tools/compare_v12_v13.py`，`records/compare_v12_v13.out`）：28 个 v1.2 文件中 27 个逐字节相同；`cl162/core.py` 改（933547df → ba43d12e：`nested()` 加默认关闭的 `keep_del_scores`，只保存本来就算出的外折预测分）；新增 11 个：`planted.py`（ecec6b75）、`run_planted.py`（eccbdbde）、`stage0.py`（a1da2dc2）、`object_ids.py`（6563bf49）、`readout.py`（092f2c96）、`driver_planted.py`（2b9c5ceb）、`tests/test_cl739_r2.py`（d0b265de）、`tests/test_cl739_p17_r3.py`（a25fc19d）、`inputs/` 下补充说明 05 冻结版副本（dcd7b4bc）与两份机时依据（ac3230e5、d178d2f4）。逐文件 SHA：`V1_3_FILE_SHA.txt`。
- 包：`V1_3_PACKAGE_CL739_candidate.tar`（dcddc905…，39 个文件，v1.2 的打包方法）。241 上演练用的是 `remote/deploy_v1_3_cl739.tar`（edec8d12…，38 个文件）：两者只差 `tests/test_cl739_p17_r3.py`（`cl162/` 逐字节相同）。
- 第 4 节 16 条性质的实现位置与合成证据：`FREEZE_RECORD_v1_3_CANDIDATE.md`（行号由 `tools/locate_lines.py` 从最终字节生成，`records/locate_lines_final.out`）。要点：派生入口 `run_planted.py`（新解锁格式 `cl739-planted-derivation-unlock-v1`，读数组之前完成全部拒绝）；两族置换与种子流 `planted.py`；阶段 0 `stage0.py`；读数与判据 `readout.py`；驱动 `driver_planted.py`（阶段次序、B 的外推、L₁ 与阶段 3 清单、按策略的第二族可行性、选择记录写文件、进度行格式限定、续跑、新目录、工程失败重跑）。

## 4 验收（计划先记摘要，再运行）

| 运行 | 计划与摘要（运行前） | 检查脚本 | 结果 | 原始输出 |
|---|---|---|---|---|
| 本机第 1 次 | `ACCEPTANCE_PLAN_CL739.md` 62607bf8…（21:23:50） | `test_cl739.py` 575716cc… | 56 项：53 过；P04.bijection_shared、P05.gate_must_fail 失败，P12 报错——三处都是检查写错（修订记录 `records/CHECK_SCRIPT_REVISION_01.md`） | `records/local_tests_run1.out` |
| 本机第 2 次 | 补充计划 `ACCEPTANCE_PLAN_CL739_SUPP01.md` c3474e6d…，修订记录 a21adfc8…，`records/acceptance_plan_digest_r2.txt`（21:31:25） | `test_cl739_r2.py` d0b265de… | 57 项：55 过；P05.gate、P17（候选）失败（见“停下的事”第 1 条） | `records/local_tests_run2.out` |
| 241 | 同第 2 次 | 同上（部署包内） | 与本机第 2 次相同：55 过，同样两项失败 | `rehearsal_fetch/logs/tests.log` |
| 本机 P17 r3（补充 02 r2，只跑一次） | `ACCEPTANCE_PLAN_CL739_SUPP02.md` 82b0ac21…；事先预测 `records/predict_p17_z_run1.json`（`tools/predict_p17_z.py` 0466b6aa…），`records/acceptance_plan_digest_r3.txt`（21:51:57） | `test_cl739_p17_r3.py` a25fc19d… | 通过 | `records/local_tests_p17_r3_run1.out` |

P17 r3 的数（夹具，D = 19）：

| 角色 | 第二族 实际 / 期望 / z | 第一族 实际 / 期望 / z | 事先预测的第一族 z | 05 原构造（只作描述） |
|---|---|---|---|---|
| 槽位 | 8,929 / 8,926.2 / 0.08 | 736 / 8,926.2 / −270.0 | −311.9 | 4,808 / 8,926.2 / −55.2 |
| 候选 | 1,124 / 1,118.8 / 0.41 | 534 / 1,118.8 / −32.9 | −28.4 | 1,038 / 1,118.8 / −3.91 |

事先预测与实际同号、量级一致；预测用不同于测试的种子前缀（73900）模拟 400 次第一族的逐抽次总数估标准误，模拟的逐抽次均值（38.2、28.4）与精确值（38.15、28.69）一致。

## 5 演练（241，合成收益）

见 `REHEARSAL_SUMMARY_CL739.md`。要点：按真实次序整链跑完（阶段 0 → 恒等 → 阶段 1 → B 的决定 → 阶段 2 → L₁ 与阶段 3 清单 → 阶段 3 → 读数 → 条件性后续判定），26 组；注入的工程失败按同一抽次重跑进新目录（旧目录保留），注入的 FitStopped 记为不完整、不补跑；断线后续跑；进度行 67 行全部合格、没有任何小数；恒等核对 6 个文件 SAME；三条阶梯都恢复（L\* = 2、8、4）、负对照不失效。缩小只用 `--budgets 20,60,200` 与驱动的演练配置（B = 3、档位子集），已标明。两组全配置（默认预算）：G_direct 42:55、5.51 GB；P_del 24:10、3.83 GB（与演练链同卡，墙钟偏长）。条件性后续这一次没有触发（只由单元测试覆盖）。

## 6 阶段 0

- **合成输入**：单元测试（P16、P17 r3）；241 演练里的阶段 0（真实特征、合成编号；`rehearsal_fetch/runs/chain/stage0/stage0.json`）：第二族实现核对一致（z = 0.04、−1.22），第一族与 05 原构造都不一致。
- **真实无标签输入**：PUSH63_DONE（d2efe6e5…，回执 PASS，写明 06 冻结版 866ddea8… 与推导 v1.2 ab928e37…）核到之后，241 #3111（22:14:50–22:15:01）。原件 `stage0_real_output/stage0.json`（cd3f2dae…）、`overlap_pairs.csv`（91d4fad8…），一页说明 `stage0_real_output/STAGE0_REAL_NOTE.md`（fa4b5119…，审查方已据此重算并签字）。κ：槽位 0.250、候选 0.085；按推导 v1.2 第 4 节两项策略的第二族都不可行。
- **补充 04**：覆盖界与等效样本 `records/COVERAGE_STAGE0_REAL.md`、数据结构表 `records/DATA_STRUCTURE_DEV_EVAL.md`（脚本 `tools/coverage_stage0.py` d7acc25c…，241 #3118，只读不写）。相邻版上界 0.03521、0.009413、0.002700 与审查方的相同；精确份额（等权 / 训练权重）槽位 3.16% / 4.23%、候选 0.89% / 1.66%、动作对 0.25% / 0.87%；同一录制任意两窗版 3.23% / 4.38%、0.93% / 1.72%、0.25% / 0.87%。完全相关时的加权等效样本比 n_corr/n_ind：槽位 0.79–0.80、候选 0.95、动作对 0.97。编号是录制内持续的轨迹编号（跨录制 0 个；≥ 2 窗的身份槽位 489、候选 519）。

## 7 补充 03 的走查

`records/WALK_SUPP07_QUANTITIES.md`（17e1ca94…，22:18）。结论：候选量都能在已登记的恒等运行里、从与真实表逐字节相同的内存表加无标签置换算出，不另开表、不另加运行、不改已有输出（只新增一个文件）。补充 04 第 0 节说 07 已改结构（不要比值与名义带）：走查里与比值、名义带有关的部分不实现。

## 8 前提节（由 `scan_session.py` 9b46d340… 从本会话记录生成）

- 扫描：`records/scan_session_01.md`（标记 `PROMPT_CL739_v1_3_and_stage0_r2.md` 起的 244 次工具调用；子代理 0；覆盖说明照原样附在文件头：不含其他会话、ssh 包装器输出范围需手引、shell 展开的路径）。破坏性命令扫描：#156 `rm v1_3/code/tests/test_cl739.py`（本会话新建、未交付的草稿，先复制到 `records/superseded/test_cl739.py`、SHA 相同 575716cc…，然后从包目录移除）；#170、#210 是 grep 的模式里含 kill/rm/del 字样，没有执行。没有其他删除、覆盖或进程操作。
- ssh 记录（包装器 `cl131_post_seed2_tools/phase_b/ssh_log/NNNN_10.4.42.241/`，每次一个目录，request/stdout/stderr/meta）：#3104 前提、#3105 meta 键名、#3106 部署与启动、#3107–#3110 #3112 #3113 #3115 #3116 状态（只读）、#3111 阶段 0 真实、#3117 取回演练摘要、#3118 覆盖界。#3114 不是本会话的。

| 文件 | 标注 | 支撑的陈述 |
|---|---|---|
| 补充说明 05 冻结版、06 冻结版与草稿 v0.2、推导 v1.2、19:53 / 21:22 / 22:40 / 22:56 裁定、各补充 | 前提 | 第 3、4、6 节的实现与判法；若不同，对应条文的实现就不成立 |
| v1.2 `labels.py`、`core.py`、`run_pipeline.py`、`report.py`、`features_v1.py`、`label_variants.py`、`FREEZE_RECORD_v1_2.md`、部署 tar | 前提 | 第 3 节“27 个文件逐字节相同”、P03 |
| `REPORT_CL231.md`（命令段） | 前提 | 演练的运行参数照首轮 |
| `records/precheck_01.out`、`precheck_02.out`（#3104、#3105） | 前提 | 第 2 节全部 |
| `stage0_real_output/stage0.json`、`records/coverage_run1.json` | 前提 | 第 6 节的数 |
| `records/local_tests_run*.out`、`local_tests_p17_r3_run1.out`、`rehearsal_fetch/`、`records/rehearsal_summary_01.out` | 前提 | 第 4、5 节 |
| `PUSH63_DONE.md` 与其回执 | 前提 | 第 6 节“PUSH63 核到之后” |
| `inputs/cl131/cache_build.py`、`native_rows.py`、`stat_inference.py` | 前提 | 补充 03 走查第 8 问、补充 04 第 6 项 |
| 记忆文件（ssh 模式、241 写前 df、服务器先测、无内联检查、Edit 后再跑、CL231、无工作流、时间上限） | 背景 | 工作方式 |
| `tools/*.py`、`remote/*.sh`、`records/locate_lines_*.out`、`smoke_parse_*.out` | 工具 | — |
| 设计页 r6、走查与证据清单（CL736） | 背景 | 派发第 0 节列为背景；只用 grep 看了“未写/待 v1.3”各行 |

- 应有却不存在：无（`PUSH63_DONE.md` 在 20:57 与 21:48 两次 `ls` 时不存在，22:13 前后收到补充 03 后核到存在，见第 6 节）。
- 孤儿陈述：无。

## 9 文件

见 `SHA256SUMS_CL739.txt`。权重与大数组留在 241（`/home/thsxw/cl131/planted_signal_cl739/runs/`）。
