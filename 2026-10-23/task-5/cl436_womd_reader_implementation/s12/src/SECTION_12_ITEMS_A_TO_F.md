## 5 CL549 第 5 节要的六项（都只是提议：没有实现、没有运行、没有改 dev33）

行号指 dev33，`womdr/` 省略。各项都写了关上什么、留下什么。几项须由用户定。

### A 真实无标签输入上的全链演练

**你在第 3 节的读法是对的。** 两次正式规模运行用合成队列：`s12\tests\m_config33.py:15-17` 读的是 `S12_T11/cohorts/<name>/config.json`，只替换绑定的代码路径；真实账本只被 `s11\tests\m_layout.py:20-27` 读过索引与动作标识，用来定规模。

**做什么。** 用启动器 C，以 `--mode standin` 经生产入口依次起三颗种子与 joint：真实无标签输入，合成真值，一次性运行根，正式环境，带一份只绑定该运行根的演练放行（否则放行核对、清单核对与放行记录三步都不会走）。

| 输入 | 内容 |
|---|---|
| 缓存、stage-0、排除表、折、历史与 S0 特征、三颗原账本、CL429 表、三波噪声与回执、人群回执、stage-A 标记、补充说明 04 正文 | 与正式配置相同的路径与摘要。代码里只有一部分的真实路径（`standin/harness_supp.py:23-54`），其余须在派发里点名 |
| 真值 | 合成：5,867 个访问前场景。有效位全为 1，所以 C = 5,858、F = 9（上限 58），是名单与各数组最大的情形 |
| 标注 | 合成：从各场景已有的槽位与候选标识里按种子抽取 |
| 受保护位置 | `protected_roots` 写入评估侧转换目录。不给 `locators`，不构造真实提供者 |

**合成真值怎么造，请你定。**

- 甲（建议）：每个场景取三颗种子之一的 S0 Top-1，加运行前写定种子与尺度的噪声。它很可能让三颗过闸，于是两两阶段与 S1 跨种子都走到。代价：产物里的分数是“预测之间的差异”，属于真值之前就看到的预测侧信息。所以演练只报返回码、状态、类别、计数、字节、峰值、清单重算；**任何得分、读法都不打印、不读**，产物不出 241。
- 乙：常速度外推加噪声。不含预测侧信息，但很可能三颗都不过闸，跨种子的几条分支走不到。

**运行前写定的预期：** 四个返回码 0；三颗 `complete`；普查 5,867、5,858、9；每颗一条 ACCESS 且 `provider = synthetic`、真实提供者计数为 0；四个 S1 文件 `complete`；清单重算差异 0；真实 stage-0 的 `context` 全长等于 `n_occ`。不预期过闸的颗数。任何一项不符即停，不重跑。B 若不为 0，先裁定再做 A。

**关上：** R18。**在前提 P 下挡下确定性的错：** R5a、R5d、R8、R12、R13b；另给 R6 一个真实预测下的全进程峰值。

**关不上、盖不住：**

- 真实提供者、真实标注文件、原生路径在评估场景上；`seed_main.py:105-106, 163-164` 与 `receipts.py:548` 三处只在 real 模式走的分支。
- 资格不足的场景（有效位不全）与原生上限；由真值决定的分支，含偶然相等造成的并列、哪几颗过闸。
- 演练之后的任何改动；瞬时失败；不经启动器的启动。

**先决：** 第二波验收、正式配置、启动器各自定稿并按 SHA 审过；另行批准读这些评估侧无标签文件。

### B 不看真值的并列暴露计数

**设计。** `count_tie_exposure.py`，每颗种子一个进程，只读三颗原账本：

1. 先核 `INDEX.json` 与每个分片的摘要。只取 `traj`、`probs`、`top1`、`a_type`。核 `top1` 等于 `probs` 第一个最大值的位置。
2. 对每个换入动作（`a_type = 2`）取它存下的 Top-1 轨迹 `traj[a][top1[a]]`，形状 (30, 2)，按原样字节分组。
3. 每颗、每窗：换入数、有重复的组数、逐字节相同的无序对数、其中与 S0 的 Top-1 也相同的对数、最大重数。另用一列记“数值相等但字节不同”的对数（正负零）。
4. 逐窗表只写在 241 的新文件，键只有种子与 `superset_index`。标准输出只有每颗的合计。不碰真值、标注、噪声账本。
5. 在评估侧运行之前，先在三个合成用例上跑通：一对相同的换入；与 S0 相同的一对；两条只差一位的轨迹。脚本按 SHA 另批。

**问：这样一对在它是正的最大值时，`oracle176` 一定报并列吗？读代码：是。**

| 步 | 代码 | 为什么相等会一直传下去 |
|---|---|---|
| Top-1 的位置 | `preflight.py:129`；`scorer/ego_scorer.py:117` | 预检要求存下的 `top1` 等于第一个最大值，打分器取的也是它 |
| ADE | `cl131/scoring.py` 的 `score_window` 与 `_J`；`ego_scorer.py:95-98, 107, 118` | 只是该条轨迹 30 帧 xy、同一真值、同一掩码的确定函数，与动作序号和模态序号无关 |
| 落盘 | `scoring.py:33, 112`；`seed_main.py:307` | 同一个 float64 原样进 `top1_ade` |
| 增益 | `frozen/cl172_analysis.py:165, 170` | `D = J[0] − J[换入]`，相等仍相等 |
| 并列 | `wrappers.py:329-332, 357-362, 421-422` | `flat == flat.max()` 命中不少于 2 个即计一次，随后停 |

这是在同一进程、同一实现的确定性浮点运算下的推断，没有执行。与 S0 相同的对增益恰为 0，永远不是“正的最大值”。

**关上：** 无。它只把一种来源在读取之前量出来。**留下：** 两条不同的轨迹恰好同一 ADE（要真值才知道）；一对相同的轨迹也未必是最大值，所以计数不为 0 不等于会停，为 0 也不等于不会停。读取之前怎么处置，由用户定（规格第 61、243 行）。

### C 启动器

一个 Python 文件 `launch_read.py`，只用标准库。**没有命令行参数：** 已签记录的路径与 SHA-256 是文件里的两个常量，所以正式与演练是两份只差这两行的脚本，各按 SHA 逐行审。记录里写定：用途与模式、读取编号、配置、放行、运行根、`task_root`、`TMPDIR`、解释器、包成员表、原生文件与库的清单、环境白名单、各进程的命令行。

首条命令 `nvidia-smi`。启动行：

```
setsid nohup nice -n 19 ionice -c2 -n7 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/cl436_womd_reader/launch/launch_read.py > /home/thsxw/cl436_womd_reader/launch/<读取编号>.<时刻>.out 2>&1 < /dev/null &
```

它起的四个进程（工作目录是包根，环境只有记录里的白名单）：

```
PY -B -m womdr.entry --config CFG --mode MODE --root RUN --release REL --release-sha REL_SHA seed 20261006
PY -B -m womdr.entry --config CFG --mode MODE --root RUN --release REL --release-sha REL_SHA seed 20261007
PY -B -m womdr.entry --config CFG --mode MODE --root RUN --release REL --release-sha REL_SHA seed 20261008
PY -B -m womdr.entry --config CFG --mode MODE --root RUN joint
```

| 步 | 做什么 | 不成立时 |
|---|---|---|
| 1 | 在运行根之外的登记里追加一行“被调用”（只增、fsync），早于任何检查 | 写不下即退出 |
| 2 | 取独占锁；登记里同一读取编号不得已经起过进程 | 拒绝，追加一行原因 |
| 3 | 核记录、配置、放行的摘要（放行摘要只取自记录）；模式只取自记录；包内与搜索路径里没有清单外文件；原生清单 | 拒绝并记录 |
| 4 | 运行 T3 第 2 版；real 模式另对各真值源与标注文件只核存在与读权限 | 拒绝并记录 |
| 5 | 独占新建运行根；第 1 颗之前再核一次为空 | 拒绝并记录 |
| 6 | 每个进程之前：重核第 3 步；核运行根里只有前几颗的完成记录与同一放行；按 `environment.py:64-100` 的同一组条件核容量 | 容量不足就等并记录，不调用入口；其它一律停 |
| 7 | 起进程：独立会话，标准输入为空，标准输出与错误写到运行根之外独占新建的文件；不设时限、不设地址空间上限 | — |
| 8 | 等它结束，记返回码、类别、峰值常驻内存。成功须同时成立：返回码 0；状态 `complete` 且产物清单摘要相符（joint 则是 `DONE`）；种子恰有一条 ACCESS | **第一个不成立即停：不起下一个、不重试、不发信号** |
| 9 | 记 S1 的状态。缺失或失败要报告，不因此停（登记 7.4） | 报告 |

每一次被拒的启动都在登记里有一行：时刻、步骤、有界原因。D(b) 若被采纳，被拒种子的记录就靠这一份与标准输出。**续跑不在这份脚本里**：任何再启动都要一份新签的记录和你的裁定。

**关上：** R5c、R20、R24（就无声而言）。**只降低：** R1–R4、R5b、R9、R10、R13a、R16、R21–R23。**留下：** 同一账户直接调用入口或改动登记；核对与使用之间的时间差；被杀、内存不足终止、断电；启动器自己中途死亡（它不会再起下一颗，恢复须裁定）。

### D 窄改动（只是草图）

草图：`s12\src\SKETCH_D_dev33_not_applied.diff`（`deb62f3aa721e23a5e044851e8402276c5e3df91d43ac9ead99a54a0e131fca7`）。两个成员：`womdr/seed_main.py`、`womdr/writers.py`。生成时只核过锚点各一处、改后能解析；没有应用、没有运行。

- **(a)** 第 1 颗在别的种子已有状态或 ACCESS 时拒绝。有了 (b) 之后，提前误启动已经不留记录，所以 (a) 只在运行根被改动或复用时起作用。
- **(b)** 第一次写状态（第 111 行）之前的停止什么都不记：不写状态、不写 `STOP.json`；类别照旧上标准输出，返回码不变。第 111 行起一切照旧。ACCESS 的写法不动。
- **(c)** 运行根里已有非替身模式写的放行记录时拒绝 standin。放行记录现在不记模式（`release.py:250-253`），所以草图给它加一个 `mode` 键并纳入比较；没有这个键的记录一律拒绝。只管种子进程：joint 本来不看模式（R2）。

**改变的替身预期（只有这些是我从代码里找到的）：**

| # | 位置 | 现在的预期 | 改后 |
|---|---|---|---|
| 1 | `standin/harness.py:379-383` `out_of_order_seed_refused_before_access` | `STOP.json` 里类别 `seed_order` | 没有该文件、没有状态；类别改从标准输出取 |
| 2 | `harness.py:385-389` `environment_breach_refused_before_access` | `STOP.json` 里类别与阶段 `environment` | 同上；阶段不上标准输出（`entry.py:72-73`），只能比类别 |
| 3 | `harness.py:452-455` `entry_real_without_release_rc4_release_stage` | `STOP.json` 里 `release_refused`、阶段 `release` | 同上 |
| 4 | `harness.py:456` `stop_record_bounded_labels_only` | 取上一条的 `STOP.json` 的键 | 须换一个第 111 行以后停下的用例来取 |
| 5 | `s12\tests\t33_check.py` 的 `run_roots` 比较（按 `run/STATUS.json` 找运行根） | 存档里有 `order_branch`、`env_branch`、`refusal_entry` 三个运行根 | 三个都不再有状态文件，从表里消失 |
| 6 | `run/RELEASE.json` | 无 `mode` 键 | 多一个键。读它的两处检查（`harness_s02.py:484-486`、`harness_supp.py:162-167`）只取别的键 |

不变：第 111 行以后停下的各用例（`harness.py:641-652`）、四类返回码、`attempt_consumed` 三例（`harness.py:368-378`）。须新增的用例：误启动第 2 颗之后第 1 颗照常完成；带着别颗记录的运行根拒绝第 1 颗且不写；环境拒绝之后同一运行根再启动并完成；第 111 行以后被杀仍算消耗；真实放行记录在时拒绝 standin。

**它碰到的条文（原文由脚本从各文件取出）：**

规格 v0.3 第 12 行：

> 4. **Preflight and failure.** “真值运行只做一次；中途失败即停，不改代码重跑。” (A:559). Exhaust every label-free check before enabling a real source. An attempted real opening consumes the access.

(b) 不碰“真实打开即消耗”：第 111 行之前没有任何受保护的打开。

规格第 43 行：

> 7. **Reader release, before seed 1.** The launch verifies (i) three completed trainings and final epoch-100 checkpoint identities, (ii) the approved, timestamped and pushed scientific freeze and governing specifications, (iii) each signed P/T/U/K/R/V/pseudo-truth/seal pass and resolved R investigations for all three, (iv) launch-time producer pins, all three ten-set seals and signed 30-set root verified to leaf, (v) signed final code/dependency/input/table/feature manifests and prospective freeze, (vi) successful full-entry stand-in, independent recomputation within its stated scope, and integrated production scorer equivalence, and (vii) actual release for this separate read, fresh run state and no prior attempted access for this seed. Record verification before real lookup. Any absent, stale, unsigned required receipt or mismatch blocks startup. A:553–559,564,573–574; Z:11; W:134; X:70; Y:28. A declared missing input during a completed run never waives a pre-read seal.

(a) 落实其中的 “fresh run state”。(b) 之下“此前没有尝试过访问”仍为真。

规格第 49 行：

> 1. Use the released bytes in registered seed order. Durably log seed, time, source identity and purpose before the first real lookup/open, including annotation lookup. On a failed log, stop before opening. Authenticate source bytes during their single scan. Inspect the SDC scoring-frame validity bits in this scan. Keep the anchor transform and scoring coordinates in seed RAM only for the eligible cached survivors identified in step 2. No two-pass reload for eligibility, CV, oracle, tuning, noise, profile or wrapper descriptions.

ACCESS 先于第一次打开的写法不动；登记的顺序由 (a) 加强。

规格第 503 行：

> A pre-read failure blocks the real entry before any protected lookup. A failed opening, read, unexpected numerical/identity/serialization failure or nonzero wrapper return ends the real run. Close the provider, withhold dependent completion markers, record only safe status/provenance. No resumed seed, code change, second opening or repaired run supplies an interpretation. A usable process can return a failed usability gate; that is a registered result. A mathematical NA, reasoned whole-input absence or inapplicable reading follows its registered dependency rule, without filling zeros. Record attempts and state before lookup, including a failed first opening (A:557–559,574; Z:11; W:83,134).

**冲突在这里，须用户定：** 被拒之后再启动，算不算 “resumed seed”；“Record attempts and state before lookup” 是否要求被拒的启动也记在运行根里（(b) 把这条记录移到了 C 的登记）。“A pre-read failure blocks the real entry” 仍成立：被拒的那一次没有进入读取。

补充说明 04 第 559 行：

> 6. 真值运行只做一次；中途失败即停，不改代码重跑。

补充说明 04 第 574 行：

> 5. 最终放行读取器（读取器放行）：要求三颗种子都训完、本补充说明已打时间戳、封存与闸的回执齐全并签收、整合打分程序与替身等价。之后每颗种子读一次真值；运行失败即停。

同一个问题：第 1 颗已读之后，第 2 颗启动时被拒，算不算“中途失败”。

补充 03 第 7 条（提示文件第 39 行）：

> 7. **重启时先查重**（复核判断 6）。已完成的种子被重复启动时，现在可能先走环境或放行检查，把 complete 改成 stopped。把"本种子已有记录"的判断放到最前面，命中即返回，不改任何已有文件。

不违反：查重仍是第一步，命中仍原样返回（草图里原分支在前）。

**R13-13 的十一项，在有了 (a)、(b)、A、C 之后还多买到什么：**

| # | 项 | 还多买到 | 代价或冲突 |
|---|---|---|---|
| 1 | 分开访问前、访问后两种状态 | 第 111 行以后、ACCESS 之前的瞬时停止可以重来（R13b 的剩余） | 扩大再读风险；第 503 行 |
| 2 | 运行根锁与单调状态 | 不经 C 的重叠启动也挡得住 | 较小 |
| 3 | `access` 状态挪到 ACCESS 落盘之后 | 只在做第 1 项时需要 | 动访问边界 |
| 4 | 第 1 颗的放行记录可幂等 | 只在做第 1 项时需要 | 较小 |
| 5 | 每次重试同一配置、模式、代码、放行 | 配置绑定本身（R3）仍有价值；其余已由 C 核 | 较小 |
| 6 | 每次尝试各一份停止记录 | 几乎没有：(b) 与 C 的登记已覆盖被拒的启动 | 改写出允许表 |
| 7 | 不读的收尾、joint 重来 | R13c、R17 的一部分 | 第 503 行；见 F |
| 8 | 净根与三颗全检先于第一次 ACCESS | 几乎没有：(a)、A、C 已做，差在时间差 | 启动变长 |
| 9 | 区分“可重来”与“已消耗”的返回标志 | 不看运行根也能分辨；C 本来就看 | 改返回约定 |
| 10 | 各边界上被杀再启动的测试 | (b) 本身就需要其中一部分 | 测试时间 |
| 11 | 新代码清单与相关放行证据 | (a)、(b) 本身就需要 | 重建一次 |

所以我只提 (a)、(b)、(c)，不提其余。

**关上：** R13a、R16（须用户先定第 503 行），R9 的一段，R7 的一段。**留下：** R13b、R13c，及一切不经 C 的问题。

### E 运行根离开共享盘

**三颗种子与 joint 的产物总字节数：等两次正式规模运行写完**，取 `SIZES_dev32_formal.json` 与 `SIZES_dev33_formal.json` 的 `total`，另列各颗、S1 与宿主。现在没有读数。

**现行代码下能否把运行根、`task_root`、`TMPDIR` 都放在 241 的 `/home`：能。**

| 条件 | 代码 | 在 `/home` 上 |
|---|---|---|
| `task_root` 是绝对路径，运行根在其内 | `environment.py:79-81` | 成立 |
| `TMPDIR` 在 `task_root` 内且存在 | `environment.py:82-87` | 成立 |
| 写出留底 | `environment.py:33-40, 95`；`writers.py:105-113` | 与 `/mnt/evo` 不同设备时只留 1 GB |
| 输入在别的盘 | `inputs.py:28-32` | 输入只受 `formal_root` 约束，与运行根无关 |
| 包内的硬路径 | `environment.py:19` | 除下一条外没有 |
| **`/mnt/evo` 仍须有 70 GB 空闲** | `environment.py:97-98` | **不随运行根改变**：每个进程启动时都查 |

两次正式规模运行的运行根、`task_root`、`TMPDIR` 已经都在 `/home/thsxw/cl436_womd_reader` 之下；241 上 `/home` 与 `/mnt/evo` 是两个挂载（`s12\records\SSH_s11_r10_wait_formal_cohort.txt`）。

**关上：** 读取之后因 `/mnt/evo` 被别人写满而失败的写出。**留下：** 启动时那道 70 GB 检查（R13a）；读输入仍在 `/mnt/evo`；`/home` 自身被写满。

### F joint 在逐字节副本上重来，是否合于规格第 503 行

**我的读法：按现在的文字，不合。** 决定它的几行：

| 行 | 文字 | 怎么决定 |
|---|---|---|
| 第 503 行第 2 句 | “A failed opening, read, unexpected numerical/identity/serialization failure or nonzero wrapper return ends the real run.” | joint 的失败属于这些即终止这次运行，不是暂停 |
| 第 503 行第 4 句 | “No resumed seed, code change, second opening or repaired run supplies an interpretation.” | 在副本上补出来的 joint 是用来给出判读的修复运行，正是 “repaired run” |
| 第 61、243 行 | “failed handoff stops” | CL168、CL176 交接失败与并列就是停，不留重来 |
| 第 12 行 | “中途失败即停，不改代码重跑。” | 只禁改代码的重跑；单看这一句会宽一些，但第 503 行更具体 |
| 第 11、505 行 | joint 不读真值；事后诊断只用存下的键与标量 | 说明副本重来不会再读真值，但没有授权它给出判读 |

有一种较窄的读法：同一代码、同一字节、只因外部终止而重来，不算 “repaired”。文字没有给这个例外，所以我不采用。**若用户要留这条路，须在读取之前写成规格修订**，并限定：只在外部终止时；逐字节复制 `run/STATUS.json`、`seed/`、`shared/`（joint 只需要这些：`joint_main.py:45-56, 80, 101-102`）；同一代码与配置摘要；原运行根与每次尝试都留着。确定性失败（例如并列）无论如何不能这样恢复。

**关上：** 无。**留下：** R17。
