## 5 CL549 第 5 节要的六项（第 3 版；都只是提议：没有实现、没有运行、没有改 dev33）

取代第 1 版（`e1b35d981c506143b010c3732088fc6dd0bbc5ed08bb880c106ba85a6016a45b`，未交付）：只读复审驳倒了其中的前提 P、C 的登记与续跑、D 与 F 对规格第 503 行的不一致读法（`s12\records\A03_review_*.txt`）。行号指 dev33；未写目录的模块在 `womdr/` 下。

### 先看这四条

1. **D 与 F 必须用同一种读法，分界是第一次读取。** 第 503 行第 1 句（读取之前的失败只是挡住这一次进入）与第 2 句（哪些失败终止整次运行）是两回事；第 2 句里的 wrapper 指 CL168、CL176（第 61、243 行），不是入口的返回码。所以按我的读法：**第一次读取之前**被拒的启动不终止运行，D(b) 之后可以照常启动；**第 1 颗已读之后**被拒，补充说明 04 第 559 行“中途失败即停”与第 503 行“No resumed seed”不许再启动。所以 **D(b) 自己关不上你点名的阻断项**：要三件齐全，D(b)、读取之前的规格修订、另一份续跑启动器。
2. 阻断项里“容量不足”这一类有一条不需要再启动的路：让进程在环境检查处等而不退。它不产生非零返回，也就没有“续跑”。只提，不画草图（你没有要），由你与用户定要不要。
3. D 若被采纳，A 必须在重建之后做；在 dev33 上做的 A 不能沿用。
4. A 要先有三件还不存在的脚本：演练放行构造器、合成真值生成器、事后核对脚本，各按 SHA 另批。

### A 真实无标签输入上的全链演练

**你在第 3 节的读法是对的。** 两次正式规模运行用合成队列：`s12\tests\m_config33.py:15-17` 只把队列配置换上绑定代码的路径；真实账本只被 `s11\tests\m_layout.py:15-22` 读过索引与动作标识，用来定规模。

**做什么。** 用启动器 C 的演练副本，以 `--mode standin` 经生产入口依次起三颗种子与 joint：真实无标签输入，合成真值，一次性运行根，正式环境，一份只绑定该运行根的演练放行（否则放行核对、清单核对、放行记录三步都不走）。

| 项 | 内容 |
|---|---|
| 输入 | 缓存、stage-0、排除表、折、历史与 S0 特征、三颗原账本、CL250 三份对照回执、CL429 表、两波噪声及其闸回执、人群回执、stage-A 标记、补充说明 04 正文、`bound_code` 与两个核目录。只有一部分真实路径在包里（`standin/harness_supp.py:23-61, 275-278`），其余须点名 |
| 配置 | 等于正式配置，只差一张签过的封闭清单：`standin_truth`、运行根及随之必须不同的位置。`chunk`、`budget`、`stages`、`workers` 与正式相同 |
| 演练放行 | 现成的构造器不能用：它把 `formal_root` 整个放进无标签根（`standin/cohort.py:994-997`），与受保护位置重叠即被拒（`release.py:146-148`）；它还要只有合成队列才有的 `noise._root30`（`standin/cohort.py:907`）。无标签根只能是窄目录或证据副本，30 组总根取自真实封条 |
| 真值文件 | `ids`、`valid` (5867,30)、`gt` float64 (5867,30,2)、`has_gt`、三个标注数组，放在独立目录。有效位全为 1；9 个原生排除 `has_gt` 为假、`gt` 为 NaN。于是 C = 5,858、F = 9（上限 58） |
| 受保护位置 | `protected_roots` 写入转换目录与标注文件所在目录。**它不拦打开**（只用于 `release.py:74-84`，T3 另做审计）：运行前由脚本解析配置里每个路径与 `DONE_inputs_shared` 列出的每个文件（`preflight.py:225-226`），有一个落在受保护位置即停 |

**合成真值请你定。** 两种都会走到全部三对的 CL168、CL176（含并列即停）与 N2 的 CL168，与过闸无关。

- **甲（建议）：** 每个有缓存的场景按写定的规则取三颗之一的 S0 Top-1，加写定种子与尺度的噪声。目的是走到依赖过闸的几步（第 11 项、step 1a 的入向、合并读法、S1 站点均值）。代价：产物里的分数是三颗预测之间的差异，是真值之前就存在的预测侧信息。演练只报返回码、状态、类别、计数、字节、峰值与清单重算；任何得分、读法都不打印、不读，产物不出 241。
- **乙：** 常速度外推加噪声（历史不足时的退路先写定）。不含预测侧信息，依赖过闸的几步很可能走不到。

**运行前写定：** 四个返回码 0；三颗 `complete`；普查 5,867、5,858、9；每颗一条 ACCESS 且 `provider = synthetic`、真实提供者计数 0；四个 S1 文件 `complete`；清单重算差异 0；`context` 全长等于缓存的 `n_occ`；没有第 10 项完整性停止。任一不符即停，不重跑。三颗过闸是覆盖条件，不是通过条件：不足三颗时把没走到的步骤报成“未覆盖”。B 的暴露数不为 0 时先裁定再做 A。

**关上：** 没有一条能说全。**在前提 P 下降低：** R5a、R5d、R8、R12、R13b 中与 standin 共用的步骤、R18 中无条件取用的部分；另给 R6 一个真实预测下的全进程峰值。

**盖不住：** 真实提供者、真实标注、评估场景上的原生路径；只在 real 走的 `seed_main.py:105-106, 163-164`、`receipts.py:548`、`release.py:78-83`；真实放行本身；真实提供者改变后的导入搜索路径；由真值选出的分支与其中的字面句；资格不足的场景；演练之后的改动与瞬时失败。

### B 不看真值的并列暴露计数

**设计。** `count_tie_exposure.py`，每颗一个进程，只读三颗原账本：

1. 先核索引与每个分片的摘要，核 `top1` 等于 `probs` 第一个最大值的位置。
2. 对每个换入动作取存下的 Top-1 轨迹 `traj[a][top1[a]]`，(30, 2)。
3. 每颗、每窗报三个对数：**逐字节相同**（你要的数）；**数值相等**（另含只差正负零的）；**暴露**，即数值相等且不等于 S0 的 Top-1。最后一个才是保证会在“它是正的最大值”时并列的一类，A 的闸用它。
4. 逐窗表只写在 241 的新文件，键只有种子与 `superset_index`；标准输出只有每颗合计。不碰真值、标注与噪声账本。
5. 先在四个合成用例上跑通：相同的一对；只差正负零的一对；与 S0 相同的一对；只差一位的一对。脚本按 SHA 另批。

**这样一对在它是正的最大值时，`oracle176` 一定报并列吗？读代码：是。**

| 步 | 代码 | 为什么相等会传下去 |
|---|---|---|
| Top-1 的位置 | `preflight.py:131-132`；`scorer/ego_scorer.py:117` | 预检与打分器都取第一个最大值 |
| ADE | `cl131/scoring.py:74-75, 91`；`scorer/ego_scorer.py:95-98, 107, 118` | 只由这条轨迹、同一真值、同一掩码决定 |
| 落盘 | `scoring.py:33, 112`；`seed_main.py:307` | 同一个 float64 |
| 增益 | `frozen/cl172_analysis.py:165, 170` | `J[0] − J[换入]`，相等仍相等 |
| 并列 | `wrappers.py:329-332, 357-362, 421-422` | 命中不少于 2 个即计，随后停整个 joint，该种子过不过闸都一样 |

这是确定性浮点运算下的推断，没有执行。与 S0 相同的对增益为 0，永远不是正的最大值。

**关上：** 无，只把一种来源在读取之前量出来。**留下：** 不同轨迹恰好同一 ADE（要真值）；暴露的对也未必是最大值。所以计数既不证明会停，也不证明不会停；怎么处置由用户在读取之前定（规格第 61、243 行）。

### C 启动器

一个只用标准库的 Python 文件。正式与演练各一份、各一个永不覆盖的路径 `launch_read_<读取编号>.py`，只差记录的路径与 SHA 两个常量。**没有命令行参数。** 登记与锁的路径是脚本正文里两份共同的常量，在所有运行根之外。

签过的记录写定：用途与模式；配置、放行的路径与摘要（放行摘要只取自这里）；运行根、`task_root`、`TMPDIR`；解释器；包的全部成员与摘要（部署目录里若有 `code.tar` 也列入）；三颗种子全部无标签输入的清单与摘要；原生文件与库版本；搜索路径各目录；环境白名单（含 `PYTHONNOUSERSITE=1`，不得有 `PYTHONOPTIMIZE`）；T3 的路径、摘要与命令行；四个进程的命令行。

首条命令 `nvidia-smi`。启动之前先 `sha256sum -c` 核该文件批准过的摘要，然后：

```
setsid nohup nice -n 19 ionice -c2 -n7 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/cl436_womd_reader/launch/launch_read_<读取编号>.py > /home/thsxw/cl436_womd_reader/launch/<读取编号>.<时刻>.out 2>&1 < /dev/null &
```

四个进程，工作目录是包根，环境只有白名单：

```
PY -B -m womdr.entry --config CFG --mode MODE --root RUN --release REL --release-sha REL_SHA seed 20261006
PY -B -m womdr.entry --config CFG --mode MODE --root RUN --release REL --release-sha REL_SHA seed 20261007
PY -B -m womdr.entry --config CFG --mode MODE --root RUN --release REL --release-sha REL_SHA seed 20261008
PY -B -m womdr.entry --config CFG --mode MODE --root RUN joint
```

| 步 | 做什么 | 不成立时 |
|---|---|---|
| 1 | 登记追加一行“被调用”并 fsync，早于任何检查 | 退出（此前的失败最多留下 `.out`） |
| 2 | 取独占锁。real 模式时：登记里已有这次评估的任何一次 real “将启动”，不论读取编号与运行根，一律拒绝 | 记录并退出 |
| 3 | 按记录逐项核摘要；搜索路径由一个与子进程同命令行旗标、同目录、同环境的探测进程给出；预算在这台机器上永远满足不了的也在此拒绝 | 记录并退出 |
| 4 | 在同一环境与目录里跑 T3 | 记录并退出 |
| 5 | 先等容量够，**再**独占新建运行根并核其为空 | 记录并退出 |
| 6 | 每个进程之前重核第 3 步与容量。运行根只许有：前几颗 `complete` 的状态、同一放行的记录、前几颗各一条 ACCESS、前几颗清单里的文件与三个共享文件。不许有 `STOP.json` 或后面种子的任何文件 | 容量不足就等并记录；其它即停 |
| 7 | 起进程之前先追加并 fsync “将启动：模式、读取编号、种子、运行根”，之后追加进程号。子进程继承锁，另成会话，输入为空，输出写到运行根之外的新文件。不设时限与地址空间上限 | — |
| 8 | 记返回码或终止信号、类别、该种子的状态与 ACCESS 条数、峰值常驻内存。成功须同时成立：返回码 0；`complete`；种子清单或 joint 清单重算差异 0；种子恰有一条 ACCESS | **第一个不成立即停：不起下一个，不重试** |
| 9 | 报 S1 状态；报 `joint/INTEGRITY.json` 的 `integrity_stop` 与 `original_implicated` | 有任何一项即报“完成但挂起”，不报成功 |

**须你与用户定的两处：**

- 启动前对真值源与标注文件只做存在与读权限检查（R5b）：按规格第 43、49、503 行的字面，这已是访问记录之前对受保护路径的查找。**未裁定之前不做。**
- 容量等待没有上限。第 1 颗已读之后谁有权结束等待，要先写下来。

**不续跑。** 起过进程之后的任何继续都要另一份单独审的续跑启动器、新签的记录与裁定，并须与被拒那次的配置、模式、代码、放行逐项相同。只换一份记录做不到：运行根已经存在。

**关上（只管经它的启动）：** R5c、R20、R24、R28 的“无声”一面。**降低：** R1–R4、R9、R10、R13a 中容量与顺序两类、R16、R21–R23。**留下：** 直接调用入口、改登记；第 1 步之前的失败没有记录；核与用之间的时间差；被杀、断电。

### D 窄改动（只是草图）

草图第 2 版：`s12\src\SKETCH_D_dev33_not_applied_r2.diff`（`19f352043a4cc7a87f7893a17a1a4396d97800f66fe07b13ef4888ae294f1c25`）。成员：`seed_main.py`、`writers.py`、`release.py`、`joint_main.py`、`entry.py`；另须改 `standin/harness.py` 的预期（未画）。只核过锚点各一处、改后能解析；没有应用、没有运行。

- **(a)** 第 1 颗在别的种子已有状态或 ACCESS 时拒绝。它只是“新运行根”的一部分：不查残留的放行记录、停止记录与产物。
- **(b)** 第一次写状态开始之前的停止不写状态、不写 `STOP.json`；类别上标准输出，返回码不变。从那次写开始一切照旧（结果不明也算已记）。
- **(c)** 运行根里有非 standin 写下的放行记录时拒绝 standin，**种子与 joint 都拒**，不写任何文件，类别 `standin_in_released_root`。为此放行记录加一个 `mode` 键；没有这个键即拒绝。只对先后启动成立，重叠启动需要锁（R22）。

**(b) 丢掉的记录：** 经 C 的启动只剩返回码、类别、状态（阶段没有：`entry.py:72-73` 不打印）；不经 C 的误启动一条持久记录都没有；而且返回码与类别分不清“没记”与“已消耗”。若用户认为第 503 行要求读取器自己留记录，就得另加一份不消耗种子的尝试记录，那已超出你要的 (b)。

**(b) 不管 joint：** 提前误启动的 joint 仍写下独占的 `STOP.json`，它会吞掉以后真正失败的记录（`writers.py:232-235`），也会让 C 第 6 步停下。

**改变的替身预期：**

| # | 位置 | 改成什么 |
|---|---|---|
| 1 | `standin/harness.py:379-383` | 不再有 `STOP.json`；类别从标准输出取，另查没有状态 |
| 2 | `standin/harness.py:385-389` | 同上；阶段不再可比 |
| 3 | `standin/harness.py:452-455` | 同上 |
| 4 | `standin/harness.py:456` | 换一个第 111 行以后停下的用例 |
| 5 | `s12\tests\t33_check.py:491-499, 540-543` | `order_branch`、`env_branch`、`refusal_entry` 没有状态文件，从运行根表里消失 |
| 6 | `run/RELEASE.json` | 多一个 `mode` 键；现有两处检查只取别的键（`standin/harness_s02.py:484-486`、`standin/harness_supp.py:162-167`） |
| 7 | 第一个停下的是第 1 或第 2 颗的各队列 | `STATUS.json` 里后面几颗不再有 `stopped`。现有检查不比它，须新加一项 |
| 8 | `s12\tests\t33_check.py:243-248`、`t33_expect.py:95-96` | 新检查名与运行根须版本化；对存档 dev29、dev32 的预检要保留旧预期，否则序列停在预检 |

须新增：误启动第 2 颗之后第 1 颗照常完成；带别颗记录时拒绝第 1 颗且不写；(c) 对种子与 joint 各一例；第一次写状态前后各一例被杀。“被拒之后在同一运行根再启动并完成”一例还要先裁定规格第 460 行。测试文件里我没有读全的（边界、计数、参照各脚本）不在这张表的保证之内。

**它碰到的条文（原文由脚本取出）。** 你点名的七处：

规格第 12 行：

> 4. **Preflight and failure.** “真值运行只做一次；中途失败即停，不改代码重跑。” (A:559). Exhaust every label-free check before enabling a real source. An attempted real opening consumes the access.

规格第 43 行：

> 7. **Reader release, before seed 1.** The launch verifies (i) three completed trainings and final epoch-100 checkpoint identities, (ii) the approved, timestamped and pushed scientific freeze and governing specifications, (iii) each signed P/T/U/K/R/V/pseudo-truth/seal pass and resolved R investigations for all three, (iv) launch-time producer pins, all three ten-set seals and signed 30-set root verified to leaf, (v) signed final code/dependency/input/table/feature manifests and prospective freeze, (vi) successful full-entry stand-in, independent recomputation within its stated scope, and integrated production scorer equivalence, and (vii) actual release for this separate read, fresh run state and no prior attempted access for this seed. Record verification before real lookup. Any absent, stale, unsigned required receipt or mismatch blocks startup. A:553–559,564,573–574; Z:11; W:134; X:70; Y:28. A declared missing input during a completed run never waives a pre-read seal.

规格第 49 行：

> 1. Use the released bytes in registered seed order. Durably log seed, time, source identity and purpose before the first real lookup/open, including annotation lookup. On a failed log, stop before opening. Authenticate source bytes during their single scan. Inspect the SDC scoring-frame validity bits in this scan. Keep the anchor transform and scoring coordinates in seed RAM only for the eligible cached survivors identified in step 2. No two-pass reload for eligibility, CV, oracle, tuning, noise, profile or wrapper descriptions.

规格第 503 行：

> A pre-read failure blocks the real entry before any protected lookup. A failed opening, read, unexpected numerical/identity/serialization failure or nonzero wrapper return ends the real run. Close the provider, withhold dependent completion markers, record only safe status/provenance. No resumed seed, code change, second opening or repaired run supplies an interpretation. A usable process can return a failed usability gate; that is a registered result. A mathematical NA, reasoned whole-input absence or inapplicable reading follows its registered dependency rule, without filling zeros. Record attempts and state before lookup, including a failed first opening (A:557–559,574; Z:11; W:83,134).

补充说明 04 第 559 行：

> 6. 真值运行只做一次；中途失败即停，不改代码重跑。

补充说明 04 第 574 行：

> 5. 最终放行读取器（读取器放行）：要求三颗种子都训完、本补充说明已打时间戳、封存与闸的回执齐全并签收、整合打分程序与替身等价。之后每颗种子读一次真值；运行失败即停。

补充 03 第 39 行：

> 7. **重启时先查重**（复核判断 6）。已完成的种子被重复启动时，现在可能先走环境或放行检查，把 complete 改成 stopped。把"本种子已有记录"的判断放到最前面，命中即返回，不改任何已有文件。

我另外查到的：

补充说明 04 第 233 行：

> - 一次读取：诊断只用存下的键与标量，不重读真值，修复后的重跑不进任何判读。

补充说明 04 第 646 行：

> - 不在 WOMD 上做任何调整后重跑：第 13–15 项只算一次。

规格第 41 行：

> 5. Verify integrated reader/provider/aggregation/writer and CL168/176 bindings, final schema and path permissions, expected computation/IO capacity and approved resource budget under W:130 and Z:7–11. Identify real-access record location and fresh task-owned outputs. Verify policy against spills, temporary output and failure serializers. Check reviewed CL307 conditional verdict, the stand-in result including both wrappers and independent step 1a, the shared-matrix prefix and production scorer equivalence. Exercise the integer/ID and numeric invariants on stand-ins only. Resolve any Open disposition required for the actual schema/logic before pinning it.

规格第 445 行：

> | run/RELEASE.json, run/ACCESS_<seed>.jsonl, run/STATUS.json | K/L, signed-manifest digests, run/seed identity, intended source and purpose, time and status; no returned labels | Controller and auditor on 241; commit access entry before lookup; publish only counts/status/hashes |

规格第 456 行：

> | joint/RESULTS.csv, READINGS.json, FORECASTS.csv, SHA256SUMS.txt, DONE; on failure run/STOP.json | G/K/L. Registered aggregates with units, levels, support and counts, statuses and authorized literal text; two forecast lists keyed separately; dependency-cleared failure report. Safe metadata only before release. Never promote failed staging. | Aggregate export/reviewer only after reconciliation (or expressly allowed, flagged incomplete reporting). Fine-grained files and D stay on 241 |

规格第 460 行：

> Use **one pre-freeze invocation of the production entry** with a synthetic provider selected before construction or resolution of any real label, annotation or source locator. A suite of named synthetic cohorts/branch records in that invocation exercises mutually exclusive successful and stopping paths in isolated contexts. A stop ends its synthetic case. Observe its returned state from the harness; do not turn a real stop into a branch that resumes scoring. Do not run the real provider as a test. W:119–128; A:553,594–596,604–608.

规格第 14 行：

> 6. **Stand-in and freeze.** “第 9–15 项的全部代码（含 C-train 的偏差表、N6 与各描述臂、调参与打分，以及第 9、10 项第 1a 步的取数与跨种子查表；F0 特征与折表已有）在不读评估真值的核对上通过，用替身真值把读取真值的那个入口从头到尾干跑一次，然后冻结并取 SHA。” (A:553). The normal entry, including the joint consumer, must pass its end-to-end stand-in before its bytes are frozen.

| 条文 | (a)、(b)、(c) 与它的关系 |
|---|---|
| 12、49 | 不碰：第一次写状态之前没有受保护的打开，ACCESS 的写法不动 |
| 43 | (a) 落实 “fresh run state” 的一部分 |
| 503、559、574、233、646 | **冲突，须先裁定四问：** 第 1 颗已读之后，访问之前的非零返回是否终止整次运行；再启动是否是 “resumed seed”；是否是修复后的重跑、两次之间允许改什么；尝试记在哪里。**我的读法（与 F 相同）：第一次读取之前不受这些限制；第 1 颗已读之后前三问都读成不许** |
| 41、445、456 | (b) 去掉第一次写状态之前的失败在运行根里的两种记录，须与第 503 行一并裁定 |
| 460、14 | 新用例与重建：须在最终字节上重做一次端到端替身 |
| 补充 03 | 不违反：查重仍是第一步，命中原样返回 |
| 补充 02 第 10 项（代码注释所引，我没有读原文） | (b) 收窄“每次失败都有记录” |

**R13-13 的十一项，在有了 (a)、(b)、A、C 之后还多买到什么：**

| # | 项 | 还多买到 | 代价或条件 |
|---|---|---|---|
| 1 | 分开访问前、访问后两种状态 | 第 111 行至 ACCESS 之间的停止可以重来，确定性的也一样 | 需第 3–6 项；再读风险；第 503 行 |
| 2 | 锁与单调状态 | 不经 C 的重叠启动；使 (c) 不受竞争 | 较小 |
| 3 | `access` 状态挪到 ACCESS 落盘之后 | 第 1 项的前提 | 动访问边界 |
| 4 | 放行记录幂等 | 第 1 项的前提 | 较小 |
| 5 | 每次再启动绑定同一配置、模式、代码、放行 | **实质：** (b) 之后被拒的第 1 颗不留任何东西，换了配置再启动查不出。允许再启动就必须有它 | 较小 |
| 6 | 每次尝试各一份停止记录 | 被拒的 joint 不再吞掉以后的失败记录；第 1 项的前提 | 改写出允许表 |
| 7 | 不读的收尾、joint 重来 | R13c、R17 的一部分 | 第 503 行；F |
| 8 | 第一次 ACCESS 之前三颗全检 | **实质：** 按真实放行核第 2、3 颗（例如 30 组总根里各自的摘要：`release.py:234-241`、`noise.py:216-220`）。A 用的是演练放行，C 不做预检 | 也可用一份读取前脚本做，不改读取器 |
| 9 | “没记”与“已消耗”的标志 | (b) 需要它，否则分不清 | 改标准输出 |
| 10 | 各边界被杀再启动的测试 | (b) 本身需要一部分 | 测试时间 |
| 11 | 新代码清单与放行证据 | (a)、(b) 本身需要 | 重建、最终字节上的全套替身与核对、新冻结证据；dev33 的正式规模读数能否沿用须裁定 |

**关上：** R16（就第一次读取之前种子的误启动而言；之后发生的须裁定）；R9 中已有真实放行记录的一段（先后启动时）。**部分：** R13a、R7 的前一段：只去掉代码里的阻挡，续跑还要修订与另一份启动器。**留下：** R13b、R13c、joint 的误启动。

### E 运行根离开共享盘

**三颗种子与 joint 的产物总字节数：等两次正式规模运行写完**，取 `SIZES_dev32_formal.json` 与 `SIZES_dev33_formal.json` 的 `total`，另列各颗、S1 与宿主。现在没有读数。

**现行代码下能否把运行根、`task_root`、`TMPDIR` 都放在 241 的 `/home`：能，条件如下。**

| 条件 | 代码 |
|---|---|
| `task_root` 是绝对路径；运行根与 `TMPDIR` 解析之后都在其内、都在 `/home` 那个设备上（符号链接到 `/mnt/evo` 会恢复 70 GB 留底） | `environment.py:24, 33-40, 79-82` |
| `TMPDIR` 存在且可写（否则回落 `/tmp` 而被拒） | `environment.py:82-87` |
| 每个进程启动时 `/home` 空闲减 `disk_bytes` 不少于 1 GB；每次写出留 1 GB | `environment.py:95`；`writers.py:105-113` |
| **`/mnt/evo` 仍须有 70 GB 空闲**，与运行根放哪无关 | `environment.py:97-98` |
| 放行与两份凭据写的是这个运行根 | `release.py:139, 223-225`；`provider.py:225` |
| 输入留在原处：`formal_root` 只约束 stage-0、排除表与 stage-A 所列文件，分片各受自己目录约束 | `inputs.py:28-32, 64, 94`；`preflight.py:226` |

读取器自己据以行事的硬路径只有 `environment.py:19`（被导入的核模块里另有两处，未见入口走到：`cl298/adapters.py:25`、`cl298/prepare_womd.py:57`，只读代码）。两次正式规模运行的这三个位置已经都在 `/home/thsxw/cl436_womd_reader` 之下；241 上 `/home` 与 `/mnt/evo` 是两个挂载（`s12\records\SSH_s11_r10_wait_formal_cohort.txt`）。

**关上：** 读取之后因 `/mnt/evo` 被写满而失败的写出。**留下：** 启动时的 70 GB 检查（R13a）；输入仍在 `/mnt/evo`；`/home` 自身。

### F joint 在逐字节副本上重来，是否合于规格第 503 行

**我的读法：按现文不合；其中一种情形文字没有明说。**

| 情形 | 读法 | 决定它的行 |
|---|---|---|
| 确定性失败，或修复、改码、调整之后重来 | **明确不许** | 503 第 2、4 句；补充说明 04 第 233、559、646 行；规格 61（CL176 正并列须为 0，CL168 的并列按规则取定、不停）与 243（“failed handoff stops”） |
| 外部终止，同一代码、同一字节 | 没有明文例外；**我取不许** | 503 “ends the real run”；559“只做一次”；646“只算一次”；456 “Never promote failed staging” |

**最强的反方：** 三处中文禁令（233、559、646）都带着“修复”“改代码”“调整”的限定；逐字节相同、因外部被杀而重来的 joint 三者都没有，也不读真值，不是种子，也未必属于第 503 行第 2 句列举的失败。把它叫做 “repaired run” 是我的推断。我不采用，因为文字没有给出例外，而“只算一次”与“终止这次运行”是无条件的。

**代码并不执行这一读法：** joint 在写出 `THRESHOLDS.json` 之前失败，原地再启动就能完成并返回 0（`joint_main.py:168-176, 229`），不需要副本。现在只有 C 的不重试管着它。用户的裁定须同时涵盖原地与副本两种。

**若用户要留例外，须在读取之前修订规格：** 先写明什么证据算外部终止（终止信号及来源；内存不足是否除外）与谁来定；副本除 `run/STATUS.json`、`seed/`、`shared/`（`joint_main.py:45-56, 80, 101-102`）外，一并带上放行记录与三条 ACCESS，按摘要绑到原运行；副本运行根写进签过的记录；同一代码与配置；原运行根与每次尝试都留着。不修订时，现文里唯一可查的退路是第 456 行须明示许可的“带标记的不完整报告”。

**关上：** 无。**留下：** R17。
