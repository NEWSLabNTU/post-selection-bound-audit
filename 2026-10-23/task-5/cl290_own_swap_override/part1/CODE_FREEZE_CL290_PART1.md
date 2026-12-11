# CL290 第 1 部分 代码冻结记录（真值读取之前）

写于 2026-11-18 18:20（UTC+08:00），执行方 Claude Code。依据：`PROMPT_CL290_PART1_DISPATCH.md` `ef31c862…04c2`；`PROMPT_CL290_PART1_v0_1.md` `d091ff5e…1b5d`；`SPEC_CL290_PART1_v0_1.md` `5ea0a50c3c4216e4faa27fbf1ae285f44556f560849c2ccff10e49d72a2dfbb6`；`SUPPLEMENT_01_CL290_PART1.md` `048ed675dcf4ba26cf77ffa75c65c44f138d748a3a3159391e55733d99e1e5bd`；`BOUND_FILES_CL290_PART1.txt` `fa7a9086…392e0f`（25 个绑定文件开工时逐个核对，全部相符）；`NOTES_FOR_REVIEWER_CL290_PART1.md` `ac94d03c…39ce`。

## 1. 冻结的文件

| 文件（本机 `part1\`） | SHA-256 | 来源 |
|---|---|---|
| `code/cl290_run.py` | `d976dac9db9a00f79f2c8bffd0ea83462b865135665481b849b3893bd67cb9ad` | 新增（以 `cl259_run.py` 为底本） |
| `code/cl290_core.py` | `55afd31a10da03f0b05d732896decab796124ba821d8e7015f420de25ab190d9` | 新增 |
| `code/config_real.json` | `29d625be053d9ab55cf28db4bdd2ea2e22cdcb2abfbe77800eb5edf212ba2b7b` | 新增（`build_config.py` 由 CL259 `config_real.json` 派生） |
| `tests/test_cl290.py` | `6989cff767bccb66287ef9ae6e38dad8c012cde55e8e14e7da9bc8cd2ca09e21`（部署包内只改了一行导入路径：`707ccef6…debe`） | 新增 |
| `tests/synth_cl290.py` | `5e2fe4f86425c5d4af85eaa17fb3995088db006772f6ff61d48d0e284ab9896a` | 新增（由 CL259 的本机合成环境派生） |
| `make_report.py` | `295ba3b2b1b3f4ae0d67e62dba042e9925e48f7d49a5c1f1f4d9d1141a3416b8` | 新增（只读 SUMMARY / RUN_CHECKS 排表） |
| `code/` 下 12 个被绑定文件 | 与 `BOUND_FILES_CL290_PART1.txt` 逐位相同：`cl240_core.py` `00ddbf73…`、`cl240_run.py` `59f038e0…`、`cl243_core.py` `5ed1a8ce…`、`cl244_core.py` `97c93bf4…`、`cl244_run.py` `667a4efa…`、`cl245_core.py` `d41f915f…`、`cl245_run.py` `8619be90…`、`cl247_core.py` `4234d407…`、`cl248_core.py` `2257ac4f…`、`cl253_core.py` `e04ffb3f…`、`cl253_run.py` `d3890ade…`、`cl259_core.py` `1a0ee935…` | 原样，旧文件不改 |
| `deploy_cl290_p1_v2.tar` | `cf15f2d5a94331da9943d7fee2994dd9134e478e60e9ad3455d22b9a45dd0ab4` | 以上 16 个文件（`cl248_run.py`、`cl259_run.py` 不被导入，不进包） |

真实运行只用 241 上 `/home/thsxw/cl131/cl290_ownswap/v2/` 里这个包解出的文件；启动脚本再逐个核对 SHA。冻结之后不改代码，真实运行只做一次。

## 2. 输入绑定（241 只读核实，ssh_log #466）

- CL259 真实输出 `/home/thsxw/cl131/cl259_dirprior/real/out/`：`PER_WINDOW_s20261006.csv` `c8f7b5d6…5b15`、`…s20261007.csv` `a6c09657…f025`、`…s20261008.csv` `9f40002e…f5`、`SUMMARY.json` `937d3004…361b`，与本机 `SHA256SUMS_CL259.txt`（`9c85c247…5f1c`）第 45–49 行一致（补充 01 第 10 项）。这四个文件写进 `config_real.json` 的 `files`，运行时 `load_env` 再核一次。
- 其余依赖沿用 CL259 配置（账本头、评分解锁、CL244 逐窗文件、v1.2 `cl162` 代码 `core.py` `933547df…`、`report.py` `96f85996…`、`features_v1.py` `aed1535f…`、`stat_inference.py` `f102a34b…`，标签表头与解锁），由 `load_env` 核对；H5（`ab698b23…34fa`）、cache_v2 头与三份登记修订在启动脚本里核对（同 CL259）。
- 运行环境：241 python 3.10.22、numpy 2.2.6（`unitraj_cu128`），`PYTHONPATH` 为 `formal_s20261007/code`（`cl131` 工具包，`tools_sha256` 运行时核对）。
- 新目录：`/home/thsxw/cl131/cl290_ownswap/`（开工时不存在）。`v1/`：第一版部署、合成测试、计时；`v2/`：冻结版部署与合成测试；`real/`：真实运行；`tmp/`：TMPDIR。

## 3. 实现选择（规格与补充 01 未写到的部分）

1. **代码结构**。`cl290_run.py` 保留 `cl259_run.run` 中所需语句的作用域与次序：第一遍（真值、S0 Top-1、S0 摘要、可替换窗口全部动作的 Top-1 轨迹留内存）、C-med P10 与残差、岭回归、`BASEB`（只 F0）、N6 的 `fields` / `corr` / 选择、S 与 S_donor 的 `s_arm` / `lam_keys`。去掉 F1、C / CG、N1–N5、S⁺、S_dir、S⁺_cheap、S_perm、S_rand58。N6 的选择挪到第二遍之前（它不依赖替换分数；模式 b 的 q 需要 c₆）。
2. **c₆**。每个 (种子, a)：外层窗口用 `corr(..., pte)`，内层留出窗口用 `corr(..., ptr)`（键 `model_key(a, fold)`），都取 N6 选出的 (α*, κ*, 数值 τ*)，经 `cl248_core.gated` 后不出手处置 0。内层 N6 总收益 = G_c^a + 增量（G_c^a = `corr_gain(e, MED[model_key(a, fold)])`，外层窗口即 G_c）。
3. **第二遍**。每个可替换窗口、每个 (a, α, λ)：p = λ·`BASEB`，q = p − c₆[a, w]。本窗菜单与池前 16 个供体的菜单各用 `pick_dhat` 打分（p、q 各一次；模式 a、c 共用 p 的分数与行号）；跨供体只在分数严格增大时替换；在第 1、4、16 个供体后存前缀赢家（本次池长全部为 16）。实现收益：模式 a、b 为 `corr_gain(r, c₆ − δ)`，δ = Y_d[行] − Y_d[S0]；模式 c 为 `window_realized(Y_d, s0_d, sw_d, res5)[a, j]`。
4. **`pick_dhat` 每批 16 个先验**（规格第 7 节允许更小的批）。本机核对：分数与行号与每批 64 逐位相同；合成数据上整个驱动输出与每批 64 逐字节相同。
5. **第二遍用 4 个 fork 出的工作进程**（`multiprocessing`，同一个纯函数 `pass2_window`，按窗口分发，结果按窗口写回）。单进程估计约 8.5 小时，超过补充 01 第 9 项的停线；CL259 用 1 个进程 × 4 个数值库线程，这里改为 4 个进程（逐元素运算不走数值库线程），占用的核数相当。运行内核对：前 8 个窗口在主进程里重算一遍，与工作进程的结果逐位相同才继续（计时运行中已通过）。
6. **候选的 U**。T1 / T2 的每个候选、每个网格点：`grid_candidates` 原样给出 τ、网格号与 keep 上的生效率；U 换成完整策略总收益（回退臂总收益复制、开门处写入 G_c^a + u）在 keep 上的 `agg3` 均值；`grid_candidates` 自己算的 U 另存为 `U_grid_candidates`，不参与选择。
7. **并列**：`cl290_core.select_stage`（全搜索域一次容差集 → 生效率精确最小 → K 最小（仅 T1）→ 模式 a、c、b → `select_joint3`）。T1[K] 在固定 K 的候选内同法选。
8. **M1**：c = (κ*·(m_k ÷ g(r̂)))·r̂，只在 N6 出手且 g(r̂) > 0 的窗口；g(r̂) = 0 保留 c₆。**M2**：供体 r̂ 取 `BASEB[α*][a][d]`，层与 V、m 取受体在 {a} 下的值，重新过 N6 的门；无供体不出手。只算外层。
9. **E1 对照**：三系统平均增量 T1 严格大于 N6 才取 T1。各阶段生效率：外层拼合的开关在全部窗口上零扩展日等权（`Reporter.mean_q(..., band=False)`）。
10. **回归核对的判据**：七列 `numpy.array_equal`；另报数值相等而位型不同的项数；N6 / S / S_donor 的逐折选择与旧 `SUMMARY.json` 的 `chosen` 逐键相等（无穷按 repr 还原）。另保留 `cl259_run.py` 原有的 G_c 对 CL244 `gain|C-med|P10` 与重算收益对标签表 D（≤ 1e-6 mm）两项核对。任何一项不过：rc = 4，只写 `REGRESSION_FAILED.json`（定位信息）。
11. **资源停线写在驱动里**：常驻内存 > 12 GB 或 `/mnt/evo` 可用 < 70 GB（`os.statvfs`），在第一遍每 500 个窗口、第二遍每 250 个窗口、T1 每个外层折选完后检查；触发即 rc = 5，不写结果。（ssh 包装器不允许发送 kill，所以停线不能放在外部脚本里。）

## 4. 测试（规格第 10 节的封闭清单；都不读真值）

| 项 | 做法 | 结果 |
|---|---|---|
| 1. 回归恒等式 | `tests/synth_cl290.py`：本机合成窗口结构（40 天、240 窗、211 可替换）与合成账本，先依次跑原样的 `cl248_run.py` → `cl253_run.py` → `cl259_run.py` 得到独立的 CL259 参照，再跑 `cl290_run.py`：七列、N6 / S / S_donor 逐折参数、两项单用模式 c，三个系统全部逐位相同 | 通过（`results/synthetic/RUN_CHECKS_synthetic.json` `1b5dae14…`，日志 `synth_run3.log` `85ec6b69…`） |
| 2. 三窗手算 | `tests/test_cl290.py`：规格第 10.2 节表的 27 格（三种模式 × 三窗：分数、选中项、开关、最终 x、总收益），经 `menu_scores`、`pool_prefix_winners`（同一组候选作为一个菜单与作为两个供体两种方式）、`stage_on`、`realized_ab` / `realized_c`、`stage_total`；精确相等 | 通过（本机 `hand_test_local.log` `f85371aa…`；241 v1 #467、v2 #471 `tests.log` `b5e6b032…`） |
| 3. 嵌套 | 同第 1 项的运行：T1 全关（τ = +∞）= N6，T2 全关 = 实际选出的 T1，内层 5 折与外层，总收益、最终出手、预测偏移逐位相同；合成数据上 T1 的库阶段实际生效（外层日等权率 0.16），N6 出手率 0.58，非平凡 | 通过 |

另：合成数据上以 `pick_dhat` 每批 16、第二遍重构后的代码再跑，三份逐窗输出与 `SUMMARY.json` 结果与第一次（每批 64、重构前）逐字节相同。

## 5. 计算量与估算（补充 01 第 9 项，读真值之前）

不含标签的计数（241 计时运行算出）：可替换窗口 2,455；每个池截到 16 个供体，全部满 16（最短 16）；Σ B(w) = 26,423,544 个替换行；Σ O(w) = 1,647,996；每系统评分次数（400 个先验口径）11,228,616,000，三系统 33,685,848,000。K = 1 的供体与 `first_donor` 逐窗相同。

计时（241，ssh_log #467 启动、#468 取回；`v1` 包，`cl290_run.py` `140367f6…`，与冻结版只差第 3 节第 11 项的资源检查）：种子 20261006、外层折 0，合成替身真值（同 CL259 干跑公式），不构造 `H5Truth`、不调用 `check_split`、不打开标签表（只构造无标签的 `PC.Dev`）。只为 a = 0 的 5 个 (a, α) 设定打分（每菜单 80 个先验，即全量的 1/5）。

| 阶段 | 秒 |
|---|---|
| 第一遍（读全部账本分片） | 369.2 |
| 先验、残差、岭回归、BASEB | 142.3 |
| N6 选择（1 折） | 1.0 |
| 第二遍（4 个工作进程，1/5 的先验） | 1264.4 |
| S、S_donor、核对、T1 / T2 选择（1 折） | 4.8 |
| 总墙钟 | 30:04（CPU 168%，负载约 44 / 24 核） |
| 最大常驻内存（主进程） | 1.27 GB |

估算（第二遍与每折的量乘 5）：每系统约 369 + 142 + 5 × 1 + 5 × 1264 + 5 × 4.8 ≈ 6,860 s ≈ 1.9 h，三系统约 5.7 h；第二遍里不随先验数增长的部分（实现收益、供体菜单的兑现）也乘了 5，估算偏保守。常驻内存估计 < 2 GB（分数与赢家数组全量约 0.16 GB 已在计时运行中分配）。两项都在停线（8 h、12 GB）之内，可以启动。

风险：`/mnt/evo` 可用空间 17:29 为 220 GB、18:11 为 188 GB（其他任务在写）；若持续下降到 70 GB 以下，驱动按停线以 rc = 5 停下。

## 6. 241 调用

ssh_log #465（连接超时；随后 `rasdial NEWSLAB442` 一次，已连接）、#466（只读探查：GPU、负载、磁盘、环境、新目录不存在、CL259 参照 SHA）、#467（v1 部署、合成测试、启动计时）、#468（等待并取回计时）、#471（v2 部署与合成测试）。#469、#470 属于并行会话。
