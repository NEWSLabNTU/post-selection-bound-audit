# REPORT_CL219：种子 1 三份新版派发的本机只读复审

审查日期：2026-11-15（Asia/Taipei）。执行：Codex。

任务依据：`PROMPT_CL219_seed1_dispatch_codex_review.md`，SHA-256 `d9aabfc605e5136aec5acb26abee78c7d9c3d3ad6b92dd27bd77e0fc78af4c6f`。brief 与全部 15 个指定输入（含按 WRAPPER_BINDING 绑定的两份包装脚本）均重算一致后，才开展实质核对。

仅写本目录中新建的报告与核对脚本；未修改原有派发、报告、源码或清单。没有连接服务器、联网、运行训练/评估/包装脚本，没有读取真值、confirmation 或 sealed 数据。只做任务所列的文本比对、源码/参数静态检查、路径及 SHA 来源核对；未导入受审程序。所读 JSON 是任务指定的状态证据及 CL189 引用的包装来源记录，不是评估数据集。

文中 CL181、CL182、CL183 无另注时分别指 **v3、v4、v4**；旧行号只在差异表及附录 A 中使用。其余简写文件名按附录 B 的唯一完整相对路径定位。`T5` = `D:\Codex\2026-10-23\task-5\`。本报告的“可以派发”仅指派发文本，不代替训练完成、门通过及审查方核对等原有前提。

## 1. 一页结论

| 新版 | 结论 | 派发前需处理的文字 |
|---|---|---|
| **CL181 v3** | **需改后派发** | 第 18 行把 job payload 放在 `job/` 下，但第 8 次快照显示它在部署目录根层；训练 stderr 在 `logs/` 下。两个允许根目录本身正确，需把文件定位写准，见本报告乙-1。 |
| **CL182 v4** | **需改后派发** | B6 两次 `run` 实际各开一次真值句柄；第 34 行“记一条”没有说明是一条汇总记录还是每次一条。需明确两次实际读取的记录方式，见乙-3。B6 等待窗口表、五类交付清单、全精度对账、选卡等待均已补齐。 |
| **CL183 v4** | **需改后派发** | 第 10 行把 CL168 表 4 与有 `--expect-*` 的输入混写为第 4 节以 `list::` 读取；冻结包装脚本没有 `--expect-cl168-t4`。需明确表 4 在调用前独立核 SHA、再以路径传入，见乙-2。全部 11 个实际存在的 `--expect-*` 均已有可行来源。 |

**CL217 九项：7 项已解决，2 项部分解决（甲-1、甲-3）；没有整项漏套替换。** 两个旧甲项的主要阻断已解除，残留为文字问题，不继续按旧甲项定级。**本次没有确认新的甲类问题；有 3 项乙类澄清建议。** CL182 的 B6 记录粒度是旧措辞残留，不是这次新引入的读取次数变化；CL217 乙-3 原本针对的 ego/非 ego 范围与解锁用途已改对。

新旧文件除 11 处业务文字替换外，另有三处标题版本号、三段版本说明及对应空行。所有改动均与 REVIEW_CL217 采纳事项及版本说明对应；没有其他实质改动。完整逐行 diff 见附录 A。不能把“只有九项改动”理解成只有九行变化。

CL182 第 50 行列出的 `actions.csv`、`windows.csv`、`window_quantities.csv`、`store_s1.npz`、B6 `records.csv` **覆盖 CL183 第 10 行从该清单读取的全部四项**；后者不读取 B6 records 的 SHA。CL183 §1 完成后记表 3/4，§3 两次验重完成后记 B7，再进入 §4，顺序成立，没有依赖环。

丙类边界：本次没有验证未来 CL182/STAGE 清单的实际内容、服务器当下文件/显存或最终 epoch 100 实物；这些不能由派发文本及历史快照证明。既有种子 2、3 的 10 个 SHA 来源条目已在本机逐项确认恰好命中一次，两个 JSON 来源自身 SHA 也已核对。

## 2. 问题一：新旧版的全部改动

核对脚本 `check_cl219.py` 对完整文件逐行比较，并断言下面允许的替换行之外，其余行连同换行字符不变；附录 A 列出所有原文和新版文本。

| 文件 | 旧版替换行 → 新版行 | 对应事项 |
|---|---|---|
| CL181 v2 → v3 | 1 → 1；新增 2–3 | 标题版本与修订说明 |
| 同上 | 16 → 18 | 甲-1，两根目录，括注增加“CL217 甲-1 再更正” |
| 同上 | 19 → 21 | 甲-1，“运行目录”改成“上述两个目录” |
| CL182 v3 → v4 | 1 → 1；新增 2–3 | 标题版本与五项修订说明 |
| 同上 | 13 → 15 | 乙-1，全精度门文件 |
| 同上 | 32 → 34 | 乙-3，B6 读取范围与用途 |
| 同上 | 36 → 38 | 甲-2，preflight 可并行、run 等窗口量表 |
| 同上 | 38 → 40 | 乙-2，共卡等待 |
| 同上 | 48 → 50 | 甲-3，241 五项产物的绝对路径、远端 SHA、唯一条目 |
| CL183 v3 → v4 | 1 → 1；新增 2–3 | 标题版本与修订说明；说明中明确前提为 CL182 v4 |
| 同上 | 8 → 10 | 甲-3，CL182 清单与 CL183 STAGE 清单分工 |
| 同上 | 14 → 16 | 乙-6，241 父目录 |
| 同上 | 26 → 28 | 乙-5，窗口量表、`--seed s1`、两次验重 |
| 同上 | 30 → 32 | 乙-4，自迁移目标改为 T1_B1 |

合计：14 个旧行被替换（含 3 个标题），新插入 6 行（3 个空行、3 个说明），正文业务替换 11 处。CL182 的第 50 行相比 REPORT_CL217:197 的建议多了 windows/window_quantities 及唯一条目说明，正是 REVIEW_CL217:10 的明确调整。CL183:16 的目录名与 REVIEW_CL217:11 一致。CL183:3 的前提版本说明与使用新版 CL182 配套；第 14 行一般前提“CL182 交付并经审查方核对”未改，不构成另加执行步骤。没有未说明的计算定义、参数或分析范围改变。

## 3. 问题二：CL217 九项逐一裁定

| CL217 项 | 状态 | 新版行号及源码/证据 |
|---|---|---|
| 甲-1：243 文件范围 | **部分解决** | CL181:18–24 已允许 code 与 runtime 两根目录，全部列出的已知/预期路径都落在这两根内；但 :18 对 job payload 的下级目录定位不对，:20 又一般性允许该 payload，残留乙类歧义。FORMAL_JUDGEMENT:517 与 :1370–1405；详细路径见 §4。 |
| 甲-2：B6 顺序 | **已解决** | CL182:38 明确 `run` 在窗口量表写出并核 SHA 后启动，只有 preflight 可与 §1 并行。`cl178_b6.py`:232–256 为 preflight；239–249 使用账本；269–276 前向；278–306 真值读取；317 调 reconcile，210 立即打开窗口量表；332 写汇总。该顺序能避免旧版的文件未就绪失败。 |
| 甲-3：期望 SHA 来源 | **部分解决** | CL182:50 覆盖四项种子 1 输入；CL183:10 把 B7、表 3/4 分到本任务 STAGE，§1、§3 先于 §4。所有实际 `--expect-*` 都有来源。残留是表 4 没有对应 `--expect` 接口，需独立核 SHA，见乙-2；不是仍缺 CL182 清单项。`wrap_cl168.py`:111–129；`wrap_cl176.py`:160–188、124–145。 |
| 乙-1：全精度门对账 | **已解决** | CL182:15 明确 GATE_RESULT 与 GATE_PER_WINDOW_S0；`cl167_consistency.py`:21–30 读逐窗、23 读聚合、34–39 比均值，容差 :13 为 1e-9。不再从报告的舍入数取目标。 |
| 乙-2：等待条款 | **已解决** | CL182:40 与 CL181:40 同为不足 8 GiB 时每 30 分钟复查、最多 12 小时、仍不足停、OOM 停。`s1_launch.template.sh`:47–51 原先立即退出；新版派发明确覆盖启动控制方式，未要求修改 `cl178_b6.py`。等待的是启动条件，不是读完真值后重跑。 |
| 乙-3：B6 读取对象与用途 | **已解决** | CL182:34 明确 ego+非 ego 33,678 条，代码用途 scoring、记录用途 B6。`cl178_b6.py`:43 为 33678/2915/30763；166 为 scoring gate；278–306 遍历所有 records。原来误写“非 ego”的问题已消除；两次 run 的记录粒度另列本报告乙-3，不混作范围仍未修正。 |
| 乙-4：自迁移目标 | **已解决** | CL183:32 改为 CL152/CL167/CL182 的 T1_B1.csv；`wrap_cl176.py`:137–141 正是按 H、Top-1 ADE、all、day-equal mean 取 `value`。CL168 的 H/Hdel 也由 `wrap_cl168.py`:82–95 从 T1_B1 取，不手填。 |
| 乙-5：CL172 输入和验重 | **已解决** | CL183:28 明确 store+window_quantities、`--seed s1` 和两次逐字节相同。`cl172_run.py`:470–480 要求并读取这些输入；499–509 使用 seed 写输出名；CL172 派发:30 和模板:34–41 要求两次验重。B7 文件名因此为 PER_WINDOW_B7_s1.csv。 |
| 乙-6：241 写域 | **已解决** | CL183:16 指定新的 `/home/thsxw/cl131/cl183_seed1/` 与子目录，禁止旧 slices 目录。`wrap_cl168.py`:121–123、146、158–161 与 `wrap_cl176.py`:181–183、198–212 的 staging/out 均由参数给定；`cl172_run.py`:470–476、499–509 的 out 也可置于新根内，没有必须写旧根的参数约束。此为可配置性判断，未宣称已检查服务器目录不存在。 |

## 4. 甲-1 专项：243 每类文件的落点

为避免重复长路径，以下 **C** = `/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/`，**R** = `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3/formal-s20261006-v3/`，**U** = `runs/067089d59cd14d7d871774d6019af63a/`。C、R 恰是 CL181:18 的两根目录。

| CL181 要读的类别 | 第 8 次快照 / CL185 定位 | 是否在 C/R 内及证据边界 |
|---|---|---|
| 运行配置（:19） | `C/configs/formal-s20261006-v3.json`；FORMAL_JUDGEMENT:346、1384–1389 | 是，C；快照 state=read。 |
| 训练 job payload（:20） | `C/job_payload.json`；FORMAL_JUDGEMENT:517 的真实 job_formal.py 命令参数，同时另有 `C/job/job.json` 参数 | 是，C；**不是 C/job/job_payload.json**。快照证明命令引用的位置；本次未另外读取 payload 内容，不能把 job/job.json 当成源码绑定 payload。 |
| terminal（:21） | `C/job/terminal.json`；CL185:212；FORMAL_JUDGEMENT:1377–1382 | 是，C；快照为 absent，不能当最终完成证据。 |
| stderr 尾（:21） | `C/job/stderr.txt` 与 `C/logs/formal-s20261006-v3.stderr`；FORMAL_JUDGEMENT:1370–1375、1398–1403 | 都在 C；前者 0 B，后者 6400 B。新版不应把训练 stderr 的定位误限在 job/。 |
| RUN_LINEAGE（:18、21、24） | `R/RUN_LINEAGE.jsonl`；CL185:212；FORMAL_JUDGEMENT:1405–1410 | 是，R；快照为 read。 |
| run_end_record（:18、29） | `R/U/run_end_record.json`；CL185:213；PAYLOAD:46–52 包含该记录类别 | 是，R；这是 CL185 指定的终态证据位置，不能由本次快照认定已生成。 |
| run_events（:18、21） | `R/U/run_events.jsonl`；CL185:213；FORMAL_JUDGEMENT:1433–1438 | 是，R；快照为 read。 |
| step_log（:18、21） | `R/U/step_log_rank0.jsonl`；CL185:213；FORMAL_JUDGEMENT:1447–1452 | 是，R；快照只有部分内容。v3 仅授权所需末 epoch 部分，不等于授权所有记录内容。 |
| epoch 100 checkpoint（:18、22、24） | CL185:214 推定 `R/checkpoints/epoch=100-b067089d59cd14d7d.ckpt`；FORMAL_JUDGEMENT:613 起的已完成 epoch 文件都在 `R/checkpoints/` | 预期路径在 R；**该快照不是 epoch 100 存在或 SHA 的证据**，最终以 lineage 最后一条 checkpoint_path 为准。 |

PAYLOAD:26–27 给出部署根和较宽的 runtime 根，:40–44 给出 formal-s20261006-v3，:33–39 是 job 文件类别，:46–57 是运行记录类别。FORMAL_JUDGEMENT:7 的路径其实是 **sample_manifest.jsonl**，:613 是 **epoch 001**；CL217:145 用它们证明所在目录是合理的，但它们不是 run_end 或 epoch 100 的直接实物证明。

CL185:213 另列 exposure_rank0.jsonl；它不是 CL181 v3:18–22 本次列出的允许读取类别，不能因为同处 R 就顺带读取。本审查没有据此扩大允许名单。结论是：两根目录的覆盖已修正；剩余问题是括注对子路径的描述，而非仍有必需文件落在两根之外。

## 5. 甲-3 专项：每个 expect 参数、来源与顺序

### 5.1 全部参数的一一映射

以下按 a=种子 1（20261006）、b=种子 j（j=2 或 3；20261007/20261008）写出两对调用。调换角色时应一并调换输入、期望来源、T1_B1 与 seed 标识。本次只静态检查，不运行包装器。

- `L182`：CL182 交付的 SHA256SUMS_CL182.txt。
- `LS`：CL183 的 SHA256SUMS_CL183_STAGE.txt。
- `P1(name)`：L182 中该种子 1 产物的**实际 241 绝对路径条目**，不是这里猜造的路径。
- `PB7`、`PT3(1,j)`：本次 CL183 正式产物的唯一条目名；必须区分种子对和目录。选用正式输出绝对路径即可使两个同名 T3 文件互不冲突。
- `A_j/W_j/S_j/Q_j/B_j`：下表 §5.2 经核实的既有来源规格。

| 包装器与参数 | (1,2) / (1,3) 的来源规格 | 生成/读取时点 |
|---|---|---|
| CL168 `--expect-actions-a` | `list::<L182>::<P1(actions.csv)>` | CL182 交付；CL183 §1 读取 |
| CL168 `--expect-windows-a` | `list::<L182>::<P1(windows.csv)>` | 同上；是打分 windows，不是窗口量表 |
| CL168 `--expect-actions-b` | `A_2` / `A_3`（json::） | 既有 CL169 来源记录 |
| CL168 `--expect-windows-b` | `W_2` / `W_3`（list::） | 既有 CL151/CL167 清单 |
| CL176 `--expect-store-a` | `list::<L182>::<P1(store_s1.npz)>` | CL182 交付；CL183 §4 读取 |
| CL176 `--expect-store-b` | `S_2` / `S_3`（list::） | 既有 store 旁注 SHA 文件 |
| CL176 `--expect-windows-a` | `list::<L182>::<P1(window_quantities.csv)>` | 是描述量表，不能误传 scoring/windows.csv |
| CL176 `--expect-windows-b` | `Q_2` / `Q_3`（list::） | 既有 CL152/CL167 窗口量表 |
| CL176 `--expect-b7-a` | `list::<LS>::<PB7>` | CL183 §3 验重通过后，§4 前 |
| CL176 `--expect-b7-b` | `B_2` / `B_3`（list::） | 既有 CL172 r1 条目 |
| CL176 `--expect-cl168-t3` | `list::<LS>::<PT3(1,2)>` / `list::<LS>::<PT3(1,3)>` | CL183 §1 产出并记清单，§4 前 |

AST 静态解析确认 CL168 有 4 个、CL176 有 7 个 expect 参数；两对调用各覆盖这 11 个。代码证据：`wrap_cl168.py`:111–114、127–129；`wrap_cl176.py`:160–171、186–187。`resolve_expected` 的格式分别在 :60–79、:91–109。

**T4 与 T1_B1 不属于这 11 个参数。** `wrap_cl176.py`:166–167 接收 `--cl168-t4`、`--t1b1-a/b` 普通路径；124–145 直接读 CSV 并记录 SHA；没有 `--expect-cl168-t4`、`--expect-t1b1-*`。WRAPPER_BINDING:3 节末尾也明确对账目标来源不按清单核对。把 T4 先列入 LS 本身没有问题；如要执行 CL183:10 对 T4 的清单核验承诺，需在调用前自行读 LS、核实际文件，再传路径。不可把 `list::...` 当成 `--cl168-t4` 的文件路径，也不可增加不存在的参数。

### 5.2 种子 2、3 的实际条目：10/10 恰好一次

来源规则与 `cl189_real_tests.py`:37–55、88–95 一致。下表所列清单均为 T5 内留存文件；执行时可复制清单及相应 JSON 到 CL183 新写域，规格中的清单/JSON 路径换成部署后的实际位置，**entry 字符串不随之改写**。

| 代号 | 格式 / 清单文件 | 精确 entry（JSON 时另给字段） | 清单行号 / 命中数 |
|---|---|---|---|
| A_2 | `json::<J>::seed_values.registered.actions::<CL169清单>::<entry>` | J 与 entry 均为 `cl169_seed3_posthoc_replication/results/t1/cl155_wrap.json` | SHA256SUMS_CL169.txt:80 / 1 |
| A_3 | 同上 | `cl169_seed3_posthoc_replication/results/s3/cl155_A.wrap.json` | SHA256SUMS_CL169.txt:24 / 1 |
| W_2 | `list::<CL151清单>::<entry>` | `cl151_seed2_dev_scoring/results/windows.csv` | SHA256SUMS_CL151.txt:9 / 1 |
| W_3 | `list::<CL167清单>::<entry>` | `cl167_seed3_scoring_and_descriptives/results/scoring/out/windows.csv` | SHA256SUMS_CL167.txt:27 / 1 |
| S_2 | `list::<store_s2.sha256>::<entry>` | `/home/thsxw/cl131/cl169_posthoc_s3/store/store_s2.npz` | results/store/store_s2.sha256:1 / 1 |
| S_3 | `list::<store_s3.sha256>::<entry>` | `/home/thsxw/cl131/cl169_posthoc_s3/store/store_s3.npz` | results/store/store_s3.sha256:1 / 1 |
| Q_2 | `list::<CL152清单>::<entry>` | `results/out/window_quantities.csv` | SHA256SUMS_CL152.txt:18 / 1 |
| Q_3 | `list::<CL167清单>::<entry>` | `cl167_seed3_scoring_and_descriptives/results/out/window_quantities.csv` | SHA256SUMS_CL167.txt:23 / 1 |
| B_2 | `list::<CL172清单>::<entry>` | `cl172_additivity_and_cheap_estimators/results/s2_r1/PER_WINDOW_B7_s2.csv` | SHA256SUMS_CL172.txt:18 / 1 |
| B_3 | `list::<CL172清单>::<entry>` | `cl172_additivity_and_cheap_estimators/results/s3_r1/PER_WINDOW_B7_s3.csv` | SHA256SUMS_CL172.txt:28 / 1 |

两份 A 来源 JSON 的整文件 SHA 与 CL169 清单一致：`b5241cf952b0fb4cdd1c5355781e407bb9423275b528335c7f3844dad196ef8b`、`cf476c172d224f827949688900eaf9a53b7655963fda4e971d03ec0ae9a99b88`。各自字段值为 `c7aebaa936e33dbaf972a3464220352baceb02d7ecba6b30000a2729304c67be`、`1852e47580318d25d4886879ba3924db2561a88bc8cee4760cde2357ef559884`。本次核的是来源记录，不是读取远端 actions 大表重算 SHA。

**唯一命中的实现细节不能误述：** 两包装器 `read_sha_list` 分别在 :55、:86 检查的是 `len(set(hits)) != 1`，不是 `len(hits) != 1`；相同 SHA 的重复条目会被接受。CL217:184 / REVIEW_CL217:9 所说“必须恰好命中一次，否则停”比实际代码更严格。本次独立按出现次数核对，既有上述 10 项确为一次；CL182:50 明确要求每个绝对路径条目一次，能够由写清单步骤满足，不能拿“包装器返回成功”代替这个检查。CL183 STAGE 也应在写入/调用前核次数，见乙-2 的建议，不要求改动冻结包装器。

### 5.3 未来来源的可行性及清单先后

1. CL182:50 要求五个实际 241 绝对路径条目；CL183:10 读取其中 actions/windows/store/window_quantities 四项，集合完全覆盖，并明确每个 entry 仅一行。没有把 T1_B1 冒充为 expect 输入，也不需要从 CL182 读取 B7/T3。
2. CL183 §1（:18–20）先用 L182 和既有种子来源完成两对 CL168；依 :10 **各节完成后先写 STAGE**，此时记两对各自的 T3、T4，条目必须带实际路径以区别同名文件。
3. CL183 §3（:26–28）用 store+window_quantities 跑两次 CL172，按其既定验重要求通过后，将选定正式副本的 PER_WINDOW_B7_s1.csv 记入 STAGE。另一次验重副本无需给同一 entry 再追加一行；若也列清单，用它自身不同路径。
4. §4（:30–32）才读两对 T3 与种子 1 B7。§1/§3 的每节完成后先写清单与通常的章节顺序共同给出前置条件，**没有“先读清单后产出”的问题**。T4 的附加核验按乙-2 明确即可。

因此可以构造所有 future `list::` 来源，不存在必然撞名或缺来源的结构问题。但产物尚未在本次审查中生成/读取：未来清单是否真的按要求写好、每个 SHA/entry 是否真实唯一，必须在执行时验证，属于丙，不能写成“已核 1 次”。

## 6. 问题三：新矛盾及需替换文字

### 甲类

本次未确认新的甲类问题。旧版 runtime 排除与 B6 过早运行的主要阻断已修正，所有真实 expect 参数都有来源。以下问题均可通过派发文字明确既有路径或调用前操作解决，不需要改变算法、数据定义或冻结包装源码。

### 乙-1：CL181 对 job payload / stderr 子路径的括注不准确

证据：CL181:18 与 :20；FORMAL_JUDGEMENT:517、1370、1398。第 20 行一般性允许 job payload、两个大目录也覆盖实际位置，因此不能断言执行必然失败；但第 18 行的限制性括注会把执行者引向不存在于证据中的 job/job_payload.json。CL166 的种子 3 位置确实在 job/（REPORT_CL166:23），不能把它搬作种子 1 的实际位置。

原文（CL181:18 的部署目录括注）：

> （运行配置、`job/` 下的 job payload、`terminal.json`、stderr）

建议替换为：

> （`configs/formal-s20261006-v3.json`；部署目录根层的 `job_payload.json`，用于核对训练源码绑定，不是 `job/job.json`；`job/terminal.json`；`job/stderr.txt` 与 `logs/formal-s20261006-v3.stderr` 的所需尾部）

同时将 :23 原文片段“具体文件名先在该目录内 `ls` 定位”改为“具体文件名仅在上述两个允许目录内 `ls` 定位”。后一处是消除残留单数指代，不扩大读取范围。runtime 部分以及按 lineage 确认 run_id/checkpoint 的规则保留。

### 乙-2：CL183 的表 4 清单承诺与冻结包装接口未区分

证据：CL183:10；`wrap_cl176.py`:160–175 无 T4 expect，124–145 直接读 T4；唯一 entry 的实际代码行为见 §5.2。这是新加入中间清单句子留下的接口歧义，所有真实 expect 参数本身已经接通。若执行者自行在调用前核表 4，流程可执行；现文没有写明由谁核，故不升为必然失败的甲。

原文（CL183:10 中间两句）：

> 种子 1 的 B7 逐窗表，以及 (1,2)、(1,3) 的 CL168 表 3、表 4，由本任务第 1、3 节产出：各节完成后先把产物的 SHA 写入本任务的中间清单 `SHA256SUMS_CL183_STAGE.txt`（只追加，不改），第 4 节以 `list::` 从它读取。

建议替换为：

> (1,2)、(1,3) 的 CL168 表 3、表 4 在第 1 节完成后，种子 1 的 B7 正式逐窗表在第 3 节两次验重通过后，分别先将 SHA 写入 `SHA256SUMS_CL183_STAGE.txt`（只追加，不改）。条目名用各正式产物的实际 241 绝对路径，区分种子对和验重副本；每个条目名只写一行，调用前按出现次数核为恰好一次，不以包装器的去重检查代替。第 4 节的 `--expect-b7-a`（种子 1 放在 a 角色时）与 `--expect-cl168-t3` 以 `list::` 读取相应条目；CL168 表 4 没有 `--expect-cl168-t4` 参数，调用前另从本清单取期望 SHA 并核对表 4 文件，再将普通文件路径传给 `--cl168-t4`。不修改 CL189 冻结包装脚本。

L182 来源及“种子 2、3 来源照 CL189”前后两句保留。建议没有新增实验或真值读取，只使已经承诺的 SHA 核对可按现接口实施。

### 乙-3：B6“记一条”的粒度未说明两次实际读取

证据：CL182:34“记一条”、:39 两次完整 run；`cl178_b6.py`:278 每次构造 TruthReader，282 每次遍历全部 records，306 关闭；CL178 模板:66–70 两次独立命令。preflight :232–256 不调用 TruthReader。故正常路径 B6 是 **2 次读取，每次 33,678 条**，不是总共只读一次。

CL182:17 的“每一次真值读取都单独记一条”位于 §1，:22 是 store 单独读取规则；:34 没有说 B6 一条是否汇总两次。这可以解释为分节的记录策略，**不把它武断认定为全局逻辑矛盾或数值错误**。REPORT_CL178:76 也只称一个编号的访问记录，而 :83 明确每颗种子两次 run；不能从记录条数倒推实际只读一次。本项是旧措辞保留的歧义，CL217 乙-3 的替换修正了对象与用途，未明确次数。

原文（CL182:34 片段）：

> B6 的真值访问（ego 与非 ego 共 33,678 条记录，代码解锁用途 `scoring`）记一条（种子 1，记录用途 B6）。

建议替换为：

> B6 的 preflight 不读真值；第 4 节预先规定的两次 `run` 各读取 ego 与非 ego 共 33,678 条记录（代码解锁用途 `scoring`）。两次读取各单独记录一条，写明种子 1、记录用途 B6 及 run1/run2，不合并，也不表述为只读一次。

这仅统一访问记录粒度，不增加 run、不改变两次确定性验重，也不改变“不重跑”条款。若审查方本来要沿用一条汇总的格式，则至少应将“一条”明确为“汇总两次 run、分别列两次访问”，而不能留成一次访问的表述。

### 其余冲突核对

| 核对点 | 结论与证据 |
|---|---|
| 执行先后 | CL181:44 门结论后停等；CL182:7 交付+门通过+审查前提；CL183:14 在 CL182 交付并审查后启动，阶段边界一致。CL182:38 的等待与 CL183:10 的中间清单顺序均可执行。 |
| 写域 | CL182 在 formal_s20261006 新子目录，CL183 在独立 cl183_seed1 新根；读 L182/旧种子文件不等于写旧目录。CL183 的 staging、out、STAGE 都可置于其允许根内。未来复制来源清单/JSON 时应写自己的新目录。没有因本次修改要求回写 CL182 或旧 slices。 |
| 真值访问 | CL182 §1/§2/§3 原有读取仍按各自程序；preflight 并行不会多读真值。B6 两次读取的记录歧义见乙-3。CL183:44 禁读真值，与其使用已交付表及 store 相容；静态检查没有因本次修改新增解锁步骤。 |
| “不重跑” | CL182:39 明确两次 B6 为预定确定性核验，:46 禁结果后重跑，不矛盾。CL183 新增的两次 CL172 验重是 CL172 原验收要求，CL183 没有与之相反的 blanket 禁令。 |
| 选卡与等待 | preflight 需模型/GPU（cl178_b6.py:238、227–229），可与 CPU §1 并行但仍受 CL182:40 的共卡规则；两次 run 也受该规则。派发已明确等待 30 分钟/12 小时，旧 launch 模板“立即退出”不能覆盖新版规则。没有授权中止训练或 OOM 后继续。 |
| m、Δ、角色 | CL183:11 的固定 m、:36 的 Δ 定义、:12 的角色标记都未被本次改动；:32 的 T1_B1 改动与源码一致，不导致重新选择目标。未评价研究设计。 |

### 丙类：仅凭本机不能确认

- **丙-1（未来运行/产物）**：最终 epoch 100、run_end、lineage 连续性及 SHA、CL182 和 CL183 清单的实际 entry/内容、所有对账实绩，均未在本次生成或远端读取。证据：CL185:212–218；第 8 次 FORMAL_JUDGEMENT:3 为 RUNNING、:1378 terminal absent。不得把预期路径写成存在证明。
- **丙-2（服务器时点状态）**：241 新根是否仍不存在、未来显存/运行耗时、远端 CL189 副本及 CL217 丙-5 所说旧回放基准文件的完整性，本次不连接服务器，未补核。新版已有开工时核对/选卡/等待/停止约束；没有证据表明这些条件现已满足。
- CL217 丙-4 的 code→runtime 符号链接是否存在仍未确认，但新版已直接允许 runtime，不再需要靠该链接才能读到相应记录。上述不确定性不据猜测升级为甲。

## 7. 问题四：审查方有无漏改

**按 CL217 §5 的 3 甲+6 乙建议逐条检查，没有一项被审查方遗漏套用。** REVIEW_CL217:5–11 的采纳范围均能在新版找到；CL182 还按 reviewer 第 10 行补齐了 windows/window_quantities，优于 CL217:197 原建议只列三项的不足。

“采纳替换”不等于每处已经足够精确：CL181 的错误 job 子路径直接来自 CL217:155 建议；CL183 表 4 的 `list::` 概括来自 CL217:205；B6 的单条记录写法来自 CL217:222。这三处属于被采纳建议自身仍需澄清，见本报告乙-1～乙-3。CL217:184/REVIEW:9 对包装器唯一命中的实现描述也不精确，详见 §5.2；不能据其宣称未来清单必然没有重复行。

CL217:35 关于已接受的训练宿主差异披露，不在本次三份评估派发的九项修改清单内；:243–250 的丙项也不是已证实漏改的甲/乙错误。新版本没有义务把尚不能确认的服务器状态改写为已确认。本报告未扩展到训练设计或其他测试。

核对脚本运行结果：brief+15 指定输入 SHA 全通过；三组差异白名单通过；实际 expect 参数 4+7；既有来源 10/10 精确一次，两个来源 JSON SHA 通过；列明的 243 已知/预期路径全部位于 C 或 R。未运行受审脚本，也未读取未来产物来冒充完成证据。

## 附录 A：全部改动行（零上下文 unified diff）

下列 diff 保留全部新增、删除行；未列出的行按原始换行逐字节一致。三个版本均另插入第 2–3 行（空行与版本说明）。

```diff
--- cl181_seed1_labelfree_and_gate/PROMPT_CL181_seed1_labelfree_and_gate_v2.md
+++ cl181_seed1_labelfree_and_gate/PROMPT_CL181_seed1_labelfree_and_gate_v3.md
@@ -1 +1,3 @@
-# CL181（v2）：种子 1 最终 checkpoint 的正式运行（不含标签的部分）与最低可用性门
+# CL181（v3）：种子 1 最终 checkpoint 的正式运行（不含标签的部分）与最低可用性门
+
+v3（2026-11-15 21:10）：按 CL217 复查（REPORT_CL217.md（84d64d74bee5a607a8115bdcf078a3ea83f3cae1448018a58de60b1fb7ed08dc））甲-1 改正 243 的读取范围。v2 只允许读部署目录 `code/task_CL107_formal_v3/`，但 lineage、运行记录与 epoch 100 checkpoint 在运行写域 `runtime/task_CL107_formal_v3/formal-s20261006-v3/` 下；v2 为 e948c352dbc5b86317aac7c3103512558f150ca82a20a53b835f863a923a0f5c。其余不变。
@@ -16 +18 @@
-- 243 上只读：只允许 `ls`、`stat`、`tail`、`sha256sum` 与读取文件内容；`ionice -c2 -n7`、`nice -n 19`。**允许读取的文件只限训练目录 `/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/` 之内的以下几类**（CL185 B12 的更正）：
+- 243 上只读：只允许 `ls`、`stat`、`tail`、`sha256sum` 与读取文件内容；`ionice -c2 -n7`、`nice -n 19`。**允许读取的文件只限以下两个目录之内的以下几类**（CL185 B12 的更正；CL217 甲-1 再更正）：部署目录 `/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/`（运行配置、`job/` 下的 job payload、`terminal.json`、stderr）与运行写域 `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3/formal-s20261006-v3/`（`RUN_LINEAGE.jsonl`；lineage 指明的 `runs/<run_id>/` 下的 `run_end_record.json`、`run_events.jsonl`、`step_log_rank0.jsonl`；lineage 最后一行 `checkpoint_path` 指向的 epoch 100 checkpoint）：
@@ -19 +21 @@
-  3. 运行目录里的 `terminal.json`、`RUN_LINEAGE.jsonl`、`run_events`、`step_log_rank0.jsonl`（只读最后一个 epoch 的部分，用于末 epoch 的 loss 与学习率，同 CL165 §1.4）、stderr 尾部；
+  3. 上述两个目录里的 `terminal.json`、`RUN_LINEAGE.jsonl`、`run_events`、`step_log_rank0.jsonl`（只读最后一个 epoch 的部分，用于末 epoch 的 loss 与学习率，同 CL165 §1.4）、stderr 尾部；
```

```diff
--- cl182_seed1_scoring_store_b6/PROMPT_CL182_seed1_scoring_store_b6_v3.md
+++ cl182_seed1_scoring_store_b6/PROMPT_CL182_seed1_scoring_store_b6_v4.md
@@ -1 +1,3 @@
-# CL182（v3）：种子 1 的 dev 打分、登记的描述量、逐动作存储、事后分析的重复与 B6
+# CL182（v4）：种子 1 的 dev 打分、登记的描述量、逐动作存储、事后分析的重复与 B6
+
+v4（2026-11-15 21:10）按 CL217 复查（REPORT_CL217.md（84d64d74bee5a607a8115bdcf078a3ea83f3cae1448018a58de60b1fb7ed08dc））改了五处：B6 的 `run` 必须等窗口表（甲-2）；SHA 清单须列出留在 241 的产物（甲-3）；对账目标取全精度文件（乙-1）；共卡规则写明含等待条款（乙-2）；B6 真值访问的记录写法（乙-3）。v3 为 1c8481e666cdace49e6f523bf92835ab295e0623e099191e1e71a87a33511c29。
@@ -13 +15 @@
-- 一致性核对的目标换成 CL181 门报告里种子 1 的 S0 数值；
+- 一致性核对的目标换成 CL181 交付的 `GATE_RESULT.json`、`GATE_PER_WINDOW_S0.csv` 中种子 1 的 S0 全精度值（逐窗与日等权均值，容差同 `cl167_consistency.py`）；
@@ -32 +34 @@
-用 `T5\cl178_b6_ego_vs_nonego\cl178_b6.py`（ad152d17…，以 `SHA256SUMS_CL178.txt` 为准）原样跑种子 1；ego 对账目标换成种子 1 的窗口表；非 ego 真值访问记一条（种子 1，用途 B6）。报告另给三颗种子的算术平均（点值）。
+用 `T5\cl178_b6_ego_vs_nonego\cl178_b6.py`（ad152d17…，以 `SHA256SUMS_CL178.txt` 为准）原样跑种子 1；ego 对账目标换成种子 1 的窗口表；B6 的真值访问（ego 与非 ego 共 33,678 条记录，代码解锁用途 `scoring`）记一条（种子 1，记录用途 B6）。报告另给三颗种子的算术平均（点值）。
@@ -36 +38 @@
-- 第 3 节（B6）的前向只依赖 checkpoint、缓存与 dev H5，可以与第 1 节并行，放在另一张卡上；但它的 ego 对账要读第 1 节描述量产生的窗口表（`S0_top1`、`S0_min`），所以**对账与汇总必须等第 1 节的描述量完成后再做**。第 2 节在第 1 节之后。
+- 第 3 节（B6）的 `cl178_b6.py preflight`（不读真值）只依赖 checkpoint、账本、缓存与 dev H5，可以与第 1 节（只用 CPU）并行。`cl178_b6.py run` 在同一进程内依次做前向、真值读取与对账，不能拆开，所以**`run` 必须等第 1 节描述量的 `window_quantities.csv` 写出并核对 SHA 之后才启动**。第 2 节在第 1 节之后。
@@ -38 +40 @@
-- 共卡规则同 CL181。
+- 共卡规则同 CL181 第 3 节（含：两张卡都不满足剩余 ≥ 8 GiB 时每 30 分钟复查、最多 12 小时，仍不满足就停下报告；不终止或挤占任何训练；OOM 即停）。
@@ -48 +50 @@
-`REPORT_CL182.md`（第 1、2、2b、3 节各自的验收数字与表；只给定义、数字与核对结果）、`SHA256SUMS_CL182.txt`。回复里给出报告的完整 SHA-256、打分验收、store 的 SHA 与核对、第 2b 节的包装测试与对账、B6 的对账。
+`REPORT_CL182.md`（第 1、2、2b、3 节各自的验收数字与表；只给定义、数字与核对结果）、`SHA256SUMS_CL182.txt`。清单里另外各列一行留在 241 的 `actions.csv`、`windows.csv`、`window_quantities.csv`、`store_s1.npz` 与 B6 的 `records.csv`，条目名写 241 绝对路径，SHA 在 241 上计算（CL183 以 `list::` 从这份清单读取，每个条目名必须恰好出现一次）。回复里给出报告的完整 SHA-256、打分验收、store 的 SHA 与核对、第 2b 节的包装测试与对账、B6 的对账。
```

```diff
--- cl183_seed1_cross_seed_and_slices/PROMPT_CL183_seed1_cross_seed_and_slices_v3.md
+++ cl183_seed1_cross_seed_and_slices/PROMPT_CL183_seed1_cross_seed_and_slices_v4.md
@@ -1 +1,3 @@
-# CL183（v3）：三颗种子的跨种子分析、种子 1 的 B7/B8、补充说明 6、Δ 与三系统标签表
+# CL183（v4）：三颗种子的跨种子分析、种子 1 的 B7/B8、补充说明 6、Δ 与三系统标签表
+
+v4（2026-11-15 21:10）按 CL217 复查（REPORT_CL217.md（84d64d74bee5a607a8115bdcf078a3ea83f3cae1448018a58de60b1fb7ed08dc））改了四处：种子 1 期望 SHA 的来源（甲-3）；自迁移目标取 `T1_B1.csv`（乙-4）；CL172 运行的输入与验重（乙-5）；241 写域（乙-6）。v3 为 fff262ef661d2021ca3d72c69cf900ecd745fa48936cc48e0ab2b419b84e012f。派发前提改为 CL182 v4。
@@ -8 +10 @@
-- 种子 1 输入的期望 SHA 从 `SHA256SUMS_CL182.txt` 读取；种子 2、3 的来源照 CL189。
+- 种子 1 的 `actions.csv`、`windows.csv`、`store_s1.npz`、`window_quantities.csv` 的期望 SHA 从 `SHA256SUMS_CL182.txt` 以 `list::` 读取（条目名照该清单）。种子 1 的 B7 逐窗表，以及 (1,2)、(1,3) 的 CL168 表 3、表 4，由本任务第 1、3 节产出：各节完成后先把产物的 SHA 写入本任务的中间清单 `SHA256SUMS_CL183_STAGE.txt`（只追加，不改），第 4 节以 `list::` 从它读取。种子 2、3 的来源照 CL189。
@@ -14 +16 @@
-本机只写 `T5\cl183_seed1_cross_seed_and_slices\`；241 上只写新建子目录。只用 CPU。
+本机只写 `T5\cl183_seed1_cross_seed_and_slices\`；241 上只写新建目录 `/home/thsxw/cl131/cl183_seed1/`（开工前不存在）及其子目录，不写入任何已有目录（包括 `cl173_converter/slices/`）。只用 CPU。
@@ -26 +28 @@
-用 CL172 绑定的抽样器（`e4afc1bb…`）与 `cl172_analysis.py`（`60965bf6…`）、`cl172_run.py` 跑种子 1（`store_s1.npz`；直接运行，见第 0 节）。冻结稿乙部通用规定要求 B7/B8 按种子分别报并另报三种子算术平均，这里补齐。歧义的处理沿用 CL172 报告里标为更贴近原文的读法，不重新选。
+用 CL172 绑定的抽样器（`e4afc1bb…`）与 `cl172_analysis.py`（`60965bf6…`）、`cl172_run.py` 跑种子 1（`store_s1.npz` 与 CL182 的 `window_quantities.csv`，`--seed s1`；直接运行，见第 0 节；照 CL172 跑两次，要求逐字节相同）。冻结稿乙部通用规定要求 B7/B8 按种子分别报并另报三种子算术平均，这里补齐。歧义的处理沿用 CL172 报告里标为更贴近原文的读法，不重新选。
@@ -30 +32 @@
-`T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_06.md`（`a4c6ea02658b71235dac9a874181b68ae86903753c13e86f16faae764adaf3d0`，先核对）：用 `cl176_cross.py`（`20dabc5ac06602f08116a4d72be4981822ed92b9020c1e6b46f78057f0abfc0d`）经第 0 节的包装脚本 `wrap_cl176.py` 跑种子对 (1, 2)、(1, 3)。包装脚本替换的取值包括：输入 SHA、两颗种子的标识、四个方向、两个跨种子迁移目标（取第 1 节输出）、两个自迁移目标（各自种子的 H̄，取 CL152 / CL167 / CL182 的窗口表）、"最优替换相同的窗口数"目标（取第 1 节输出）。三对（含 (2, 3)）并列，另报三对平均（点值）。
+`T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_06.md`（`a4c6ea02658b71235dac9a874181b68ae86903753c13e86f16faae764adaf3d0`，先核对）：用 `cl176_cross.py`（`20dabc5ac06602f08116a4d72be4981822ed92b9020c1e6b46f78057f0abfc0d`）经第 0 节的包装脚本 `wrap_cl176.py` 跑种子对 (1, 2)、(1, 3)。包装脚本替换的取值包括：输入 SHA、两颗种子的标识、四个方向、两个跨种子迁移目标（取第 1 节输出）、两个自迁移目标（各自种子的 H̄，取 CL152 / CL167 / CL182 的 `T1_B1.csv`）、"最优替换相同的窗口数"目标（取第 1 节输出）。三对（含 (2, 3)）并列，另报三对平均（点值）。
```

## 附录 B：本次读过的文件及 SHA-256

路径相对 `D:\Codex\2026-10-23\task-5\`。包括仅检索/节选读取的文件；清单为本机文件整文件 SHA，不表示重算服务器大文件。脚本自身单列，报告自身 SHA 在回复中给出以避免自引用。

| 文件 | SHA-256 |
|---|---|
| `cl107_formal_v3/evidence/formal/status_read_08/attempt_01/FORMAL_JUDGEMENT.json` | `64bc023ba1d293199efb508c00abe078c7381a5a2d768d9ff9759e1e909e0d8e` |
| `cl107_formal_v3/evidence/formal/status_read_08/attempt_01/PAYLOAD.json` | `fcbf27a4ddc31adbc27844aba02642f1ac6df950a98a0dbb0b2c12680022f631` |
| `cl151_seed2_dev_scoring/SHA256SUMS_CL151.txt` | `7de39ea0aacd11d557c035e67352aeb94c8d6f6622307129440672546ed0cb85` |
| `cl152_seed2_oracle_descriptives/SHA256SUMS_CL152.txt` | `be84506c1b63b561d4cc96e18843ca77c9a1bf5cf417bec73902ea6ef4918130` |
| `cl166_seed3_usability_gate/PROMPT_CL166_seed3_usability_gate.md` | `82d69c4b6baf7c293d2bba1fcaedeb6eb3cdacd6667ca3d618e3287f3dc0862d` |
| `cl166_seed3_usability_gate/REPORT_CL166.md` | `509871dea324d926bbdc0ed2a06dc5a32dbde05e077f6f9d26ced1e2bd3a03e9` |
| `cl167_seed3_scoring_and_descriptives/SHA256SUMS_CL167.txt` | `9da5163f1b5bb00e2d6722d63805a8778081d413d912a641fffbbe4e3f5c4435` |
| `cl167_seed3_scoring_and_descriptives/cl167_consistency.py` | `1c0b31f3877d2a61c114168f560028f7849dd0c0ec17110b981bf2a6bfb88e48` |
| `cl169_seed3_posthoc_replication/SHA256SUMS_CL169.txt` | `f428b8565e4f2884707a4b0354cb4b34a7b9895e81b51e0b66248bb62ede38be` |
| `cl169_seed3_posthoc_replication/results/s3/cl155_A.wrap.json` | `cf476c172d224f827949688900eaf9a53b7655963fda4e971d03ec0ae9a99b88` |
| `cl169_seed3_posthoc_replication/results/store/store_s2.sha256` | `b914f72ac9c5f320bfeb5854f6a8c5a9794d5c9ba758477864ffd33b8a31fc26` |
| `cl169_seed3_posthoc_replication/results/store/store_s3.sha256` | `3b9115c42c0bcc75dd8b8efa2c27b816f6a257ed0971f9fcdb3113110bfd5a9b` |
| `cl169_seed3_posthoc_replication/results/t1/cl155_wrap.json` | `b5241cf952b0fb4cdd1c5355781e407bb9423275b528335c7f3844dad196ef8b` |
| `cl172_additivity_and_cheap_estimators/PROMPT_CL172_additivity_and_cheap_estimators.md` | `740a6698bc06998cf83b5bdc6231adccff3775f78ccebb8e91500f1aadbbff08` |
| `cl172_additivity_and_cheap_estimators/SHA256SUMS_CL172.txt` | `853342a5fe3c208069753a18e65018f14efa5acc274f642dfa21ec304ebb8c7a` |
| `cl172_additivity_and_cheap_estimators/cl172_run.py` | `33310765ebf7c760e2b43209b7cb0bfe3d36da2ecc7dd99a6413ca333a78c449` |
| `cl172_additivity_and_cheap_estimators/s_launch.template.sh` | `8883d7725dacb47788b40f202631e6f2e6a605f70ae09958469fd21acd0f7613` |
| `cl178_b6_ego_vs_nonego/REPORT_CL178.md` | `4d5ed9573bf6c1bce29da967a948c027e1f1261a7111aca80237b5824125945f` |
| `cl178_b6_ego_vs_nonego/cl178_b6.py` | `ad152d17a84eff6983999817a932c8e1cc4f05a0f99ed749408f31a296bba495` |
| `cl178_b6_ego_vs_nonego/s1_launch.template.sh` | `6b25b960a617f6f36ed643708da79b63a9710643b2835dca8bebe0c4defa83ea` |
| `cl181_seed1_labelfree_and_gate/PROMPT_CL181_seed1_labelfree_and_gate_v2.md` | `e948c352dbc5b86317aac7c3103512558f150ca82a20a53b835f863a923a0f5c` |
| `cl181_seed1_labelfree_and_gate/PROMPT_CL181_seed1_labelfree_and_gate_v3.md` | `5f333d437af3ae42a325941419815db0580e2d51253a14ec0c66444936858075` |
| `cl182_seed1_scoring_store_b6/PROMPT_CL182_seed1_scoring_store_b6_v3.md` | `1c8481e666cdace49e6f523bf92835ab295e0623e099191e1e71a87a33511c29` |
| `cl182_seed1_scoring_store_b6/PROMPT_CL182_seed1_scoring_store_b6_v4.md` | `a97bc4d51403500472a317d5a7ffa22f668fbd6080d0594da6ec240210e0e3be` |
| `cl183_seed1_cross_seed_and_slices/PROMPT_CL183_seed1_cross_seed_and_slices_v3.md` | `fff262ef661d2021ca3d72c69cf900ecd745fa48936cc48e0ab2b419b84e012f` |
| `cl183_seed1_cross_seed_and_slices/PROMPT_CL183_seed1_cross_seed_and_slices_v4.md` | `15a8aae93f2fcfe28c7f88db50ce1bfeaa8890f43a4ca7125559b40ad8c60f96` |
| `cl185_seed1_consistency_review/REPORT_CL185.md` | `35ba171f27bcc0d260d7462eb82436c038d3b98899388aff09224d673ddfe156` |
| `cl189_cross_seed_wrappers/WRAPPER_BINDING.md` | `79d25e9b86debdc840684fbdb815c5e7330567ae12042e14742fa97357545b1d` |
| `cl189_cross_seed_wrappers/cl189_real_tests.py` | `787c33e06f2a4822aa840fdbb6271abe3793d70f295b36b446fcee6466ddb1d5` |
| `cl189_cross_seed_wrappers/wrap_cl168.py` | `2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301` |
| `cl189_cross_seed_wrappers/wrap_cl176.py` | `73866feb3d791da302740d5d19af0adf165c57a78e8d34d688c072a647ce1dbf` |
| `cl217_seed1_dispatch_recheck/REPORT_CL217.md` | `84d64d74bee5a607a8115bdcf078a3ea83f3cae1448018a58de60b1fb7ed08dc` |
| `cl217_seed1_dispatch_recheck/REVIEW_CL217_BY_REVIEWER.md` | `0c817d9c5548c67e17cca9591ac2ec6c30a3492e7e3c7706b15dc6466e13058b` |
| `cl219_seed1_dispatch_codex_review/PROMPT_CL219_seed1_dispatch_codex_review.md` | `d9aabfc605e5136aec5acb26abee78c7d9c3d3ad6b92dd27bd77e0fc78af4c6f` |
| `cl219_seed1_dispatch_codex_review/check_cl219.py`（本次新增核对脚本） | `ce1e69fa3d0f71c0bf9b6cee9b9c78d7694fc0fe3ff12c8b591ed2ab7b18c7df` |
