# 科研（11）回报｜第三模型主读准备与出手收益分解
Tier 3 - 涉及 HP07 一次性读取的受理人安排和一段旧表再读申请，接错会出现两端同时受理或多用一次读取。本件不发令、不登记、不改原号，候选代码都在本机。
Action: none

科研（11），Claude Code。2026-12-18 23:00，台北时间。CL635，v6。给负责人，由负责人转主线总表。本件为 r2，取代同目录同名无后缀的一稿。那一稿没有交付，提交门拒收了它，原因是第七节预测表的一行没有带出处标记。两稿的数字和结论相同。指令的摘要与负责人给的值相符，相邻回执列 134 项，结尾为 RESULT: PASS。主线对我上一份回报的复核我读了全文。[C01][C02][C03][C04]

**没有新增正式数字。** 三类证据分开写。真实执行：241 只读查询 #9785 至 #9792 共八次，139 只读查询两次，没有别的服务器动作。合成验证：D_A 与 T_off 的候选代码做了两次离线贯通，172 项和 14 项核对都是 0 项失败。正式收表：没有。没有读真值、标签、私表或逐窗研究件。[C05][C06][C07][C08][C09][C29][C42]

## 一、离第三模型还缺什么

| 路线 | 还缺的一件 | 谁在办 | 下一时点 |
|---|---|---|---|
| DenseTNT | 正控 K6 的科学验收。原号 a02 首组还没有算完，22:51 没有决定 [C05] | 241 原进程自己跑，我只读 | 首组回执到就核。按原 48 小时规则最晚 12 月 20 日 11:31 [C10] |
| DenseTNT | 精简新号的完整合成计时，本轮没有测成，原因见第三节 | 科研（11） | 负责人同意换到 Linux 服务器后一天内 |
| MTR WOMD | 三颗的账。06 的 C 还差 119,063 个动作，07 的 C 在 139 上算到 3,248 窗 [C06][C09] | 两台服务器自己跑 | 06 估 12 月 19 日 02:21 算完，07 估 12 月 20 日 04:28，都是外推 [C10] |
| MTR WOMD | 训练校正表，GPU 段和配对段都没有登记 [C65][C66] | 原 MTR 241 执行端，现在没有人接，见第四节 | 要负责人转一次话 |
| MTR WOMD | 主读的读权和冻结 | 主线与负责人 | 三账收齐后 |

第三模型的日期我不改，仍是主线的 12 月 23 日至 25 日工作估计。

## 二、HP07 的真实受理状态

四个状态分开报。[C07][C08][C12][C13][C14]

- **已安装：是。** 241 上 coordinator24.py 在 `KEYAN10_CL1324_coord_hp_33b11c2d7ee13271`，12,528 字节。disk26.py、hp25.py、quota26.py、supply25.py 在 `KEYAN10_CL1327_HP_9713d3dd26d2b7c9`。22:51 的 #9792 与一小时前相同。[C08]
- **有人承接：没有。** 241 上没有等着受理的进程。本会话没有通道联系任何 Codex 线程，科研（10）已停止例查。方案甲现在只能等负责人转话。[C08][C20]
- **实际登记：没有。** #9791 里 .code、.coord、.slot24、pair 四个标记都是 false。[C07]
- **已开 H：没有。** [C07]

**合格条件现在都不满足。** K6 没有退。MTR 06 的 C 没有算完，GPU0 上有两个计算进程。241 可用主存 64.36 GiB，比下限少 35.34 GiB。K6 的匿名页和三块缓存若全部归还，可用主存约 107.71 GiB，比下限多 8.01 GiB，这是情景估计，不是可用量。[C05][C06][C07][C10]

**首个合格时段。** 要 K6 真退并交还，还要 MTR 06 回读和验收过。06 的 C 估 02:21 算完，收尾按两小时算，最早 04:21 交卡。K6 何时退是未知。两者都到之后时段才开始，不会自己过期，前提是没有新任务占 241。[C10]

### 按指令提请一次具名确认

甲走不通的原因只有一个：没有人能把话带给科研（10）。所以我按指令把乙案提请确认，同时把乙的缺口说清。**乙也不能由我自主承接，而且比甲多要两次转话。** 请负责人在下面两个做法里选一个。

**做法一，我建议。** 负责人现在给科研（10）的 Codex 线程 01a279ce 带一句话，约一个固定的白天时刻，不用半夜。可直接转的话如下。

> 请科研（10）回答：能否在 12 月 19 日 08:30 上 241，按已装字节受理 HP07-a01。届时科研（11）会给出 K6 实退、MTR 06 验收和主存、显存、净盘的实测回执路径与摘要。若不能，请明说，受理将转给科研（11）。

受理人、已装字节、执行端和供核端都不变。04:21 到 08:30 之间 GPU0 空着，这段可以用掉，见第四节。[C12][C18]

**做法二，乙案。** 请负责人确认下面这句话，原文会进记录并被代码钉住摘要。

> 批准 HP07-a01 的受理、预记与对账改由科研（11）办，限本号。科研（10）自本确认起对本号停止受理。

乙案的七点说明如下。[C12][C13][C14][C15][C16][C18][C19]

1. **候选身份。** 沿用上一份回报第 31 行：本 Claude Code 会话 1d76c98f-eaa2-463f-aa7b-74c5e904136f，本机同一 Windows 账户，241 同一 thsxw 账户，走原 ssh_log.py。[C04]
2. **旧端何时停。** 负责人确认的时刻。此后科研（10）对本号不调 on_slot，不出订单。[C13]
3. **新端怎样成为单独一个受理人。** 执行端换装后，registrar24.py 第 59 行只认新标识，旧标识签的订单会被拒。换装完成前新端不生效，两端不会同时有效。241 上本号的四个标记保证登记一次后不能再登记。[C15][C07]
4. **谁供核和执行。** 不变。执行端是 AutoBot 留出线，Codex 线程 01a26fb4。供核端是 CL253，Codex 线程 01a27480。科研（11）不执行、不供核。[C21][C22]
5. **受影响的绑定不是三件，是五件代码加两份记录。** 上一份回报和主线都写了三件，漏了执行端那一侧，这里更正。[C12][C13][C14][C15][C16][C17][C18][C19]
   - coordinator24.py 第 24 行的受理人线程号，第 21 至 23 行钉的 registrar 摘要、批文摘要、桌面退役记录摘要。[C12]
   - hp25.py 第 10 至 11 行钉的 coordinator 目录和摘要。[C13]
   - disk26.py 第 6 行钉的 hp25 摘要。[C14]
   - 执行端安装目录里的 registrar24.py 第 14 行受理人线程号、第 13 行钉的 custody 摘要。[C15]
   - 同目录的 custody24.py 第 20 行受理人线程号，第 28 至 29 行钉的批文和退役记录摘要。[C16]
   - 两份记录：OWNER_HP24.txt 写的是由科研（10）受理，PC_OFF_241.txt 点名科研（10）。两份都要有新文本，新摘要再进上面各处。[C18][C19]
6. **同账号局限。** 新旧两端和执行端都用 241 的 thsxw 账户，技术上排除不了改写，证据强度与原批相同。
7. **241 怎样接到真实终态。** 受理函数不轮询。新端要在终态后自己上 241 读原状态再受理。本会话没有自动唤醒。可行的办法有两个：负责人早上来一条消息，或者允许我在本机设一个一次性的定时只读核查。后一个不在服务器上建任何东西，但属于新增的常驻设置，要负责人同意。[C13]

**乙案缺的步骤。** [C15][C16][C17]

- 执行端要重出并重装它的链接目录。registrar24.py 和 custody24.py 是执行端的字节，我可以备好差异，不能代签代装。联系执行端要负责人转话。[C15][C16][C17]
- 差异要 CL253 独立核，也要转话。
- 受理时要现场提供认证、现场、排程、成本、配额、承诺六个对象和 MTR 06 的三项决定。我在已装目录和本机 hp 目录里没有看到现成的驱动件，科研（10）手里是否有，我没有核实。[C13][C14][C08]
- 唤醒，见上面第 7 点。

所以乙案至少要负责人转两次话，再加半天左右的改装和独审，赶不上 12 月 19 日上午。做法一只要一次。未获确认前我不代签，不装第二套入口，不登记。

**若 HP07 进不了首个时段。** 下一个时段就是受理人到位的时刻，条件不会过期。中间能用掉的空档有两段。GPU0 可以给 MTR 训练校正的预测段，原记录的代理耗时约 56 分钟。主存和 CPU 可以给 DenseTNT 精简版的等规模合成计时，同机测出来的秒数可以直接和真实 G 比。两段都要在 HP07 登记前结束。[C66][C55]

**新 K6 与 HP07 的先后。** 只在原号按预算停下、新号又获批时才会碰到。两者在 241 上互斥。HP07 先办要 30.48 或 56.88 卡时，新 K6 顺延这么久。新 K6 先办，HP07 最多顺延 64 小时。我的意见是谁先具备条件谁先上，不让 241 空等。现在两边都还不具备，这一项先知悉，不用现在定。[C01]

## 三、K6 原号和精简实测

**原号 a02，实测。** 22:51:12 进程 531296 状态 R。decision-time、budget-close、returned、outer、terminal-fault-a02 五件都没有出现，所以还没有 G，没有决定，没有退出，没有交还。I 是 615.42 秒。缓存就绪后已过 40,170.8 秒，即 11.16 小时，这段时间不是 G。两次读数之间平均占 7.24 个核，进程在算。[C05][C10]

**原号接下来。** 首组回执一到，我核 G、决定、退出和交还。full107 就沿原号。按预算 stop 只认计时。到 12 月 20 日 11:31 还没有回执就按原规则处理，不抢停。[C10][C60]

**精简版的完整合成计时，本轮没有测成。** 这是本轮没有完成的一项，原因和缺口如下。[C55][C56][C57][C58][C59]

- 已有的合成数是分段拼的，不是一次跑完的零档。已测部分合计 1,212 至 1,267 秒，64 小时方向下 G 的上限约 1,667.30 秒，余量 400 至 456 秒。[C56][C10]
- 漏项没有变：供体构造、基线与先验、阈值、安慰剂、宽菜单核验、投影和封装。独算只有按颗的片段数。漏项合计若到 400 秒，决定就会变。所以现在不能说精简版过得了准入。[C55][C56]
- 已有的计时件只能在 Linux 上跑。timing27.py 第 69 行和 bench.py 用了 Linux 专有的内存文件封印，menu28 是 Linux 下编译的库。科研（10）当时在本机的 Linux 子系统里测，measure28.txt 首行记着 Ubuntu 的编译器。本会话不用 WSL，指令也写明不必等它。[C58][C59][C57][C01]
- 把精简路径接到实际候选入口、一次测完等规模零档，要先读完 k6r3 那一套件再接。等规模的三块缓存合计 29,059,829,760 字节，约 29 GB。这一步我估要半天到一天，本轮没有做完，不报任何新秒数。[C07]

**这里有一处真实的授权缺口。** 原许可的合成计时写的是本机。我请求把它换到一台 Linux 服务器上跑，只用合成数，不读任何研究件，单进程，主存 50 GB 以内。首选 241 在 K6 交还之后、HP07 登记之前的空档，同机的秒数可以直接和真实 G 比。241 没有空档时用 118 或 243 的空闲主存，先只读看余量。

**T1 的收表端已备好，见第五节。** 父端 entry24.py 是科研（10）留下的休眠件。采用我的候选要改它的两处钉值，也列在第五节。原号交还并拿到真实 G 之前，不送新号申请。[C47][C46]

## 四、MTR 的训练配对表、父端与接续

**训练配对表：不存在，没有进展。** CPU 起源段 12 月 16 日 15:23:56 在 241 验收，407 项输入和 36,854 条名单核过。GPU 预测段、独立配对和制表都没有登记。[C65][C66][C67]

**原执行端的承接：没有落实。** 本项目目录下标题为 MTR WOMD（241）的 Claude Code 会话，应用的会话列表显示它最后活动在 12 月 14 日，状态是失败。a02 是 12 月 16 日办的，不是它。当时的执行端在 Codex 一侧，我没有通道联系，也没有核实它是否还在。当前快照与 START 的对照、隔离和实载这三项无卡准备，本轮没有做，它们要走原执行端的入口。请负责人转话时一并问一句：MT-CL1308-a02 的原执行端能否在 12 月 19 日上午接 GPU 预测段。[C65][C66]

**139 的四项由谁交。** 07 终态后，139 上的原父进程会生成一条带随机数的事件，然后等 clearance.json，不会自己放行。四项必须绑这条新事件的摘要，提前写好的无效。[C61][C62][C63][C64]

| 项 | 内容 | 谁出 | 现状 |
|---|---|---|---|
| science07 | 07 的科学验收，PASS，绑事件、复核件和 CLOSED [C62] | 人工验收，主线与负责人 | 等 07 终态 |
| facts06 | 06 的事实，ACCEPTED 或 NOT_ACCEPTED，连同 COMMON_CLEAR [C62] | 协调端，现在是科研（11） | 等 241 上 06 的验收结果 |
| common | 共性放行，绑前两项的摘要 [C62] | 协调端，科研（11） | 等前两项 |
| resource | 08 的资源时段，起止时刻 [C62] | 139 的资源持有方 | 等前三项 |

四份文件由 139 的原认证执行方用 entry.py 的 receive 一次送入，要四个独立转达的摘要。这一步我不能办，我在 139 上只有只读取样。所以 07 终态后还是要有人转一次：把事件摘要带出来，把四份文件和摘要带回去。07 估 12 月 20 日 04:28 算完，这件事不在今晚。满足后由服务器接 08，不从桌面发。[C63][C64][C09][C10]

**主读的父端投影、收件和退出：候选已写，合成核对 14 项全过。** 新件 mtr_parent29.py 不读流，不持读权，等有读权的父端把 three.collect 的结果交给它。[C40][C41][C42][C43]

- 主表原样保留 dual.py 第 7 行登记的八列，每列点值和带，过门各颗一行，两颗以上再加一行合并，并带上原代码已判的档。不重算，不丢列。证书批 C 不进主表。[C40][C51][C43]
- 先交主表，再交补表。补表建不出来或被拒收，主表保持已交，退出码是 5，不会要求再读一次。主表被拒是 4，没有过门的颗是 3，都交齐是 0。[C40][C42]
- gain24 整块缺失时，补表各格留空并写原因，W2 原值照出。[C42]

没有做的部分：有读权的认证父端本身没有人写，登记、读权和退出记录不在这个件里。菜单、查询与 NMS 六路对应、同支持、原过门和原配对带的核对在原读取链里，本轮没有重核。[C40]

## 五、D_A 与 T_off 到了哪一层

**到了最终表的文本，用的是合成数。** 真实读取没有，正式收表没有。DenseTNT、NDPNet、MTR 三条路都从原出手标志走到了最终表。[C29][C30][C31][C32]

### 修了什么

主线指出的缺陷属实。上一版在未出手的窗里也加了 X，任何标志都能通过相减校验。新件放在 `da29\r2`，旧件没有动。[C03][C23]

- **去掉了自证路径。** 现在逐窗先核三件事，再求和。标志必须与原动作一致。弃权的窗 S 相对 C 的收益必须是零。动作必须在该窗的合法菜单里。[C23][C24]
- **缺值先查，再转布尔。** 标志里有 None，或者不是布尔型，整颗的新字段留空并写原因，不当成弃权。MTR 那一处也改了。[C23][C36]
- **A 不从菜单、收益或位移推断。** 出手但收益为零的窗算出手。空菜单另核 N6 也回退到 C，不成立时只把空菜单计数留空。[C23]
- **直接加 A·Y。** 用同序的原 W4 逐窗加，再与 W1 减 D_A 对。未出手窗 Y 的正部和负部各自加总，对 u 和 v。[C23]
- **每颗核界。** `|D_off| ≤ T_off ≤ min(2(p−a)+D_off, 2q−D_off)`。全体弃权时 D_A 记 0，T_off 照算。[C23][C29]
- **新增字段缺证不动原表。** 受影响的颗和均值留空，其余颗照出，原 18 列逐字节不变。[C29]

新增的汇总只有 T_off 一个非负量，连同状态、出手数和合并键带到补表。D_off、u、v、a_A、b_A、R_A 和两项绝对量都在表尾由它推出。[C25]

### 小样的结果

下面是合成数，不是实验结果。[C30][C31]

| 小样 | W2 | D_A | T_off | b_A | 说明 |
|---|---:|---:|---:|---:|---|
| 合成颗 06 | +0.525 | +0.675 | 0.350 | −0.100 | 把有菜单当出手会得 +0.525 |
| 合成颗 07 | +0.625 | −0.375 | 1.000 | −0.100 | W2 为正而 D_A 为负，负值保留 |
| 合成颗 08 | +0.100 | 0 | 0.650 | 0 | 全体弃权，T_off 不为零 |
| 六窗例一 | +0.167 | +0.167 | 0.667 | +0.333 | 主线给的第一组 |
| 六窗例二 | +0.167 | +0.167 | 1.667 | −0.167 | 原 15 个数值列与例一全同 |

两组六窗例的原表各列和 D_A 都相同，T_off 是 2/3 和 5/3，b_A 是 +1/3 和 −1/6，与主线算的一致。[C31][C29]

出错情形都被拦住，新字段留空并写原因：缺标志，标志写了出手而动作缺失，动作不在菜单里，两个窗的标志互换而总数不变，弃权窗有非零收益，独算的 W2 或 W4 不符，出手计数不符，标志里有 None，标志是数值型。主线的三窗例 X=(0,0,1)、Y=(2,−2,0)，标志 011 对动作 101，被拒。主线的两窗例 X=(2,0)、Y=(1,−2) 两种错法都被拒。[C29]

**一处拦不住的情形，如实记下。** 标志和动作若一起错成同一个样子，计数、回退和代数全都能过，三窗例会读出 +1。DenseTNT 的标志和动作在原 main.py 第 201 至 207 行来自同一个下标，第 204 行另用拟合结果的出手向量核过一次。所以真正独立的那一道是原代码第 204 行，我的核对防的是写出之后到读入之间的错位。[C29][C44]

### 各路径接到了哪里

| 路径 | 走通的真实函数 | 没有走到的 | 要重绑的字节 |
|---|---|---|---|
| DenseTNT T1 | tables21.t1、新 tables29.t1、原 t1_receiver24、paper24.t1，最后到 paper29.t1 [C24][C26][C53][C52] | 原 main.py 的评分段，要服务器和真实流 | main.py 一处调用，新摘要 6f69193c。link18 第 13 行钉值换成它，新摘要 f5b8d975。LAYOUT.tsv 第 7 行和第 25 行换摘要并加两行，entry24.py 的 74 件计数和 LAYOUT 钉值跟着改。登记端改绑 t1_receiver29 [C33][C34][C35][C45][C46][C47] |
| NDPNet T1 | 原 paper23.T1Receiver 和 paper_routes23.ndp_finish，新 paper29.ndp_finish 直接取 paper_summary.side21 [C25] | 同上。原接收件第 22 行只认 DenseTNT，所以 NDPNet 不走它 [C53] | 下一次原 T1 时改用 paper29.ndp_finish |
| MTR 正式 F | 候选 main.executed_share、three.attach_executed、原 fitted24.after_joint、paper29.mtr_f、mtr_parent29.close [C36][C37][C54][C25][C40] | summarize_one 第 54 至 81 行的尾段和 collect 第 83 行那一次传递，要真实流。我只核了源码里取标量在丢弃逐颗对象之前 [C36][C37] | main.py 新摘要 a3123cd9，three.py 新摘要 15cf2fb2，新增 executed29.py。OVERLAY 从 30 行变 31 行，原顺序不变 [C38][C39][C50] |

主线要求验证真实函数之间的传递。MTR 这条我做到了从 executed_share 到最终表，summarize_one 到 collect 的那一跳没有做到，原因是它要真实读流。本机解释器是 3.9，原包的 analysis_core.py 要 3.10，核对脚本对这一个模块按原字节延迟求注解后加载，候选件和原件的字节都没动。[C28][C41]

Wayformer nuPlan 和 MTR nuPlan 没有接，到原定读取时再接。

## 六、已有模型的补量

**AutoBot WOMD，最小用途申请。** 与其他事项同报，单独生效，批准后才访问。[C68][C69][C70]

- 先查了旧量。#9679 的回执里有三颗的 W2 侧表和 gain 附表。T_off 要逐窗的出手标志，回执里没有，只能推出外包范围 [0.1121, 23.4563] mm，分不开主线列的三种解释。[C69][C70]
- 上一次的一次许可已经用完，用在 #9679 这一次。[C68][C69]
- 申请内容：由原 CL298 在 241 原域 CPU 上，对正式根下 20261006、20261007、20261008 三份 ARM_GAINS.csv 各顺读一次，摘要先过再解析，单次内存处理。出手标志取 `S_F0_action_row >= 0`，−1 为弃权。X 和 Y 用 `S_F0_total_mm`、`N6_F0_total_mm` 分别减 `C_eval_minus_S0_mm`。核 5,858 场景、顺序、折和可替换性。[C01]
- 只带回：逐颗和等权的 T_off，既有 D_A 与 W2 的复现状态，行政回执。D_A 三颗应复现为约 +1.990287、−0.025145、+1.457056 mm，不符即停。[C01]
- 不开账本、真值、标签或其他结果，不跑模型，不传行，失败不自动重读。
- 这一步要原 CL298 执行端在线，也要负责人转话。

**AutoBot nuPlan 留出。** 只随 Q6 原次带出，现在不动。HP07 不碰这些数据。

**Wayformer WOMD。** 首读已关。我在上一轮补表时查过的派生汇总里没有逐窗出手量，D_A 保持代数界，T_off 缺值，不开第二读。[C71]

## 七、下一模型读前写下的预测

写在见数之前，都能被推翻。概率是我自己的判断，不是测量。

| 预测 | 我给的概率 | 怎样算被推翻 |
|---|---:|---|
| 等权 D_A 为正 [C25] | 0.75 | 等权 D_A 小于等于零 |
| 每个有效颗都有 a_A 大于 0 且 b_A 小于 0 [C25] | 0.55 | 任一有效颗不满足 [C25] |
| N6 绝对收益变化的出手份额高于可替换窗内的出手率 [C25] | 0.60 | 份额小于等于出手率。只在空菜单双回退成立且计数齐备时比较，否则判未定 [C25] |

依据是已有的两个模型三格：AutoBot WOMD 的 D_A 为 +1.141，AutoBot nuPlan 留出为 +3.465，Wayformer 三颗的出手都净多改善也净多损失。写法上的限制照指令：点值和配对带分开报，没有带不做总体推断。W2 为正而 D_A 非正时，不说实际出手取得净优势。b_A 小于 0 说明负部损失更大，不说明方差更高。出手集合是策略自选的，不能据此识别择时和对象身份各自的因果效应。[C01]

## 八、要负责人定的事，一次列完

1. **HP07 受理。** 做法一或做法二，见第二节。我建议做法一，现在就把那句话转给科研（10）。
2. **合成计时换到 Linux 服务器跑。** 见第三节，只用合成数。
3. **AutoBot WOMD 三张旧表再读一次。** 见第六节，批准后才访问。
4. **是否允许本会话设一个本机的一次性定时只读核查。** 用来在 12 月 19 日清晨核 K6 和 MTR 06 的终态，不在服务器上建东西。不同意的话，我在负责人下一条消息到时先核这两项。

转话可以合成一次：给科研（10）问 HP07，给 MTR 241 原执行端问 GPU 预测段，给 CL298 原执行端问旧表补读。

## 九、接下来

1. K6 的首组回执和 MTR 06 的 C 完算，哪个先到先核哪个，随后复测 HP07 的主存、显存、净盘，把回执交给负责人。
2. 获准后做精简版等规模零档的合成计时，报环境、组规模、墙钟、峰值和最大耗时项。
3. 06 验收结果出来后备好 139 四项里归协调端的两份文本格式，等 07 的事件摘要。

```claims
C01 | sha | T5\cl_mainline_next_keyan11_active_20261218\NEXT_KEYAN11_DA_TOFF_r2.md | d6520e8cd7fa22d976a62c8cb487c05d0938c106f10afe140f6beeb476be923d
C02 | sha | T5\cl_mainline_next_keyan11_active_20261218\CLAIMS_NEXT_KEYAN11_DA_TOFF_r2.txt | 50f2a24a00b79f28e49157fd55bacb48a55b5cb31672964c944b5c83a81353bd
C03 | sha | T5\cl_mainline_review_1329_progress_20261218\REVIEW_CL1329_PROGRESS_r2.md | 32dcfeed20366e470116e1e729ab469781e29f47b58877d1db8b2876f11ef01f
C04 | sha | T5\cl1329_keyan11\REPORT_NEXT_KEYAN11_20261218_r2.md | 4cad381744175a7169834db3811a3ac38a6840b99bd40b4e7b4ce9f3a8fcec65
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9789_10.4.42.241\stdout.txt | 41773980e3ffb0f74ac2b9a111e4bdb610c51d0e6fc604e463f898b64407187e
C06 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9790_10.4.42.241\stdout.txt | dd2c284cb159842dcbc8461a63d8a7011b0d97cc41122b8384f7234e82580944
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9791_10.4.42.241\stdout.txt | c4e9f518cf803be03bdee0444b27bd0454e4da7bd8802444979794c848a9ca7c
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9792_10.4.42.241\stdout.txt | cc9f25152fd9dbc82b8fba83d7df6c7b00164ef92c4bc4329f5ed67e09dc190f
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\k11c004_139.out | 911313e7a448ad5f3badacd9d4653f39ac8de3bb9e6435032ed5f9b046498560
C10 | sha | T5\cl1329_keyan11\next29\DERIVED_r3.txt | 848dcc46639a4c6472249b5c51325155be33b75050fb352fd9184eeb6190f1d1
C11 | sha | T5\cl1329_keyan11\next29\derive_r3.py | 50a518bd5c79f7e0bf7d1c8255a5c604b19245b0747c112d63716963a7641abb
C12 | sha | T5\cl1324_hp_origin\parent24_r2\coordinator24.py | 33b11c2d7ee13271aa2ba49356495a25835bb037bae2a51889ad73dd595daf91
C13 | sha | T5\cl1326_keyan10\hp\hp25.py | c6d9608f2ce0522d409227636b0bcdc7f8af1411940af1650ec31005f7a15a69
C14 | sha | T5\cl1326_keyan10\hp\disk26.py | 9713d3dd26d2b7c9a24e115d38045a7b78b2a9058f9fae1236108cc34955c01a
C15 | sha | T5\cl1324_hp_origin\handoff24\registrar24.py | 640a0a84491844713d081d960223031d837d249b001f16e18be357fcce94d8fb
C16 | sha | T5\cl1324_hp_origin\handoff24\custody24.py | aeda7f37bd2ef2566d69ddc34892ca735edb6b7ae5ec3d91d29fa76b31da500f
C17 | sha | T5\cl1324_hp_origin\handoff24\FILES.tsv | ae1b5766fc0490014f4874e0973b61859b9cd7100f2aba59df54d715f097682a
C18 | sha | T5\cl1324_keyan10\OWNER_HP24.txt | aaa216b6e4dc8b6c129a557554d48b14fc43b9cf1c7a064c81ac0c8992d6a11d
C19 | sha | T5\cl1324_keyan10\PC_OFF_241.txt | cb79ea61a8992450516029dbb4a0a6e56de596f2575812879d4b742a41e53d49
C20 | sha | T5\cl_handoff_keyan11\HANDOFF_KEYAN11_r2.md | c490a93556ff765ebb77a92f0cbfb1c734f8f5845c8ac60cfb7078278ce34985
C21 | sha | T5\cl1307_keyan10\RECEIPT_H0_heldout_CL1307.json | e055465b5c41601ff88b8a3edd127a7ea5ff79533878b5fd54f8998e08f45645
C22 | sha | T5\cl1307_keyan10\RECEIPT_H0_COMBO_CL253.txt | afccb78791759482bb9150225226ba52af8dc9220d637f463d9ea0491f1c786e
C23 | sha | T5\cl1329_keyan11\da29\r2\executed29.py | c7856e4c379aa5dc64baa1cc48ebfcd9a9d68704820507e5eaf7c33fd6840278
C24 | sha | T5\cl1329_keyan11\da29\r2\tables29.py | 90c58528991b51d9b8f7d821ce297c0d9af9aa1718035abbd157a677e7bf0827
C25 | sha | T5\cl1329_keyan11\da29\r2\paper29.py | 743418030a7118b3b44f916201a531bca2f808f39456aea5ae4ef37e7c400bba
C26 | sha | T5\cl1329_keyan11\da29\r2\t1_receiver29.py | 4c64a8b16f2793af9dbf48840b85fbb2142c95d9ad32ef77f4928e4a8531ef6f
C27 | sha | T5\cl1329_keyan11\da29\r2\make_candidates_r2.py | 000c7b4aeedf879d36571523974ce9e58074cbcfbbf1bb87bcf8124582e4e870
C28 | sha | T5\cl1329_keyan11\da29\r2\run_e2e_r3.py | 436dca31d96f32c4863643250d28a16a0c17a43dfcb0b3eeeb032aefd4473aec
C29 | sha | T5\cl1329_keyan11\da29\r2\e2e_03\E2E_CHECKS.txt | 96b52f78136d2fe01218a830e3b1557286aeff50644e224cbda143415e2b508e
C30 | sha | T5\cl1329_keyan11\da29\r2\e2e_03\E2E_T1.tsv | 6b59291ca29e18ceecdc05a570df5b857efe77a54fa147c4ec53277723596a0c
C31 | sha | T5\cl1329_keyan11\da29\r2\e2e_03\E2E_TOY.tsv | c9dc72c70cf3e45b84517f70f369000c7985cd91e054ce4779c42800080f9b58
C32 | sha | T5\cl1329_keyan11\da29\r2\e2e_03\E2E_MTR.tsv | e99c0addaa87547bd5cbd82e8c02b04698ad0dee98551cf39df93fda1f7ca1db
C33 | sha | T5\cl1329_keyan11\da29\r2\cand\t1\main.py | 6f69193c185fe40ba164e1ce499a09d71a6da85acc1b644e21bfca9cdb247659
C34 | sha | T5\cl1329_keyan11\da29\r2\cand\t1\link18.py | f5b8d975cde1bd1e757c0c64960c7ab2330e1f27d45aed73266b8bf251333db3
C35 | sha | T5\cl1329_keyan11\da29\r2\cand\t1\call29.diff | 6bdad8924ca28f40d1559c780d4ce71bbd3b4043a161b747116c84251a357683
C36 | sha | T5\cl1329_keyan11\da29\r2\cand\mtr\main.py | a3123cd93e29325d359463056e2b00786f299ff9b43b2b85b518245886dfb609
C37 | sha | T5\cl1329_keyan11\da29\r2\cand\mtr\three.py | 15cf2fb29227097c4f6fd5262216238165016e89d2202029e4cdf3d96b3de052
C38 | sha | T5\cl1329_keyan11\da29\r2\cand\mtr\OVERLAY.tsv | c86546a039e43436fd64cae5f1ab503fcfb0cfa73d0bff5f1f1f6f418f842ffd
C39 | sha | T5\cl1329_keyan11\da29\r2\cand\mtr\mtr29.diff | 1dd0eaaaf43e545f9b2db52679b0005ba0a8794d8dff903d3a1cba1b352bc158
C40 | sha | T5\cl1329_keyan11\da29\r2\mtr_parent29.py | d3b6f1c37ef4b74a9b8a5236f5b22a8d4c991f140a220a1c1ed90861738bd2e4
C41 | sha | T5\cl1329_keyan11\da29\r2\run_parent_r2.py | 646d3df8e7e39b4a7ba4154e2cd16c7b8966e1f45cddbff8b026c0d76737fa53
C42 | sha | T5\cl1329_keyan11\da29\r2\parent_02\PARENT_CHECKS.txt | b79c093029f65bd2bb8b5a47d0a524ffd9688b0b40eb45f0bea6a88192542650
C43 | sha | T5\cl1329_keyan11\da29\r2\parent_02\PARENT_MAIN.tsv | 5e61808056a4a93f3ac9c1b2c94109e59cb4c0b3212fa974c33da207edfab25a
C44 | sha | T5\cl1321_keyan10\candidate\t1\main.py | bf2364f88651971146469d482c16f7f8fc3d7d2ce5380f529a39712c230f0893
C45 | sha | T5\cl1321_keyan10\candidate\t1\link18.py | f55427cad701e7d9a90b786d3ebefd15a17af8a20967bd8c204acea330ab1c48
C46 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\t1_later\LAYOUT.tsv | 14ce4545b25aac7713fb4156a70e476b912d1f14fba5f7ddbc7ac7f4379ac8c8
C47 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\t1_later\entry24.py | e494d83561e52224c0ccf7b4d709d8a2eb352e578a00fafa1039db45817e3b7a
C48 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1327_mt\main.py | f05d723efd0b2a14948c38abc7befefafead5feaab3373e2dce2c1e67fc1733e
C49 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1327_mt\three.py | 3980904011fd071c1afdbbff5d710a01f958a276ccc037749bb7e0817b1a481a
C50 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1327_mt\OVERLAY.tsv | 23c72c5b700a86541079bcc6f6e62f8924063827f61db0122e1a8ad0e2092a6a
C51 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\fitted\dual.py | 0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e
C52 | sha | T5\cl1324_keyan10\paper24.py | b9b5eb2f87fa240f72e5b548955609fa4f87d93f55dd064d3b5fb947ec8f3169
C53 | sha | T5\cl1324_keyan10\dense\t1_receiver24.py | 568a65e62f73173024f55c4e686633624af1eff03d63cb34fc6c8d9c067fcc97
C54 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\fitted\fitted24.py | a5d22349b62871b0d085281a4fcff4ee5de6f77c84988df2afc53640fece50a8
C55 | sha | T5\cl1328_keyan10\SUMMARY_CL1328_r2.md | 7e6dcb725b5c65bccd6939ac3ee5f1585a5c73164bed599b5a06023110f8aec1
C56 | sha | T5\cl1328_keyan10\work\more.txt | 0155ba88580c24095f94621829632d9ccca09fa48eb7a43ce33149fddabb1913
C57 | sha | T5\cl1328_keyan10\dense\measure28.txt | 42bf18d42e80761c49718cc2a468373a50ea4ecf1b8dcbe800ee1909eea67bab
C58 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1327_dense\timing27.py | 99ecd46e3ef4ae6693b5f374bf264ec8c8709dcebe92841f4c20d58b91fd924d
C59 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1328_mt\bench.py | d9dfc3cf6421ca48a0eeb658dda61bf3604c165ac48ddd5874479e9b3149e681
C60 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\budget21_r2.py | 454af4eb3849f0c97e69e46c05374e49416fccf9ce9989982b2a6c5ab2573873
C61 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\custody139\auto139\parent.py | b4c376c5d1b5c4ed56a32078f307fdd111eca9d4290c5ac9c05918d15f3103fe
C62 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\custody139\auto139\custody.py | 51d1a944e4f4a2a670ca68e61d78f15f58fbb1915604f16fd147e3d47abf86c8
C63 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\custody139\auto139\entry.py | 6e558c3d33071808c1757611bcf034e962f4b017a119787168da922b1143aac8
C64 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\custody139\CUSTODY_R2.md | 34b8dbc01659fb205aa99997ac175cafe7b92ab1d636a2f0cab4d8e9a18d51f3
C65 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\REPORT_MT_A02_CLOSED.md | b4a277056f903b863abeefd70944d1cb41376e1316383743b65c3cb7ad950e2e
C66 | sha | T5\cl1312_keyan10\SUMMARY_CL1312.md | 10bc55b0c0bc2359d951ba19ac0b08382fcdc0dbf6032cce48efd37e86c8d3d6
C67 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_mt241_admin\REPORT_MT241_CL1312_r2.md | 2afea4be7c1c50013aa944d4a4a26287f5e395221998d9f4f51343c1f218d4b5
C68 | sha | T5\cl1323_keyan10\OWNER_ARM.txt | 908810fe571e4e2416ab1df1e58f99417f547a9738c9295f8cdc973983b60adc
C69 | sha | T5\cl1323_arm241\RECEIPT_9679.json | 55aff196c1efce8552e0afa0de245e4b57facd5cc0e606a9c3c34f5e7001e7ea
C70 | sha | T5\cl_mainline_next_keyan11_active_20261218\verify_active.txt | 660aea2121180148daf50cc67d37eca34e4fe26a08e2539a8f6892ee6fa96cfe
C71 | sha | T5\cl1329_keyan11\supp_w2\r2\DA_EXISTING.tsv | 6f206bbf0e42be80b0e007f13e7cb42d0197f967e7cb0bb6b10d5aa091bd3f32
```
