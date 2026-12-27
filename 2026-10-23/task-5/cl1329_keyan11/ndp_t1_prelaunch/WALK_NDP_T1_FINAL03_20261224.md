# NDPNet T1 首读走查表（定稿）

Tier 3 - 若有错，T1 的一次性真值读取可能在花掉之后失败，或读完才发现缺一项；起跑之前都能改正 [N01]。
Action: none

科研（11），Claude Code，写于 2026-12-24 16:22，台北时间。照统筹 12-24 起跑前六件的第 2、4、5 条 [C190][C191][C192]。**这是定稿。** 负责人已批首读：一次，三颗，不重试 [C193]。起跑还要过第 6 件：正式空跑一次，再只读核 MTR 各进程不在这 8 个核上 [C194]。没有读真数据；241 上只跑了演练（自造真值，读数不看）和不读标签的检查。

**本稿取代定稿候选 02（WALK_NDP_T1_FINAL02_20261224.md，见 [C195]）**；定稿候选 02 是照统筹验收第 2 条 [C01] 和安排第 2、3 条 [C162] 出的，取代过定稿候选 01（见 [C163]）、草稿 03（见 [C02]）、02、01，并进了 r10 的空跑 [C03] 和第 10a 步的检查 [C04]。本稿改五处，其余照定稿候选 02：第 11 行写明 M bind 的正式分支已在包外走过（统筹第 1 条）；第 17 行加跨家族复核第 01 条的答案（统筹第 4 条）；第 19 行加 G_rank 一步的内存上界；第 25b 行加 FDE 读后规则的分支，第二节最后一种状态改写法（统筹第 2 条）；第三、四节照上更新。

**简称。** R = t1_run.py（r7）；S = t1_site.py；E = entry37.py；O = t1_outer.py；P = seal37.py；以上都在 T1 工具包 kit05 里，清单 ad788ba1… [C05]。M = p01 读本包里 cl1257_main/main.py；p01 包清单 4ec1182a… [C06]。演练：r03、r04（12-23 晚，kit03，策略短步数 1、2、3）；r07（12-24，kit04，带先封，先封被 seal36 全拒）；r08（12-24，kit05，带先封，验收七行全过）[C07]；r10（12-24，kit05，只空跑，写死的 8 个核）[C03]。

## 一　走查表

| 步 | 做什么（进程，文件:行） | 读什么 | 留给下一步 | 会在哪里失败；花费前还是后 | 失败丢什么 | 哪次跑过 |
|---|---|---|---|---|---|---|
| 0 | 起跑前，241 上的外层启动方：只读核起跑条件（S5 已收货并经统筹验收；MTR 各进程允许用的核与这 8 个核没有交集；/home 剩余不低于 20 GiB、可用内存不低于 40 GiB）[C08][C09]；建根目录和 admin、launch、code、t1、journal（journal 须是 0700 的空目录）[C10][C11]；放入放行件、会话文件和 S5 投影回执；**用正式会话只空跑一次**，空跑一字不写 [C12] | 241 的 /proc、df、会话 | 空目录树 | 任一不符就停，不起正式；花费前 | 无；日志是空的，这一号要不要换由负责人定 | 门槛照 r08 守候脚本 [C09]；演练模式的空跑：r03、r04、r07、r08、r10。**正式模式的空跑没跑过**：它就是第 2–7 步正式分支的第一次实跑 |
| 1 | O：独占建 exit.json 和 child.txt，S5 那一套线程环境变量全设 1，只启 R 一次，不重试 [C13][C14][C15] | 会话路径和摘要 | 子进程 | exit.json 已在就起不来；花费前 | 无 | r03、r04、r07、r08 |
| 2 | R platform()：用户号、主机名、-I -B、无 GPU、线程变量全 1、解释器路径和摘要、umask、关 core、nice 19 [C16][C17] | 解释器 | 进程设置 | 退出 2，什么也不写；花费前 | 无 | 演练各次 |
| 3 | R session() 正式分支：正式号格式、根目录；absent、fake 为空；五个外部字段、两个投影摘要、放行件摘要都不是演练假值；8 个核且不含 0、1、3；策略 8 线程；内存上限写死 32 GiB；策略步数 null、计时步数 0；end_ns 未过 [C18][C19][C20][C21][C22] | 会话文件 | 会话 | 退出 2；花费前 | 无 | 演练分支各次；**正式分支由第 0 步的正式空跑第一次走** |
| 4 | R run()：根和子目录属主与权限、journal 空、restricted 和 result.json 不在、R 的位置；p01 包与 kit05 两份清单逐件核摘要；正式时核 launch/RELEASE.md 的摘要 [C23][C24] | 部署树、放行件 | — | 退出 2；花费前 | 无 | 清单：演练各次，r10 也核过两层摘要 [C25]；放行件摘要：正式空跑第一次走 |
| 5 | R body()：导入监视；8 个核在允许范围内并绑核 [C26]；torch 线程 1；E.version() 核 7 个入口模块摘要和读本紧凑身份 [C27][C28]；各模块、读本、tables29 的位置；menu28 已编译 [C29]；读本内存上限由 12 GiB 改为 32 GiB [C30]；策略 8 线程，单线程检查 | 部署树里的代码 | 读本各模块（含 tables29）已载入；进程绑在 8 个核上 | 检查不过退出 2；异常退出 1，只有回溯 [C31]；花费前 | 无 | 演练各次；写死的这 8 个核：r10 [C32] |
| 6 | R 配置和证据：环境记录、数值清单；正式时数值清单摘要须等于会话里的值 [C33]；读 launch/S5_PROJECTION.json，closed、restricted 须等于会话，只取 rows、events [C34][C35]；E.evidence_link → bind_pc.compare：号、包、授权件，三个标志为 False，107 行 24 个事件，两个摘要，五个外部字段，正控 [C36][C37][C38] | 数值来源记录、S5 投影回执 | cfg、pin、proof、投影 | 退出 2 或 1；花费前 | 无 | 演练用假值。**r10 在写死的 8 个核、32 GiB 上算出数值清单 aad37f41…，与放行件相同** [C32][C39][C40]；环境记录里没有模式一项，所以正式模式算出的也是它 [C41]。S5 投影回执在本机过了 T1 要用的全部字段检查 [C42]。正式值第一次走：正式空跑 |
| 7 | R：9 个训练文件摘要、10 个绑定输入都在 [C43]；空跑在此打印一行退出 [C12] | 训练文件 | — | 退出 2；花费前 | 无 | 演练各次；r10 打印 9 和 10 [C44] |
| 8 | R 写 admin/environment.json（只许新建）[C45]；建 FormalTruth，不打开任何文件 [C46][C47]；Journal（0700、空）[C11]；**写日志 begin** [C48] | — | begin 记录；这一号从此用掉 [C49] | 写盘失败；花费前，无颗用过 | 这一号；三颗都没动 | 演练各次（建的是 SyntheticTruth） |
| 9 | E.bind：再核 version()、identity、数值清单、来源记录；training30.bind；PaperSummary、Runtime、Receipt、parent30.bind [C50][C51] | — | once | 异常接住，写 result.json，退出 1 [C52][C53]；花费前 | 这一号 | 演练各次 |
| 10 | once()：装上 P、win35、flags31、fde33 [C54] → handoff → M execute 前段：out 不在、只许全预算 [C55][C56] → adapter_r3.before → audited_inputs → evidence_link 用正式值再核一次 [C57][C58][C59][C60] | proof | linked | 同上；花费前 | 这一号 | 演练用假值；同一个 evidence_link 在第 6 步由正式空跑用正式值核过；adapter 对正控只核 64 位十六进制和相等 [C61] |
| 11 | M bind：名册、缓存、特征、折号、三份账本；产量 5,858 窗、3,299,254 个动作 [C62][C63] | 241 上的无标签输入和账本 | ordered、dbs | 不符；花费前 | 这一号 | 演练 r03、r04、r07、r08 在 241 真实输入上走的是演练那一支：82 行跳过，109 行就返回，后面的正式分支都没走 [C196][C198][C197]；正式空跑在 R 352 行就返回，也走不到 M bind [C199]。**统筹第 1 条补上了**：第 2d 步在 5,858 窗上逐窗核 82 行的条件，三个必须不通过的改动都被拒 [C200][C201]；第 2e 步用正式配置调真的 M bind 一次，走完正式分支（三份账本、S0/F0 扫描、次序、检查点），返回 5,858 窗、3,299,254 个动作，用时 271.3 秒 [C202][C203][C204] |
| 12 | 三颗训练表：bound_table；Fetch 每个训练文件只许读一次 [C64][C65][C66][C67] | 241 训练文件 | 三颗的表 | 不符；花费前（第一颗 reserve 在其后） | 这一号 | r03、r04、r07、r08 |
| 13 | M out.mkdir [C68] | — | restricted/ | 已存在、权限；花费前 | 这一号 | 演练各次 |
| 14 | 第一颗：E 在内存记 used [C69]；S Host.reserve 核次序（只许 06、07、08 依次）、核此颗没有 reserve 记录，**写日志 reserve-<颗>（从这里开始花费）**，然后取真值流 [C70][C71][C72][C73] | 日志 | reserve 记录 | 写日志失败；在花费点上 | 见第二节 | 演练（自造真值）；r08 三颗都写了 reserve、accepted、closed [C74] |
| 14b | S 301 行：reserve 记录写下之后，写 admin/log.jsonl 一行并 fsync，不接异常 [C170][C171] | — | 日志一行 | 写盘或 fsync 出错；**花费之后、建来源之前** | 该颗算用过而没读到真值 | 出错那一支没走过（跨家族复核第 02 条）；同一块盘刚写成 reserve 记录；2b 时 /home 可用 580,486,108 KiB [C172] |
| 10a | **FormalTruth.plan**，第一次取流时建 [C75]：读定位文件、名册、缓存，各按绑定摘要 [C76]；解析定位文件，须 5,867 项（165 行）[C77]；名册每行 anchor 20、sdc_id 整数且等于 roster 第一项（170–171 行）；缓存每行 cached、下标不重复且在 0–5866（178–179 行）；窗号在名册里（180 行）；定位项的 scenario_id、sdc_id，路径在真值根下、.pkl、不重复，摘要格式（181–185 行）[C78]；两边 5,858 窗且集合相同（190 行）；顺序、折号摘要（192–193 行）[C79] | 定位文件、名册、缓存 | 计划在内存，三颗共用 | 任何不符；**在 reserve-20261006 之后** | 第一颗算用过而没读到真值 | **12-24 在 241 上走全了**。第 10a 步检查：kit05 原样的 plan 在真实名册和缓存上跑完 5,858 窗，12 个必须不通过的改动都停在预定那一行 [C04][C80]；那次定位文件换成了由名册造的替身 [C81]，159 行没打开真文件，162–164 行解析的是替身，定位文件只 stat 过一次 [C82]，所以当时只剩 165、181–185 行没走过。**第 2b 步补上了**：kit05 原样的 plan 打开真实的定位文件、名册、缓存，5,858 窗 [C165]，顺序摘要、折号摘要与配置相同 [C166][C167]，包外只开这三份、场景根下 0 次 [C164]，两个必须不通过的改动停在 192、193 行 [C168][C189]；定位文件前后 stat 相同 [C169]。旁证（不是 NDPNet 走过）：这几行与 DenseTNT 首读 provider24 的对应行逐字相同 [C83][C84][C85]，定位文件、名册、缓存的路径和摘要相同 [C86][C87][C88][C89]；DenseTNT 的真值来源只在 241 上建，用的是同一个解释器 [C90][C91][C92]；统筹也写明 DenseTNT 已在同一份定位文件上过了这一步 [C93] |
| 16 | 逐窗读场景 read_world：按摘要打开、反序列化，核窗号与自车号，第 20 帧有效，位置和朝向与名册 pose 逐位相同，取 30 帧 [C94]；任何异常改报 source HOLD [C95] | 241 真值场景 | 每窗 valid、y | **花费后** | 整个首读，不重试 [C96] | **NDPNet 没走过**：演练从不建正式来源 [C97]。旁证：与 provider24 的 read_world 逐字相同，只差元组拆包 [C98]；DenseTNT 首读在 241 上用同一解释器读过同一批场景，跑完 [C99]。那时的 numpy 等包版本，我没有核 |
| 17 | scoring：逐窗取真值、独算 ADE 核对、门槛、比率、投影、两个视图各拟合一次、逐窗写行 [C100][C101][C102]；读本内存上限 32 GiB [C30] | 真值、行 | 行和部件在内存 | 任何异常、内存超限；花费后 | 整个首读 | 演练自造真值；r08 峰值 16,974,884,864 字节，在 22,372,084 KiB 之下 [C103]。跨家族复核第 01 条（未来帧无效的窗被跳过）：资格回执已核，文件在，窗数 5,858（241 记录 #11465）[C191]；NDPNet 预计跳过 0 窗 [C209]；读后报实际跳过的窗数 [C214] |
| 12a | P 先封：policies.run 入口把本颗三件写到 early_seal/<颗>/，再写 SEAL.json；正式写完后比对写 compare.json；写之前查无坐标和逐帧误差；每步接住异常只记 LOG [C104][C105][C106][C107] | 内存中的行 | 五个文件 | 不抛 | 只丢先封件 | 失败支：r07 三颗被 seal36 拒，后面照常跑完 [C108]；成功支：r08 三颗都在第一次策略训练之前封上、比对相同 [C109][C110] |
| 19 | 策略训练 policies.run，8 个线程，全步数 [C111][C112] | — | controls | 异常；花费后 | 整个首读 | 演练只跑短步数 1、2、3 [C113]。**全步数、8 线程在 NDPNet 上没跑过**；S5 跑过全步数但是 1 个线程 [C114]。旁证：DenseTNT T1 用同一份策略代码（policies.py、core.py 摘要相同）和代码默认的 8 线程跑完 [C115][C116][C117][C118]。G_rank 一步的内存上界（统筹 15:20 第 3 条）：每步至多 539,712 行 [C211]；这么多行的一步在 r10 根里实测不抬高峰值 [C223]，上界取表建好后的峰值减底，2,552,816 KiB [C220]；加 r08 整链峰值 16,577,036 KiB [C103]，不超过 19,129,852 KiB（18.24 GiB），是 32 GiB 的 57%；推算见报告 [C221] |
| 20 | flags31、win35、fde33 写字段；出错记 null 和 LOG，不抛 [C119][C120] | — | 行里的字段 | 不抛 | 只丢这些字段 | 演练各次 |
| 21 | private：建颗目录，写 actions.jsonl（只许新建）、components.npz、seed.json [C121][C122][C123]；P 比对先封 | — | 三个文件 | 盘满、字段核对；花费后 | 整个首读 | 演练各次 |
| 22 | accept：S 写 accepted-<颗>；退出 reserve 时要求 accepted 已在，再写 closed-<颗> [C124][C125][C126] | seed.json 摘要 | 两条记录 | 花费后 | 整个首读 | 演练各次 |
| 22b | S 319 行：accepted 记录写下之后，写日志一行，不接异常 [C173] | — | — | 出错；花费后 | 有 accepted 无 closed，Runtime 没收下该颗回执；日志若一直写不进，R 433 行也过不去，result.json 写不出 [C174] | 出错那一支没走过（跨家族复核第 02 条） |
| 23 | 第二、三颗：同第 14、16–22 步；计划只建一次 [C75] | 同上 | 同上 | 同上 | 已读的各颗 | 演练各次 |
| 24 | 三颗 closed 之后：按摘要重读三颗 [C127]，joint [C128]，主表 [C129]，写 joint.json、restricted_summary.json [C130]；主表先只交给内存里的汇总件（M 419 行）[C175]；**接着就在 M 里跑 tables29 算补充表（M 423 行），只接六类异常（M 424 行）** [C176][C177] | 盘上三颗 | 内存里的主表和补充表 | tables29 抛出六类以外的异常（例如 need 的 RuntimeError）时 M 退出，**日志里没有 primary**，joint.json 已在；花费后 | 无新花费；t1_rejoin2 可在新的旁目录补做，原目录只读，不读真值 [C134][C135] | 演练各次（成功那一支）；补做在本机通过 [C136]；异常那一支没走过（跨家族复核第 15 条） |
| 25 | M 返回之后，交件函数才把主表交给收件方 → accept30 → S 写日志 primary（same_pass.py 121 行，receive30.py 32、34 行）[C178][C179][C180][C131][C132][C133]；再交补充表 → S 写日志 supplement [C137][C138] | 同上 | 日志 primary、supplement | 补充表的异常接住；花费后 | 补充表 | 演练各次。定稿候选 01 把 primary 写在第 24 行、tables29 之前，先后写反了 |
| 25b | once 的 with 块退出时，fde33 读回各颗 FDE 记录，合并后写 FDE 的 joint（fde33.py 355 行）[C181]；通过的颗取自各颗 FDE 记录自己（fde33.py 225 行）[C182]；缺一颗记录时总状态改成 failed，但已算出的两颗合并值不清（fde33.py 248 行）[C183] | 各颗 FDE 记录 | FDE 合并文件 | 不抛；花费后 | 只丢 FDE 合并；判读时通过的颗以主 joint 的 passing 为准，FDE 合并的状态不是 complete 就不读它的合并值；**分支：缺记录的那一颗在主 joint 里本来没过门槛时，FDE 合并值也先不读，报主线总表判** [C205][C206] | r08 三颗齐全那一支；缺一颗那一支没走过（跨家族复核第 05 条） |
| 26 | once 收尾核对 [C139]；R 写日志 complete，记下各 LOG、峰值、用时；在 241 上跑 t1_judge_r2，只出状态行；写 result.json [C140][C141][C142][C52] | — | result.json | 判读异常接住；写盘失败只丢 result.json | — | 演练各次 |
| 27 | O 等子进程结束，写 exit.json：退出码、起止、历时、峰值、CPU 秒 [C143] | — | exit.json | — | — | 演练各次 |
| 28 | 收货：ndpx3 导出，只读它点名的文件，不读 early_seal；访问日志照登记补记 | joint.json 等 | 导出件 | 只读 | 无 | r08：只开了点名的 10 件，四种塞入先封件都被拒 [C144][C145] |

## 二　某颗在花费之前停下，会不会被记成用过

只有日志里的 reserve-<颗> 把一颗记成用过；E 的 used 只在内存里，进程一死就没了 [C146]。这一号在第一次启动时就用掉，目录不再复用 [C49]。

| 停在哪里 | 日志里有什么 | 哪几颗算用过 | 还能不能再跑 |
|---|---|---|---|
| 第 0 步正式空跑不过 | 什么也没有；空跑不写日志 [C12] | 无 | 三颗都没动；这一号要不要换，由负责人定 |
| begin 之前（第 1–7 步） | 什么也没有；检查不过退出 2 [C147]，异常退出 1，只有回溯 [C31] | 无 | 同上 |
| begin 之后、reserve-20261006 之前（第 8–13 步） | begin；result.json 里 spent 为空 [C148] | 无 | 同上 |
| reserve-20261006 之后、第一次读到真值之前（第 10a 步） | begin、reserve-20261006 | 第一颗 | 第一颗已用。修正案要求第一次查之前先写访问记录 [C149]，也要求先做完能做的无标签检查 [C150]：第 10a 步已在 241 上用真实定位文件走全（见第一节） |
| reserve 记录写下、写日志一行出错（第 14b 步） | begin、reserve-<颗> | 该颗 | 没读到真值；还能不能另读，由负责人定 |
| reserve 记录和 .done 都建了，最后一次目录 fsync 出错（S 89–90 行）[C184] | 记录和 .done 都在；result.json 的 journal 没有这一条，spent 却有（S 92、96 行）[C185][C186] | 该颗，以盘上 .done 为准 | 没读到真值；同上。两处不一致时按盘上 .done 认，不按 journal 那一栏 |
| reserve 记录写了，.done 没建成 | 只有记录文件 | 程序不算（committed 只看 .done）[C186] | 没读到真值；算不算占用由负责人定 [C207] |
| 某颗评分中途 | 该颗及之前各颗的 reserve | 已 reserve 的各颗 | 不重试 [C96] |
| 三颗都 closed 之后 | 三颗的 reserve、accepted、closed | 三颗 | 第 24–25 步可在旁目录补做 |

## 三　241 上跑过的

- r01（12-23，kit02，单核）停在第一颗，r02 没起，负责人同意 [C151]。
- r03、r04（12-23 晚，kit03）：两份都跑完；r03 合并判读通过，r04 拿掉增补，合并投影单独报失败，照设计 [C152][C153]。
- r05 没起跑（凑不出 8 个空闲核，按设计退出 6）；r06 按 S5 变慢的规定停下，已报 [C154]。
- r07（12-24，kit04）：跑完，rc 0；三颗的先封都被 seal36 拒掉，正式写出不受影响 [C108]。
- r08（12-24，kit05）：09:33:42 起跑，10:53:44 整链结束，rc 0；验收七行全过 [C155][C156][C157]。
- r10（12-24 11:46，kit05）：只空跑一次，写死的 8 个核、32 GiB，退出码 0；数值清单 aad37f41…，与放行件相同；空跑后 journal、admin 都空，正式根不存在 [C32][C158][C159]。
- 第 10a 步检查（12-24 11:48，在 r10 的根里）：通过；护栏拒绝 0 次，根和解释器之外只打开了名册和缓存 [C80][C160]。
- 第 2b 步（12-24 14:12，在 r10 的根里）：通过；护栏拒绝的只有三个探针，根和解释器之外只打开了定位文件、名册、缓存 [C164][C187]。
- 第 2c 步（12-24 14:13，只读 r08 受限件，只数个数）：通过；个数见证据清单定稿候选 02 第 37 号 [C188]。
- G_rank 一步的内存上界（12-24 15:23，在 r10 的根里，241 记录 #11464）：见第 19 行 [C211][C221]。
- 第 2d 步（12-24 16:12，在 r10 的根里，241 记录 #11466）：通过；82 行的条件逐窗核过 5,858 窗，三个必须不通过的改动都被拒 [C200][C201]；护栏拒绝 0 次，根和解释器之外只打开名册、缓存、特征三份 [C210]。
- 第 2e 步（12-24 16:13–16:18，在 r10 的根里，241 记录 #11467）：通过；真的 M bind 用正式配置走完正式分支 [C202][C204]；护栏拒绝 0 次，根和解释器之外只打开三份账本、它们的清单、落地记录和三份无标签输入 [C212]。

## 四　放行前仍开着的

1. 放行件的〔批〕各格：已填进放行件定稿（最晚起跑时间、clearance、首读批示、起止时间）。
2. 第 3、4、6 步的正式分支：由第 0 步正式空跑第一次走；不过就退出 2，不花费。
3. 第 10 步用正式值过 adapter：在 begin 之后、第一颗 reserve 之前；失败用掉这一号，不用颗。同一个 evidence_link 在第 6 步由正式空跑核过。第 11 步 M bind 的正式分支已由第 2d、2e 步在包外走过（见第三节）。
4. 第 10a 步：已在真实定位文件上走全（第 2b 步）；花费之后第一次打开的场景文件在第 16 步。
5. 第 16 步读场景、第 19 步全步数 8 线程策略训练：NDPNet 没走过，在花费之后；都只有 DenseTNT 的旁证。
6. K3a、K3b 跨颗转移的程序：照统筹第 4 条，等 T1 跑起来再写，不挡首读 [C161]。
7. 跨家族复核找出的花费之后才会出错的步骤：统筹 15:20 定了，第 02、05 条不改正式程序，照披露和读后规则办 [C213]。主线总表分了三类：读数口径上要写的，第 01、04、11、09 条 [C214]；只在发生时才写的运行事故，第 02、03、16 条 [C215]；收货时核的，第 06、07、13、14 条 [C216]。
8. 跨家族复核第 01 条：资格回执已核，文件在，窗数 5,858（241 记录 #11465）[C191]；NDPNet 预计跳过 0 窗 [C209]；读后报实际跳过的窗数。
9. 主线总表看过 2a 的不同，不挡起跑 [C217]。dev35.tar.sha256 由 M 33 行读进一张“文件名到摘要”的表，36 行逐个核 34 行点名的各件 [C218][C219]；首行整包那一行在表里，但没有哪一行去查它（统筹第 3 条，答话写进给统筹的报告）。

```claims
C01 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_S5_FINAL_20261224.md | 5 | contains "写明 10a 只剩 t1_site.py 165、181–185 行没走过"
C02 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_DRAFT03_20261224.md | deb4db1b75b1132e893d2243231ab2f834e8068ff666611203dd59cd7ba377d8
C03 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 13 | contains "INVENTORY_MATCH yes aad37f41e1d141f8017f0a7a96cea5fcfbfc17d3026cd053ba05ab384fa3f880"
C04 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 29 | contains "CHK10A_RESULT PASS base True mustfail 12 of 12 dense True deny_opened 0 standin_calls 13"
C05 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\FILES.json | ad788ba155265eb8c74ba2f0284a59800352fbb469db9f550aaabdaa18576af6
C06 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\FILES.json | 4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952
C07 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 52 | contains "ACC_RESULT PASS {'E1': 'PASS', 'E2': 'PASS', 'E3': 'PASS', 'E4': 'PASS', 'E5': 'PASS', 'E6': 'PASS', 'E7': 'PASS'}"
C08 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 6 | contains "起跑条件改成：S5 已收货并经我验收，MTR 已让出这 8 个核，内存和磁盘够。"
C09 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\sup_t1s8_01.sh | 85 | contains "MemAvailable"
C10 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 223 | contains "for d in ('admin', 'launch', 'code', 't1'):"
C11 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 70 | contains "stat.S_IMODE(st.st_mode) == 0o700, 'journal dir')"
C12 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 7 | contains "training catalogue and the nine training-file digests, presence of the ten bound inputs) and prints one line; it writes"
C13 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_outer.py | 14 | contains "fd = os.open(exit_file, os.O_WRONLY \| os.O_CREAT \| os.O_EXCL \| os.O_NOFOLLOW, 0o600)"
C14 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_outer.py | 16 | contains "env.update(CUDA_VISIBLE_DEVICES='', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1',"
C15 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_outer.py | 20 | contains "p = subprocess.Popen([sys.executable, '-I', '-B', str(root / 't1/t1_run.py'), session, digest],"
C16 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 118 | contains "need(os.getuid() == os.geteuid() == 1000090 and socket.gethostname() == 'newslab-server-241', 'host')"
C17 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 121 | contains "need(sys.executable == PY and sha(Path(PY).read_bytes()) == PY_SHA, 'interpreter')"
C18 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 140 | contains "need(FORMAL.fullmatch(att) is not None, 'formal attempt')"
C19 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 149 | contains "need(s['absent'] == [] and s['fake'] == [], 'formal: nothing absent, nothing fake')"
C20 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 154 | contains "need(token(s['release_sha256']) != fake('release'), 'formal release')"
C21 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 170 | contains "need(s['worker_bytes'] == FORMAL_BYTES and s['policy_steps'] is None and s['timing_steps'] == 0,"
C22 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 176 | contains "need(type(s['end_ns']) is int and s['end_ns'] > time.time_ns(), 'end')"
C23 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 227 | contains "need(not os.path.lexists(out) and not os.path.lexists(root / 'admin/result.json'), 'fresh root')"
C24 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 233 | contains "need(sha((root / 'launch/RELEASE.md').read_bytes()) == s['release_sha256'], 'release file')"
C25 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 6 | contains "FILES_JSON 4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952 ad788ba155265eb8c74ba2f0284a59800352fbb469db9f550aaabdaa18576af6"
C26 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 258 | contains "need(set(s['cpus']) <= os.sched_getaffinity(0), 'cpus not allowed')"
C27 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\entry37.py | 49 | contains "for name,h in MODULES.items(): need(sha(Path(sys.modules[name].__file__).read_bytes())==h)"
C28 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\entry37.py | 52 | contains "need(len(code)==65 and sha(raw)==READER==bind_pc.READER==training30.READER==env_link_pc.READER)"
C29 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 275 | contains "need(sys.modules['cl240_core']._ADE28 is not None, 'menu28 compiled')"
C30 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 283 | contains "kernel.RSS_LIMIT_GB = s['worker_bytes'] / 2 ** 30"
C31 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 42 | contains "Exit codes: 0 once() returned (result.json written); 1 fault (after the journal 'begin': result.json written; before it:"
C32 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 10 | contains ""cpus": [8, 11, 15, 16, 17, 18, 21, 22], "dry": "ok""
C33 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 314 | contains "need(sha(inv) == s['numeric_inventory_sha256'], 'numeric inventory')"
C34 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 335 | contains "need(p['closed'] == s['projection']['closed'] and p['restricted'] == s['projection']['restricted'], 'S5 receipt')"
C35 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 336 | contains "rows, evs = p['rows'], p['events']"
C36 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 344 | contains "t.evidence_link(cfg, proof, checked, proj, inv, code_map)"
C37 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\bind_pc.py | 102 | contains "need(projection['release'] is projection['certified'] is projection['zero_proven'] is False,'raw projection')"
C38 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\bind_pc.py | 108 | contains "need(evidence['k6_receipt']==cfg['positive_control'] and evidence['method']=='S5','independent acceptance')"
C39 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 8 | contains ""worker_bytes": 34359738368"
C40 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_DRAFT01_20261224.md | 58 | contains "aad37f41…（全长见 C60"
C41 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 302 | contains "envdoc = dict(host='241', python=sys.version.split()[0], numpy=np.__version__, torch=torch.__version__,"
C42 | line | T5\cl1329_keyan11\ndp_s5_port\l241\run_receipt_p01_01_run01.txt | 4 | contains "T1_FIELDS match=True rows_107=True events_24=True closed=True restricted=True flags_false=True hex=True"
C43 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 350 | contains "need(all(p.is_file() for p in bound) and len(bound) == 10, 'bound inputs')"
C44 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 10 | contains ""bound_inputs": 10, "compiled": true"
C45 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 359 | contains "with open(root / 'admin/environment.json', 'xb') as f:"
C46 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 372 | contains "truth = site.FormalTruth(main, cfg)"
C47 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 150 | contains "opened only after reserve-<first seed> is committed.  Not exercised by any rehearsal."
C48 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 377 | contains "journal.commit('begin', dict(pin=pin, mode=s['mode'], package=s['package_sha256'], kit=s['kit_sha256'],"
C49 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 14 | contains "is spent by its first start: the root, journal and output folder are created once and never reused."
C50 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\entry37.py | 135 | contains "training=training30.bind(cfg,pin,train_refs=train_refs,source_match=source_match,"
C51 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\entry37.py | 140 | contains "handoff,state=parent30.bind(cfg,pin,rt,out,receipt.first,receipt.extra)"
C52 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 434 | contains "with open(root / 'admin/result.json', 'x', encoding='utf-8') as f:"
C53 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 395 | contains "except BaseException as exc:"
C54 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\entry37.py | 143 | contains "with seal37.attached(main,out), win35.attached(main), flags31.attached(main), fde33.attached(main,out):"
C55 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 364 | contains "need(pin==identity(cfg) and not out.exists(),"
C56 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 365 | contains "need(not short,"
C57 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 372 | contains "adapter_r3.before(runtime,cfg,pin)"
C58 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\adapter_r3.py | 16 | contains "e=runtime.audited_inputs(digest(pin))"
C59 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\entry37.py | 90 | contains "evidence_link(self.cfg,e,*self.link)"
C60 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\adapter_r3.py | 29 | contains "fixed_history_pc.review(runtime,config,e,pin)"
C61 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\adapter_r3.py | 11 | contains "need(isinstance(v,str) and re.fullmatch('[0-9a-f]{64}',v) is not None)"
C62 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 379 | contains "ordered,dbs=bind(cfg,stack,dense=dense)"
C63 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 104 | contains "==(5858,3299254),"
C64 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 388 | contains "table=runtime.bound_table("
C65 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\training30.py | 172 | contains "table = _decode(seed, row, self._fetch)"
C66 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\training30.py | 187 | contains "need(self._next == 9)"
C67 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 353 | contains "need(name in self.names and name not in self.taken, 'training fetch')"
C68 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 396 | contains "out.mkdir(mode=0o700)"
C69 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\entry37.py | 105 | contains "self.used.add(seed)"
C70 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 298 | contains "need(p == self.pin and scope == 'T1' and i < 3 and seed == SEEDS[i] and self.current is None)"
C71 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 299 | contains "need(not self.journal.committed('reserve-' + str(seed)))"
C72 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 300 | contains "self.journal.commit('reserve-' + str(seed), dict(seed=seed, truth=self.truth.kind, pid=self.pid))"
C73 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 302 | contains "src = self.truth.stream(seed)"
C74 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_admin_01_call01.txt | 27 | contains "["20261008", "sealed"], ["20261008", "compare equal"]"
C75 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 224 | contains "if self.rows is None:"
C76 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 159 | contains "release = bound_bytes(LOCATOR_FILE, RELEASE)"
C77 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 165 | contains "need(type(loc) is dict and len(loc) == 5867)"
C78 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 184 | contains "need(p.parent.parent == Path(TRUTH_ROOT) and p.suffix == '.pkl' and str(p) == v['path'])"
C79 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 193 | contains "need(ident([[v[1], self.main.common.fold_of(v[1])] for v in seq]) == cfg['folds'])"
C80 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 11 | contains "BASE plan passed rows 5858"
C81 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\chk10a_01.py | 5 | contains "t1_site's module-level bound_bytes is wrapped so that the locator file is never opened; plan gets a stand-in built from"
C82 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 3 | contains "LOCATOR_STAT size=4888633 mtime=2026-12-06 00:06:05.408293361 +0800"
C83 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\provider24.py | 68 | contains "need(type(loc) is dict and len(loc) == 5867)"
C84 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\provider24.py | 85 | contains "need(v['scenario_id'] == sid and str(v['sdc_id']) == ego)"
C85 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\provider24.py | 87 | contains "need(p.parent.parent == Path(ROOT) and p.suffix == '.pkl' and str(p) == v['path'])"
C86 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\provider24.py | 22 | contains "LOCATOR_FILE = '/home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json'"
C87 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\provider24.py | 25 | contains "RELEASE = '6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588'"
C88 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 38 | contains "RELEASE = '6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588'"
C89 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 24 | contains "DENSE paths_equal True True digests_equal True True bytes_equal True True"
C90 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\worker24.py | 14 | contains "'241':('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python','181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8')}"
C91 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\worker24.py | 100 | contains "need(sys.executable==u['python'])"
C92 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\worker24.py | 188 | contains "if host=='241':"
C93 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_DRY_10A_20261224.md | 10 | contains "DenseTNT 已在同一份定位文件上过了这一步"
C94 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 215 | contains "need(np.isfinite(pose).all() and np.array_equal(xy0, np.asarray(pose[:2], dtype=xy0.dtype)))"
C95 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 236 | contains "raise RuntimeError('NDPNet T1 source HOLD') from None"
C96 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 363 | contains "No retries."
C97 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 18 | contains "(formal only, never constructed in a rehearsal): provider24's locator plan and converted-scene reader, unchanged in"
C98 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\provider24.py | 137 | contains "need(np.isfinite(pose).all() and np.array_equal(xy0,np.asarray(pose[:2],dtype=xy0.dtype)))"
C99 | line | T5\cl1329_keyan11\REPORT_TOTAL_KEYAN11_20261222_r6.md | 361 | contains "历时 14.21 小时，CPU 合计 62.66 核时，平均 4.41 核，峰值内存 21.3 GiB"
C100 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 401 | contains "p,z=scoring("
C101 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 197 | contains "ls,lw,valid,gt=provider.read(seed,w)"
C102 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 227 | contains "result=r.fit(scenes,actions,targets,speeds,design,train)"
C103 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 33 | contains "E5 exit_rc 0 maxrss_kib 16577036 limit_kib 22372084 result_peak_bytes 16974884864"
C104 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 11 | contains "when main.scoring calls policies.run (before the policy training starts)"
C105 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 20 | contains "writes <out>/early_seal/<seed>/compare.json"
C106 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 25 | contains "Every step is in try/except: a failure is logged in LOG"
C107 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\seal37.py | 123 | contains "if not (all(clean_row(s) for s in scenes) and clean(rest)"
C108 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s7_01_call01.txt | 19 | contains "ROW E2 PASS"
C109 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 9 | contains "s_before_first_policy_start 65.3"
C110 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 14 | contains "ROW E1 PASS"
C111 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 237 | contains "extra=(policies.smoke if short else policies.run)"
C112 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 68 | contains "POLICY_THREADS = 8"
C113 | line | T5\cl1338_ndp_t1_prep\SUPP01_NDP_T1_RUNTIME_20261223.md | 24 | contains "只把策略训练的步数换成本机快版用过的 1、2、3"
C114 | line | T5\cl1338_ndp_t1_prep\DISPATCH_NDP_T1_PREP_20261223.md | 22 | contains "S5 在进程里设成 1"
C115 | line | T5\cl1338_ndp_t1_prep\DISPATCH_NDP_T1_PREP_20261223.md | 26 | contains "DenseTNT T1 的策略训练用的是代码默认值，读本里默认是 8"
C116 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\LAYOUT.tsv | 23 | contains "23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455"
C117 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455
C118 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\core.py | 9650470ad37c7748c40030811652e6c4d6b6f3ddbe8eac18847f3b7f6b25743a
C119 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\flags31.py | 65 | contains "d['N6_abstain'] = d['S_eligible'] = None"
C120 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\flags31.py | 19 | contains "LOG = []"
C121 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 403 | contains "receipts[seed]=private(out,p,z)"
C122 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 331 | contains "with rows.open("xb") as f:"
C123 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 338 | contains "meta.write_bytes(encode(dict(p,rows=l.digest(rows),components=l.digest(path))))"
C124 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 404 | contains "runtime.accept(seed,receipts[seed])"
C125 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 318 | contains "self.journal.commit('accepted-' + str(s), dict(seed=s, private=h))"
C126 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 309 | contains "self.journal.commit('closed-' + str(seed), dict(seed=seed))"
C127 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 344 | contains "need(l.digest(path)==pin,"signed seed")"
C128 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 410 | contains "j=joint("
C129 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 414 | contains "paper=paper1309.build(j,private_decomp)"
C130 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 417 | contains "(out/"restricted_summary.json").write_bytes(encode(disclosure(j)))"
C131 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 419 | contains "need(receive(pin,paper) is True,"
C132 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\accept30.py | 80 | contains "need(self.take_primary(scope,pin,model,passing,rows) is True)"
C133 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 332 | contains "self.journal.commit('primary', dict(pin=pin, passing=list(passing), rows=[list(r) for r in rows]))"
C134 | sha | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_rejoin2.py | bbdd5774866eca44d0c11cf414b1ca43b8aeab74a4f5b21739c2b9e5ecf45154
C135 | line | T5\cl1329_keyan11\ndp_t1\r4\host241\t1_rejoin2.py | 19 | contains "Never into the original root: a NEW sibling root <original root>_rejoin_rNN"
C136 | line | T5\cl1329_keyan11\ndp_t1\r4\test_rejoin_03_run01.txt | 15 | contains "RESULT: PASS"
C137 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 420 | contains "import tables29"
C138 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 339 | contains "self.journal.commit('supplement', dict(tsv=text))"
C139 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\entry37.py | 145 | contains "need(tuple(rt.receipts)==SEEDS and j['receipts']==rt.receipts)"
C140 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 393 | contains "journal.commit('complete', dict(handoff=handed, stages=list(journal.stages)))"
C141 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 410 | contains "result['seal_log'] = [list(map(str, x)) for x in seal37.LOG]"
C142 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 416 | contains "ok, lines = t1_judge_r2.judge(json.loads((out / 'joint.json').read_bytes()))"
C143 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_outer.py | 23 | contains "rec = dict(pid=p.pid, rc=os.waitstatus_to_exitcode(status), start_ns=start_ns, end_ns=time.time_ns(),"
C144 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 27 | contains "E4 rc 0 opened_files 10 names ['journal/primary', 'restricted/20261006/seed.json'"
C145 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_acc_t1s8_02_call01.txt | 32 | contains "ROW E4 PASS"
C146 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 13 | contains "that mark dies with the process and is never a record."
C147 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 44 | contains "inventories, settings, configuration), nothing written in the journal."
C148 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 404 | contains "result['spent'] = [x for x in SEEDS if journal.committed('reserve-' + str(x))]"
C149 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 67 | contains "durably commit the exclusive seed access record"
C150 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 67 | contains "Exhaust established label-free checks first."
C151 | ruling | T5\cl1341_mtr_first_read_prep\OWNER_FIRST_READ_ANSWERS_20261223.txt | 7 | contains "停掉 r01，r02 不起：同意"
C152 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_admin_02_call01.txt | 2 | contains "OK True"
C153 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_admin_02_call01.txt | 7 | contains "failed (stage reading, category unexpected_FileNotFoundError)"
C154 | sha | T5\cl1329_keyan11\STOP_T1_WALK36_R06_20261224.md | 7aa33f0de92eb7a26da1aceb4946dd0ab40bbe935bdbf8fd9472a5c34c7a7218
C155 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224105329.txt | 11 | contains "09:33:42 LAUNCHED NDPNet-T1-REHEARSAL-r08"
C156 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224110343.txt | 16 | contains "10:53:44 CHAIN_END NDPNet-T1-REHEARSAL-r08"
C157 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s8_look_w1224105329.txt | 54 | contains ""pid": 93441, "rc": 0"
C158 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 9 | contains "DRY rc=0 seconds=2"
C159 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 11 | contains "AFTER_DRY journal=0 admin=0 restricted=ABSENT real_root=ABSENT"
C160 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 26 | contains "GUARD refused [] outside_files 2"
C161 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_S5_FINAL_20261224.md | 7 | contains "K3a、K3b 的程序等 T1 跑起来再写，不挡首读。"
C162 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_LOCKS_PRESTART_20261224.md | 13 | contains "三件有一件不符就停下报我。都过了，出放行件定稿候选，只留〔批〕的空格"
C163 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL01_20261224.md | 5d7e621925e712416f9a8272fc2a7273cc55c43284631725d59f3794d004dc5d
C164 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 35 | contains "CHK10B_RESULT PASS probes True base True mustfail 2 of 2 guard_outside True locator_opens 3"
C165 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 17 | contains "BASE plan passed rows 5858"
C166 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 18 | contains "BASE order_digest_computed 8904d9e76b64dd2b2ff4670f7d1e4179c42ef1b40dd2efecb3276e5805e6374f equals_cfg True"
C167 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 19 | contains "BASE fold_digest_computed 877b21fb7f5ebde8618e232bfbafcbabe9c832fac7c59075fea307a67ad1a6d4 equals_cfg True"
C168 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 28 | contains "MUSTFAIL order_digest_one_char REFUSED RuntimeError line 192"
C169 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 8 | contains "LOCATOR_STAT_AFTER size=4888633 mtime=2026-12-06 00:06:05.408293361 +0800"
C170 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 301 | contains "self.log('reserve', seed=seed)"
C171 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 215 | contains "os.fsync(self.f.fileno())"
C172 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 2 | contains "DF_HOME_AVAIL_KIB 580486108"
C173 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 319 | contains "self.log('accepted', seed=s)"
C174 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 433 | contains "log('result', status=result['status'])"
C175 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 419 | contains "need(receive(pin,paper) is True"
C176 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 423 | contains "receive.side21=tables29.t1(products,j,1e-9)"
C177 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 424 | contains "except (ValueError, KeyError, TypeError, IndexError, AttributeError, ArithmeticError) as error:"
C178 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\same_pass.py | 121 | contains "need(recipient(cfg['model'],sink.table.passing,sink.rows) is True)"
C179 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\receive30.py | 32 | contains "need(primary('T1', pin, model, passing, rows) is True)"
C180 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\receive30.py | 34 | contains "return finish(model, passing, rows)"
C181 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\fde33.py | 355 | contains "write_new(self.folder() / 'joint.json', encode(together(docs, self.ref)))"
C182 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\fde33.py | 225 | contains "passers = [s for s in SEEDS if docs.get(s) and docs[s].get('gate') == 'passed']"
C183 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\fde33.py | 248 | contains "category='seed_record_absent', seeds=absent))"
C184 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 89 | contains "os.mkdir(name + '.done', 0o700, dir_fd=self.fd)"
C185 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 92 | contains "self.stages.append(name)"
C186 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 96 | contains "return os.path.isdir(os.path.join(self.path, name + '.done'))"
C187 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 30 | contains "GUARD refused_total 3 refused_are_the_three_probes True"
C188 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_count2c_01_call01.txt | 8 | contains "COUNT final 20261006 rows=5858 empty_menu=2611 N6_projection:value=3247"
C189 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 29 | contains "MUSTFAIL fold_digest_one_char REFUSED RuntimeError line 193"
C190 | line | T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md | 13 | contains "照主线总表答复改两处写法"
C191 | line | T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md | 15 | contains "资格回执已核：文件在，窗数 5858（241 记录 #11465）。写进走查表第 01 条。"
C192 | line | T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md | 16 | contains "出走查表、证据清单、放行件定稿，填〔批〕各格，过闸。"
C193 | line | T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md | 3 | contains "批准 NDPNet WOMD T1 首读，一次，三颗，不重试。"
C194 | line | T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md | 17 | contains "再只读核 MTR 各进程不在这 8 个核上。都过才起，只起一次。"
C195 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL02_20261224.md | 39f3e73ae497b77d9c9a8cce3fa88b486777a96b818fa2aa7fdb6d016b11c0ad
C196 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 80 | contains "if not rehearsal:"
C197 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 109 | contains "return ordered,fixture"
C198 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 82 | contains "context coverage"
C199 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 352 | contains "if dry:"
C200 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk82_01_call01.txt | 12 | contains "BASE windows 5858 history_ok 5858 context_ok 5858 with_menu 3247 failures 0"
C201 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk82_01_call01.txt | 17 | contains "CHK82_RESULT PASS base True mustfail 3 of 3"
C202 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk82b_01_call01.txt | 29 | contains "BIND returned windows 5858 actions 3299254 seeds [20261006, 20261007, 20261008]"
C203 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk82b_01_call01.txt | 33 | contains "SECONDS 271.3 PEAK_KIB 2468368"
C204 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk82b_01_call01.txt | 35 | contains "CHK82B_RESULT PASS"
C205 | line | T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md | 13 | contains "缺记录的那一颗本来没过门槛时，先不读，报主线总表判"
C206 | line | T5\cl_mainline_ndp_prestart_20261224\REPLY_TO_COORDINATOR_NDP_PRESTART_20261224.md | 37 | contains "这种情况请不要直接丢：先不读，报我判"
C207 | line | T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md | 13 | contains "走查表第 61 行改成“没读到真值；算不算占用由负责人定”"
C209 | line | T5\cl_mainline_ndp_prestart_20261224\REPLY_TO_COORDINATOR_NDP_PRESTART_20261224.md | 48 | contains "回执在、窗数是 5,858，NDPNet 这边预计跳过 0 窗"
C210 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk82_01_call01.txt | 16 | contains "GUARD refused [] outside_opened ['/mnt/evo/thsxw/cl1137_reader_real_inputs/inputs/indexes/cache/WINDOWS.jsonl', '/mnt/evo/thsxw/cl1137_reader_real_inputs/inputs/windows.jsonl', '/mnt/evo/thsxw/cl1137_reader_real_inputs/k31_a.jsonl']"
C211 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk13_01_call01.txt | 11 | contains "A_BOUND rows_max 539712 = 65536 + 64*31* 239"
C212 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk82b_01_call01.txt | 34 | contains "GUARD refused [] outside_opened ['/home/thsxw/womd_recv_v1/ndpnet/LANDED_CL1169.json', '/home/thsxw/womd_recv_v1/ndpnet/ndpnet_20261006.bin', '/home/thsxw/womd_recv_v1/ndpnet/ndpnet_20261006.manifest.json', '/home/thsxw/womd_recv_v1/ndpnet/ndpnet_20261007.bin', '/home/thsxw/womd_recv_v1/ndpnet/ndpnet_20261007.manifest.json', '/home/thsxw/womd_recv_v1/ndpnet/ndpnet_20261008.bin', '/home/thsxw/womd_recv_v1/ndpnet/ndpnet_20261008.manifest.json', '/mnt/evo/thsxw/cl1137_reader_real_inputs/inputs/indexes/cache/WINDOWS.jsonl', '/mnt/evo/thsxw/cl1137_reader_real_inputs/inputs/windows.jsonl', '/mnt/evo/thsxw/cl1137_reader_real_inputs/k31_a.jsonl']"
C213 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_E49F_GRANK_20261224.md | 4 | contains "第 02、05 条不改正式程序，照你写的披露和读后规则办。"
C214 | line | T5\cl_mainline_ndp_prestart_20261224\REPLY_TO_COORDINATOR_NDP_PRESTART_20261224.md | 43 | contains "第 01 条，未来帧无效的窗被跳过，读后报实际跳过的窗数；第 04、11 条"
C215 | line | T5\cl_mainline_ndp_prestart_20261224\REPLY_TO_COORDINATOR_NDP_PRESTART_20261224.md | 44 | contains "只在发生时才写的运行事故**：第 02、03、16 条"
C216 | line | T5\cl_mainline_ndp_prestart_20261224\REPLY_TO_COORDINATOR_NDP_PRESTART_20261224.md | 45 | contains "证据可信度，收货时核**：第 06、07、13、14 条"
C217 | line | T5\cl_mainline_ndp_prestart_20261224\REPLY_TO_COORDINATOR_NDP_PRESTART_20261224.md | 21 | contains "要知道的两点，都不挡起跑"
C218 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 33 | contains "members={line[66:]:line[:64]"
C219 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 36 | contains "need(l.digest(p)==members[k]"
C220 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk13_01_call01.txt | 13 | contains "B_BASE table_rows 2996460 VmRSS_kib 1983520 VmHWM_kib 4536336"
C221 | sha | T5\cl1329_keyan11\REPORT_GRANK_BOUND_20261224.md | 0484b56d4a6ec527e1e58842fa50be033c93a69d98fafed6b4095054079d79f3
C223 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk13_01_call01.txt | 16 | contains "B_STEP rows 539712 loss_finite True seconds 0.25 HWM_before 4536336 HWM_after 4536336 HWM_rise_kib 0"
N01 | nocode | 分级说明，不断言代码
```
