# 第二批分批交付之一：几何零模型的结果；第二份便条第二节；两句只读回答

写于 2026-12-26 02:37　科研（11）

Tier 1 - 若这里有错，丢的是这几张事后描述表；都只读已存记录，可另出新版重算，旧版留档 [N01]。
Action: none

## 〇 收件、次序与约束

- 经您转来的统筹排期存在 `T5\cl1329_keyan11\ORDER_TONGCHOU_B2_B3_SCHEDULE_20261226.md` [C01]，原话“三件按这个次序做，分批交” [C02]。本件交第 1 件的结果（核心程序的定稿与摘要已在 01:05 写成的那件里报过 [C10][C209][C03]）、第 2 件第二节三项 [C04]、第 3 件两句回答 [C05]。第 4、5 件另批。
- 依据：补充便条 [C06]，第二份便条 [C09]。下面每张表都是事后描述，非登记结果 [C07]。没读真值、标签、标注；没重跑模型推理；DenseTNT 的数只在本机受限文件里，本件一个也不写。

## 一 几何零模型（补充便条第三节第 1 项）

- 241 上跑的核心是 01:05 写成并报过的定稿 `null_core.py`，运行记录打出的摘要 0cdba311… 与报过的相同 [C209][C10][C11]。读记录、调核心、做核对的外壳 `b2_null_run_01.py`（bb38b712… [C12]）是报完之后才定稿的，起跑前没有另报它的摘要；下面第 2 条的两个门限就写在这个外壳里。01:13:11 起跑（#12366）[C13][C202]。
- 做法照便条：每个可替换窗，r 取已存的原生误差，各替换的位移取自流，误差方向在平面上均匀取 72 个角 [C08]，线性、常数、平方三种形状。“全部”是该窗菜单里的全部替换；另算位移最大的一步（maxdisp）和 8 个代表（rep8）。窗数：NDPNet、Wayformer 各 3,247，AutoBot 4,972（它自己的可替换窗）。
- 三颗均值如下（毫米；逐颗的数、窗数和秩相关见附表 `deliv\B2_NULL_PERSEED_TABLE_20261226.md`，f2150ff2… [C70]，由 `null_table_01.py`（44b3b87b… [C71]）从状态输出逐行抄出）：

| 格 | 菜单 | 形状 | 零模型均值 | 实际上界均值 | 比 | 出处 |
|---|---|---|---|---|---|---|
| NDPNet | 全部 | 线性 | 31.535 | 65.743 | 0.4797 | [C20] |
| NDPNet | 全部 | 常数 | 23.741 | 65.743 | 0.3611 | [C21] |
| NDPNet | 全部 | 平方 | 34.588 | 65.743 | 0.5261 | [C22] |
| NDPNet | 位移最大 | 线性 | 15.395 | 43.610 | 0.3530 | [C23] |
| NDPNet | 位移最大 | 常数 | 9.120 | 43.610 | 0.2091 | [C24] |
| NDPNet | 位移最大 | 平方 | 18.050 | 43.610 | 0.4139 | [C25] |
| NDPNet | 8 代表 | 线性 | 30.583 | 64.964 | 0.4708 | [C26] |
| NDPNet | 8 代表 | 常数 | 22.541 | 64.964 | 0.3470 | [C27] |
| NDPNet | 8 代表 | 平方 | 33.714 | 64.964 | 0.5190 | [C28] |
| AutoBot | 全部 | 线性 | 42.437 | 88.489 | 0.4796 | [C29] |
| AutoBot | 全部 | 常数 | 33.296 | 88.489 | 0.3763 | [C30] |
| AutoBot | 全部 | 平方 | 45.167 | 88.489 | 0.5104 | [C31] |
| AutoBot | 位移最大 | 线性 | 22.733 | 62.243 | 0.3652 | [C32] |
| AutoBot | 位移最大 | 常数 | 14.765 | 62.243 | 0.2372 | [C33] |
| AutoBot | 位移最大 | 平方 | 25.235 | 62.243 | 0.4054 | [C34] |
| AutoBot | 8 代表 | 线性 | 41.161 | 87.448 | 0.4707 | [C35] |
| AutoBot | 8 代表 | 常数 | 31.692 | 87.448 | 0.3624 | [C36] |
| AutoBot | 8 代表 | 平方 | 43.968 | 87.448 | 0.5028 | [C37] |
| Wayformer | 全部 | 线性 | 38.088 | 79.693 | 0.4779 | [C38] |
| Wayformer | 全部 | 常数 | 29.427 | 79.693 | 0.3693 | [C39] |
| Wayformer | 全部 | 平方 | 40.083 | 79.693 | 0.5030 | [C40] |
| Wayformer | 位移最大 | 线性 | 18.094 | 53.833 | 0.3361 | [C41] |
| Wayformer | 位移最大 | 常数 | 10.895 | 53.833 | 0.2024 | [C42] |
| Wayformer | 位移最大 | 平方 | 20.219 | 53.833 | 0.3756 | [C43] |
| Wayformer | 8 代表 | 线性 | 36.356 | 78.284 | 0.4644 | [C44] |
| Wayformer | 8 代表 | 常数 | 27.380 | 78.284 | 0.3498 | [C45] |
| Wayformer | 8 代表 | 平方 | 38.407 | 78.284 | 0.4906 | [C46] |

- 比是三颗零模型均值的平均除以三颗实际上界均值的平均。逐窗秩相关（全部菜单、线性形状，06、07、08 三颗）：NDPNet 0.856、0.872、0.854 [C47][C48][C49]；AutoBot 0.915、0.902、0.921 [C50][C51][C52]；Wayformer 0.867、0.867、0.862 [C53][C54][C55]。
- 读法一句：只靠误差幅度与替换位移的几何、误差方向随机，全部菜单上的零模型约为实际上界的 36%–53%（看形状），三格接近；位移最大那一步的比低一些（20%–41%）。
- 核对：
  1. 每块都核了每窗“全部”菜单的实际上界等于记录里的 H，并做三角核对，全部通过：NDPNet、AutoBot 各 8 块，Wayformer 4 块 [C56][C57][C58]。合并也都通过 [C67][C68][C69]。
  2. 三角核对：|r − 替换误差| 不超过替换与原生首选的三十帧平均距离 [C14][C15]；超过 1 mm 就停，超过 0.001 mm 计数 [C16][C17]。九颗的计数都是 0 [C59][C60][C61]。这两个门限是我定运行程序时定的，便条没给。
  3. 紧性：位移不小于 1 mm 的替换里，|r − 替换误差| 与位移之比的最大值 [C18][C19]，九颗在 0.99985 [C62] 到 0.9999987 [C63] 之间：三角上界在个别替换上几乎取到，说明误差和位移是同一单位（便条的该失败例子是米与毫米混用）。
  4. 打开检查：每块打开的文件里没有带真值字样的路径，也没有 CL1156 那份流 [C64][C65][C66]。
- DenseTNT：同一程序走 B 账本，8 块与合并的退出码都是 0 [C72][C73]；每块的 H 核对与三角核对都通过 [C74]，打开检查同上 [C75][C76]。三颗的数和比只写进 241 上的 0600 文件 `null_summary.json`（4,859 字节，261b182b… [C77]），02:33 一次取回本机受限文件夹 `b2_1226\dt_custody\DenseTNT-b2null-r1`，取回的字节摘要与合并打出的相同（#12450）[C78]。我没有打开，数只交主线总表（二）。

## 二 第二份便条第二节

程序 `b2_sec2_01.py`（91014508… [C80]），241 上 01:36:58 起跑，自检 11/11 [C81][C82][C83][C203]；起跑前在本机的替身数据上做过独立重算，全过 [C84]。运行退出码 0 [C85]；打开 37 个文件，带真值字样的路径 0，流路径 0（本节不读流内容）[C86]。重抽表就是登记的那张，20,000 行，摘要等于 NDPNet 记录里的 [C87]。每窗三颗取均值，窗等权。DenseTNT 的各行和含 DenseTNT 的四模型一行只写进受限文件（见第 2 项末）。

### 1. D_A 与 O

- 定义照便条 [C88]：X、Y 是 S、N6 相对校准的逐窗增量，A 是 S 出手的窗；D_A 是全部窗上 1_A·(X − Y) 的均值；O 是 S 不出手的窗上的 −Y，按同一分母平均（A 内记 0），所以 W2 = D_A + O。出手：NDPNet、AutoBot 用记录里的出手标志；Wayformer 没存，照便条用“增量非零”当出手 [C89]。
- 带是登记重抽表上的 95% 配对带，端点向外取 3 位小数。

| 格 | 支持 | 窗数 | D_A [A95] | O [A95] | W2 [A95] | 出处 |
|---|---|---|---|---|---|---|
| NDPNet | 可替换窗 | 3,247 | 0.721 [0.029, 1.402] | 0.187 [−0.049, 0.433] | 0.908 [0.166, 1.638] | [C91] |
| NDPNet | 全部窗 | 5,858 | 0.399 [0.016, 0.777] | 0.104 [−0.028, 0.240] | 0.503 [0.092, 0.909] | [C92] |
| AutoBot | 可替换窗 | 4,972 | 1.344 [−0.717, 3.481] | 0.080 [−0.204, 0.367] | 1.424 [−0.680, 3.614] | [C93] |
| AutoBot | 全部窗 | 5,858 | 1.141 [−0.608, 2.953] | 0.068 [−0.173, 0.311] | 1.209 [−0.574, 3.071] | [C94] |
| Wayformer（增量非零当出手） | 可替换窗 | 3,247 | 2.151 [1.054, 3.267] | 0.457 [0.130, 0.792] | 2.607 [1.496, 3.757] | [C95] |
| Wayformer（增量非零当出手） | 全部窗 | 5,858 | 1.192 [0.585, 1.811] | 0.253 [0.072, 0.438] | 1.445 [0.828, 2.086] | [C96] |

- 与总表原行对得上：AutoBot 全部窗的 D_A 1.141 [−0.608, 2.953]，与便条抄的原行相同 [C90][C94]。
- 核对（每格每颗）：D_A + O 与 W2 的最大差 0.0 mm；S 不出手的窗上 X 非零的窗数 0；出手的窗都在可替换窗里 [C97]。性质的该失败例子（不出手的窗上 X 不为零）由自检构造，能被计数抓到 [C79]。
- 出手窗数（06、07、08）：NDPNet 2,397、698、1,154，可替换 3,247 [C98][C99][C100]；AutoBot 4,230、3,733、3,513，可替换 4,972 [C101][C102][C103]；Wayformer（增量非零）1,015、1,446、965，可替换 3,247 [C104][C105][C106]。
- Wayformer 那两行的含义：出手但增量正好为零的窗会被算进 O 而不是 D_A；W2 不受影响。

### 留出汇总：原生误差的总均值，未查到

- 照排期，只开便条点名的两份：`o11_totals.json`（966fce49… [C107]）和 `difficulty.json`（be286a70… [C108]），用 `heldout_assemble_01.py`（6ada839b… [C109]）只读结构与计数。
- 合不出来的原因：`difficulty.json` 每颗、每种分层都是 15 格共 4,081 窗，另有 736 窗标作 L0 排除，全体 4,817 窗；原生误差的 23 个条目都落在这 4,081 窗里 [C110]，覆盖全体 4,817 窗的条目个数是 0 [C111]。`o11_totals.json` 给三条臂相对原生的总量（4,817 窗、243 天）[C112][C113]，没有原生误差本身。所以照便条报“未查到”，没开别的留出文件。

### 2. 键的结构表与共同键上重算

键 = （换出的对象，换入的对象）。名册与候选取自各格记录里的清单（AutoBot 取自账本的动作身份文件），不读流。

**各模型（自己的可替换窗）**

| 格 | 可替换窗 | 名册位数 | 候选数 中位（p10–p90；最小–最大） | 菜单键数 中位（均值） | 出处 |
|---|---|---|---|---|---|
| NDPNet | 3,247 | 31 | 21（4–69；1–239） | 651（922.8） | [C114][C115][C116] |
| AutoBot | 4,972 | 14 | 26（6–71；1–256） | 364（471.5） | [C117][C118][C119] |
| Wayformer | 3,247 | 31 | 21（4–69；1–239） | 651（922.8） | [C120][C121][C122] |

**两两（共同的 3,247 窗）**

| 对 | 共同键数 中位（均值；最小） | 共同键占各自菜单（均值） | 甲有乙无的键：换出不在乙名册 / 换入不在乙候选 / 两者都不在 | 出处 |
|---|---|---|---|---|
| NDPNet–AutoBot | 294（416.8；14） | NDPNet 每窗 0.452（14/31）；AutoBot 0.521 | NDPNet 有：1,643,220 / 0 / 0；AutoBot 有：0 / 772,786 / 0 | [C123][C124][C125][C126][C127] |
| NDPNet–Wayformer | 651（913.4；0） | 两边 0.923 | 各有 30,678：3,553 / 24,306 / 2,819 | [C128][C129][C130][C131][C212] |
| AutoBot–Wayformer | 294（416.8；14） | AutoBot 0.521；Wayformer 0.452 | AutoBot 有：2 / 772,782 / 18；Wayformer 有：1,643,205 / 13 / 18 | [C132][C133][C134][C135][C196] |

- NDPNet 与 AutoBot：对不上的键全是名册之差（AutoBot 名册 14 位，NDPNet 31 位）和候选之差，两类不交叉。
- NDPNet 与 Wayformer：名册位数与候选数的分布相同，但有 115 窗一个共同键也没有 [C140]，其余窗也有少量对不上（均值占比 0.923）。原因我没查；要查的话，只读两格这 115 窗的对象编号就够，不碰数值，等您定。

**共同键上重算**（两边的最优都限在共同键里取；括号里是全菜单的值）

| 甲 → 乙 | 同赢家占比 | 照搬留下的比例 | 甲 共同键上界占全菜单 | 乙 共同键上界占全菜单 | 出处 |
|---|---|---|---|---|---|
| NDPNet → AutoBot | 0.032（0.012） | 0.095（0.085） | 0.894 | 0.825 | [C136][C137] |
| AutoBot → NDPNet | 0.032（0.012） | −0.144（−0.021） | 0.825 | 0.894 | [C138][C139] |
| NDPNet → Wayformer | 0.035（0.025） | 0.097（0.087） | 0.965 | 0.969 | [C140][C141] |
| Wayformer → NDPNet | 0.035（0.025） | 0.039（0.033） | 0.969 | 0.965 | [C142][C143] |
| AutoBot → Wayformer | 0.044（0.011） | −0.016（−0.009） | 0.823 | 0.871 | [C144][C145] |
| Wayformer → AutoBot | 0.044（0.011） | 0.110（0.084） | 0.871 | 0.823 | [C146][C147] |

- 三模型一行（NDPNet、AutoBot、Wayformer）：共同最优与分开最优之比，共同键上 0.7044，全菜单 0.5819（即总表的 0.582）；各自共同键上界占全菜单：NDPNet 0.861，AutoBot 0.788，Wayformer 0.844；115 窗三家没有共同键，两边都记 0 [C148]。
- 读法一句：限到共同键后，三模型比从 0.582 升到 0.704；两两同赢家占比 0.032–0.044，照搬留下的比例 −0.144 到 0.110，仍然低。
- 性质（分子分母用同一批键）：六对里，取用的键落在共同键外的次数都是 0，甲的赢家在乙上的增益超过乙共同键上界的次数都是 0 [C136][C138][C140][C142][C144][C146]；三模型一行取用的键落在共同键外 0 次，共同最优高于分开最优的窗 0 个 [C148]。该失败的例子（一边仍取全菜单最优）：赢家落在共同键外的窗数分别是 913、1,788、239、238、1,790、1,075，三模型一行 4,158；另注入一个共同键外的赢家，六对都抓到 [C137][C139][C141][C143][C145][C147][C148]。
- 与第四节已交的全菜单数逐位相同（同赢家占比、照搬留下的比例、三模型的共同和、分开和与比）[C149][C150][C151][C152][C153][C154][C155][C156]。
- DenseTNT 的各对、四模型一行：只写进 241 上的 0600 文件 `b2sec2_densetnt.txt`（8,935 字节，e2c0418d… [C157]），02:19:15 一次取回本机受限文件夹 `b2_1226\dt_custody\DenseTNT-b2sec2-r1`，取回的字节摘要与运行打出的相同（#12435）[C158][C159][C208]。我没有打开。

### 3. 各行那次读的流目录和当时打出的摘要

| 总表的行 | 那次运行 | 读的流目录 | 当时打出的摘要 | B 账本上重算 |
|---|---|---|---|---|
| 候选范围表、位移统计（模型响应表 DenseTNT 格） | `resp_dt.py`（3665120b…），12-25 11:44:31，#11531 [C161][C163][C204] | `/home/thsxw/womd_recv_v1/densetnt`，即 CL1156 那份 [C160][C210] | 没打流的摘要；打了程序摘要和账本文件字节数（first30.bin 9,676,711,982）[C161][C162] | 已重做：`resp_dt_b_02.py`（b8d6a51b…），12-25 22:37:47，#12248 [C205]，读 `/home/thsxw/womd_recv_v1/densetnt_b_cl1308` [C164][C166]，打出 B4 收口身份 833462ae… [C165]；已交（第四节交付 r4，d8938887… [C167]） |
| 跨颗搬运用到轨迹的两项（位移搬运、路径搬运） | `deep_02.py`（72d391a8…），12-25 18:09:29，#11954 [C168][C169][C170][C206] | 同上，CL1156 那份（同一个读取函数）[C211][C210] | 只打了程序摘要 [C169] | 已重做：`deep_dt_b_02.py`（dfe7f157…），12-25 20:54:51，#12126 [C207]，读 `densetnt_b_cl1308` [C171][C176]，打出收口文件 c2804f06…、收口身份 833462ae… [C172] 和每颗载荷摘要（06 b03f63cf…、07 c0100788…、08 4a889a44…）[C173][C174][C175]；已交（dbbda8c3… [C177]） |
| DenseTNT 的投影与符号那一行 | 我这边的程序里没有以 DenseTNT 流为输入的投影或符号分析（上次交付已写）[C178] | — | — | 总表这一行是哪次运行填的，未查到：总表我不开 |

## 三 两句只读回答（第 3 件）

1. **Wayformer nuPlan 留出接标签用的评分程序：不在我手里，我也没找到它写成。** 第 13 项（`WF7B_ITEM13_20261222_r2.md`）写明本次批准止于无标签封存 [C180][C181]，标签连接不在本次范围 [C182]。第 3 项“终拟合、参照与套用”绑定的是无标签套用程序 `apply_session_r5.py` [C183][C184]，它的用途是不带标签套用、输出只进阶段私域 [C186][C187]；同项绑定的合成核对 `synth_r2.py` [C185] 是内存合成、模拟保管人、没有真实访问 [C188]，核的是套用这一段，不是接标签评分。接标签的评分程序在本角色的文件夹和这两项绑定的文件里未查到。在谁那里我确认不了：据我的工作记录，7b 留出线的事由「留出线7b」会话处理，它手里有没有，请统筹问那一边。
2. **加“N6 起点逐替换增益”要重做的核对：** N6 在每窗选了哪个替换，是套用程序的输出；套用程序的输出只进阶段私域 [C187]，里面存了哪些字段我没核。至少要重做：(a) 套用程序要存下 N6 每窗的选择和它起点上的各替换，套用程序和它的合成合同核对都跟着重做；(b) 接标签评分程序本身的合成真值链核对；(c) 设计页的性质行“N6 不出手的窗上，N6 起点的各增益逐个等于校准起点的”及其该失败例子 [C189]；(d) 标签连接和新增项都在第 13 项范围之外 [C182]，要负责人另批。用时：评分程序在谁手里没定，我估不出。

## 四 第 4 件里先问的两处（不猜）

1. **改的一项（每外折取内折效用最高的直接修正）：** AutoBot 的记录存了各臂每外折选参数时的效用（结构普查里每颗有 111 行带 chosen 的字段，C(F0) 存 inner_U）[C197][C193]，可以照做；M1 不选参数，没有这个效用，照便条写明。NDPNet 的 seed.json 和 Wayformer 的 REDUCED.bin，结构普查里没有选参字段（按普查输出逐段计数 [C200][C201]）[C197][C198][C199]；DenseTNT 记录的结构表在受限文件里，我没看。首读封存的 journal 里 F_statistics 记录有这一项 [C190][C191][C192]。journal 文件夹按规矩先问再开：**要不要只读开 NDPNet、DenseTNT 两格 journal 的 F_statistics 记录取这一项？** Wayformer 的选参字段存在哪里，第 4 件的程序先打印它的全部键名再报。
2. **第二份便条第三节第 4 项的速度层切点：** 登记的十层由每次拟合各自算切点（九个线性分位切点）[C194]，代码里每个外折排除集各有一套 [C195]。我打算每窗用它所在外折实际用的那一层。**要全体一套切点（同一规则，用全部可替换窗）的话请说。**

## 五 没做的

- 第 4 件（补充便条改的一项与其余六项、第二份便条第三节八项）、第 5 件（设计页第九节第 1 步只读核对）另批。
- NDPNet 与 Wayformer 有 115 窗没有共同键，原因没查（见第二节第 2 项）。

本轮没用工作流和多代理。

```claims
N01 | nocode | 本件的定级
C01 | sha | T5\cl1329_keyan11\ORDER_TONGCHOU_B2_B3_SCHEDULE_20261226.md | a24c503072e867902d9b109e2454dd9bb891fd3fd056a44ff4f3ea36d11ba7df
C02 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_B2_B3_SCHEDULE_20261226.md | 18 | contains "三件按这个次序做，分批交"
C03 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_B2_B3_SCHEDULE_20261226.md | 19 | contains "程序先定稿、记摘要、立刻报我，再跑"
C04 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_B2_B3_SCHEDULE_20261226.md | 20 | contains "留出汇总只取便条点名的两份文件"
C05 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_B2_B3_SCHEDULE_20261226.md | 21 | contains "Wayformer nuPlan 留出接标签用的评分程序在不在你手里"
C06 | sha | T5\cl_mainline_round_20261225_night\NOTE_TO_COORDINATOR_SEC2_AND_BATCH2_SUPP_20261225.md | 470048123279f91fe5fcea023f1cae4c5256fda56c63376ee5f1d12e7c81228d
C07 | line | T5\cl_mainline_round_20261225_night\NOTE_TO_COORDINATOR_SEC2_AND_BATCH2_SUPP_20261225.md | 26 | contains "每张表标“事后描述，非登记结果”"
C08 | line | T5\cl_mainline_round_20261225_night\NOTE_TO_COORDINATOR_SEC2_AND_BATCH2_SUPP_20261225.md | 38 | contains "误差方向在平面上均匀取 72 个角"
C09 | sha | T5\cl_mainline_round_20261226\NOTE_TO_COORDINATOR_SEC4_ANSWERS_AND_BATCH3_20261226.md | 3c907ee31c48e1be703e30cd160fa260a4a60df457928781b62c3bc63edd8043
C10 | sha | T5\cl1329_keyan11\b2_1226\deliv\B2_NULLCORE_LEDGERS_20261226.md | d54ec18fb633051a849455a0a4b17d4a7b804e3e1ddf526244142a875d28c98c
C11 | line | T5\cl1329_keyan11\b2_1226\null_run_01_call01.txt | 19 | contains "null_core 0cdba311b797362a43d70110a53c72cf0468a1aaecf999078e4c6a4380b3ebe6"
C12 | line | T5\cl1329_keyan11\b2_1226\null_run_01_call01.txt | 19 | contains "PROGRAM b2_null_run_01.py bb38b712951fad753421936304b34fb3f62e39134c01ad768475322964b0306c"
C13 | line | T5\cl1329_keyan11\b2_1226\null_run_01_call01.txt | 41 | contains "[ssh_log] #12366 host=10.4.42.241 rc=0"
C14 | line | T5\cl1329_keyan11\b2_1226\b2_null_run_01.py | 97 | contains "g = np.abs(r - E[1:])"
C15 | line | T5\cl1329_keyan11\b2_1226\b2_null_run_01.py | 96 | contains "d0 = NC.dist_to(T, 0)[1:]"
C16 | line | T5\cl1329_keyan11\b2_1226\b2_null_run_01.py | 44 | contains "TRI_TOL = 1e-3"
C17 | line | T5\cl1329_keyan11\b2_1226\b2_null_run_01.py | 45 | contains "TRI_STOP = 1.0"
C18 | line | T5\cl1329_keyan11\b2_1226\b2_null_run_01.py | 101 | contains "tight = float((g[big] / d0[big]).max())"
C19 | line | T5\cl1329_keyan11\b2_1226\b2_null_run_01.py | 100 | contains "big = d0 >= 1.0"
C20 | line | T5\cl1329_keyan11\b2_1226\look_03_call02.txt | 66 | contains "NULL NDPNet mean all linear windows=NA null_mean=31.534932959253524 actual_mean=65.74321283221462 ratio=0.4796682668937225"
C21 | line | T5\cl1329_keyan11\b2_1226\look_03_call02.txt | 67 | contains "NULL NDPNet mean all constant windows=NA null_mean=23.740908252285806 actual_mean=65.74321283221462 ratio=0.3611157293586449"
C22 | line | T5\cl1329_keyan11\b2_1226\look_03_call02.txt | 68 | contains "NULL NDPNet mean all square windows=NA null_mean=34.58818988382523 actual_mean=65.74321283221462 ratio=0.5261104286475756"
C23 | line | T5\cl1329_keyan11\b2_1226\look_03_call02.txt | 69 | contains "NULL NDPNet mean maxdisp linear windows=NA null_mean=15.394789254097368 actual_mean=43.60978460180331 ratio=0.3530122745311789"
C24 | line | T5\cl1329_keyan11\b2_1226\look_03_call02.txt | 70 | contains "NULL NDPNet mean maxdisp constant windows=NA null_mean=9.11952007923342 actual_mean=43.60978460180331 ratio=0.20911637520118173"
C25 | line | T5\cl1329_keyan11\b2_1226\look_03_call02.txt | 71 | contains "NULL NDPNet mean maxdisp square windows=NA null_mean=18.049536886134643 actual_mean=43.60978460180331 ratio=0.4138873202640922"
C26 | line | T5\cl1329_keyan11\b2_1226\look_03_call02.txt | 72 | contains "NULL NDPNet mean rep8 linear windows=NA null_mean=30.58329410904415 actual_mean=64.96404281220255 ratio=0.4707726426056034"
C27 | line | T5\cl1329_keyan11\b2_1226\look_03_call02.txt | 73 | contains "NULL NDPNet mean rep8 constant windows=NA null_mean=22.54148521673908 actual_mean=64.96404281220255 ratio=0.34698402748581697"
C28 | line | T5\cl1329_keyan11\b2_1226\look_03_call02.txt | 74 | contains "NULL NDPNet mean rep8 square windows=NA null_mean=33.71438649812257 actual_mean=64.96404281220255 ratio=0.5189699568972918"
C29 | line | T5\cl1329_keyan11\b2_1226\look_03_call04.txt | 141 | contains "NULL AutoBot mean all linear windows=NA null_mean=42.43740796798525 actual_mean=88.48934953684319 ratio=0.47957644835343854"
C30 | line | T5\cl1329_keyan11\b2_1226\look_03_call04.txt | 142 | contains "NULL AutoBot mean all constant windows=NA null_mean=33.29562662384506 actual_mean=88.48934953684319 ratio=0.3762670513244329"
C31 | line | T5\cl1329_keyan11\b2_1226\look_03_call04.txt | 143 | contains "NULL AutoBot mean all square windows=NA null_mean=45.167237533813534 actual_mean=88.48934953684319 ratio=0.5104256926988464"
C32 | line | T5\cl1329_keyan11\b2_1226\look_03_call04.txt | 144 | contains "NULL AutoBot mean maxdisp linear windows=NA null_mean=22.73250221019183 actual_mean=62.24272050543416 ratio=0.3652234675090583"
C33 | line | T5\cl1329_keyan11\b2_1226\look_03_call04.txt | 145 | contains "NULL AutoBot mean maxdisp constant windows=NA null_mean=14.765083513173911 actual_mean=62.24272050543416 ratio=0.2372178367731345"
C34 | line | T5\cl1329_keyan11\b2_1226\look_03_call04.txt | 146 | contains "NULL AutoBot mean maxdisp square windows=NA null_mean=25.235204035942598 actual_mean=62.24272050543416 ratio=0.40543221490036596"
C35 | line | T5\cl1329_keyan11\b2_1226\look_03_call04.txt | 147 | contains "NULL AutoBot mean rep8 linear windows=NA null_mean=41.16107030197953 actual_mean=87.44798453520657 ratio=0.47069204076862486"
C36 | line | T5\cl1329_keyan11\b2_1226\look_03_call04.txt | 148 | contains "NULL AutoBot mean rep8 constant windows=NA null_mean=31.691989493877074 actual_mean=87.44798453520657 ratio=0.3624096045474653"
C37 | line | T5\cl1329_keyan11\b2_1226\look_03_call04.txt | 149 | contains "NULL AutoBot mean rep8 square windows=NA null_mean=43.96838310282663 actual_mean=87.44798453520657 ratio=0.50279469946074"
C38 | line | T5\cl1329_keyan11\b2_1226\look_03_call07.txt | 200 | contains "NULL Wayformer mean all linear windows=NA null_mean=38.08751018303082 actual_mean=79.69267727937499 ratio=0.47792986110266034"
C39 | line | T5\cl1329_keyan11\b2_1226\look_03_call07.txt | 201 | contains "NULL Wayformer mean all constant windows=NA null_mean=29.427330467974638 actual_mean=79.69267727937499 ratio=0.3692601562978313"
C40 | line | T5\cl1329_keyan11\b2_1226\look_03_call07.txt | 202 | contains "NULL Wayformer mean all square windows=NA null_mean=40.08285364809319 actual_mean=79.69267727937499 ratio=0.5029678386582064"
C41 | line | T5\cl1329_keyan11\b2_1226\look_03_call07.txt | 203 | contains "NULL Wayformer mean maxdisp linear windows=NA null_mean=18.093937436164946 actual_mean=53.83263681206878 ratio=0.33611464174291483"
C42 | line | T5\cl1329_keyan11\b2_1226\look_03_call07.txt | 204 | contains "NULL Wayformer mean maxdisp constant windows=NA null_mean=10.895244707430912 actual_mean=53.83263681206878 ratio=0.20239106520950315"
C43 | line | T5\cl1329_keyan11\b2_1226\look_03_call07.txt | 205 | contains "NULL Wayformer mean maxdisp square windows=NA null_mean=20.21878117948036 actual_mean=53.83263681206878 ratio=0.3755859340508377"
C44 | line | T5\cl1329_keyan11\b2_1226\look_03_call07.txt | 206 | contains "NULL Wayformer mean rep8 linear windows=NA null_mean=36.35640712543779 actual_mean=78.28379662700739 ratio=0.4644180365786586"
C45 | line | T5\cl1329_keyan11\b2_1226\look_03_call07.txt | 207 | contains "NULL Wayformer mean rep8 constant windows=NA null_mean=27.380073514219223 actual_mean=78.28379662700739 ratio=0.3497540320466941"
C46 | line | T5\cl1329_keyan11\b2_1226\look_03_call07.txt | 208 | contains "NULL Wayformer mean rep8 square windows=NA null_mean=38.40729126493322 actual_mean=78.28379662700739 ratio=0.49061610345662465"
C47 | line | T5\cl1329_keyan11\b2_1226\look_03_call02.txt | 36 | contains "spearman=0.8556386126152915"
C48 | line | T5\cl1329_keyan11\b2_1226\look_03_call02.txt | 46 | contains "spearman=0.8719711107169699"
C49 | line | T5\cl1329_keyan11\b2_1226\look_03_call02.txt | 56 | contains "spearman=0.8539705703508735"
C50 | line | T5\cl1329_keyan11\b2_1226\look_03_call04.txt | 111 | contains "spearman=0.9146660636325529"
C51 | line | T5\cl1329_keyan11\b2_1226\look_03_call04.txt | 121 | contains "spearman=0.9020287899134807"
C52 | line | T5\cl1329_keyan11\b2_1226\look_03_call04.txt | 131 | contains "spearman=0.921359536969778"
C53 | line | T5\cl1329_keyan11\b2_1226\look_03_call07.txt | 170 | contains "spearman=0.8671340938423461"
C54 | line | T5\cl1329_keyan11\b2_1226\look_03_call07.txt | 180 | contains "spearman=0.8673588911769838"
C55 | line | T5\cl1329_keyan11\b2_1226\look_03_call07.txt | 190 | contains "spearman=0.8618540530109622"
C56 | output | T5\cl1329_keyan11\b2_1226\look_03_call02.txt | regex ^run_NDPNet_[0-7]\.txt:RUN checks passed: H equal, triangle within 1 mm$ | exactly 8
C57 | output | T5\cl1329_keyan11\b2_1226\look_03_call04.txt | regex ^run_AutoBot_[0-7]\.txt:RUN checks passed: H equal, triangle within 1 mm$ | exactly 8
C58 | output | T5\cl1329_keyan11\b2_1226\look_03_call07.txt | regex ^run_Wayformer_[0-3]\.txt:RUN checks passed: H equal, triangle within 1 mm$ | exactly 4
C59 | output | T5\cl1329_keyan11\b2_1226\look_03_call02.txt | regex ^merge_NDPNet\.txt:TIGHT NDPNet 2026100[678] \S+ r_mean=\S+ tri_over_1e-3=0 tri_excess_max=\S+$ | exactly 3
C60 | output | T5\cl1329_keyan11\b2_1226\look_03_call04.txt | regex ^merge_AutoBot\.txt:TIGHT AutoBot 2026100[678] \S+ r_mean=\S+ tri_over_1e-3=0 tri_excess_max=\S+$ | exactly 3
C61 | output | T5\cl1329_keyan11\b2_1226\look_03_call07.txt | regex ^merge_Wayformer\.txt:TIGHT Wayformer 2026100[678] \S+ r_mean=\S+ tri_over_1e-3=0 tri_excess_max=\S+$ | exactly 3
C62 | line | T5\cl1329_keyan11\b2_1226\look_03_call07.txt | 179 | contains "TIGHT Wayformer 20261006 0.9998537758377193"
C63 | line | T5\cl1329_keyan11\b2_1226\look_03_call02.txt | 45 | contains "TIGHT NDPNet 20261006 0.9999986618254921"
C64 | output | T5\cl1329_keyan11\b2_1226\look_03_call02.txt | regex ^run_NDPNet_[0-7]\.txt:OPEN_CHECK opened=\d+ truth_word_paths=0 cl1156=0$ | exactly 8
C65 | output | T5\cl1329_keyan11\b2_1226\look_03_call04.txt | regex ^run_AutoBot_[0-7]\.txt:OPEN_CHECK opened=\d+ truth_word_paths=0 cl1156=0$ | exactly 8
C66 | output | T5\cl1329_keyan11\b2_1226\look_03_call07.txt | regex ^run_Wayformer_[0-3]\.txt:OPEN_CHECK opened=\d+ truth_word_paths=0 cl1156=0$ | exactly 4
C67 | line | T5\cl1329_keyan11\b2_1226\look_03_call02.txt | 76 | contains "MERGE NDPNet checks passed"
C68 | line | T5\cl1329_keyan11\b2_1226\look_03_call04.txt | 151 | contains "MERGE AutoBot checks passed"
C69 | line | T5\cl1329_keyan11\b2_1226\look_03_call07.txt | 210 | contains "MERGE Wayformer checks passed"
C70 | sha | T5\cl1329_keyan11\b2_1226\deliv\B2_NULL_PERSEED_TABLE_20261226.md | f2150ff2fef35a64fb864a3a6fad5b47ab4a3dcf3c6f69b951bc4c4ebf51f4e9
C71 | sha | T5\cl1329_keyan11\b2_1226\null_table_01.py | 44b3b87b8cd0a2b23680a710fb2ebbfee2d09cadc15e4ec1e389c6af76b736f2
C79 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 8 | contains "SELFTEST PASS X != 0 off A is counted and carried by R"
C72 | output | T5\cl1329_keyan11\b2_1226\look_03_call11.txt | regex ^RC run_DenseTNT_[0-7]\.rc 0$ | exactly 8
C73 | line | T5\cl1329_keyan11\b2_1226\look_03_call11.txt | 3 | contains "RC merge_DenseTNT.rc 0"
C74 | output | T5\cl1329_keyan11\b2_1226\look_03_call11.txt | regex ^run_DenseTNT_[0-7]\.txt:RUN checks passed: H equal, triangle within 1 mm$ | exactly 8
C75 | output | T5\cl1329_keyan11\b2_1226\look_03_call11.txt | regex ^run_DenseTNT_[0-7]\.txt:OPEN_CHECK opened=\d+ truth_word_paths=0 cl1156=0$ | exactly 8
C76 | line | T5\cl1329_keyan11\b2_1226\look_03_call11.txt | 246 | contains "merge_DenseTNT.txt:OPEN_CHECK opened=12 truth_word_paths=0 cl1156=0"
C77 | line | T5\cl1329_keyan11\b2_1226\look_03_call11.txt | 245 | contains "merge_DenseTNT.txt:DT_FILE null_summary.json 4859 261b182bc083b17e8664563ef01608ed561df726cf804021351b08fc681003f3"
C78 | output | T5\cl1329_keyan11\b2_1226\dt_custody\live_null_run01.txt | regex .n.: 12450, .host.: .10\.4\.42\.241., .start.: .2026-12-26T02:33:08.*.accepted.: .261b182bc083b17e8664563ef01608ed561df726cf804021351b08fc681003f3., .bytes.: 4859 | exactly 1
C80 | sha | T5\cl1329_keyan11\b2_1226\b2_sec2_01.py | 91014508b0067aa1f3616b367db0b20c947aeaab8a25c98002dc0655bc3923b4
C81 | line | T5\cl1329_keyan11\b2_1226\sec2_run_02_call01.txt | 10 | contains "PROGRAM b2_sec2_01.py 91014508b0067aa1f3616b367db0b20c947aeaab8a25c98002dc0655bc3923b4"
C82 | line | T5\cl1329_keyan11\b2_1226\sec2_run_02_call01.txt | 11 | contains "SELFTEST 11/11 PASS"
C83 | line | T5\cl1329_keyan11\b2_1226\sec2_run_02_call01.txt | 47 | contains "[ssh_log] #12391 host=10.4.42.241 rc=0"
C84 | line | T5\cl1329_keyan11\b2_1226\test_b2_sec2_01_run03.txt | 34 | contains "ALL PASS"
C85 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 2 | contains "RC 0"
C86 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 116 | contains "OPEN_CHECK opened=37 truth_word_paths=0 stream_paths=0"
C87 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 27 | contains "MATRIX rows=20000 sha256=c4c3ce043e6c2ebabf10fd417507b13d28128461973b08c9fc3f13d3f0cf4f9a equal_to_ndpnet_records=yes"
C88 | line | T5\cl_mainline_round_20261226\NOTE_TO_COORDINATOR_SEC4_ANSWERS_AND_BATCH3_20261226.md | 17 | contains "D_A 是全部窗上 1_A·(X − Y) 的均值；W2 = D_A + O"
C89 | line | T5\cl_mainline_round_20261226\NOTE_TO_COORDINATOR_SEC4_ANSWERS_AND_BATCH3_20261226.md | 19 | contains "Wayformer 没存出手标志，用“增量非零”当出手并注明"
C90 | line | T5\cl_mainline_round_20261226\NOTE_TO_COORDINATOR_SEC4_ANSWERS_AND_BATCH3_20261226.md | 18 | contains "AutoBot WOMD 1.141 [−0.608, 2.953]"
C91 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 39 | contains "DA NDPNet repl n=3247 seeds_used=3 D_A=0.7205499980706106 A95=0.02995652302952395,1.4018693137147118 O=0.18695438022305685 A95=-0.048933558000738134,0.43228822589253973 R=0.0 A95=0.0,0.0 W2=0.9075043782936674 A95=0.1665508518542617,1.637884555153138"
C92 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 40 | contains "DA NDPNet all n=5858 seeds_used=3 D_A=0.39938986748639 A95=0.01660140518612729,0.7765739563646714 O=0.10362595981295077 A95=-0.027058998498858778,0.23932256306012772 R=0.0 A95=0.0,0.0 W2=0.5030158272993407 A95=0.09220855474512991,0.9089536339921386"
C93 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 41 | contains "DA AutoBot repl n=4972 seeds_used=3 D_A=1.3440088630331353 A95=-0.7169926384176162,3.48010186363089 O=0.0799817489721692 A95=-0.20375154227374156,0.3664861591143982 R=0.0 A95=0.0,0.0 W2=1.4239906120053045 A95=-0.6790061828473111,3.6137009045181485"
C94 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 42 | contains "DA AutoBot all n=5858 seeds_used=3 D_A=1.1407326847048054 A95=-0.6070601749538065,2.952007364664264 O=0.06788481664213468 A95=-0.17234260493476988,0.31093681422233904 R=0.0 A95=0.0,0.0 W2=1.20861750134694 A95=-0.5734251959133224,3.0702974815678536"
C95 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 43 | contains "DA Wayformer repl n=3247 seeds_used=3 D_A=2.1505372644272795 A95=1.0548909643345818,3.266516709237851 O=0.45657201604420744 A95=0.13018763984599177,0.7912024383680657 R=0.0 A95=0.0,0.0 W2=2.6071092804714873 A95=1.4965989595428422,3.7566953083885375"
C96 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 44 | contains "DA Wayformer all n=5858 seeds_used=3 D_A=1.1920099859329762 A95=0.5850039095829591,1.8106645523426592 O=0.2530709006649952 A95=0.07202837732755452,0.4376041401528459 R=0.0 A95=0.0,0.0 W2=1.4450808865979718 A95=0.8288016987250116,2.0857666319644794"
C97 | output | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | regex ^DA_CHECK \w+ 2026100[678] gate=yes act_kind=\w+ acts=\d+ repl=\d+ acts_outside_repl=0 offact_X_nonzero=0 identity_max_mm=0\.0$ | exactly 9
C98 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 29 | contains "DA_CHECK NDPNet 20261006 gate=yes act_kind=stored_flag acts=2397 repl=3247"
C99 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 30 | contains "DA_CHECK NDPNet 20261007 gate=yes act_kind=stored_flag acts=698 repl=3247"
C100 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 31 | contains "DA_CHECK NDPNet 20261008 gate=yes act_kind=stored_flag acts=1154 repl=3247"
C101 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 32 | contains "DA_CHECK AutoBot 20261006 gate=yes act_kind=stored_flag acts=4230 repl=4972"
C102 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 33 | contains "DA_CHECK AutoBot 20261007 gate=yes act_kind=stored_flag acts=3733 repl=4972"
C103 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 34 | contains "DA_CHECK AutoBot 20261008 gate=yes act_kind=stored_flag acts=3513 repl=4972"
C104 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 35 | contains "DA_CHECK Wayformer 20261006 gate=yes act_kind=increment_nonzero acts=1015 repl=3247"
C105 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 36 | contains "DA_CHECK Wayformer 20261007 gate=yes act_kind=increment_nonzero acts=1446 repl=3247"
C106 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 37 | contains "DA_CHECK Wayformer 20261008 gate=yes act_kind=increment_nonzero acts=965 repl=3247"
C107 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\o11_totals.json | 966fce49e5e4f708e49a5c6441ff85062c1d24d4253a3973084b5117cca77e91
C108 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\difficulty.json | be286a704b1f18e1a7337bb55afcfea8e9fc3345d62febe6d05ba3bf830de6cc
C109 | sha | T5\cl1329_keyan11\b2_1226\heldout_assemble_01.py | 6ada839bf7b6cf76d058b2a4d88e4458e7adfe52b5d21f21bd9f2ca455b35762
C110 | line | T5\cl1329_keyan11\b2_1226\heldout_assemble_01_run01.txt | 5 | contains "cells=15 cell_windows=4081 L0_excluded=736 unavailable=0 total=4817 J_native_entries=23"
C111 | output | T5\cl1329_keyan11\b2_1226\heldout_assemble_01_run01.txt | regex ^STRAT \w+ 2026100[678] cells=15 cell_windows=4081 L0_excluded=736 unavailable=0 total=4817 J_native_entries=23 .* all_window_entries=0 | exactly 6
C112 | line | T5\cl1329_keyan11\b2_1226\heldout_assemble_01_run01.txt | 14 | contains "C-med-S0:windows=4817,days=243"
C113 | line | T5\cl1329_keyan11\b2_1226\heldout_assemble_01_run01.txt | 13 | contains "average_names C-med - S0,N6 - S0,S - S0"
C114 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 46 | contains "KS_DIST NDPNet own roster_out_objects n=3247 min=31.0 p10=31.0 p50=31.0 p90=31.0 max=31.0"
C115 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 47 | contains "KS_DIST NDPNet own candidates_in_objects n=3247 min=1.0 p10=4.0 p50=21.0 p90=69.0 max=239.0"
C116 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 48 | contains "KS_DIST NDPNet own menu_keys n=3247 min=31.0 p10=124.0 p50=651.0 p90=2139.0 max=7409.0 mean=922.8395441946412"
C117 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 54 | contains "KS_DIST AutoBot own roster_out_objects n=4972 min=14.0 p10=14.0 p50=14.0 p90=14.0 max=14.0"
C118 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 55 | contains "KS_DIST AutoBot own candidates_in_objects n=4972 min=1.0 p10=6.0 p50=26.0 p90=71.0 max=256.0"
C119 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 56 | contains "KS_DIST AutoBot own menu_keys n=4972 min=14.0 p10=84.0 p50=364.0 p90=994.0 max=3584.0 mean=471.50040225261466"
C120 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 62 | contains "KS_DIST Wayformer own roster_out_objects n=3247 min=31.0 p10=31.0 p50=31.0 p90=31.0 max=31.0"
C121 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 63 | contains "KS_DIST Wayformer own candidates_in_objects n=3247 min=1.0 p10=4.0 p50=21.0 p90=69.0 max=239.0"
C122 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 64 | contains "KS_DIST Wayformer own menu_keys n=3247 min=31.0 p10=124.0 p50=651.0 p90=2139.0 max=7409.0 mean=922.8395441946412"
C123 | output | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | regex ^KS_PAIR NDPNet AutoBot windows=3247 A_keys_not_in_B=1643220 out_not_in_B_roster_o.ly=1643220 in_not_in_B_candidates_o.ly=0 both=0 neither=0$ | exactly 1
C124 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 73 | contains "KS_PAIR_DIST NDPNet AutoBot common_keys n=3247 min=14.0 p10=56.0 p50=294.0 p90=966.0 max=3346.0 mean=416.76624576532186"
C125 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 74 | contains "KS_PAIR_DIST NDPNet AutoBot common_share_of_A n=3247 min=0.45161290322580644 p10=0.45161290322580644 p50=0.45161290322580644 p90=0.45161290322580644 max=0.45161290322580644"
C126 | output | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | regex ^KS_PAIR AutoBot NDPNet windows=3247 A_keys_not_in_B=772786 out_not_in_B_roster_o.ly=0 in_not_in_B_candidates_o.ly=772786 both=0 neither=0$ | exactly 1
C127 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 88 | contains "KS_PAIR_DIST AutoBot NDPNet common_share_of_A n=3247 min=0.05555555555555555 p10=0.19047619047619047 p50=0.5526315789473685 p90=0.8023255813953488 max=0.93359375 mean=0.5210342863108461"
C128 | output | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | regex ^KS_PAIR NDPNet Wayformer windows=3247 A_keys_not_in_B=30678 out_not_in_B_roster_o.ly=3553 in_not_in_B_candidates_o.ly=24306 both=2819 neither=0$ | exactly 1
C129 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 80 | contains "KS_PAIR_DIST NDPNet Wayformer common_keys n=3247 min=0.0 p10=81.0 p50=651.0 p90=2139.0 max=7409.0 mean=913.391438250693"
C130 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 81 | contains "mean=0.9231570895392069"
C131 | output | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | regex ^KS_PAIR Wayformer NDPNet windows=3247 A_keys_not_in_B=30678 out_not_in_B_roster_o.ly=3553 in_not_in_B_candidates_o.ly=24306 both=2819 neither=0$ | exactly 1
C132 | output | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | regex ^KS_PAIR AutoBot Wayformer windows=3247 A_keys_not_in_B=772802 out_not_in_B_roster_o.ly=2 in_not_in_B_candidates_o.ly=772782 both=18 neither=0$ | exactly 1
C133 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 94 | contains "KS_PAIR_DIST AutoBot Wayformer common_keys n=3247 min=14.0 p10=56.0 p50=294.0 p90=966.0 max=3346.0 mean=416.76131813982136"
C134 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 95 | contains "mean=0.5210166876483444"
C135 | output | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | regex ^KS_PAIR Wayformer AutoBot windows=3247 A_keys_not_in_B=1643236 out_not_in_B_roster_o.ly=1643205 in_not_in_B_candidates_o.ly=13 both=18 neither=0$ | exactly 1
C136 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 75 | contains "CK_PAIR NDPNet AutoBot windows=3247 K_empty=0 A_no_winner_K=2 both_winners_K=3239 same_winner_K=104 same_share_K=0.03210867551713492 retained_K=0.0953718888519145 HA_K_over_full=0.8941156692552887 HB_K_over_full=0.8245030111056441 used_keys_outside_K=0 winnerA_gain_over_HB_K=0"
C137 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 76 | contains "CK_PAIR_FULL NDPNet AutoBot same_share=0.01201108715737604 retained=0.08536246515381778 mustfail_full_winner_outside_K=913 mustfail_full_winner_gain_over_HB_K=0 mustfail_injected=DETECTED"
C138 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 89 | contains "CK_PAIR AutoBot NDPNet windows=3247 K_empty=0 A_no_winner_K=6 both_winners_K=3239 same_winner_K=104 same_share_K=0.03210867551713492 retained_K=-0.14438417916215676 HA_K_over_full=0.8245030111056441 HB_K_over_full=0.8941156692552887 used_keys_outside_K=0 winnerA_gain_over_HB_K=0"
C139 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 90 | contains "CK_PAIR_FULL AutoBot NDPNet same_share=0.01201108715737604 retained=-0.02135952499915484 mustfail_full_winner_outside_K=1788 mustfail_full_winner_gain_over_HB_K=0 mustfail_injected=DETECTED"
C140 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 82 | contains "CK_PAIR NDPNet Wayformer windows=3247 K_empty=115 A_no_winner_K=115 both_winners_K=3131 same_winner_K=111 same_share_K=0.035451932290003194 retained_K=0.09672966697222997 HA_K_over_full=0.9648740535683097 HB_K_over_full=0.968705545483574 used_keys_outside_K=0 winnerA_gain_over_HB_K=0"
C141 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 83 | contains "CK_PAIR_FULL NDPNet Wayformer same_share=0.024953789279112754 retained=0.08666468317662668 mustfail_full_winner_outside_K=239 mustfail_full_winner_gain_over_HB_K=0 mustfail_injected=DETECTED"
C142 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 103 | contains "CK_PAIR Wayformer NDPNet windows=3247 K_empty=115 A_no_winner_K=116 both_winners_K=3131 same_winner_K=111 same_share_K=0.035451932290003194 retained_K=0.038854964603168354 HA_K_over_full=0.968705545483574 HB_K_over_full=0.9648740535683097 used_keys_outside_K=0 winnerA_gain_over_HB_K=0"
C143 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 104 | contains "CK_PAIR_FULL Wayformer NDPNet same_share=0.024953789279112754 retained=0.03289132675734154 mustfail_full_winner_outside_K=238 mustfail_full_winner_gain_over_HB_K=0 mustfail_injected=DETECTED"
C144 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 96 | contains "CK_PAIR AutoBot Wayformer windows=3247 K_empty=0 A_no_winner_K=7 both_winners_K=3158 same_winner_K=139 same_share_K=0.04401519949335022 retained_K=-0.015523001071635966 HA_K_over_full=0.8231037233441814 HB_K_over_full=0.8713740215845492 used_keys_outside_K=0 winnerA_gain_over_HB_K=0"
C145 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 97 | contains "CK_PAIR_FULL AutoBot Wayformer same_share=0.01139864448552064 retained=-0.008516996641712437 mustfail_full_winner_outside_K=1790 mustfail_full_winner_gain_over_HB_K=0 mustfail_injected=DETECTED"
C146 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 110 | contains "CK_PAIR Wayformer AutoBot windows=3247 K_empty=0 A_no_winner_K=82 both_winners_K=3158 same_winner_K=139 same_share_K=0.04401519949335022 retained_K=0.11044022879539153 HA_K_over_full=0.8713740215845492 HB_K_over_full=0.8231037233441814 used_keys_outside_K=0 winnerA_gain_over_HB_K=0"
C147 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 111 | contains "CK_PAIR_FULL Wayformer AutoBot same_share=0.01139864448552064 retained=0.0840561261211634 mustfail_full_winner_outside_K=1075 mustfail_full_winner_gain_over_HB_K=0 mustfail_injected=DETECTED"
C148 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 112 | contains "CK_SET NDPNet_AutoBot_Wayformer windows=3247 no_shared_key_windows=115 common_sum=115566.79127917081 separate_K_sum=164064.03080617264 ratio_K=0.7044005362497945 separate_full_sum=198607.1083232061 ratio_full=0.5818864805740062 common_over_separate_K=0 used_keys_outside_shared=0 mustfail_full_maximiser_outside_shared=4158 H_K_over_full=NDPNet:0.8613415507487723,AutoBot:0.7880213915140307,Wayformer:0.8438863268332646"
C149 | sha | T5\cl1329_keyan11\deep_1225\sec4\l241\sec4_read_01_call04.txt | b661b20608f15c38677d188b81138c4857420ba18bf77521155f1cf834412ad0
C150 | line | T5\cl1329_keyan11\deep_1225\sec4\l241\sec4_read_01_call04.txt | 179 | contains "same_share=0.01201108715737604 retained=0.08536246515381778"
C151 | line | T5\cl1329_keyan11\deep_1225\sec4\l241\sec4_read_01_call04.txt | 180 | contains "same_share=0.024953789279112754 retained=0.08666468317662668"
C152 | line | T5\cl1329_keyan11\deep_1225\sec4\l241\sec4_read_01_call04.txt | 181 | contains "same_share=0.01201108715737604 retained=-0.02135952499915484"
C153 | line | T5\cl1329_keyan11\deep_1225\sec4\l241\sec4_read_01_call04.txt | 182 | contains "same_share=0.01139864448552064 retained=-0.008516996641712437"
C154 | line | T5\cl1329_keyan11\deep_1225\sec4\l241\sec4_read_01_call04.txt | 183 | contains "same_share=0.024953789279112754 retained=0.03289132675734154"
C155 | line | T5\cl1329_keyan11\deep_1225\sec4\l241\sec4_read_01_call04.txt | 184 | contains "same_share=0.01139864448552064 retained=0.0840561261211634"
C156 | line | T5\cl1329_keyan11\deep_1225\sec4\l241\sec4_read_01_call04.txt | 185 | contains "common_sum=115566.79127917081 separate_sum=198607.1083232061 ratio=0.5818864805740062"
C157 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 118 | contains "F b2sec2_densetnt.txt 600 8935 e2c0418d3a35d38bb927240cd63071ab48c88bb3e346f943ebefb0657720f52c"
C158 | output | T5\cl1329_keyan11\b2_1226\dt_custody\live_sec2_run01.txt | regex .n.: 12435, .* .accepted.: .e2c0418d3a35d38bb927240cd63071ab48c88bb3e346f943ebefb0657720f52c., .bytes.: 8935 | exactly 1
C159 | sha | T5\cl1329_keyan11\b2_1226\dt_custody\receive_b2_dt.py | 7004f5286142afb1947bab9b9d2202bd993a1fee662cde37d08274eb72d91f1f
C160 | line | T5\cl1329_keyan11\resp\resp_dt.py | 5 | contains "r9_input.real_stream('DenseTNT', seed): /home/thsxw/womd_recv_v1/densetnt, the"
C161 | line | T5\cl1329_keyan11\resp\l241\resp_dt_01_call01.txt | 29 | contains "PROGRAMS 536c2e4fb09508f4287b2b5eb115b054ee60be94ed62527f41c5e7e92ce4ccbe 3665120ba793e03a22fd8c792c1802cb27d203f45cedf0e7cf7350d878e5b37e"
C162 | line | T5\cl1329_keyan11\resp\l241\resp_dt_01_call01.txt | 4 | contains "LEDGER 9676711982 densetnt_20261006_first30.bin"
C163 | line | T5\cl1329_keyan11\resp\l241\resp_dt_01_call01.txt | 56 | contains "[ssh_log] #11531 host=10.4.42.241 rc=0"
C164 | line | T5\cl1329_keyan11\resp_b\resp_dt_b_02.py | 49 | contains "B_ROOT = '/home/thsxw/womd_recv_v1/densetnt_b_cl1308'"
C165 | line | T5\cl1329_keyan11\resp_b\l241\resp_dt_b_03_call01.txt | 44 | contains "close 833462aeed08591729e5c69e9acf24d4f847643a73173f5273595022002e3a44"
C166 | line | T5\cl1329_keyan11\resp_b\l241\resp_dt_b_03_call01.txt | 50 | contains "[ssh_log] #12248 host=10.4.42.241 rc=0"
C167 | sha | T5\cl1329_keyan11\deep_1225\sec4\deliv\DELIV_SEC4_20261226_r4.md | d89388875b31763a09f91fcb7fbbe91cd49a1a4342097dab4fbf200faef2e013
C168 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 638 | contains "st, pin = A.real_stream(model, int(seed))"
C169 | line | T5\cl1329_keyan11\deep_1225\l241\deep_run_01_call02.txt | 20 | contains "PROGRAM deep_02.py 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"
C170 | line | T5\cl1329_keyan11\deep_1225\l241\deep_run_01_call02.txt | 46 | contains "[ssh_log] #11954 host=10.4.42.241 rc=0"
C171 | line | T5\cl1329_keyan11\deep_1225\sec2\deep_dt_b_02.py | 49 | contains "B_ROOT = '/home/thsxw/womd_recv_v1/densetnt_b_cl1308'"
C172 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_dtb_run_02_call02.txt | 13 | contains "BIND close_file c2804f067504e5df5472bc87fc8d2aeed1e9551038a8a0257b1e645f9643aae5 close_ident 833462aeed08591729e5c69e9acf24d4f847643a73173f5273595022002e3a44"
C173 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_dtb_run_02_call02.txt | 14 | contains "BIND seed 20261006 payload b03f63cfe0be3b39689dbdeead8d574a65089ac9be8585b62a367c4f4c576d56"
C174 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_dtb_run_02_call02.txt | 15 | contains "BIND seed 20261007 payload c010078825e1fbf20dc34d29d07656f54eff19ee3c50c9013aeb5165768bb5fc"
C175 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_dtb_run_02_call02.txt | 16 | contains "BIND seed 20261008 payload 4a889a44c431b4e6dcd58657d8b6271f867b9b012efe6f625631cdc54edaacb1"
C176 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_dtb_run_02_call02.txt | 45 | contains "[ssh_log] #12126 host=10.4.42.241 rc=0"
C177 | sha | T5\cl1329_keyan11\deep_1225\sec2\deliv\DELIV_SEC2_SEC3_20261225.md | dbbda8c3c09e893df87e8dc09094276114deec11e959d175269df1c93f84d03d
C178 | line | T5\cl1329_keyan11\deep_1225\sec2\deliv\DELIV_SEC2_SEC3_20261225.md | 79 | contains "我这边的程序里没有以 DenseTNT 流为输入的投影或符号分析"
C180 | sha | T5\cl_mainline_operations_20261222\WF7B_ITEM13_20261222_r2.md | f33e2d0294d7bbc51a72ed3da817332f634589ac7ea0f6e1f99c424976258ef6
C181 | line | T5\cl_mainline_operations_20261222\WF7B_ITEM13_20261222_r2.md | 19 | contains "本次批准止于无标签封存"
C182 | line | T5\cl_mainline_operations_20261222\WF7B_ITEM13_20261222_r2.md | 49 | contains "单行证书、两项新增配对区间和标签连接均不在本次范围"
C183 | sha | T5\cl_mainline_operations_20261222\WF7B_RECORD_20261222\ITEM03.json | e3e9e145bb4cd41a6e327ac56ede559b0f421e59d41de69959c466c1b9414595
C184 | line | T5\cl_mainline_operations_20261222\WF7B_RECORD_20261222\ITEM03.json | 3 | contains "cl1304_keyan10_execution/wayformer/apply_session_r5.py"
C185 | line | T5\cl_mainline_operations_20261222\WF7B_RECORD_20261222\ITEM03.json | 46 | contains "verify22/synth_r2.py"
C186 | line | T5\cl1304_keyan10_execution\wayformer\apply_session_r5.py | 22 | contains "a['purpose']=='apply-without-labels'"
C187 | line | T5\cl1304_keyan10_execution\wayformer\apply_session_r5.py | 24 | contains "a['output_policy']=='stage-private-"
C188 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\verify22\result.json | 1 | contains "simulated custodian, original bridge prefix and handoff.load, no real access"
C189 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226.md | 44 | contains "N6 不出手的窗上，N6 起点的各增益逐个等于校准起点的"
C190 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\SHAPES42.txt | 7e212cb3c93681db6d34e1585382e73c54987c6945177c9d7d2710ed7ed6ba45
C191 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\SHAPES42.txt | 816 | contains "choices/*[]/chosen/U"
C192 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\SHAPES42.txt | 824 | contains "choices/*[]/chosen/inner_U"
C193 | output | T5\cl1329_keyan11\b2_1226\field_survey_02_call01.txt | regex ^ABPF\.C.F0\.chosen\.inner_U float$ | exactly 1
C194 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 42 | contains "nine linear-quantile cuts defining P10 with search-right"
C195 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 168 | contains "strata10 = {K: P.build_prior(E, v0, day, rec, elig[K], 'P10')['strata'] for K in keys if len(K) <= 2}"
C196 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 109 | contains "mean=0.45155991800537126"
C197 | output | T5\cl1329_keyan11\b2_1226\util_sections_01_run01.txt | regex ^SECTION AutoBot 2026100[678] SEED_AGGREGATES\.json lines=\d+ chosen=111 inner_U=1 per_fold=145$ | exactly 3
C198 | output | T5\cl1329_keyan11\b2_1226\util_sections_01_run01.txt | regex ^SECTION NDPNet 2026100[678] seed\.json lines=1464 chosen=0 inner_U=0 per_fold=0$ | exactly 3
C199 | output | T5\cl1329_keyan11\b2_1226\util_sections_01_run01.txt | regex ^SECTION Wayformer 2026100[678] REDUCED\.bin lines=\d+ chosen=0 inner_U=0 per_fold=0$ | exactly 3
C200 | sha | T5\cl1329_keyan11\b2_1226\util_sections_01.py | e19fbf3084380a06c19838adbdd1300f46a35d12e20e3f4806885f3b2eba7002
C201 | line | T5\cl1329_keyan11\b2_1226\util_sections_01_run01.txt | 1 | contains "FILE util_survey_01_call01.txt aac698d12941d3806e7c83cf01a4f3a6f0afe575f63a98f7860a37411743b9f3"
C202 | line | T5\cl1329_keyan11\b2_1226\null_run_01_call01.txt | 1 | contains "2026-12-26 01:13:11"
C203 | line | T5\cl1329_keyan11\b2_1226\sec2_run_02_call01.txt | 1 | contains "2026-12-26 01:36:58"
C204 | line | T5\cl1329_keyan11\resp\l241\resp_dt_01_call01.txt | 1 | contains "STEP host 2026-12-25 11:44:31"
C205 | line | T5\cl1329_keyan11\resp_b\l241\resp_dt_b_03_call01.txt | 1 | contains "STEP host 2026-12-25 22:37:47"
C206 | line | T5\cl1329_keyan11\deep_1225\l241\deep_run_01_call02.txt | 1 | contains "STEP host 2026-12-25 18:09:29"
C207 | line | T5\cl1329_keyan11\deep_1225\sec2\sec2_dtb_run_02_call02.txt | 1 | contains "2026-12-25 20:54:51"
C208 | output | T5\cl1329_keyan11\b2_1226\dt_custody\live_sec2_run01.txt | regex .start.: .2026-12-26T02:19:15 | exactly 1
C209 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_NULLCORE_LEDGERS_20261226.md | 6 | contains "写于 2026-12-26 01:05"
C210 | line | T5\cl1329_keyan11\deep_1225\sec2\deliv\DELIV_SEC2_SEC3_20261225.md | 10 | contains "读的是 CL1156 那份流 `/home/thsxw/womd_recv_v1/densetnt`"
C211 | line | T5\cl1329_keyan11\deep_1225\deep_02.py | 632 | contains "import r9_input as A"
C212 | line | T5\cl1329_keyan11\b2_1226\look_sec2_02_call01.txt | 102 | contains "KS_PAIR_DIST Wayformer NDPNet common_share_of_A n=3247 min=0.0 p10=0.6890322580645165 p50=1.0 p90=1.0 max=1.0 mean=0.9231570895392069"
```
