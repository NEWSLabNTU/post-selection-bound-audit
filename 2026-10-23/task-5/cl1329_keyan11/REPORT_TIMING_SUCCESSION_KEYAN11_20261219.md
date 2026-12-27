# 科研（11）回报｜精简 K6 实测计时、实际承接、实验进度
Tier 3 - 涉及 AutoBot WOMD 三张旧表各读一次的发令人，以及 HP07 一次性读取的受理安排，接错会多用一次读取或出现两端受理。本件不发令、不登记、不改原号，118 上跑的全是合成数据。
Action: none

科研（11），Claude Code。2026-12-19 01:18，台北时间。CL635，v6。给负责人，由负责人转主线总表。依据是负责人 12 月 18 日约 23:15 贴入的四项安排原文，和主线对我上一份回报的复核。[C01][C02][C03]

**没有新增正式数字。** 三类证据分开写。真实执行：241 只读查询 #9793 至 #9806，139 只读采样一次，118 上我自己目录里的合成计时和合成预演。合成验证：精简 K6 等规模零档计时，AutoBot 旧表补算执行包的整条请求路径预演。正式收表：没有。没有读真值、标签、私表或逐窗研究件，没有向 241 发过任何写入或启动的令。118 的每次访问都由我的 ssh118.py 存了请求、输出和摘要。[C05][C06][C07][C08][C10][C20][C49][C26]

## 一、先说结论

1. **精简 K6 的等规模零档合成计时测到了，三棵树各一次完整首组。** 树 C 的 G 为 1,755.30 秒，高于 64 小时规则对应的 1,667.30 秒。树 D 为 1,310.31 秒，低于 64 小时界和主线引用的 1,479 秒，比 48 小时规则对应的 1,235.84 秒高 74.47 秒。树 E 为 1,116.82 秒，比 1,235.84 秒低 119.02 秒。三次的结果格逐字节相同。这些是 118 上的秒数，不是 241 的 G。[C20][C22][C23][C70]
2. **没有换 torch。** 241 上原号 a02 的解释器是 unitraj_cu128，numpy 2.2.6，线程变量都是 1。118 上找到 numpy 2.2.6、torch 2.11.0+cu128 的同版本环境，计时用它，线程变量同为 1。[C04][C14][C19]
3. **AutoBot WOMD 旧表补算 T_off 的执行包备好了，没有发。** 整条请求路径在 118 上用合成表预演，11 项全过。发令差原 CL298 端一句 GO，我够不着那一端。[C44][C49][C13]
4. **HP07 现在谁也受理不了。** 入口要求 a02 的真实退出记录和 MTR 06 的决定，两样都还没有。科研（10）是否还能承接我核实不了，要负责人转一句话。[C55][C05][C06]
5. **进度。** K6 原号 a02 仍在算首组，没有决定。MTR 06 的 C 算到 5,750 窗，外推 02:07 前后算完。139 上 07 的 C 算到 3,357 窗，外推 12 月 20 日 05:41 前后算完。[C05][C06][C10][C11]

## 二、精简 K6 等规模零档合成计时

**环境，实测。**

| 项 | 241 原号 a02 | 118 计时 | 出处 |
|---|---|---|---|
| 解释器 | unitraj_cu128，Python 3.10.22 | /home/thsxw/cl820/venv，Python 3.10.12 | [C04][C14] |
| numpy / torch | 2.2.6 / 2.11.0+cu128 | 2.2.6 / 2.11.0+cu128 | [C04][C14] |
| OMP、MKL、OPENBLAS 线程变量 | 都是 1 | 都是 1 | [C04][C19] |
| CPU | 未在本轮读取 | AMD Ryzen Threadripper 7960X 24 核 | [C19] |

还存在的差异有四项。Python 小版本不同。CPU 型号不同，所以 118 的秒数不能直接当作 241 的 G。118 上有别人的作业，三次计时起止时的 1 分钟负载在 3.5 到 15 之间。合成驱动只建一颗种子的缓存库给三颗共用，三库内存是算术相加，不是实测。[C14][C19][C20][C70]

**规模。** 5,858 窗，3,299,254 个动作，3,247 个可替换窗，一个进程，CPU，输入全部是合成行。计时入口和阶段戳沿用候选代码自己的，驱动是我写的 k6synth_01.py。[C19][C25]

**四棵树各是什么。**

| 树 | 内容 | 状态 |
|---|---|---|
| A | 科研（10）的 CL1327 精简叠加层，盖在 a02 数值树上 | 科研（10）的件，原样 [C27][C39] |
| B | A 加 CL1328 的 NumPy 距离 | 科研（10）的件，原样 [C27] |
| C | B 加两处：距离改走 CL1328 的 menu28.c 单线程向量例程；逐动作核对改成一次数组相减，hypot 和 fsum 不变 | 我组装，未经审查 [C28][C29][C30][C36] |
| D | C 加三处：refit 的 8 目标菜单距离走同一例程；任意目标数和单目标的距离走同一例程；自助抽样的计数矩阵按块缓存复用 | 我组装，未经审查 [C31][C32][C33][C34] |
| E | D 加一处：score_prepared 里逐行的 Top-1 距离和六模态距离改成一次堆叠数组计算，写法取自科研（10）在 CL1328 核过的那一种 | 我组装，未经审查 [C71][C72][C73][C77][C78] |

C、D、E 是计时候选，不是 a02 的替代件，也没有进任何正式路径。

**逐字节核对，全部在 118 的同版本环境下做。**

| 核对 | 结果 | 出处 |
|---|---|---|
| menu28.c 对原距离算法，菜单长 29、30、31 | 输出逐字节相同，摘要与科研（10）记的三个值相同 | [C16] |
| 树 D 的距离对 NumPy 原式，覆盖 gains 能出现的各种形状 | 420,261 个值，0 处不同 | [C21][C35] |
| 计数缓存对现算，refit 菜单距离对原式 | 0 处不同 | [C21][C35] |
| 树 E 的堆叠写法对逐行原式 | 28,259 个值，0 处不同 | [C74][C73] |
| 300 窗探针的结果格摘要，B、C、D、E 四棵树 | 四者相同，f94663fe… | [C74] |
| 全尺寸结果格摘要，C、D、E | 三者相同，f89a2e48… | [C70] |

**计时结果。**

| 运行 | 首组 G（秒） | 说明 | 出处 |
|---|---|---|---|
| B，300 窗探针 | 81.15 | 完整，阶段戳齐 | [C15] |
| C，300 窗探针 | 43.46 | 完整 | [C17] |
| D，300 窗探针 | 37.13 | 完整 | [C21] |
| E，300 窗探针 | 33.91 | 完整 | [C74] |
| B，全尺寸 | 没有测成 | 23:39:01 起跑，我在 768 秒时自己停掉，好让 C 单独计时。没有阶段完成 | [C18][C19] |
| **C，全尺寸** | **1,755.30** | 23:51:52 起跑，完整，退出码 0，墙钟 1,915.76 秒 | [C19][C20][C23] |
| **D，全尺寸** | **1,310.31** | 00:29:11 起跑，完整，退出码 0，墙钟 1,481.02 秒 | [C21][C22][C23] |
| **E，全尺寸** | **1,116.82** | 00:54:57 起跑，完整，退出码 0，墙钟 1,276.64 秒 | [C70][C23] |
| B，全尺寸，补跑 | 还在跑 | 01:17:26 起跑，进程 2627236，单独跑。这是科研（10）原样的那一版 | [C75] |

树 C 全尺寸的分解，实测：

- 单颗缓存库建库 158.16 秒，库 9,686,609,744 字节。[C20][C23]
- 最慢阶段是 score_both，1,364.98 秒。其次 controls 212.23 秒，joint_checked 151.74 秒。[C23]
- 最慢的嵌套项是 refit，411.66 秒。fit 257.72 秒，tap 32.28 秒。[C23]
- 按函数：score_ext 379.00 秒（9 次），逐动作核对 195.35 秒，score_prepared 183.39 秒，ratios 148.30 秒，joint 132.96 秒。[C23]
- 峰值：匿名页加一颗库 20.42 GB。三库按算术是 39.79 GB，在 50 GB 上限内。[C23]

树 D 全尺寸的分解，实测：

- 比树 C 少 444.99 秒，即少 25.4%。refit 少 305.44 秒，ratios 少 102.95 秒，joint 少 67.48 秒，ws 少 55.44 秒，profiles 少 34.85 秒。[C23]
- 没有改的几项两次之间有上下浮动：score_ext 多 30.24 秒，score_prepared 多 12.08 秒。这是同一段代码在别人负载不同时的差，可以当作这台机器上的测量波动。[C23]
- 最慢阶段仍是 score_both，975.56 秒。最慢的嵌套项变成 fit，287.68 秒，refit 降到 106.22 秒。[C23]
- 按函数：score_ext 409.24 秒（9 次），逐动作核对 202.72 秒，score_prepared 195.48 秒，policies.tables 80.63 秒，prepare 73.75 秒。[C23]
- 峰值：匿名页加一颗库 22.27 GB，三库按算术 41.65 GB，在 50 GB 上限内。计数缓存多占了约 1.9 GB。[C23]

树 E 全尺寸的分解，实测：

- 比树 D 少 193.48 秒，即少 14.8%。其中改动的那一项 score_prepared 少 100.61 秒。其余是没有改的代码在两次之间的浮动：score_ext 少 39.51 秒，controls 少 28.66 秒，policies.tables 少 19.40 秒。E 计时那段 118 上别人的负载比 D 那段轻。[C23]
- 最慢阶段 score_both，812.16 秒。controls 197.22 秒，joint_checked 82.37 秒。最慢的嵌套项 fit，257.54 秒。[C23]
- 按函数：score_ext 369.73 秒（9 次），逐动作核对 191.99 秒，score_prepared 94.87 秒，prepare 68.00 秒，joint 65.00 秒。[C23]
- 峰值：匿名页加一颗库 22.24 GB，三库按算术 41.62 GB。单颗建库 157.73 秒。[C23]

**对照预算规则。** 规则是 ceil(I + 133.5 G) + 7200 秒。I 用 a02 在 241 上实测的 615.42 秒。下表的换算由我的 budget_k11_r2.py 从存下的记录算出。[C38][C05][C23][C24]

| G（秒） | 按规则的总时长 | 对 48 小时 | 对 64 小时 | 出处 |
|---|---|---|---|---|
| 1,235.84 | 48 小时规则允许的最大 G | 持平 | | [C11] |
| 1,479 | 主线复核引用的排程界 | | | [C02] |
| 1,667.30 | 64 小时规则允许的最大 G | | 持平 | [C11] |
| 1,755.30（树 C，118 实测） | 242,148 秒，67.26 小时 | 超 69,348 秒 | 超 11,748 秒 | [C23] |
| 1,310.31（树 D，118 实测） | 182,742 秒，50.76 小时 | 超 9,942 秒 | 余 47,658 秒 | [C23] |
| 1,116.82（树 E，118 实测） | 156,912 秒，43.59 小时 | 余 15,888 秒 | 余 73,488 秒 | [C23] |

**这些数字能说什么，不能说什么。**

- 能说：在同版本 numpy 和 torch、单线程、同规模合成输入下，118 上完整首组的秒数是 C 1,755.30、D 1,310.31、E 1,116.82，三次的结果格逐字节相同。树 B 的探针首组是 81.15 秒，树 C 是 43.46 秒，B 比 C 慢。[C15][C17][C20][C22][C70]
- 不能说：241 上的 G 是多少。241 的 CPU 不同，真实行的分布和合成行不同，精简版三库的 I 也没有在 241 上测过。这三项都是未知。
- 不能说：树 E 在 241 上一定进得了 48 小时线。没有改的代码在 D 和 E 两次之间合计差了约 93 秒，E 在 118 上离 1,235.84 秒是 119.02 秒，两者是同一量级。[C23]
- 科研（10）在 CL1328 里给再优化版的覆盖项小计是 1,212 到 1,267 秒，并注明有未测项。我这次测的是完整首组，含那份小计没有覆盖的部分。[C37]
- 树 B 是科研（10）原样的精简加 NumPy 版，它的全尺寸首组还没有测成，补跑见下。[C18]

**我接下来对计时做的事。**

- 树 B 的全尺寸首组在跑，跑完把数字补进下一份。它是经过科研（10）那一轮的原样件，所以它的数字要有。[C75]
- 树 E 里剩下的大项是 score_ext 和逐动作核对。我存了一份 300 窗探针的函数剖析，下一步从它挑改动点，每一步照旧先过逐字节探针再跑全尺寸。[C76][C23]
- 要得到能和真实 G 直接比的数，得在 241 上同机测。现在 241 的主存和 CPU 被原号占着，我不在 241 上起任何东西。[C05][C07]

## 三、AutoBot WOMD 旧表补算 T_off

负责人批准了限定用途，条件是由原 CL298 在原域各顺读一次，不得影响正式主读。[C01]

**备好的东西，都在本机，没有发。**

| 件 | 作用 | 出处 |
|---|---|---|
| toff29_r2.py | 三张表各在内存里解析一次。A 取 S_F0_action_row 不小于 0。复现既有 W2 和 D_A 到 1e-9 才给出 T_off，否则留空 | [C40] |
| arm241_toff_r2.py | 241 上的工作件，结构照搬上次 #9679 那一套。先跑已审的 tables21.arm，再算 T_off。排他建目录，第二次发令被拒，任何失败即停，不重读 | [C41][C50] |
| launch_toff_241.sh、status_toff_241.sh | 发令请求和状态请求，由 build_toff_requests.py 生成，摘要钉在 REQUEST_PINS_TOFF.json | [C43][C44][C45][C46] |
| pc_toff_request.py | 本机发送件，没有运行过 | [C47] |

复现用的既有值取自上次回执的 W2 和我上轮存的未舍入 D_A。[C50][C53]

**核对，实测。**

- 本机合成检查 18 项，0 项失败。[C42]
- 118 上整条请求路径预演，用合成表，11 项全过：发令受理，状态完整，三张表各读一次，T_off 等于独立求和，发布件只有两个键，第二次发令被拒且没有重读，D_A 不符时 T_off 留空，表被改动时停在输入摘要且第三张表没有打开。[C49][C48]

**差什么。** 上一次读这三张表，负责人批的是由 241 原保管端读，本机发送件写明要在源端会话 GO 之后才发。这次裁定写的是由原 CL298 在原域读。原 CL298 端在 Codex 一侧，Claude Code 这边同名的会话 11 月 24 日后没有活动，我没有通往它的通道，也没有给任何会话发过消息。[C51][C52][C01][C13][C58]

我的做法：请负责人把发令请求的摘要转给原 CL298 端，两种办法任选其一。

- 原 CL298 端自己在 241 原域执行这份请求。
- 原 CL298 端回一句 GO，我从本机发一次，之后只查状态。

发令请求 launch_toff_241.sh 的 SHA-256 是 6e595aceae158c298207330a557829311f47ea17c0e75d0410bff6512909966d。[C44]

主线给的读法门槛我照用：T_off 低于约 0.813194 毫米或高于约 1.953927 毫米时读法会变。结果回来我只报每颗和等权的 T_off、既有 D_A 与 W2 的复现标志、行政回执。[C02]

## 四、HP07 的实际承接和调用入口

负责人的安排是优先沿用科研（10）受理，原端接不了再提转任。此前的批示原文是“批准限本次 HP07 由科研（10）在 241 受理”。[C01][C57]

**调用入口，读代码所得。**

- 入口是 hp25.py 的 on_slot，在 241 的 tmux 窗格里、隔离模式的指定解释器下同进程调用，不是从本机发的令。它和 disk26.py 装在 241 的同一个目录里。[C55][C56][C08]
- 它先要 a02 的退出记录，记录里 pending 必须为否，并带真实退出码。[C55]
- 它还要 MTR 06 的终态和决定、现场、排程、成本、配额各对象，并要求 .coord、.slot24、.code、pair1303 四处都还不存在。[C55]
- 时段会过期。协调件在提交前反复核对当前时刻早于 K6 观测和现场凭据两者的有效期，并要求整段运行落在指令有效期内。[C54]

**更正。** 我上一份回报第二节写“下一个时段就是受理人到位的时刻，条件不会过期”，这句是错的。时段和现场凭据都有有效期，过了要重新取得。主线复核已指出，这里正式更正。[C03][C02][C54]

**现场，00:29 实测。**

| 项 | 读数 | 出处 |
|---|---|---|
| a02 退出记录 | 没有，进程 531296 仍是 R | [C05] |
| MTR 06 决定 | 没有，C 还在算 | [C06] |
| 四项行政标志 .code、.coord、.slot24、pair | 全为否 | [C07] |
| 241 上的受理进程 | 没有。tmux 里只有 MTR 06 那一个会话 | [C08] |
| 已装目录 | 协调件和 hp25、disk26、quota26、supply25 都在，时间戳没有变 | [C08] |
| 主存 | 可用 59.72 GiB，比 HP07 下限少 39.98 GiB | [C11][C07] |
| /home 可用 | 1,270,132,756,480 字节 | [C07] |

主存一项：如果 K6 把匿名页和三颗库全部交还，可用约 103.87 GiB，余量 4.18 GiB。这是情景推算，不是实测。[C11]

**实际承接能力。** 我能核到的是 241 上没有受理进程在等。科研（10）那一端现在是否还在、是否备有 on_slot 需要的各对象，我核实不了，原因是它在 Codex 一侧。所以现在不提转任，先问。问法见第七节。[C08][C58]

**最早何时能受理。** 要等三件事：a02 出真实退出记录，MTR 06 出决定，主存够。前两件的时间见第六节。[C05][C06][C11]

## 五、MTR 训练校正的无卡准备，和 139 的接续

**训练校正。** 执行人是原 MTR WOMD 241 会话，协调端的职责是核非敏感回执。CPU 原点已在 12 月 16 日受理，GPU 段和配对段都没有登记。[C59][C60]

原执行端自己列的待办是：隔离导入和分布核对，每颗的耗时和模型证据，现场隔离，容量，朝向，GPU 优先级，实时阶段授权。这些都不占卡，但都是原执行端的事，我不代做。[C61][C62]

主线的两点我照办。训练名单不等于训练校正表，名单齐了不算校正表齐了。S0_replaceable_outside 从已批准的无标签完整性核验里取，不另扫。我的候选里 prelabel 已返回这一项，今晚没有实测值，因为 06 还没有验收。[C02][C69]

Claude Code 这边的“MTR WOMD（241）”会话 12 月 14 日后没有活动，状态是 failed。12 月 16 日以后的执行端在 Codex 一侧。无卡准备有没有人在推，我核实不了，要转话。[C13][C58]

**139 的接续，归协调端的两份文件。**

- 保管规则里 08 的放行要四份：science07、common、facts06、resource。其中写明由协调端提供 06 的实际状态和单独的 common 放行。[C63][C64]
- 我写了生成件 docs139.py，按 custody.py 的规范字段出 facts06 和 common 两份，本机合成自测通过，两种不该放行的输入都被拒。[C68][C64]
- 这两份现在填不了。挑战值是 07 真实复核之后在 139 上生成的，里面有随机数。[C65]
- 生成件从已审的 gate_pc.py 和 builder.py 里取链摘要和两个运行号，custody.py 和 parent.py 的字节变了它就停。[C66][C67][C68]

接续上有一个真的权限问题，见第八节第 2 项。

## 六、实验进度

| 线 | 实测 | 外推 | 出处 |
|---|---|---|---|
| DenseTNT K6 原号 a02，241 | 00:29:43 状态 R。outer、decision-time、budget-close、returned、terminal-fault-a02 都没有。缓存就绪后已过 12.80 小时，这不是 G。两次读数间平均占 7.09 个核 | 48 小时规则的截止是 12 月 20 日 11:31:26 | [C05][C11] |
| MTR WOMD 06，241 GPU0 | 00:29:50 连续完成 5,750 窗，动作 3,084,978，还差 65,808 | 按最近 50 窗的速度，C 约 02:06:52 算完 | [C06][C11] |
| MTR WOMD 07，139 | 139 主机钟 00:26:27，3,357 窗，动作 1,877,280 | 按两次采样间 12.10 个动作每秒，C 约 12 月 20 日 05:40:55 算完 | [C09][C10][C11] |
| HP07，241 | 没有登记，没有受理进程 | 见第四节 | [C07][C08] |
| AutoBot WOMD T_off | 没有读 | 等 GO | [C44] |

外推都只用最近一段的速度，窗的动作数差别大，时点会前后移动。算式在 derive_r3.py，和上一份回报用的是同一件。[C12]

第三模型的日期我不改，仍是主线的 12 月 23 日至 25 日工作估计，负责人要争取的是 12 月 23 日。按上表，139 的 07 是 MTR 路线上最晚的一环。[C02][C01]

## 七、请负责人转的话，合成一次

1. **给科研（10）。** HP07 还由你受理吗。on_slot 需要的认证、现场、排程、成本、配额、分配各对象你手里是否齐。a02 出退出记录、MTR 06 出决定之后，你多久能到 241 的窗格里调用。接不了请直接说，科研（11）再向负责人提转任。[C55]
2. **给原 CL298 端。** AutoBot WOMD 三张旧表补算 T_off 的发令请求已备好，SHA-256 6e595aceae158c298207330a557829311f47ea17c0e75d0410bff6512909966d，在本机 cl1329_keyan11\arm_toff。请你在原域执行，或者回一句 GO 由科研（11）从本机发一次。[C44]
3. **给原 MTR WOMD 241 执行端。** 训练校正的无卡待办现在到哪一步，GPU 段打算在 06 的 C 算完、卡交还之后的哪个时段登记。
4. **给 139 的原操作端。** 07 终态出来后请把事件摘要和挑战值交给协调端，科研（11）据此出 facts06 和 common 两份。

## 八、要负责人定的事

1. **K6 的预算。** 现在不用定。等 a02 按预算停下、又要发精简新号时才会碰到。到时我带着 241 上的同机数字来提。按 118 的数，树 E 落在 48 小时规则内，树 D 要 64 小时规则，树 C 两条规则都不够。C、D、E 都是我组装的计时候选，要发新号得先由独立一端审过选定的那一棵。[C23]
2. **139 那两份协调端文件由谁出。** 交接件写明我不持有 139 的终端回执和 08 的签发。保管规则又写协调端提供 facts06 和 common。我的意见是这两份由我按规范字段生成，交原操作端调用，我不碰签发和入口。如果负责人认为这两份仍该由科研（10）出，说一声即可，我把生成件交过去。[C58][C63]

## 九、接下来

1. 树 B 全尺寸跑完后补数字，随后按剖析继续压树 E 的大项。
2. 05:07 的一次性本机只读核查照设定执行，核 a02 和 MTR 06 的终态，不含签发。
3. MTR 06 的 C 算完、a02 出首组回执，哪个先到先核哪个，随后复测 HP07 的主存、显存、净盘。
4. T_off 等 GO。GO 到了发一次，随后只查状态。

```claims
C01 | sha | T5\cl1329_keyan11\OWNER_20261218_2315.txt | 6b3fff5a196ff482cbab980d89391504683be7becb08bbb988473aabd0957e2c
C02 | sha | T5\cl_mainline_review_da_toff_20261218\REVIEW_DA_TOFF_r2.md | dd48338f6ce8558ccd974d17c14a532bec85760d29786ad6a6c8ab65e134fcee
C03 | sha | T5\cl1329_keyan11\REPORT_DA_TOFF_KEYAN11_20261218_r2.md | 051478771324f7d95f6233606d0c764780ee4446cd327756efa532f9cf834d5d
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9796_10.4.42.241\stdout.txt | 5d07a6bd1ad5ca06cb29fa7566a8dcad24e49ada6d82c16f3c3c01acc5873a00
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9803_10.4.42.241\stdout.txt | 73788ac53f5f0d3b542f786296459f58f402f62e7d390d25f27839b5c3ac75a4
C06 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9804_10.4.42.241\stdout.txt | 287d9d4935bfb66d8c03ccfbc5d180665119c13926f1a5ba2af04f971b9c00d2
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9805_10.4.42.241\stdout.txt | db60dbc6fa0bb7784867f6e1a4fb33aa4d7232b33eee85b01bcfb04421943749
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9806_10.4.42.241\stdout.txt | d34e6f4abd74aa8158f0589605002dc5922234238c4854f9a842e576cfb53539
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\k11c004_139.out | 911313e7a448ad5f3badacd9d4653f39ac8de3bb9e6435032ed5f9b046498560
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\k11c006_139.out | 7e04498acb97e3b6617954d802bed3ac5c7799ee5ab58075b06acdc4cd69b693
C11 | sha | T5\cl1329_keyan11\status\DERIVED_20261219_0030.txt | 8006a6e802820a01de1a6972baac09d9db5acac4d49a0e1c4d57f78c31e313db
C12 | sha | T5\cl1329_keyan11\next29\derive_r3.py | 50a518bd5c79f7e0bf7d1c8255a5c604b19245b0747c112d63716963a7641abb
C13 | sha | T5\cl1329_keyan11\status\SESSIONS_20261219.txt | 08872d226880bd8038c72fc4b63004cc13cfa5f6b8423aaa68e4e6c2dd5fc196
C14 | sha | T5\cl1329_keyan11\k6sim\records\site118_03b.out | 4a78de98325f468a22a91ef3b4e25cd874dec93580179ac345f2bb532aadc6cb
C15 | sha | T5\cl1329_keyan11\k6sim\records\probe118_02.out | 94676e8aed272f249874b9f8505a80ea1ac2717e0156071c4024f14b51e80085
C16 | sha | T5\cl1329_keyan11\k6sim\records\c28_118_01.out | 667e9e7a38c49945fd200d6dc4b077c4b4ce024bf24a8b18362878252473eace
C17 | sha | T5\cl1329_keyan11\k6sim\records\c_118_02.out | 67cfa76e0fb9179f9e08ec3ce1e331d9559e6a9517fc594cbb8a298dd487f2b4
C18 | sha | T5\cl1329_keyan11\k6sim\records\launch118_B01.out | 6896dfe4bd00311077cd11a57018b6e48dfe4c499de7879199db981bf35cd792
C19 | sha | T5\cl1329_keyan11\k6sim\records\launch118_C01.out | 9c3091cc60f8f5c6eb9fa3057b366d961fbd87e501d04f13af47fb0576c62c92
C20 | sha | T5\cl1329_keyan11\k6sim\records\wait118_C01.out | f7f289073caa7e6778a7129464a2ed34f03fc70edeace8161a0b2e5171eb592e
C21 | sha | T5\cl1329_keyan11\k6sim\records\d_118_01.out | e89be57ec2291df894a0dc90bde9d9b10b7782f266fb408c908e42ab3feb126c
C22 | sha | T5\cl1329_keyan11\k6sim\records\wait118_D01.out | d77524689eccc18062c7fc69be7fc4ec885057d6fdd9bd0928a51f1efa3aec14
C23 | sha | T5\cl1329_keyan11\k6sim\BUDGET_CDE_01.txt | 3753195db0259ad9c2e50ffbe151d70914537c77996d7238bd6a8be99533a134
C24 | sha | T5\cl1329_keyan11\k6sim\budget_k11_r2.py | 9f13848494577be33e60b93999a04c10aa64c79a6facfd4c2cbb780e2310022e
C25 | sha | T5\cl1329_keyan11\k6sim\k6synth_01.py | e64452c3dde818a45b35b10df3e0cd8c792f255656cc7b155edcbe546e086080
C26 | sha | T5\cl1329_keyan11\k6sim\ssh118.py | a4acf5cb9b4e198d3c56df08a6678a362e49b0d6a723c8b919657026af030542
C27 | sha | T5\cl1329_keyan11\k6sim\treeB.manifest.tsv | f229891cafe54a5e9595da450b84426698a7dc54be7fb07861ff2eda44dec125
C28 | sha | T5\cl1329_keyan11\k6sim\treeC\make_treeC_01.py | 65690eb0f43a159527dc0850023ce11e3b59867a240108f52f7976e3cba50508
C29 | sha | T5\cl1329_keyan11\k6sim\treeC\files_01\cl240_core.py | 8a968af6224ffb7c0158c508efcbc83421f0444ffccb1ac9d60111e4c42962ab
C30 | sha | T5\cl1329_keyan11\k6sim\treeC\files_01\main_candidate_CL1318.py | 516b670b6e14782f3091b91cc53d68f94a7714b998e9546fa475290cc64ba5f0
C31 | sha | T5\cl1329_keyan11\k6sim\treeC\make_treeD_01.py | d92d06b522823180cb156713fd3557543ea498e7703e789c6b06b6036e6f76e6
C32 | sha | T5\cl1329_keyan11\k6sim\treeC\files_D01\cl240_core.py | beca066fc2fb5d3f193d3e5d080d1c359fffa7c20d23f235f4ab51027a5ad138
C33 | sha | T5\cl1329_keyan11\k6sim\treeC\files_D01\draws.py | edc4aee1d9daab37eff39e51bbb8edecc86116e95ad5dfdb9976284e34c1ee90
C34 | sha | T5\cl1329_keyan11\k6sim\treeC\files_D01\refit19.py | 0b78d074bad8c06c06cef6551ff1426daa2a3274c82657c0db5bf80e85b85e06
C35 | sha | T5\cl1329_keyan11\k6sim\treeC\test_adeD.py | 18677cc184a8de48d01ab4105907e7a83d72e9e53e0df7bf0a3e8fe48bf27193
C36 | sha | T5\cl1328_keyan10\dense\menu28.c | 395f4d8000aa57024d13e7e542d9d3dd839a9ea9745d9dac0a81e0a207de77c4
C37 | sha | T5\cl1328_keyan10\SUMMARY_CL1328_r2.md | 7e6dcb725b5c65bccd6939ac3ee5f1585a5c73164bed599b5a06023110f8aec1
C38 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\budget21_r2.py | 454af4eb3849f0c97e69e46c05374e49416fccf9ce9989982b2a6c5ab2573873
C39 | sha | T5\cl1327_keyan10\dense\OVERLAY_r2.json | 9fb63d33e1e296e942de7127ce5db8cb00f323fef2ec92cfda2363512ab93a09
C40 | sha | T5\cl1329_keyan11\arm_toff\toff29_r2.py | 689f5c71c40b1a485e58d273f2423dc9fd54f95619f9b07f219ad90fce478020
C41 | sha | T5\cl1329_keyan11\arm_toff\arm241_toff_r2.py | ced0e16b7c1f7770d962d5ad4a6c0f1ebf7d6f0b397c481e4fd0c0974e5ad6bb
C42 | sha | T5\cl1329_keyan11\arm_toff\TEST_TOFF29_r2_01.txt | 325fd1307701121c80777ae1b4ec8c297b1f1d681dc9cffd2ce04fa66ba22380
C43 | sha | T5\cl1329_keyan11\arm_toff\build_toff_requests.py | b72272cd90510dfa21a96758a4d761a27c864eba3863411990bd21964b177017
C44 | sha | T5\cl1329_keyan11\arm_toff\launch_toff_241.sh | 6e595aceae158c298207330a557829311f47ea17c0e75d0410bff6512909966d
C45 | sha | T5\cl1329_keyan11\arm_toff\status_toff_241.sh | b2c2ae3df05568c5d17e70457e90a4e5ecf9af33adc6f20ddabd0e4ab8f28e6f
C46 | sha | T5\cl1329_keyan11\arm_toff\REQUEST_PINS_TOFF.json | 47a0f96df40afcd993bebf407d5e2fdace95aba42c413dae05f68afff7445774
C47 | sha | T5\cl1329_keyan11\arm_toff\pc_toff_request.py | dc9fbb5b3537c94a36942bce5624699e29c4981af517dbd7db0c71178b901fa1
C48 | sha | T5\cl1329_keyan11\arm_toff\rehearse_toff_r2.py | 5d637bf3e0f75501dd1527d2ca993ecafb46ff3cbfb6a664c0b124ca6455f9c9
C49 | sha | T5\cl1329_keyan11\k6sim\records\toff_rehearse_02.out | 3fdfbea45997024a84bc61bb7df0838c6f4d2e79a39ceae528c919285292b953
C50 | sha | T5\cl1323_arm241\RECEIPT_9679.json | 55aff196c1efce8552e0afa0de245e4b57facd5cc0e606a9c3c34f5e7001e7ea
C51 | sha | T5\cl1323_arm241\pc_request.py | 1397eb3469cc2a7ca924fde64b8587c777329154861870af8e809119e8534b4b
C52 | sha | T5\cl1323_keyan10\OWNER_ARM.txt | 908810fe571e4e2416ab1df1e58f99417f547a9738c9295f8cdc973983b60adc
C53 | sha | T5\cl1329_keyan11\supp_w2\r2\DA_EXISTING.tsv | 6f206bbf0e42be80b0e007f13e7cb42d0197f967e7cb0bb6b10d5aa091bd3f32
C54 | sha | T5\cl1324_hp_origin\parent24_r2\coordinator24.py | 33b11c2d7ee13271aa2ba49356495a25835bb037bae2a51889ad73dd595daf91
C55 | sha | T5\cl1326_keyan10\hp\hp25.py | c6d9608f2ce0522d409227636b0bcdc7f8af1411940af1650ec31005f7a15a69
C56 | sha | T5\cl1326_keyan10\hp\disk26.py | 9713d3dd26d2b7c9a24e115d38045a7b78b2a9058f9fae1236108cc34955c01a
C57 | sha | T5\cl1324_keyan10\OWNER_HP24.txt | aaa216b6e4dc8b6c129a557554d48b14fc43b9cf1c7a064c81ac0c8992d6a11d
C58 | sha | T5\cl_handoff_keyan11\HANDOFF_KEYAN11_r2.md | c490a93556ff765ebb77a92f0cbfb1c734f8f5845c8ac60cfb7078278ce34985
C59 | sha | T5\cl1308_keyan10\REQUEST_MTR_T_CL1308.md | 5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a
C60 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\REPORT_MT_A02_CLOSED.md | b4a277056f903b863abeefd70944d1cb41376e1316383743b65c3cb7ad950e2e
C61 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_mt241_admin\REPORT_MT241_CL1312_r2.md | 2afea4be7c1c50013aa944d4a4a26287f5e395221998d9f4f51343c1f218d4b5
C62 | sha | T5\cl1312_keyan10\SUMMARY_CL1312.md | 10bc55b0c0bc2359d951ba19ac0b08382fcdc0dbf6032cce48efd37e86c8d3d6
C63 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\custody139\CUSTODY_R2.md | 34b8dbc01659fb205aa99997ac175cafe7b92ab1d636a2f0cab4d8e9a18d51f3
C64 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\custody139\auto139\custody.py | 51d1a944e4f4a2a670ca68e61d78f15f58fbb1915604f16fd147e3d47abf86c8
C65 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\custody139\auto139\parent.py | b4c376c5d1b5c4ed56a32078f307fdd111eca9d4290c5ac9c05918d15f3103fe
C66 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\custody139\auto139\builder.py | 4e9cdcfcd31e353875f31c0575b79dcffe992190415425f4c2feb0fdec9fd185
C67 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\custody139\auto139\gate_pc.py | 9c7d38b067c8aab81b446aec2cd8b972e3550ae9202c372342464fe4a18ae923
C68 | sha | T5\cl1329_keyan11\mt139\docs139.py | c98e55a300d397bf60ec4e2f1c00717ef0fb08abe1e30cca84ec669034d41d74
C69 | sha | T5\cl1329_keyan11\da29\r2\cand\mtr\main.py | a3123cd93e29325d359463056e2b00786f299ff9b43b2b85b518245886dfb609
C70 | sha | T5\cl1329_keyan11\k6sim\records\launch118_E01.out | 0f5289ad84331101426ff19d6857e07495a77ecc58056dfe2c7ee8c58787b816
C71 | sha | T5\cl1329_keyan11\k6sim\treeC\make_treeE_01.py | 97b8e649f04a516be5a14fe3d709976e1e8dd0109a8be0413206d22d643ae5dd
C72 | sha | T5\cl1329_keyan11\k6sim\treeC\files_E01\reader_r2.py | 54ec7b5fbdca31d224443836ac086b1bfdcd02e346e5e5b43e977aa4aea63a77
C73 | sha | T5\cl1329_keyan11\k6sim\treeC\test_prepE.py | c539a503ad004b58b9dc6b820f50a714817519a6993d982f5432b93abc4fc371
C74 | sha | T5\cl1329_keyan11\k6sim\records\e_118_01.out | 1e6b076fa0317ede733aac08df5f8a35ff5cdece025c98a7c3fcaf4a3dc6ceeb
C75 | sha | T5\cl1329_keyan11\k6sim\records\launch118_B02.out | 622416975b165a10e21b2a20d19b1c01a0d9d2896de85373f020a9e1bec03506
C76 | sha | T5\cl1329_keyan11\k6sim\records\prof118_01.out | 520178683d6871cfb9c97862ecc207aea6908dee2593a42063d074df77f3619c
C77 | sha | T5\cl1328_keyan10\dense\verify_world.py | bdf10af88eb8382f34438ad1faf9c9fc6b14a63ada66e9e867605aa6125efb54
C78 | sha | T5\cl1328_keyan10\dense\world28.txt | ad9376f4e033a7a7fd5f766e0df12c36ac61f75174e58a103bdbdc5a8146567f
```
