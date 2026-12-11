# REPORT_CL224：策略流程代码 v1.2——补充说明 04 的两个标签变体（只用合成标签）

- 派发：`PROMPT_CL224_policy_pipeline_v1_2_label_variants_v2.md`，本机 SHA `9c5f608df2eda9371b78e5fd959d24c81fdce865fa530d71d3a52117174f9ee3`（开工时核对一致）。2026-11-16，UTC+08:00。
- 没有读取、解锁真实标签表；没有设 `CL162_REAL_LABEL_UNLOCK`，没有签发解锁文件。全部测试只用合成标签（CL162 单元测试夹具表；241 上 v1.0 起就在用的 planted 合成表）。
- 没有改动 v1.1 的任何冻结文件。v1.2 放在新目录 `v1_2/code/`，241 上只写新建目录 `/home/thsxw/cl131/policy_pipeline_v1_2_cl224/`。
- 没有启动多代理工作流，审查在本会话内逐行完成。没有做本文测试清单以外的测试；没有改训练超参数或网格。
- 远程调用都经 `phase_b/ssh_log.py`，只连 241：#255（部署、在 241 上跑 T1–T8 单元测试、启动三次 planted 运行），#256（第一次等待，超时时运行尚未结束），#257、#258（查看状态），#259（等待完成、比较），#260（取回），#261（重取远端 SHA 清单：#260 的 stderr 被包装器截断，只剩 39 行；重取后 52 个文件逐个一致）。
- 只用 CPU（`CUDA_VISIBLE_DEVICES` 置空，`nice -n 19`）。
- **结论**：八项测试全部通过，本机和 241 各跑一遍。`--label-variant own` 在 v1.1 的 planted 合成表上 75 个输出与 v1.1 逐字节相同；开启任一变体时，主 `--out` 的 75 个输出同样逐字节相同，诊断另写独立目录，目录里没有最终模型、权重和 θ／阳性对照／B* 等键。冻结记录候选见 `FREEZE_RECORD_v1_2_CANDIDATE.md`。**未冻结。**

## 0. 输入核对（开工时）

| 文件 | SHA-256 | 结果 |
|---|---|---|
| `POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04_DRAFT_v0_2.md` | 2373ca9fe56c43f329d3f2a5169ace7c7dde697a95748411e477b3ef9d2167a6 | 一致 |
| `T5\cl226_addendum04_cross_review\REVIEW_CL226.md` | fcc91457e857d61e1f8a76a47725e17b7ba1e7deb54b0094560f83b5c73cddac | 一致 |
| `T5\cl162_policy_pipeline_code\FREEZE_RECORD_v1_1.md` | 034288e07da7fab50b8ea2c8dd3da483aae05918a3071b88902da93adbade3b5 | 开工时记下 |
| `T5\cl175_v1_1_two_fixes\remote\deploy_v1_1_cl175.tar` | 74975313f94ebdccc0180105383a19b1dd42adf2e836d6c3003dca616f8f3936 | 一致（本机；241 上 #255 再核一次） |
| v1.1 `cl162/labels.py` | 8aaa2dfda3d182893436c723b9e345fd3f47d3e5b37fcc00920267e2732cae22 | 一致（解包后） |

另读了 REPORT_CL175、v1.1 源码（`core.py`、`run_pipeline.py`、`report.py`、`labels.py`、`tests/test_cl162.py`），以及 CL226 甲 1、甲 2 对源码的分析。用 CL162 的 `build_tar.py` 重新打包 v1.1 源码，得到的 tar 与 74975313… 逐字节相同，说明 v1.2 tar 的打包方法与 v1.1 一致。

## 1. 实现说明

v1.1 里 `lab` 同时用于拟合、内层候选评分、外折评分和全部报告（CL226 甲 1）。v1.2 不替换 `lab`，只在每次拟合构造训练表时换回归目标。变体参数从 `nested` 一路传到 `TrainTable`，评分函数（`candidate_table`、`window_values`、`components`、`Reporter`）不改、也不接收变体参数，始终读原始 `lab`。

### 1.1 改动文件（相对 v1.1；26 个文件中 24 个逐字节相同）

| 文件 | v1.1 | v1.2 | 性质 |
|---|---|---|---|
| `cl162/core.py` | 44d0ecd4… | 933547dfeb81e5cd035ca8416772cae0f255fd37bece3e6b106a4d9cad1b6a60 | 改：变体参数、两个新函数 |
| `cl162/run_pipeline.py` | bc484b34… | 421fc9a43e2658855bbfb7191db5412120a56a1cbde82f604fc672d8b2f22a8e | 改：两个参数、诊断调用 |
| `cl162/label_variants.py` | — | 6ad40be281fd4e432b5251e2b6edaf05030a57e0e0910e50d3fd3085e9b72d91 | 新：诊断运行与报告 |
| `tests/test_cl224.py` | — | 08ef956e20b91db4cae8738c5b4e532f62932f4eeca0d660f8f1eb3e10578871 | 新：T1–T8 |

`labels.py`、`report.py`、`stat_inference.py` 等其余文件都没动。逐文件对照见 `FILE_SHA_v1_1_vs_v1_2.txt`，补丁见 `DIFF_v1_1_to_v1_2.patch`（1,066 行）：把补丁打到 v1.1 tar 解包目录上，结果与 `v1_2/code/` 逐文件相同（`diff -r` 无输出）。

### 1.2 要点（对应 brief 要求 1–7）

1. **只加不改**：新增 `--label-variant {own,additive,loso_mean}`，默认 `own`，以及 `--diag-out`。变体不是 `own` 时必须给 `--diag-out`；`own` 时不许给；诊断目录也不许放在 `--out` 里面。`own` 下执行的语句与 v1.1 完全相同：新参数都有默认值 `'own'`，新分支只在非 `own` 时进入；主 `CONFIG.json` 不加任何键。
2. **训练目标与评分标签分开**：`TrainTable.__init__`（core.py:439 起）在 `own` 下仍是 `self.y = lab['D'][s, 0, rows]`，变体下改为 `variant_target(...)`（core.py:457）；对 G_direct 以外的策略传变体会报错（core.py:440）。`nested` 只把变体传给 `fit_and_score`，即内层拟合（core.py:690）和外层拟合（core.py:700）；`candidate_table`（core.py:696）、`apply_threshold` 和报告都用原始 `lab`。H_cv、P_del、G_rank、R_swap、S0 的调用路径没有任何改动。
3. **运行范围**：诊断在主流程写完 `--out/MANIFEST.json` 之后运行，只调用 `nested(..., 'G_direct', variant=...)`，五个外折各 4 个内层拟合加 1 个外层拟合，每个系统 25 次拟合。诊断不调用 `final_policy`，不写权重；也不生成强制出手动作或 E-sel 向量（core.py:669、704，`keep_preds` 关闭）。诊断报告不含 θ、阳性对照、B*、P8、迁移表。输出目录 `--diag-out` 自带 `CONFIG.json`、`MANIFEST.json`、`fits.jsonl`、`actions/`、`selection/`、`report_diag.json`、`paired_diff_days.csv`，标识为 `G_direct_V_add`、`G_direct_V_loso`。
4. **数学与对齐**（core.py:719 `variant_target`）：
   - 每个训练窗口按 r = row_offset[w] + (o−1)·L_w + i 取一段（与 v1.1 训练行顺序相同）。V-add 把这段视为 14×L_w 表 M，标签为 mean_i + mean_o − mean(M)，三个均值用 `math.fsum` 在 float64 下计算；L_w = 1 直接复制原值。V-loso 取表顺序中另外两个系统的 Top-1 值，按 (a + b) / 2.0 在 float64 下计算。之后照旧由 `train()` 除以 100 再转 FP32（core.py:501，未改）。
   - 函数只读传入的训练窗口自己的标签，不读其他窗口。
   - `variant_binding_check`（core.py:756）在任何拟合之前运行（run_pipeline.py:122，`run_diagnostic` 里再调用一次）。它检查：D 为 (3, 3, n_oi) float64；每个窗口的 `index_oi` 行与 r 的公式逐行一致；V-loso 下，真实表的三份切片按 (20261006, 20261007, 20261008) 排列，且每个系统的 D 与切片绑定的 SHA 一致，合成表的表头系统顺序须为这三个系统；三个系统的 Top-1 值全部有限。任一项不过就抛 `VariantRefused`，整次运行停止，不记作拟合失败。`open_label_table` 的解锁与 SHA 检查照旧不变。
5. **防泄漏**：用的是 v1.1 原有的折划分。外层 a 的拟合天不含 a；内层 b 的拟合天不含 a、b。目标逐窗构造，只来自本次拟合的训练窗口，所以三个系统在 a 上的标签，以及非目标系统在 b 上的标签，都进不了对应拟合。目标系统在 b 上的真实标签只经 `candidate_table` 用于候选评分。由 T4、T5 验证。
6. **随机性**：种子仍由 `derived_seed(sysv, a, b)` 生成，`stream_seeds` 和两条流都没动，不加变体编号。抽样只依赖行权重 p 和随机流，与 y 无关，所以公共更新步数内的抽样索引相同（T8）。每个变体按自己的内层预测分和目标系统真实收益独立选 T*、τ*，外层只拟合到这个 T*。
7. **报告**（`label_variants.py`）：只含第 4 节的清单。
   - 每个系统：U、Del、F（P4 分量，用目标系统原始标签，带按 `Reporter.mean_q`）；出手率两种口径，均只报点值；对主 G_direct 的配对差，只针对 U。
   - 每个系统还列出各外折的 T*、τ*、grid、内层 U 与出手率；完整候选网格在 `selection/*.json`。
   - Δ 位置：严格 U > Δ 写 `point_estimate_exceeds_delta`，其余有限值写 `point_estimate_does_not_exceed_delta`，缺失写 `NA`。
   - 三系统：U、Del、F 用 v1.1 的 `Reporter.average`，先把三条日序列逐日平均，再对平均序列算带；配对差先算逐日 δ̄_d，再对这一条序列重抽。
   - 逐日配对差保存在键 `day_series` 下（`strip_private` 不会删），并另存 `paired_diff_days.csv`。
   - 带不可用时，原样输出冻结的 `stat_inference.py` 给出的原因。
   - 拟合失败（`FitStopped`）照写进报告：该系统记 `status: NA` 和原因，三系统各量记 NA 并注明缺哪个系统。主 G_direct 缺失时配对差同样记 NA。

### 1.3 需要审查方注意的实现选择（不是规格冲突，但请确认）

1. **开启变体的运行仍会完整跑一遍主流程**，写入 `--out`（含 `final_policy`、θ、阳性对照、B*、P8）。这部分与不开变体时逐字节相同（T1、T6），诊断只另写 `--diag-out`。这样做是为了在同一次运行里得到配对差所需的主 G_direct OOF 动作，同时能直接验收 T6。代价：真实运行如果分三次（own、additive、loso_mean），主流程会重复计算三次；若只想算一次，可以给变体运行加 `--policies G_direct`，这时主 G_direct 照常写入 `--out`。运行派发采用哪种方式由审查方决定，代码不替你选。
2. **"打乱一个系统的动作绑定"的检测范围**：合成表没有逐系统的绑定元数据，单纯打乱某个系统的数值顺序无法从数值上识别。能检测到的有三类：真实表的切片 SHA（v1.2 在 V-loso 前再核一次 D）、表头系统顺序、特征 `index_oi` 与行公式的一致性。T3 的"打乱绑定"用内存中构造的真实格式表头完成，没有写解锁文件，也没有设环境变量；对真实表本身的拒收仍由 v1.1 的 `open_label_table` 负责。
3. 出手率的日均值无论 `--band-scope` 取什么都只报点值（按第 4 节第 2 条）。配对差的点值取 δ 日序列的 `fsum` 均值，数学上等于 U_V − U_G。
4. `--timing` 文件里的 `fits` 计数只算主流程的拟合，不含诊断拟合。该文件在 `--out` 之外，不参与比较。

## 2. 八项测试结果

所有测试在 `tests/test_cl224.py`，夹具用 CL162 的 `make_fixture`（20 天、120 个窗口、L_w ∈ 0..4，预算 3、5、8，批 64）。本机（Windows，Python 3.9.13，torch 2.8.0+cpu）：15 项全部通过，日志 `results/local/test_cl224_local.log`。241（CPU，`unitraj_cu128` 环境）：15 项全部通过，日志 `results/241/logs/test_cl224.log`。另外在 241 的 planted 合成表上跑了三次完整运行（预算 10,20,40、6 线程，命令与 v1.1 的 `planted_r` 相同，只多变体参数），用于 T1、T6。

| 测试 | 做法 | 结果 |
|---|---|---|
| **T1 回归不变** | (a) 夹具：v1.1 代码、v1.2 `--label-variant own`、v1.2 不给参数，各跑一次，逐文件比较。(b) 241 planted：v1.2 `own` 对 v1.1 当时的 `runs/planted_r` | (a) 75 个文件逐字节相同。(b) `diff -rq` 0 处不同，逐文件 SHA 清单相同（清单 SHA b16ef132…，即 CL175 的同一份），`MANIFEST.json` 都是 5f8f0852…。**被排除的键：无**（`--out` 下没有时间戳类字段，计时在 `--timing`，位于 `--out` 之外） |
| **T2 V-add** | 每 3 个 L_w ≥ 2 的窗口一组：严格可加 μ+α_o+β_i、可加加中心化交互 25·u_o·v_i、随机表；另有 L_w = 1 窗口。闭式目标与参照比较，参照为期望值和独立的哑变量最小二乘 `lstsq` 拟合值 | 严格可加：目标 = 原收益，最大差 2.8e-14。带交互：目标 = 闭式解（可加部分），最大差 2.8e-14。随机表：与 `lstsq` 拟合值最大差 6.4e-14（241 上 8.5e-14）。L_w = 1 的 24 个窗口目标与原值完全相等。`TrainTable` 的行、权重与 `own` 相同，y 等于闭式解；对 P_del 传变体会报错 |
| **T3 V-loso** | 三个目标系统各一次：逐动作比较；"打乱绑定"的四种情形；端到端运行 | 回归目标逐动作严格等于另两个系统的 (a+b)/2，行和权重与 `own` 相同。四种情形都停止，抛 `VariantRefused`：真实格式表头下打乱 20261007 的动作顺序（"action binding"）、切片系统顺序错位、特征行 (o, i) 绑定被调换（两个变体都停）、第一维为 4。端到端：表头系统顺序被调换的合成表，`run_pipeline --label-variant loso_mean` 在任何拟合前停止，诊断目录为空，主 `--out` 没有生成 `actions/` |
| **T4 防泄漏** | 目标系统 20261006，两个变体 | (a) 外层 a = 1、3：改三个系统在折 a 上的 D、Gdel，该外折 5 次拟合的训练表 SHA、标准化 SHA、快照 SHA、损失全部不变，选择记录不变，折 a 窗口的动作、分数、预测、τ、T 不变；同时确认其他外折的拟合确实读到了改动。(b) 只改训练天上非目标系统 20261007 的标签：V-loso 外层拟合的训练表 SHA 和快照改变。(c) 只改内层折 b = 3 上两个非目标系统的标签：拟合 (a = 0, b = 3) 完全不变，而用到折 3 的外层拟合 (0, 5) 改变 |
| **T5 评分路径** | 目标系统 20261007，两个变体；在 `candidate_table`、`window_values` 里加检查，并检查 `TrainTable` | 所有评分调用拿到的都是原始 `lab` 对象（`assertIs`），运行后 D 未被改写；25 次拟合全部用的是变体目标（与原 D 不同）。内层候选 U 按目标系统原始 D 独立重算，逐项完全相等；外折 U、Del、F 按原始 D、Gdel 独立重算，完全相等。把两个非目标系统的 D、Gdel 加常数后，四个外折的候选表、固定动作的 U、Del、F 都完全不变 |
| **T6 主流程不受影响** | 夹具和 241 planted 上分别跑 `own`、`additive`、`loso_mean` | 夹具：两个变体运行的主 `--out` 75 个文件与 `own` 逐字节相同（含 actions、selection、report_P7、report_P8、final、fits、CONFIG、MANIFEST）。241：两个变体运行的主 `--out` 都与 v1.1 `planted_r` `diff -rq` 0 处不同，SHA 清单相同（b16ef132…）。诊断目录各 11 个文件，清单固定（见 §3）：没有 `final/`、权重、标准化文件、forced、Esel；`report_diag.json` 的键里没有 theta*／positive_control／B_star／E_sel／E_prox／migration／forced／final；`fits.jsonl` 恰好 75 条，全部是 G_direct 加对应变体，种子尾数最大 45，没有 a′ = 5 的最终拟合 |
| **T7 报告** | 夹具上用 V-add 运行检查序列和带；另构造全零差和拟合失败两种情形 | 三个系统的 δ 日序列各 20 天，逐日等于独立重算的 U_V − U_G；三系统序列逐日等于三者的 fsum 平均；三系统带与对这条平均序列直接调用 `Reporter.band` 的结果完全相同；CSV 与 JSON 一致。全零差（把同一组动作当作变体和主策略）：三个系统和三系统平均都是点值 0.0，带 `usable: false`，原因 "nonpositive denominator, zero SE, or non-finite original statistic"，没有 low／high。拟合失败（20261007 的变体拟合被测试桩强制失败）：rc = 1；主 `--out` 与 `own` 逐字节相同；该系统 `status: NA` 并带原因；`failures` 只有 20261007；三系统各量为 NaN 并注明缺 20261007，Δ 位置为 NA；CSV 中该系统和三系统列为 NA，其他系统有值 |
| **T8 确定性** | 夹具上同一变体跑两次；三种目标的抽样索引比较 | 同一变体两次运行，主目录和诊断目录（各 11 个文件）都逐字节相同，两个变体都是。`own`、V-add、V-loso 在系统 20261008 的 25 次拟合中，共 181 个公共更新步的抽样索引逐步完全相同 |

## 3. 241 planted 合成表上的诊断输出（只证明接线，数值无含义）

planted 表三个系统的噪声彼此独立，Δ 用 `--delta synthetic` 推出（11.19 mm，与 v1.1 `planted_r` 相同，这样才能做 T1 的逐字节比较）。下表只说明诊断管线完整产出、带可算；数值不说明任何真实结论。

| | V-add | V-loso |
|---|---|---|
| 三系统 U（名义带） | 10.718（9.024, 12.412） | 11.742（9.620, 13.863） |
| 三系统 Del ／ F | −27.415 ／ 38.133 | −27.952 ／ 39.694 |
| 出手率（窗口数比 ／ 日均） | 0.5557 ／ 0.5909 | 0.5592 ／ 0.6029 |
| 配对差 U − U(G_direct)（名义带） | −1.128（−1.894, −0.361） | −0.104（−0.736, 0.528） |
| Δ 位置（三系统 U 对 11.19） | does_not_exceed | exceeds |
| 失败 | 无 | 无 |

各系统各外折都选 T* = 40；每个系统的 `day_series` 都是 40 天。诊断目录文件 SHA 见 `results/241/logs/diag_*_sha256.txt`；`report_diag.json` 为 V-add 2bf7a346…、V-loso 4f4e9d29…。

## 4. 文件

- 本机 `T5\cl224_policy_label_variants\`：
  - `REPORT_CL224.md`、`FREEZE_RECORD_v1_2_CANDIDATE.md`、`SHA256SUMS_CL224.txt`；
  - `v1_2/code/`：v1.2 全树；`v1_1_ref/`：由 74975313… 解包的 v1.1 参照（未改）；
  - `DIFF_v1_1_to_v1_2.patch`、`FILE_SHA_v1_1_vs_v1_2.txt`；
  - `remote/`：部署 tar `deploy_v1_2_cl224.tar`（ecd3bce6…）、`build_tar.py`（复制自 CL162）、启动／等待／状态／取回脚本、取回的 tar 与 SHA 清单；
  - `results/local/`：本机测试日志；`results/241/`：241 的 `run.sh`、`run.rc`、日志与比较清单、两个诊断目录、三次运行的主 `MANIFEST.json` 和 own 的 `CONFIG.json`。取回时与远端 SHA 逐个核对，52 个文件全部一致。
- 241 `/home/thsxw/cl131/policy_pipeline_v1_2_cl224/`：`code/`（v1.2）、`runs/{own,additive,loso_mean,diag_additive,diag_loso_mean}`、`logs/`、`run.sh`（6d708144…）。v1.0、v1.1 的目录只读，没有改动。
- 运行用时（241 负载约 30）：`own` 54:11；`additive` 1:03:05；`loso_mean` 1:03:25（三者并行）。

## 补充 01：T9（变体运行只跑 G_direct）

- 派发：`PROMPT_CL224_SUPPLEMENT_01_T9.md`，SHA `7348f8957fa63a54ecca9b645cf7ae491ece279cb4e5309157ef167d112231c0`，开工时核对一致。起因：用户对本报告 §1.3 第 1 条的选择，变体运行只跑 G_direct。
- **流程代码没有改**。`core.py`（933547df…）、`run_pipeline.py`（421fc9a4…）、`label_variants.py`（6ad40be2…）以及其余文件都保持 CL224 交付时的字节。只在 `tests/test_cl224.py` 里加了 T9（新 SHA `20efbf96618a20f0359b73702697eba5cd2739341227ed9d995df3845484e0d3`，原为 08ef956e…）。T9 不需要改流程代码就能通过。
- 远程调用：#262（部署新 tar 到新建子目录 `/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/`，与 CL224 部署的 `code/` 逐个 `cmp` 了 `cl162/` 和 `inputs/` 下的文件，没有不同；然后跑 T1–T9），#263（取回日志，SHA 核对一致）。只用 CPU，`nice -n 19`。
- 没有读取、解锁真实标签，没有签发解锁文件；除重跑 T1–T8 外没有做 T9 以外的测试。

### T9 做法

夹具与 T1–T8 相同（`make_fixture`）。`additive`、`loso_mean` 各做两次：

- (a) 完整模式：`--label-variant <v> --diag-out …`，不限策略（与 T6 共用同一次运行）；
- (b) 只跑 G_direct：`--label-variant <v> --policies G_direct --diag-out …`。

断言三条：(b) 的 rc = 0；(b) 的 `--diag-out` 全部文件与 (a) 的逐字节相同；(b) 的 `--out` 中 `actions/G_direct_s*.csv` 和 `selection/G_direct_s*.json`（3 + 3 个文件），与 (a) 以及 `own` 完整运行的对应文件逐字节相同。

### T9 结果

| | 本机（Windows，Python 3.9.13，torch 2.8.0+cpu） | 241（CPU） |
|---|---|---|
| T1–T9 共 16 项 | 全部通过（`results/local/test_cl224_local_supp01.log`） | 全部通过（`results/241_supp01/logs/test_cl224.log`，671ee0ef…） |
| T9 additive | rc 0；`--diag-out` 11 个文件与 (a) 相同；主 G_direct 6 个文件与 (a)、own 都相同 | 同 |
| T9 loso_mean | 同上 | 同 |

(b) 的 `--out` 实际生成的文件（只记录，没有对内容作断言），两个变体相同，各 30 个：

- `CONFIG.json`、`MANIFEST.json`、`fits.jsonl`、`report_P7.json`、`report_P8.json`
- `actions/G_direct_s{20261006,20261007,20261008}.csv`、`actions/forced_s{…}.csv`、`actions/Esel_scores_s{…}.npy`、`actions/Eprox_scores.npy`
- `selection/G_direct_s{…}.json`
- `final/G_direct_s{…}_{standardizer,weights}.{bin,json}`（12 个）

可见 `--policies G_direct` 下，主流程仍会为 G_direct 做 B 线最终拟合并写 `final/`，P7、P8 只含 G_direct 相关部分。这些都是 v1.1 主流程本来的行为。按冻结记录候选的运行方式，变体运行 `--out` 中这些文件不作为任何结果使用。

### 更新后的交付

- 部署 tar：`remote/deploy_v1_2_cl224.tar`，**`5075597417c46b1e90dd969008ca155c8fdfc4eb6d925afd9012b734ad9f77bc`**（28 个文件；与上一版只差 `tests/test_cl224.py`）。上一版 ecd3bce6… 作废，存档为 `remote/deploy_v1_2_cl224_CL224_original.tar`。本报告 §1.1、§4 中的 08ef956e…、ecd3bce6… 以本节为准。
- 补丁 `DIFF_v1_1_to_v1_2.patch` 已重新生成：1,085 行，8aba83bf0b1654ba5743e6b277441f52374096a9bb452cc61bff551ff177779b。打到 v1.1 tar 解包目录上，结果与 v1.2 全树逐文件相同。CL224 版存档为 `remote/DIFF_v1_1_to_v1_2_CL224_original.patch`。`FILE_SHA_v1_1_vs_v1_2.txt` 同步更新。
- `FREEZE_RECORD_v1_2_CANDIDATE.md` 已更新：新的 tar SHA 和测试文件 SHA，逐一列出流程代码文件 SHA 以证明未变；写明真实运行方式。主结果只取 own 完整运行；V-add、V-loso 各以 `--policies G_direct` 运行；每次变体运行后核对主 G_direct 的 6 个动作与选择文件与 own 逐字节相同，不同就停。
- 本报告和冻结记录候选的 SHA 见 `SHA256SUMS_CL224.txt`。
