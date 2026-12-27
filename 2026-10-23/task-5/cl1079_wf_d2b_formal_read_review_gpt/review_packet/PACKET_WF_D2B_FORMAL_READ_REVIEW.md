# PACKET: Wayformer nuPlan D2-B, formal read of the development label table, cross-family review before release

Each file below is reproduced verbatim with line numbers (format "<n>: <text>"). The header of each file gives its path under T5 (the study root on the coordinator PC), its SHA-256, the line range included and its role. Files named in claims blocks but not reproduced here are not in this packet.

======== FILE T5\cl1078_gate_d2b_rehearsal_and_formal_prelaunch\WALK_WF_D2B_FORMAL_20261213.md | sha256 7b3d38cd60ef7eaf9298f406b0285a5c61d84c32b2dc7d410ec5e0bd45f3dd75 | lines 1-47 of 47 | under review: walk of the formal run ========
1: # WALK：Wayformer nuPlan D2-B 正式读取（开发标签表读一次）的真实运行逐步走查
2: 
3: 写于 2026-12-13，会话「科研（8）」。对象是 241 上已部署的这一套文件（摘要见把关 CL1078 的声明块），按正式调用：
4: `D2_PY=<解释器> bash run_d2_b_cl1044_r2.sh --mode formal --code <运行包> --features <特征> --labels <正式根>/labels --actions-dir <own_base>/actions --selection-dir <own_base>/selection --reference <own_base>/report_P7.json --stat-inference <运行包>/inputs/stat_inference.py --delta-lock <D2 根下的 Δ 锁> --out <D2 根下新目录> --f1-out <同名加 _f1> --config <配置> --config-sha … --authority <授权> --authority-sha … --access-snapshot <访问快照> --unlock <解锁>`。
5: 
6: 我全文读了：`d2_b_entry.py`、`d2_dayseries_b.py`、`d2_compare.py`、`d2_lib.py`、`d2_f1.py`、`run_d2_b_chain_cl1044.py`、`run_d2_b_cl1044_r2.sh`、`timed_d2_b_host_cl1044.py`、演练的准备脚本、冻结包里的 `labels_r4.py`、`report_r4.py`；`core.py` 读了第 56 至 305 行（数据结构、聚合、动作、组成量）；`run_pipeline_r4.py` 读了第 130 至 310 行（拟合时写 P7 的那一段）。没有读：`stat_inference.py`（登记的重抽模块，按摘要载入）、`core.py` 其余部分（拟合用，D2 不调用）。
7: 
8: 失败的代价先说清：开发标签表没有次数预算，拟合已经在第 88 至 90 条下读过三次。这一次读失败，损失的是一条访问记录、一轮负责人裁定和相应的时间，不损失数据。按负责人 11:58 的要求，仍按“只读一次”来备。
9: 
10: | 步 | 进程与代码 | 输入 | 留给下一步的状态 | 这里可能失败 | 失败的代价 | 演练覆盖 |
11: |---|---|---|---|---|---|---|
12: | 0 | PC，统筹：访问记录追加一条预留；复制快照；写授权与解锁两份文件 | 访问记录、表头摘要、配置摘要 | 三份文件及摘要 | 偏移或摘要写错 | 无：第 5 步在打开前拒绝 | 拟合那次（第 88 至 90 条）做过同样的事；D2 这次未做 |
13: | 1 | 241，外层一次性脚本（脱离会话）：读卡表、负载、内存、/home；解包并核 11 个文件摘要；生成正式配置 | 部署包；own_base 的 13 个文件；表头摘要（常数）；运行包清单 | D2 根下的新包目录、配置文件 | 摘要不符；目录已存在 | 无：未读 | 解包与核摘要：演练做过（SSH 7275）。**正式配置的生成脚本还不存在：未演练。脱离会话的起法：未演练**（演练是前台 SSH，35 秒） |
14: | 2 | 241 shell：启动脚本第 4、5、14 行，去掉 PYTHONPATH，不设可见显卡，4 线程，nice 19，起启动链 | 命令行 | 环境 | 无 | 无 | 第 4、5 行演练走过；**第 14 行（正式走的那一支）在 241 上没有走过**，演练走的是第 12 行的计时包装 |
15: | 3 | 进程 P1 启动链第 15 至 22 行：F1 输出必须是日表输出的同名兄弟目录且不存在；从特征表读车日与分层，同一车日两个分层就停 | 特征的 eval_windows.csv | 分层事实（内存） | 目录已存在；分层冲突 | 无：未读 | 演练走过（真实特征，2,915 窗） |
16: | 4 | P1 第 23 行：起子进程 P2 `python -B d2_dayseries_b.py` | 其余参数 | 子进程 | 导入失败 | 无：未读 | **241 上未演练**：计时包装把这一行换成了同进程调用 |
17: | 5 | P2 `setup()`：环境变量里有解锁就拒；不设显卡、容差固定；输出目录已存在就拒；各路径在各自的根下；正式模式下参照件与标签目录必须是正式根里那两个；配置的摘要、模式、键集合；Δ 与特征清单摘要；除表头外 17 份输入逐个核摘要；运行包清单逐个核摘要；**正式分支第 106 至 123 行：授权（阶段、批准、配置摘要、表头摘要）、快照摘要、解锁摘要、预留字节段**；读表头并核摘要、核特征绑定、真实标记、解锁点名的表头与三个切片；Δ 值 | 上列文件；`labels/HEADER.json`（只在授权核过之后读） | 无文件写出 | 任一项不符即抛出 | 无：数组未开，输出目录未建，同一份授权可以再起 | 公共各行：241 演练走过。**正式分支第 75 至 77、106 至 123、129 至 133 行：241 上未演练**；PC 上只在内存里验过解锁核对函数 |
18: | 6 | P2 第 65 行建输出目录；第 76 至 77 行载入冻结模块并核摘要；第 85 行特征校验；第 89 至 111 行六份动作重建并与运行时摘要比 | 运行包、特征、六份动作与选择 | 六个动作集；`actions_check.json` | 摘要不符：rc 4 | 无：未读；输出目录已建，再起要换新目录名 | 演练走过，用的就是正式的六份动作与选择 |
19: | 7 | P2 第 112 至 118 行：解析参照件 16 个点值并要求有限；载入统计模块 | `report_P7.json` | 参照点（内存） | 缺点、非有限：rc 2 | 无：未读；换新目录名再起 | 统计模块：演练走过。**正式参照件的解析：未演练**（演练用的是合成参照件） |
20: | 8 | P2 第 119 至 121 行：写 `OPEN_BOUNDARY.json` 与第一版 `run_record.json` | — | 两个文件 | 写盘 | 无：未读 | 演练走过 |
21: | 9 | **P2 第 125 行：唯一一次 `open_label_table`**。`labels_r4.py`：读表头（115 至 120）；真实表核解锁（121 至 123）、格式、特征绑定（126 至 129）；然后逐个数组：读入算摘要（135 至 142）、载入、核形状与类型（143 至 146）；全部有限（147 至 148）；真实表再核三系统与切片绑定（149 至 154） | 真实表的四个数组 | 内存里的 D、Gdel、JS0、switch | 第 129 行之前的拒绝：数组未读。第 135 行之后的拒绝：数组已读，rc 2 | 前一类无读取；后一类算读了一次，没有任何输出 | 合成分支：241 满规模走过。真实分支（121 至 123、149 至 154）：**拟合在这张表上走过三次**，同一个 `labels_r4.py`（运行包清单摘要相同）、同一个解释器路径；D2 自己没有走过 |
22: | 10 | P2 第 132 至 140 行：冻结报告器，三系统两策略，再求三系统平均 | 标签、动作、Δ、统计模块 | 每个量的点值与逐日序列 | 报告器或重抽模块异常：没有 STOP 文件，只有 stderr 的回溯 | 读取已用，无输出 | 241 满规模合成走过；同样的调用在拟合写 P7 时对这些动作与这张表做过（`run_pipeline_r4.py` 第 199 行） |
23: | 11 | P2 第 143 至 179 行：内部检查。每个量 40 天；逐日序列均值、独立聚合都与点值相差不超过 1e-9；三系统逐日平均与报告器平均相符 | 第 10 步结果 | `internal_check.json` | 不过：rc 5 | 读取已用，不写日表 | 241 满规模走过，但标签是噪声型合成（标准差 40 mm）。**独立聚合用的是普通浮点求和，误差随标签量级变；重尾情形未演练** |
24: | 12 | P2 第 181 至 185 行：比较器，16 个点值对正式 P7，容差 1e-9 | 第 7 步的参照点 | `compare.json` | 不过：rc 3 | 读取已用，不写日表 | 相符、不符两支：PC 与 241 合成都走过。正式那一侧：两边都是同一个报告器的精确求和（`core.py` 第 183 至 207 行），输入相同则差为零；输入相同靠第 5、6、9 步的摘要保证 |
25: | 13 | P2 第 187 至 201 行：写日表、点值、`run_record.json`、`DONE` | — | 日表及摘要 | 写盘 | 读取已用；可从内存重写的机会随进程结束消失 | 演练走过；/home 可用 1.86 TB，写入不到 1 MB |
26: | 14 | P1 第 25 至 29 行：写 `f1_facts.json`，起子进程 P3 跑 F1 | 日表、分层事实 | F1 结果目录 | F1 异常或 rc 6 | 不需要再读：启动脚本第 7 至 10 行可单独续做 | 241 走过（子进程，真实分层，合成日值）。**单独续做那一支在 241 上未演练** |
27: | 15 | PC：取回输出；访问记录追加闭合条目；把关 | 241 输出目录 | — | — | — | — |
28: 
29: ## 检查
30: 
31: - **等待：** 没有。
32: - **读取之后才做的检查：** 第 9 步数组摘要、形状、切片绑定；第 11 步内部检查；第 12 步比较器。各自的覆盖见表。
33: - **共享资源：** 只用 CPU；写入在 D2 自己的根下，不到 1 MB；不碰卡。SSH 断线是唯一的外部依赖：前台起，断线会在读到一半时带走进程。所以正式要脱离会话起，日志写在 D2 根下。
34: - **替身与真实的差别：** 演练的标签是噪声型合成；参照件由准备脚本用独立聚合算出，不是报告器写的 P7；入口是在计时包装的同一进程里调的，不是子进程；模式是 host-synthetic。
35: - **尝试规则：** 第 9 步第 129 行之前的任何停止都没有读数组，授权不绑定输出目录名，换一个新目录名可以再起，不需要新签字；每次尝试都记在报告里。第 135 行之后的任何停止都算读了一次：不自动再跑，停下报告，是否再读由负责人定。
36: - **最后一步的恢复：** F1 可以单独续做，不再开表。日表只在进程活着时能写；写盘失败要重读。
37: 
38: ## 结论
39: 
40: 读取之后的各步里，没有一步是完全没走过的。但有四处在正式放行前要补，全部不需要标签：
41: 
42: 1. 正式配置的生成脚本和外层一次性脚本还没有写（第 1 步）。
43: 2. 正式分支、启动脚本第 14 行、子进程布局、脱离会话的起法，在 241 上没有走过（第 2、4、5 步）。都在打开之前，失败不花读取，但会再停一轮。
44: 3. 正式参照件的解析没有走过（第 7 步）。
45: 4. 内部检查对重尾标签的浮点余量没有量过（第 11 步）。这一处在读取之后，是四处里唯一会花掉读取的。
46: 
47: 这四处由把关 CL1078 第 3 节交执行方一次做完。做完之前，正式读取不放行。

======== FILE T5\cl1078_gate_d2b_rehearsal_and_formal_prelaunch\EVIDENCE_WF_D2B_FORMAL_20261213.md | sha256 b72563998a694a6e8f6c1b985cb6beb59bd4e341c5540664a1af84ccfa576fb9 | lines 1-29 of 29 | under review: evidence inventory ========
1: # EVIDENCE：Wayformer nuPlan D2-B 正式读取时才产生、之后要用的证据
2: 
3: 写于 2026-12-13，会话「科研（8）」。“由谁写”取自我读过的代码行；行号对应把关 CL1078 声明块里绑定的那几份文件。谁要这些证据：Wayformer 计划第 77 行（D2 在训练后、7b 前完成并审定）；留出登记对 D2 的要求（执行及审定记录）；F1 规格；以及读取之后的把关。
4: 
5: | 谁要 | 证据 | 由谁写（位置与条件） | 只在什么时候拿得到 | 由谁比对、何时 | 状态 |
6: |---|---|---|---|---|---|
7: | D2 的执行记录 | 访问记录里启动前的一条预留：表头摘要、解锁摘要、用途、输出目录 | 统筹在放行时追加；授权文件记下它的偏移、长度、摘要 | 启动之前 | 入口第 116 至 123 行在打开前核字节段；把关时核 | 启动前写：放行时做 |
8: | 同上 | 访问记录的闭合条目：通过、停止或没跑成 | 统筹，取回输出之后 | 运行之后 | 把关时 | 运行后写 |
9: | 同上 | 授权、解锁、快照三份文件的摘要 | 命令行参数，进 `run_record.json` 的 args（`d2_dayseries_b.py` 第 66 行）；解锁摘要另记（第 82 至 83 行） | 进程启动时 | 把关时对放行件 | 运行保留 |
10: | 同上 | 起止时刻、命令行、解释器与 numpy 版本、三个模块的摘要、三份输入的摘要 | 第 66、78 至 81 行，写在第 121 行（打开前）和每个出口（第 70、198 行） | 进程活着时 | 把关时对运行包清单 | 运行保留 |
11: | 同上 | 打开时刻、耗时、`synthetic` 字段、四个数组的摘要 | 第 128 至 129 行，随后的出口写盘 | 标签在内存时 | 把关时对拟合 `CONFIG.json` 里记的表头 | 运行保留；**未预期异常的出口不重写记录**，那时只有第 121 行那一版和 stderr |
12: | 同上 | “请求打开”的边界记录 | 入口 `mark_preopen`，第 156 至 159 行，打开之前 | 打开之前 | 把关时 | 运行保留 |
13: | 动作身份 | 六行动作检查表：文件摘要、重建摘要、运行时摘要 | 第 109 行，打开之前 | 打开之前 | 把关时 | 运行保留 |
14: | 日级量确是 θ 的分解 | 内部检查表 | 第 177 行 | 标签在内存时 | 把关时 | 运行保留 |
15: | 正对照 | 比较表：16 个点值与正式 P7 之差 | 第 182 行，日表之前 | 标签在内存时 | 把关时 | 运行保留 |
16: | F1 | 日表（三系统 × 40 车日 × 四列）及摘要、点值表、`DONE` | 第 187 至 200 行，仅在两项检查都过之后 | 标签在内存时 | F1 读；把关时核摘要 | 运行保留 |
17: | F1 | 分层事实、三种重抽的 SE、两个方差比、留一范围、NA 及原因、重抽索引摘要 | 启动链第 26 至 29 行；`d2_f1.py` | 任何时候（可续做） | 把关时 | 运行保留 |
18: | 排查用 | stdout、stderr（含未预期异常的回溯）、返回码 | 入口不写文件；**要由外层脚本重定向到 D2 根下的文件** | 运行时 | 把关时 | 启动时由外层脚本留：第 3 节要求 |
19: | 排查用 | 线程数、nice 值、卡表、负载、可用内存、/home 可用空间 | 入口不记；外层脚本在启动前打印 | 启动时 | 把关时 | 启动时由外层脚本留：演练的脚本已这样做 |
20: | 可重复性 | 拟合当时的解释器、numpy 版本、特征清单摘要、表头里的数组摘要 | 拟合的 `CONFIG.json`（`run_pipeline_r4.py` 第 135 至 144 行），已在盘上 | 已有 | 空跑时与 D2 的环境比 | 第 3 节要求在空跑里比 |
21: 
22: ## 有意不保留的
23: 
24: - 逐窗口的组成量不落盘。F1 只用日表；逐窗口的开发集收益落盘会扩大真值的存放面，后面没有登记的分析要用它。以后要用只能再读一次。这是统筹的决定，沿用 AutoBot 那次的做法，不是负责人的裁定。
25: - 标签数组只在内存里，不复制、不写出。
26: 
27: ## 结论
28: 
29: 没有“拿不到”的行。两行要靠外层脚本补：stdout 与 stderr 落盘，启动前的环境读数。一处要知道：未预期异常时 `run_record.json` 停在打开前那一版，打开之后的事实只在 stderr 里，所以 stderr 落盘不是可选项。

======== FILE T5\cl1078_gate_d2b_rehearsal_and_formal_prelaunch\DESIGN_WF_D2B_20261213.md | sha256 48dc33b210ec447378ba7a9b8c3510b6c0eeafaa2073ca305ef05cc79b701262 | lines 1-31 of 31 | under review: design page ========
1: # DESIGN：Wayformer nuPlan 的开发集依赖诊断 D2（含一次开发标签表读取）
2: 
3: 写于 2026-12-13，会话「科研（8）」。方法与 AutoBot 那次相同，设计页沿用 `T5\cl966_heldout7b_d2_dev_dependence\DESIGN_D2_DEV_DEPENDENCE_20261205.md`（c019de96…）；本页只写 Wayformer 这次不同的地方和我的封存概率。
4: 
5: 1. **服务的句子。** Wayformer 计划第 77 行要求 D2 在训练后、7b 前完成并审定。论文里它是一句披露：在 40 个开发车日上，按字面车辆（日期）整簇重抽相对按车日重抽，Wayformer 四个 θ 的描述性方差比是多少；留出集的日级带没有计入这层依赖。它不支持任何显著性判断，也不改变 7b 的判读规则。
6: 
7: 2. **对手解释与分开它们的办法。**
8:    - 日级序列算错（录制不等权、取了别的策略或系统、取了别的模型的动作）：读取时的正对照，四个 θ 的系统点值要复现拟合写下的正式 P7，容差 1e-9 mm；动作按运行时摘要核身份；路径都锁在 Wayformer 的拟合目录下。
9:    - 簇映射错：映射取自无标签的特征表，启动前先核同一车日只有一个分层。
10:    - 重抽实现错：F1 程序与 AutoBot 那次字节相同（摘要 03de7b7f…），那次有植入结构的对照。
11:    - 簇大小不均与城市构成波动：不分开，只披露，规格原文如此。
12: 
13: 3. **会同样通过的管线错误，和挡住它的检查。**
14:    - 把 AutoBot 的 Δ 或动作当成 Wayformer 的：Δ 由程序读锁定件并核值；动作目录不在 Wayformer 根下即拒。
15:    - 14 槽与 31 槽错位：载入时核三个模块的槽数都是 31；动作重建逐行对特征索引。
16:    - 参照件与重算取了同一个错的输入：参照件是拟合进程写的，重算在另一个进程里从存盘动作重建，两边只共用标签表、特征和冻结代码，这三样各有摘要。它挡不住的是冻结报告器本身的错；那是拟合阶段审过的，不在 D2 的范围。
17: 
18: 4. **分辨率。** 40 个车日；车辆簇十几个，方差比本身波动大，只作描述，不设阈值。
19: 
20: 5. **结果表。**
21: 
22: | 区域 | 论文可写的句子 | 下一步 | 我的概率（封存） |
23: |---|---|---|---|
24: | 正对照通过，方差比都有限 | 第 1 条的披露句，填入数值 | 审定，并入 7b 的凭据 | 0.90 |
25: | 正对照通过，部分记 NA | 同一句，NA 照写原因 | 同上 | 0.04 |
26: | 读取后失败（内部检查、比较器或异常） | 不写；没有日表 | 停下查原因；是否再读请负责人定 | 0.06 |
27: 
28:    两个通过区域给出同一句、只差数字。D2 必须做是负责人 10-31 的裁定，方向不再另请。
29:    另封存一个判读前的猜测：三系统均值上至少一个 θ 的车辆方差比大于 1，概率 0.60。
30: 
31: 6. **代价。** 开发标签表读一次，241 上 CPU 单进程，演练整链 35 秒。访问记录加两条。失败的代价是多一条访问记录和一轮裁定，不损失数据。

======== FILE T5\cl1078_gate_d2b_rehearsal_and_formal_prelaunch\GATE_CL1078_D2B_REHEARSAL_ACCEPT_AND_FORMAL_PREP_r2.md | sha256 42b3bea393fec91956fdb7ff54158aad1c68db42ceaced09c9703562c54413e7 | lines 1-151 of 151 | under review: gate record with pre-runs F-1 to F-8 ========
1: # 把关与派发 CL1078：D2-B 的 241 合成演练接受；正式读取先不放行，读取前还差四项无标签的补演，现在一次做完 [C01]
2: 
3: Tier 1 - 判错的代价是带着没走过的行去读开发标签表，那一次读作废或要重读；恢复途径：本件只放行无标签的脚本编写与替身演练，都可以重做，不打开真实标签表 [N01]。
4: Action: run [C02]
5: 
6: 本件取代同一文件夹里没有 r2 后缀的那一份（过门被拒，未发出）[N01]。
7: 写于 2026-12-13 12:09，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
8: 收件：交付 `T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1075_D2B_241_REHEARSAL_r3.md` 的会话（Wayformer nuPlan 线）[C01]。
9: 转发即可执行第 3 节。本件不含读真实标签的任何授权 [N01]。
10: 
11: ## 0 结论
12: 
13: - **演练接受** [C01]。空跑和合成整链在 241 上都通过，冻结包与判据没有动 [C05][C11]。
14: - **正式读取现在不放行** [N01]。我按读取前的规矩写了实跑走查、证据清单和设计页 [C13][C14][C15]。走查找到四处在读取前要补，都不需要标签，见第 2 节 [C13]。
15: - 第 3 节把这四处一次交给你，做完不用回来问，接着做下一项 [N01]。
16: - 同时我备跨家族复审的包。你的回报和复审意见都回来之后，我写正式放行，交负责人签字 [N01]。
17: 
18: ## 1 演练报告逐项核过（对 SSH 原始输出）
19: 
20: | 项 | 出处 | 结果 |
21: |---|---|---|
22: | 报告、回执、原始输出的摘要 | 报告摘要与来信相符 [C01]；回执末行通过 [C03]；原始输出摘要我自己算过 [C04] | 相符 [N01] |
23: | 空跑没有开标签 | 原始输出第 97 行 [C05] | 是 [N01] |
24: | 运行包模块清点 | 第 86 行，39 对 39，差集为空 [C06] | 相符 [N01] |
25: | 窗口数取自特征表 | 第 90 行，2915 对 2915 [C07] | 相符；第一次用错了单位，是你自己的外层检查，改后重跑，接受 [N01] |
26: | 六份动作重建 | 六行，各 2915 行 [C09] | 相符 [N01] |
27: | 合成整链 | stderr：合成表打开，报告器完成，日序列与 F1 都返回 0 [C10][C11] | 通过 [N01] |
28: | 分段耗时 | 第 147 行 [C08] | 与报告的表相符；整链 35 秒 [N01] |
29: | 导入缺口的修法 | 外层准备脚本第 60 行把上一级的特征模块登记到同级名下，只为合成生成器用；冻结包没有改 [C16] | 接受。正式读取不调用合成生成器，用不到这一行 [N01] |
30: 
31: 没有读：第一次尝试的记录（SSH 7274）；两份差异文件 [N01]。
32: 
33: ## 2 这次演练没有证明的（走查的结论）
34: 
35: 1. **正式配置的生成脚本和正式的外层一次性脚本还没有写** [N01]。
36: 2. **正式那条路在 241 上没有走过** [C13]：
37:    - 启动脚本对合成模式走的是第 12 行的计时包装，正式走第 14 行 [C18][C19]；
38:    - 计时包装把入口换成了同进程调用，正式是子进程 [C20]；
39:    - 入口里只有正式模式才走的授权、快照、预留、解锁各行 [C21]；
40:    - 演练是前台 SSH，正式要脱离会话 [N01]。
41:    这些都在打开标签之前，失败不花读取，但会再停一轮 [N01]。
42: 3. **正式参照件的解析没有走过** [C22]。演练用的是准备脚本算出的合成参照件 [N01]。
43: 4. **内部检查对重尾标签的浮点余量没有量过** [C13]。入口拿独立聚合去对报告器的点值，容差 1e-9 [C24]；独立聚合用普通浮点求和，报告器用精确求和 [C25][C26]。演练的标签是噪声型 [C17]。这一处排在读取之后，不过就会花掉读取；前三处不会 [N01]。
44: 
45: 已经有依据、不用补的两处 [N01]：
46: - 标签入口里只有真实表才走的行：拟合在这张表上走过，同一份运行包清单，同一个解释器 [C27][C31][C32][C29][C30]。
47: - 报告器对这些动作和这张表的调用：拟合写 P7 时做过 [C28]。
48: 
49: ## 3 现在做（都不需要标签；一口气做完；工程问题自己修）
50: 
51: 期望值由你的验收计划从代码或原始输出读出，我只写性质 [N02]。
52: 
53: | 编号 | 性质 | 它保护什么 | 检查要能判为不过的情形 |
54: |---|---|---|---|
55: | F-1 | 正式配置由脚本在 241 上生成：模式为 formal，键集合与入口要求的相同；17 份无标签输入的摘要现算；表头摘要取拟合授权里的常数，不打开 `labels` [C37] | 正式那次不现场手写配置 [N02] | 改掉一份动作的摘要，入口在打开前拒绝 [C37] |
56: | F-2 | 空跑里把正式参照件解析一遍：16 个点、全部有限；只打印个数，不打印数值 [C37] | 参照件的问题不留到正式那次才暴露 [C22] | 删掉一个点的副本，解析在打开前停下 [C37] |
57: | F-3 | 空跑里比两样：拟合 `CONFIG.json` 记的解释器与 numpy 版本、特征清单摘要，对 D2 这边的 [C37] | 切片绑定要对数组重新序列化后算摘要，依赖 numpy 版本 [C27][C34] | 无 [N02] |
58: | F-4 | 子进程布局走一遍：用启动脚本第 14 行那条命令的同样环境，直接起启动链，合成模式，标签用重尾型 [C37] | 正式的进程布局；重尾下的浮点余量 [C19][C40] | 无 [N02] |
59: | F-5 | 报两个数：噪声型那次（已有的输出）和重尾型这次，`internal_check.json` 里两列差值各自的最大值 [C37] | 我据此判断 1e-9 的余量够不够 [C24] | 无 [N02] |
60: | F-6 | 正式分支在替身根上走一遍：入口和包里各文件字节不变，只在外层换根；替身表用合成数值、真实表的格式；授权、快照、预留、解锁都用替身 [C37] | 入口第 106 至 133 行与真实表的打开路径在 D2 自己的调用里走过 [C21][C27] | 授权摘要不符；解锁点名另一张表；预留字节段不符；环境变量里有解锁。四种都在数组打开前被拒 [C37] |
61: | F-7 | 正式的外层一次性脚本写好不跑：脱离会话；stdout、stderr、返回码落在 D2 根下；启动前打印卡表、负载、内存、/home、线程数、nice [C37] | SSH 断线不带走进程；未预期异常的回溯留得下来 [C14] | 用合成模式起一次，断开 SSH，进程照常结束，三个文件都在 [C37] |
62: | F-8 | F1 单独续做那一支在 241 上走一次，用替身日表 [C37] | 读取之后 F1 出错不必再读 [C41] | 无 [N02] |
63: 
64: 说明 [N01]：
65: - F-6 里替身表带真实表的标记而数值是合成的。根目录名要以 standin 开头，里面放一个说明文件，写明数值不来自任何账本。
66: - F-6 做不到不改字节就走到的行，列出来即可，不要为此改入口。
67: - F-5 的数字拿到我再定，这里不写门槛。
68: - 正式配置生成后，把它的字节取回 PC，报摘要。授权文件要绑这个摘要，由我来写。
69: 
70: **不做** [N01]：不读、不列 `labels` 目录，包括表头文件；不写真实的授权、解锁、访问记录；不起占卡的进程；不改冻结包、入口和科学代码；不删任何东西；不动别的线的进程。
71: 
72: **工程问题** [N01]：路径、目录、环境、你自己的外层脚本和检查的毛病，自己修了接着做，次数不限，逐次列出。停下来报的只有：要改包里文件或判据；要碰 `labels`；写到访问块以外；原因说不清。
73: 
74: ## 4 要交的
75: 
76: 1. 验收计划（上表每条一行；摘要记在第一次运行之前）[C37]。
77: 2. 正式配置的字节与摘要；配置生成脚本；正式外层脚本草稿；各自的摘要 [N01]。
78: 3. 正式那次的完整命令行草稿，路径都填实，只留授权、快照、解锁三处 [N01]。
79: 4. F-2、F-3、F-5 的原始输出行 [N01]。
80: 5. 自行修复清单 [N01]。
81: 
82: 交付末尾附 claims 块并通过 commit_gate。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C36]。把关 CL1075 其余各条照旧 [C35]。
83: 
84: ## 5 我读了什么
85: 
86: - 全文：报告；SSH 7275 的 stdout、stderr、元数据；入口、日序列程序、比较器、公共库、F1、启动链、启动脚本、计时包装、演练准备脚本；冻结包的标签模块与报告器；拟合放行件与它的授权、解锁 [C01][C04][N01]。
87: - 部分：`core.py` 第 56 至 305 行；`run_pipeline_r4.py` 第 130 至 310 行 [C26][C28]。
88: - 没读：`stat_inference.py`；SSH 7274；`core.py` 其余部分。241 我没有连 [N01]。
89: 
90: SUPERSEDED-OK REPORT_CL1075_D2B_241_REHEARSAL_r3.md 来信点名这一版
91: SUPERSEDED-OK RUN_ONCE_CL1075_HOST_CPU_STAGE_r2.sh 报告绑定的就是这一版
92: SUPERSEDED-OK prepare_d2_b_host_synthetic_cl1075_r2.py 报告绑定的就是这一版
93: SUPERSEDED-OK run_d2_b_cl1044_r2.sh 已部署的就是这一版
94: SUPERSEDED-OK wrap_fit_241_r2.sh 拟合放行绑定的就是这一版
95: 
96: ```access
97: READ   | pc  | T5\cl1078_gate_d2b_rehearsal_and_formal_prelaunch
98: READ   | pc  | T5\cl1075_release_d2b_241_closure_and_dryrun
99: READ   | pc  | T5\cl1019_wf31_fit_release
100: READ   | pc  | T5\wayformer_posttraining_ports\policy31
101: WRITE  | pc  | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\*
102: WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
103: READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features
104: READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/folds.csv
105: READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015
106: READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_fit_cl1019_a01
107: READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/fits/own_base
108: WRITE  | 241 | /home/thsxw/cl788/wayformer_nuplan_postfit_cl1025
109: FORBID | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/labels
110: ```
111: 
112: ```claims
113: C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1075_D2B_241_REHEARSAL_r3.md | 0371e1b8c48c08fed07d0b3aba6697daf4ad51c6974c518cbc09c023086b266d
114: C02 | exec | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\run_d2_b_chain_cl1044.py | 483f58cbee2b65a88a74d4a609858ad3035d23c22ca6829b7dbe48c5db8caa08
115: C03 | output | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CLAIMS_REPORT_CL1075_D2B_241_REHEARSAL_r3.txt | regex ^RESULT: PASS$ | exactly 1
116: C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7275_10.4.42.241\stdout.txt | 0483ffdc2ea260aba7f66d8afd0c169af11a614a17c0b9196e64d467bf164cf9
117: C05 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7275_10.4.42.241\stdout.txt | 97 | contains "CL1075_DRY_PASS no label table opened"
118: C06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7275_10.4.42.241\stdout.txt | 86 | contains "CL1075_DRY_INVENTORY expected 39 observed 39 difference []"
119: C07 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7275_10.4.42.241\stdout.txt | 90 | contains "expected CSV windows 2915 observed 2915"
120: C08 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7275_10.4.42.241\stdout.txt | 147 | contains "CL1044_STAGE_SECONDS"
121: C09 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7275_10.4.42.241\stdout.txt | regex ^CL1075_DRY_ACTION_REBUILD \S+ expected row count 2915 observed 2915$ | exactly 6
122: C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7275_10.4.42.241\stderr.txt | 2 | contains "label table opened (synthetic=True)"
123: C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7275_10.4.42.241\stderr.txt | 5 | contains "[d2_f1] done rc=0"
124: C13 | sha | T5\cl1078_gate_d2b_rehearsal_and_formal_prelaunch\WALK_WF_D2B_FORMAL_20261213.md | 7b3d38cd60ef7eaf9298f406b0285a5c61d84c32b2dc7d410ec5e0bd45f3dd75
125: C14 | sha | T5\cl1078_gate_d2b_rehearsal_and_formal_prelaunch\EVIDENCE_WF_D2B_FORMAL_20261213.md | b72563998a694a6e8f6c1b985cb6beb59bd4e341c5540664a1af84ccfa576fb9
126: C15 | sha | T5\cl1078_gate_d2b_rehearsal_and_formal_prelaunch\DESIGN_WF_D2B_20261213.md | 48dc33b210ec447378ba7a9b8c3510b6c0eeafaa2073ca305ef05cc79b701262
127: C16 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\prepare_d2_b_host_synthetic_cl1075_r2.py | 60 | contains "sys.modules['policy31.cl1012_r1.features_v1']=feature_module"
128: C17 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\prepare_d2_b_host_synthetic_cl1075_r2.py | 114 | contains "LB.make_synthetic(str(FEATURES),str(lab),'noise',966)"
129: C18 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\run_d2_b_cl1044_r2.sh | 12 | contains "timed_d2_b_host_cl1044.py"
130: C19 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\run_d2_b_cl1044_r2.sh | 14 | contains "run_d2_b_chain_cl1044.py"
131: C20 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\timed_d2_b_host_cl1044.py | 36 | contains "return b.main(command[3:])"
132: C21 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_b_entry.py | 108 | contains "D2-B needs new, explicit owner authority and reservation"
133: C22 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_dayseries_b.py | 113 | contains "ref = CMP.reference_points(load_json(a.reference))"
134: C24 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_dayseries_b.py | 154 | contains "'diff_indep_agg_vs_value': abs(iv - v)"
135: C25 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_lib.py | 111 | contains "np.add.at(rec_sum, dev.rec, values)"
136: C26 | line | T5\wayformer_posttraining_ports\policy31\variants_v12\core.py | 199 | contains "rec_val[r] = fsum_mean(kept)"
137: C27 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\labels_r4.py | 154 | contains "_check_slice_binding(header, out, unlock)"
138: C28 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\run_pipeline_r4.py | 199 | contains "R, comp = rep.policy(s, acts, name, fam)"
139: C29 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\wrap_fit_241_r2.sh | 6 | contains "unitraj_cu128/bin/python -B -m policy31.cl1012_r1.stage_wrapper_r2 fit"
140: C30 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\RUN_ONCE_CL1075_HOST_CPU_STAGE_r2.sh | 7 | contains "unitraj_cu128/bin/python"
141: C31 | line | T5\cl1019_wf31_fit_release\AUTHORITY_CL1019_WF31_FIT.json | 1 | contains "cc34e4ca16b3ea9b755c0e984a3ebef39e549cbb876c2f433d938adf18ebef49"
142: C32 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\prepare_d2_b_host_synthetic_cl1075_r2.py | 7 | contains "cc34e4ca16b3ea9b755c0e984a3ebef39e549cbb876c2f433d938adf18ebef49"
143: C34 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\run_pipeline_r4.py | 139 | contains "'numpy': np.__version__"
144: C35 | sha | T5\cl1075_release_d2b_241_closure_and_dryrun\GATE_CL1075_D2B_241_CLOSURE_AND_DRYRUN.md | d9c0e70235aee1eb22c802f857f49c83618042396fab22366cadcbaac6895cd6
145: C36 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
146: C37 | plan | CL1078.F-1:F-8
147: C40 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\labels_r4.py | 31 | contains "KINDS = {'noise': 1, 'planted': 2, 'heavy': 3}"
148: C41 | line | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\run_d2_b_cl1044_r2.sh | 9 | contains "d2_f1.py"
149: N01 | nocode | 统筹的把关结论、决定、要求、范围与阅读说明
150: N02 | nonacceptance | 此句说明性质的用途或分工，不是验收条目
151: ```

======== FILE T5\cl966_heldout7b_d2_dev_dependence\DESIGN_D2_DEV_DEPENDENCE_20261205.md | sha256 c019de96093cca69d03d1139027946a417ac9439b3cb5bb0a2094db9e84366b5 | lines 1-50 of 50 | design page of the same diagnostic for the AutoBot family (method reused) ========
1: # DESIGN_D2_DEV_DEPENDENCE_20261205：开发集依赖诊断 D2（含一次开发集标签表读取）
2: 
3: Tier 3 - 写错的代价是一次开发集真值读取产出的日级表不是 θ 的分解，D2 的方差比建在错的输入上而 7b 凭据第 2 项失真；恢复途径是 A 段在替身标签上先走通全部代码，B 段同一进程先复现 CL231 的四个 θ 点值，对不上就停、不写日级表。
4: Action: none
5: 写于 2026-12-05 16:09，会话「留出线7b」。负责人 16:04 对 D2 的方向回复“同意。” [C01]；本页是读取前的设计页，批准另行请求。[N01]
6: 
7: 1. **服务的句子。** 7b 凭据第 2 项要 D2 的执行及审定记录 [C02]；登记写明无论结果如何正式总体推断保持关闭 [C03]。论文里它是一句披露：在 40 个开发车日上，按字面车辆（日期）簇重抽相对按车日重抽，θk 的方差比为 DE，这是本重抽设计下的描述性方差比 [C04]，留出集的日级带没有计入这层依赖。最强的干净结果也只到这一句，不支持任何显著性或开门判断。[N01]
8: 
9: 2. **对手解释。** 同一组 DE 数值还可能来自：(a) 日级序列算错（录制不等权、窗口没先在录制内平均、取了别的策略或系统），用 B 段正对照分开：日级序列按日等权的均值须复现 CL231 记录的 θ 点值 [C05]；(b) 簇映射错（车辆或日期标签错位），用映射来自不读结果的事实文件、且逐车日核对计数来分开 [C06]；(c) 重抽实现错（固定除以 N、先算簇均值），用 A 段的植入结构对照分开（第 3 条）；(d) 簇大小不均与城市构成波动本身，原文已规定不写成纯聚类效应 [C04]，本设计不分开它，只披露。[N01]
10: 
11: 3. **对照。** 正对照（读取时）：四个 θ 的系统点值与 CL231 的已存结果相差不超过原派发的容差 [C07]。正对照（读取前）：在替身日级表里植入车辆共享效应，DE_veh 须明显大于 1；负对照：替身日级表各日独立同分布，DE 应在 1 附近，判据由执行方从 10,000 次重抽的蒙特卡洛误差推出并写进验收计划。[N02]
12: 
13: 4. **分辨率。** 抽样单位是车日，共 40 个 [C08]；车辆簇与日期簇的个数由执行方脚本从映射文件读出，按分组计数减去跨组簇推算约为十几个车辆簇、三十几个日期簇（推断）[C06]。车辆簇少，DE_veh 本身的抽样波动大，所以只作描述，不设阈值；10,000 次重抽只压低蒙特卡洛误差，不改变这一点。[N03]
14: 
15: 5. **结果表。** 没有登记的数值阈值，任何结果都不改变 7b 的判读规则 [C03]。
16: 
17: | 区域 | 论文可写的句子 | 下一步 | 我的概率（封存） |
18: |---|---|---|---|
19: | 正对照通过，DE 有限 | 上面第 1 条的披露句，填入各 θ 的 DE_veh、DE_date 与 2E 范围 | 审定并入 7b 凭据第 2 项 | 0.85 |
20: | 正对照通过，部分 DE 记 NA | 同一句，NA 项照原文写原因 [C09] | 同上 | 0.08 |
21: | 正对照失败 | 不写；不出日级表 | 停下查复算路径，读取是否重做另请负责人 | 0.07 |
22: 
23: 两个通过区域给出同一个披露句、只差数字。负责人已裁定 D2 必须做 [C10]，16:04 又同意读取的方向 [C01]，不再另请。[N01]
24: 
25: 另封存一个判读前的猜测：三系统均值上至少一个 θ 的 DE_veh 大于 1 的概率 0.65。[N03]
26: 
27: 6. **最强构造。** 日级序列不重写算法，直接用 CL231 冻结报告代码的同一聚合，截取它写出前丢掉的逐日序列 [C11][C12]；动作取 CL231 的已存五折外推动作，并以运行时记录的动作摘要核对身份 [C13]。车辆与日期映射用 F1 的事实文件，不读结果。[N01]
28: 
29: 7. **代价。** 开发集真值读取一次（按 CL231 的同一张表）；241 上只用 CPU、一个进程，读两个标签数组；不用卡、不训练。开发集真值访问日志追加一条。[N01]
30: 
31: 结果出来后填“观察”，与上面的概率对照，在 CALIBRATION.md 加一行。
32: 
33: ```claims
34: C01 | ruling | T5\cl966_heldout7b_d2_dev_dependence\OWNER_MESSAGE_2026-12-05_1604.txt | 3 | contains "同意。"
35: C02 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 289 | contains "dev 依赖诊断 D2 的执行及审定记录"
36: C03 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 181 | contains "无论结果如何，正式总体推断保持关闭"
37: C04 | line | T5\plan_2026-10-31_first_training\F1_SPEC_v1.md | 43 | contains "统一称为「本重抽设计下的描述性方差比」"
38: C05 | sha | T5\cl231_policy_stage_real_run\results\runs\own\report_P7.json | e6ab9d689eeaa9ac9c6090aafe93f607a910ec9cef93114b6423c978b37385e3
39: C06 | sha | T5\plan_2026-10-31_first_training\f1_facts\f1_cluster_structure.json | b7ad2b86f7f416c0468a6cf33f9bb18ebcaf4e821135217e8391bd2e96ff53e6
40: C07 | line | T5\cl966_heldout7b_d2_dev_dependence\DISPATCH_CL966_D2_DEV_DEPENDENCE.md | 26 | contains "相差不超过 1e-9 mm 才继续"
41: C08 | line | T5\plan_2026-10-31_first_training\F1_SPEC_v1.md | 23 | contains "dev 为 40 个 vehicle-day"
42: C09 | line | T5\plan_2026-10-31_first_training\F1_SPEC_v1.md | 46 | contains "下列情况相关项记 NA，并写明原因"
43: C10 | ruling | T5\cl93_registration_fill\RULINGS_2026-10-31_1020_C11_C12_C14.md | 11 | contains "必须在 7b 放行及 confirmation 开放前完成并绑定证据、签字"
44: C11 | line | T5\cl162_policy_pipeline_code\code\cl162\report.py | 84 | contains "'_days': a['day_values']}"
45: C12 | line | T5\cl162_policy_pipeline_code\code\cl162\report.py | 414 | contains "if not str(k).startswith('_')"
46: C13 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\run_pipeline.py | 168 | contains "'oof_actions_sha256': r['oof'].digest()"
47: N01 | nocode | 设计页的论证、出处与代价；不是对代码行为的断言
48: N02 | nocode | 对照的设计，判据由执行方的验收计划从蒙特卡洛误差推出
49: N03 | nocode | 由分组计数推算的簇数与我的封存概率，标为推断
50: ```

======== FILE T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | sha256 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e | lines 70-80 of 503 | governing: Wayformer plan, table rows around the D2 row (line 77) ========
70: | B9 结构零及全槽删除 | A:361–365 | 改。N≤31 替换及策略删除记 0；全槽删除参照另含所有占用槽，空槽域为 0。结构零同时报原始窗比与三级等权指示均值。 | 是 |
71: | B10 不变量与 T6 | A:367–383；V:59–64 | 改。各末轮 checkpoint 单做 T1–T5，计分后解释前做 T6。同输入对照失败停止归因；可重现的 T3 填充差报告受影响结果，仍可打分。T5、置换或改批超差先调查后解释。 | 是 |
72: | B10 写回与地图并列 | A:367–386；V:59–63 | 改。31 槽压紧／原位写回、固定置换分别绑定。403 条记录的新旧地图顺序对照仅用种子 2（20261007）做一次。〔A:97,373–385〕按审查方提出的分工，CL137 写回只用种子 2，比较已绑定测速名单上的全部替换。固定置换与改批测试每颗末轮 checkpoint 均做；T3 补查全部未满槽 S0 及名单上全部删除。31 槽输入及名单均在无标签期限绑定。〔A:97–99,369–385；WFReview:202〕 | 是 |
73: | B11 日级相关 | A:387–397；P:190 | 同。调阈值 H_cv、G_direct 各自的 H_d 与 U_d 的平均秩相关，依原适用组合、常数与缺日规则。在 confirmation 独立重复已登记的 H_d/U_d 表，列有效日与缺失日。〔A:390–394〕 | 是 |
74: | F1 2A 按车辆编号聚类 | I:22–49；A:226 | 同。与按车日重抽的 SE／方差比较。随表披露 Boston 仅一车辆 ID，本结果没有增加其独立车辆证据，也不估计该城专属依赖。 | 是 |
75: | F1 2B 按日期聚类 | I:22–49；A:226 | 同。原单位、退化及 NA，同列方差比。 | 是 |
76: | F1 2E 留一 | I:50–57 | 同。逐单位留一范围；不启用正式推断。列最大变化的具体编号或日期。 | 是 |
77: | D-dev 依赖诊断 D2 | A:74,196–212；R:181 | 同。训练后、7b 前完成并审定；结果不自动开启总体推断。 | 是 |
78: 
79: ### 1.3　策略报告表与 dev 补充
80: 

======== FILE T5\wayformer_posttraining_ports\policy31\cl1025_postfit\run_d2_b_cl1044_r2.sh | sha256 dff902c23ce593993515e6bc4a72e84aa3945676da2461c3f97c68123bb57553 | lines 1-14 of 14 | code: launcher (formal path is line 14) ========
1: #!/usr/bin/env bash
2: set -eu
3: cd -- "$(dirname -- "$0")"
4: unset PYTHONPATH
5: export CUDA_VISIBLE_DEVICES="" OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 NUMEXPR_NUM_THREADS=4
6: test -n "$D2_PY"
7: if [ "$1" = f1-only ]; then
8:     shift
9:     exec nice -n 19 "$D2_PY" -B d2_f1.py "$@"
10: fi
11: if [ "$1" = --mode ] && [ "$2" = host-synthetic ]; then
12:     exec nice -n 19 "$D2_PY" -B timed_d2_b_host_cl1044.py "$@"
13: fi
14: exec nice -n 19 "$D2_PY" -B run_d2_b_chain_cl1044.py "$@"

======== FILE T5\wayformer_posttraining_ports\policy31\cl1025_postfit\run_d2_b_chain_cl1044.py | sha256 483f58cbee2b65a88a74d4a609858ad3035d23c22ca6829b7dbe48c5db8caa08 | lines 1-30 of 30 | code: chain (entry as subprocess, then F1) ========
1: """Validate F1 strata before B entry, then run unchanged F1 after B passes."""
2: import argparse, csv, json, subprocess, sys
3: from pathlib import Path
4: from d2_b_entry import BASE
5: from d2_f1 import mapping_facts
6: 
7: def main(argv=None):
8:     q=argparse.ArgumentParser()
9:     q.add_argument('--f1-out',required=True)
10:     args,tail=q.parse_known_args(argv)
11:     f1=Path(args.f1_out)
12:     def option(k):return Path(tail[tail.index(k)+1])
13:     day=option('--out')
14:     feat=option('--features')
15:     if f1.exists() or f1.resolve()!=day.resolve().parent/(day.name+'_f1'):
16:         raise ValueError('F1 output must be a fresh sibling of the D2 output')
17:     with (feat/'eval_windows.csv').open(encoding='utf8',newline='') as f:
18:         city={}
19:         for row in csv.DictReader(f):
20:             vd,s=row['vehicle_day'],row['city_stratum']
21:             if city.setdefault(vd,s)!=s:raise ValueError('multiple strata for a vehicle-day')
22:     facts_payload=mapping_facts(list(city),city)
23:     rc=subprocess.call([sys.executable,'-B',str(BASE/'d2_dayseries_b.py'),*tail])
24:     if rc:return rc
25:     facts=day/'f1_facts.json'
26:     with facts.open('x',encoding='utf8') as f:
27:         json.dump(facts_payload,f,sort_keys=True,ensure_ascii=False)
28:     return subprocess.call([sys.executable,'-B',str(BASE/'d2_f1.py'),
29:                             '--day-table',str(day/'day_table.csv'),'--facts',str(facts),'--out',str(f1)])
30: if __name__=='__main__':sys.exit(main())

======== FILE T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_dayseries_b.py | sha256 0b72c4173a2474228020a67d6c40d2221bef75eff82b4a0e8d8c7264260d4bf5 | lines 1-206 of 206 | code: day-series program with the one label open ========
1: """CL966 script 1: per-vehicle-day theta series from the CL231 stored actions, the dev features and one label table,
2: through the frozen cl162 v1.2 reporter (Reporter.policy -> mean_q -> agg3), taken from the '_days' entries before any
3: JSON writing could drop them.  The comparator (script 3, d2_compare) runs in this same process before the day table
4: is written; on any mismatch the process ends with rc 3 and no day table exists.
5: 
6: Order: Dev (label-free, SHA-verified) -> rebuild actions and check their digests against the run-time
7: oof_actions_sha256 (P6; rc 4 on mismatch, before any label is opened) -> open the label table (once) -> Reporter.policy
8: for P_del and G_direct, three systems -> internal checks (P7; rc 5) -> comparator against --reference (rc 3) ->
9: day table.  The label arrays are opened once and never written.
10: 
11: Label access: open_label_table(--labels, --features, real_unlock=--unlock).  --unlock is empty in segment A (synthetic
12: table, the switch is not consulted) and the unlock file in segment B.  The environment variable CL162_REAL_LABEL_UNLOCK
13: must not be set (rc 2): the unlock is passed only explicitly.
14: 
15: rc: 0 day table written; 2 setup refused; 3 comparator mismatch; 4 actions identity mismatch; 5 internal check failed.
16: """
17: import argparse
18: import csv
19: import json
20: import math
21: import os
22: import sys
23: import time
24: from d2_b_entry import setup, check_loaded, mark_preopen
25: 
26: import numpy as np
27: 
28: from d2_lib import (SYS, SYS_S, THETA, ActionsMismatch, indep_agg, load_frozen, load_json, rebuild_actions,
29:                     sha256_file)
30: import d2_compare as CMP
31: 
32: 
33: def now():
34:     return time.strftime('%Y-%m-%dT%H:%M:%S%z')
35: 
36: 
37: def wjson(path, obj):
38:     with open(path, 'w', encoding='utf-8') as f:
39:         json.dump(obj, f, indent=1, sort_keys=True, ensure_ascii=False, allow_nan=True)
40:         f.write('\n')
41: 
42: 
43: def main(argv=None):
44:     ap = argparse.ArgumentParser()
45:     ap.add_argument('--code', required=True, help='directory holding the frozen cl162 package (CL231: supp01/code)')
46:     ap.add_argument('--features', required=True)
47:     ap.add_argument('--labels', required=True)
48:     ap.add_argument('--fixture-root')
49:     ap.add_argument('--mode', choices=('pc','host-synthetic','formal'), required=True)
50:     ap.add_argument('--config', required=True)
51:     ap.add_argument('--config-sha', required=True)
52:     ap.add_argument('--authority')
53:     ap.add_argument('--authority-sha')
54:     ap.add_argument('--access-snapshot')
55:     ap.add_argument('--unlock')
56:     ap.add_argument('--delta-lock', required=True)
57:     ap.add_argument('--actions-dir', required=True)
58:     ap.add_argument('--selection-dir', required=True)
59:     ap.add_argument('--reference', required=True, help='P7-shaped JSON; segment B: CL231 runs/own/report_P7.json')
60:     ap.add_argument('--stat-inference', required=True)
61:     ap.add_argument('--tol', type=float, default=1e-9)
62:     ap.add_argument('--out', required=True)
63:     a = ap.parse_args(argv)
64:     a.delta, lock_sha, bound = setup(a)
65:     os.makedirs(a.out, exist_ok=False)
66:     rec = {'start': now(), 'argv': sys.argv, 'args': vars(a), 'python': sys.version, 'numpy': np.__version__}
67: 
68:     def stop(rc, why):
69:         rec.update(end=now(), rc=rc, stop_reason=why)
70:         wjson(os.path.join(a.out, 'run_record.json'), rec)
71:         with open(os.path.join(a.out, 'STOP_rc%d' % rc), 'w', encoding='utf-8') as f:
72:             f.write(why + '\n')
73:         print('[d2_dayseries] STOP rc=%d: %s' % (rc, why), file=sys.stderr, flush=True)
74:         return rc
75: 
76:     C, LB, RP, mod_sha = load_frozen(a.code)
77:     check_loaded(bound, mod_sha)
78:     rec['module_sha256'] = mod_sha
79:     rec['delta_lock_sha256'] = lock_sha
80:     rec['input_sha256'] = {'reference': sha256_file(a.reference), 'stat_inference': sha256_file(a.stat_inference),
81:                            'features_MANIFEST.json': sha256_file(os.path.join(a.features, 'MANIFEST.json'))}
82:     if a.unlock:
83:         rec['input_sha256']['unlock'] = sha256_file(a.unlock)
84:     # ---- label-free part
85:     dev = C.Dev(a.features, verify=True, load_x=False)
86:     rec['dev'] = {'n_eval': dev.n, 'n_days': len(dev.day_names), 'n_recordings': len(dev.rec_names)}
87:     print('[d2_dayseries] %s features verified: %d windows, %d days' % (now(), dev.n, len(dev.day_names)),
88:           file=sys.stderr, flush=True)
89:     acts, achk, bad = {}, [], False
90:     for s, sv in enumerate(SYS):
91:         for pol, fam in (('P_del', 'del'), ('G_direct', 'swap')):
92:             cp = os.path.join(a.actions_dir, '%s_s%d.csv' % (pol, sv))
93:             sp = os.path.join(a.selection_dir, '%s_s%d.json' % (pol, sv))
94:             row = {'system': sv, 'policy': pol, 'csv': cp, 'csv_sha256': sha256_file(cp), 'selection': sp,
95:                    'selection_sha256': sha256_file(sp)}
96:             try:
97:                 ac = rebuild_actions(C, dev, cp, fam)
98:                 row['digest_observed'] = ac.digest()
99:                 row['acted'] = int(np.sum(ac.g))
100:             except ActionsMismatch as exc:
101:                 row['digest_observed'] = None
102:                 row['error'] = str(exc)
103:                 ac = None
104:             row['digest_expected'] = load_json(sp)['oof_actions_sha256']
105:             row['pass'] = row['digest_observed'] == row['digest_expected']
106:             bad = bad or not row['pass']
107:             achk.append(row)
108:             acts[(s, pol)] = ac
109:     wjson(os.path.join(a.out, 'actions_check.json'), achk)
110:     if bad:
111:         return stop(4, 'rebuilt actions differ from the run-time oof_actions_sha256 (see actions_check.json)')
112:     try:
113:         ref = CMP.reference_points(load_json(a.reference))
114:         if len(ref) != 16 or not all(math.isfinite(v) for v in ref.values()):
115:             raise ValueError('reference has a non-finite or incomplete point set')
116:         SI = RP.load_stat_inference(a.stat_inference)
117:     except (ValueError, KeyError, TypeError, OSError) as exc:
118:         return stop(2, 'pre-open reference/stats: ' + str(exc))
119:     mark_preopen(a, 'wayformer_d2_b')
120:     rec['pre_open'] = now()
121:     wjson(os.path.join(a.out, 'run_record.json'), rec)
122:     # ---- the one label access
123:     t0 = time.time()
124:     try:
125:         lab = LB.open_label_table(a.labels, a.features, real_unlock=(a.unlock or None))
126:     except Exception as exc:
127:         return stop(2, 'label boundary failed: ' + type(exc).__name__ + ': ' + str(exc))
128:     rec['label_open'] = {'time': now(), 'seconds': round(time.time() - t0, 3), 'synthetic': lab['header'].get('synthetic'),
129:                          'arrays': {k: v['sha256'] for k, v in lab['header']['arrays'].items()}}
130:     print('[d2_dayseries] %s label table opened (synthetic=%r)' % (now(), lab['header'].get('synthetic')),
131:           file=sys.stderr, flush=True)
132:     rep = RP.Reporter(dev, lab, a.delta, SI, RP.Options())
133:     per = {'P_del': [], 'G_direct': []}
134:     comps = {}
135:     for s in range(3):
136:         for pol, fam in (('P_del', 'del'), ('G_direct', 'swap')):
137:             R, comp = rep.policy(s, acts[(s, pol)], pol, fam)
138:             per[pol].append(R)
139:             comps[(s, pol)] = comp
140:     avg = {pol: rep.average(per[pol]) for pol in per}
141:     print('[d2_dayseries] %s reporter done' % now(), file=sys.stderr, flush=True)
142:     # ---- internal checks (P7) and the recomputed points
143:     n_days = len(dev.day_names)
144:     series, points, ichk, ibad = {}, {}, [], False
145:     for th, pol, _fam, key in THETA:
146:         comp_name = {'4_theta1': 'U', '4_theta2': 'theta2_term', '4_F_excess': 'F_excess', '4_F': 'F'}[key]
147:         for s in range(3):
148:             q = per[pol][s][key]
149:             days = q['_days']
150:             v = float(q['value'])
151:             m_series = math.fsum(days.values()) / len(days) if days else float('nan')
152:             iv, _ = indep_agg(dev, comps[(s, pol)][comp_name])
153:             r = {'theta': th, 'scope': SYS_S[s], 'value': v, 'n_days': len(days),
154:                  'diff_series_mean_vs_value': abs(m_series - v), 'diff_indep_agg_vs_value': abs(iv - v)}
155:             r['pass'] = (len(days) == n_days and r['diff_series_mean_vs_value'] <= a.tol and
156:                          r['diff_indep_agg_vs_value'] <= a.tol and math.isfinite(v))
157:             ibad = ibad or not r['pass']
158:             ichk.append(r)
159:             series[(th, SYS_S[s])] = days
160:             points[(th, SYS_S[s])] = v
161:         # three-system mean: point = mean of the system points; series = day-wise mean of the three series
162:         mv = float(avg[pol][key]['value'])
163:         dsets = [set(series[(th, sc)]) for sc in SYS_S]
164:         common = sorted(set.intersection(*dsets))
165:         mine = {d: math.fsum(series[(th, sc)][d] for sc in SYS_S) / 3.0 for d in common}
166:         theirs = avg[pol][key].get('_days', {})
167:         r = {'theta': th, 'scope': 'mean', 'value': mv, 'n_days': len(mine),
168:              'day_sets_equal': all(x == dsets[0] for x in dsets),
169:              'max_diff_daywise_mean_vs_reporter_average': max([abs(mine[d] - theirs[d]) for d in mine]) if theirs else None,
170:              'diff_mean_of_points_vs_value': abs(math.fsum(points[(th, sc)] for sc in SYS_S) / 3.0 - mv)}
171:         r['pass'] = (r['day_sets_equal'] and len(mine) == n_days and r['max_diff_daywise_mean_vs_reporter_average'] is not None
172:                      and r['max_diff_daywise_mean_vs_reporter_average'] <= a.tol and r['diff_mean_of_points_vs_value'] <= a.tol)
173:         ibad = ibad or not r['pass']
174:         ichk.append(r)
175:         series[(th, 'mean')] = mine
176:         points[(th, 'mean')] = mv
177:     wjson(os.path.join(a.out, 'internal_check.json'), ichk)
178:     if ibad:
179:         return stop(5, 'internal check failed (see internal_check.json); no day table written')
180:     # ---- comparator (script 3) before anything day-level is written
181:     ok, rows = CMP.compare(ref, points, a.tol)
182:     wjson(os.path.join(a.out, 'compare.json'), rows)
183:     if not ok:
184:         return stop(3, 'comparator: recomputed theta points differ from the reference (see compare.json); '
185:                        'no day table written')
186:     # ---- day table
187:     tp = os.path.join(a.out, 'day_table.csv')
188:     with open(tp, 'w', newline='', encoding='utf-8') as f:
189:         w = csv.writer(f, lineterminator='\n')
190:         w.writerow(['system', 'vehicle_day', 'city_stratum', 'theta1', 'theta2', 'theta3', 'theta4'])
191:         for sc in SYS_S:
192:             for d in range(n_days):
193:                 w.writerow([sc, dev.day_names[d], dev.day_city[d]] +
194:                            [repr(float(series[(th, sc)][d])) for th, _p, _f, _k in THETA])
195:     wjson(os.path.join(a.out, 'day_points.json'),
196:           {'%s|%s' % k: {'value': v, 'n_days': len(series[k])} for k, v in sorted(points.items())})
197:     rec.update(end=now(), rc=0, day_table_sha256=sha256_file(tp))
198:     wjson(os.path.join(a.out, 'run_record.json'), rec)
199:     with open(os.path.join(a.out, 'DONE'), 'w', encoding='utf-8') as f:
200:         f.write('rc 0\n')
201:     print('[d2_dayseries] %s done rc=0' % now(), file=sys.stderr, flush=True)
202:     return 0
203: 
204: 
205: if __name__ == '__main__':
206:     sys.exit(main())

======== FILE T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_b_entry.py | sha256 332e84f026adcbed278b69094a7de40807a0ad980d7d1e9211bd789734e7df8e | lines 1-159 of 159 | code: entry checks (setup, authority, unlock) ========
1: """CL1039 entry-only checks. No authority or access-log writer."""
2: import hashlib
3: import importlib.util
4: import json
5: import math
6: import os
7: from pathlib import Path
8: import sys
9: 
10: BASE=Path(__file__).resolve().parent
11: HOME=Path('/home/thsxw/cl788')
12: RUNTIME=HOME/'wayformer_nuplan_policy31_runtime_cl1015'
13: FORMAL=HOME/'wayformer_nuplan_policy31_formal_20261211_a01'
14: OUT=HOME/'wayformer_nuplan_postfit_cl1025'
15: FEATURES=HOME/'wayformer_nuplan_policy31_bind_20261211'/'features'
16: DELTA_SHA='de864fdda84cf37d0a26027d393a39b78ed9cd83cd56395117c4e17c273a751e'
17: FEATURE_SHA='47ec83ae4e6a2d404ac578602cd0dce7d8091ed8341fc0dc32e1dec6c4633267'
18: SEEDS=(20261006,20261007,20261008)
19: MODULES=('policy31.variants_v12.core','policy31.cl1012_r1.labels_r4','policy31.cl1012_r1.report_r4')
20: KEYS=('reference','stat_inference','delta_lock','features/MANIFEST.json','label/HEADER.json')+tuple(
21:     f'{folder}/{pol}_s{s}.{ext}' for folder,ext in (('actions','csv'),('selection','json'))
22:     for pol in ('P_del','G_direct') for s in SEEDS)
23: 
24: def digest(p):
25:     with Path(p).open('rb') as f:
26:         h=hashlib.sha256()
27:         for b in iter(lambda:f.read(4194304),b''):h.update(b)
28:         return h.hexdigest()
29: 
30: def checked(path, expected, role):
31:     if type(expected) is not str or digest(path)!=expected:
32:         raise ValueError(f'{role}: SHA mismatch')
33: 
34: def json_bytes(p,expected,role):
35:     raw=Path(p).read_bytes()
36:     if hashlib.sha256(raw).hexdigest()!=expected:raise ValueError(f'{role}: SHA mismatch')
37:     return json.loads(raw)
38: 
39: def within(p,r,role):
40:     q=Path(p).resolve()
41:     if not q.is_relative_to(r.resolve()):raise ValueError(f'{role}: outside bound Wayformer root')
42:     return q
43: 
44: def expected_paths(a):
45:     f=Path(a.features); l=Path(a.labels)
46:     result={'reference':Path(a.reference),'stat_inference':Path(a.stat_inference),
47:             'delta_lock':Path(a.delta_lock),'features/MANIFEST.json':f/'MANIFEST.json','label/HEADER.json':l/'HEADER.json'}
48:     for key in KEYS[5:]:
49:         folder,name=key.split('/')
50:         result[key]=Path(a.actions_dir if folder=='actions' else a.selection_dir)/name
51:     return result
52: 
53: def setup(a):
54:     if 'CL162_REAL_LABEL_UNLOCK' in os.environ:
55:         raise PermissionError('CL162_REAL_LABEL_UNLOCK is set; explicit unlock only')
56:     if os.environ.get('CUDA_VISIBLE_DEVICES','') or a.tol!=1e-9:
57:         raise ValueError('CPU only and fixed tolerance')
58:     if Path(a.out).exists():raise FileExistsError(f'output exists: {a.out}')
59:     local=a.mode=='pc'
60:     if local:
61:         root=Path(a.fixture_root).resolve(strict=True)
62:         if root.parent!=BASE or not root.name.startswith('synthetic_b_'):
63:             raise ValueError('not a local B synthetic root')
64:         if (root/'CL1025_SYNTHETIC_ONLY').read_bytes()!=b'CL1025 synthetic fixture\n':
65:             raise ValueError('not a local B synthetic fixture')
66:         for key in ('config','code','features','labels','actions_dir','selection_dir','reference','stat_inference','delta_lock','out'):
67:             within(getattr(a,key),root,key)
68:     else:
69:         within(a.config,OUT,'config')
70:         for key,r in (('out',OUT),('code',RUNTIME),('features',FEATURES),('actions_dir',FORMAL/'fits/own_base/actions'),
71:                       ('selection_dir',FORMAL/'fits/own_base/selection'),('stat_inference',RUNTIME),('delta_lock',OUT)):
72:             within(getattr(a,key),r,key)
73:         if Path(a.features).resolve()!=FEATURES or Path(a.code).resolve()!=RUNTIME:
74:             raise ValueError('changed Wayformer feature/runtime root')
75:         if a.mode=='formal':
76:             if Path(a.reference).resolve()!=FORMAL/'fits/own_base/report_P7.json' or Path(a.labels).resolve()!=FORMAL/'labels':
77:                 raise ValueError('changed formal own reference or label root')
78:         else:
79:             for key in ('labels','reference'):
80:                 within(getattr(a,key),OUT,key)
81:     if a.mode!='formal' and any((a.unlock,a.authority,a.authority_sha,a.access_snapshot)):
82:         raise PermissionError('synthetic modes never accept real authority, unlock or access snapshot')
83:     conf=json_bytes(a.config,a.config_sha,'config')
84:     if conf['mode']!=a.mode or set(conf['files'])!=set(KEYS):
85:         raise ValueError('wrong configuration stage or input set')
86:     if conf['files']['delta_lock']!=DELTA_SHA or (not local and conf['files']['features/MANIFEST.json']!=FEATURE_SHA):
87:         raise ValueError('locked Wayformer Delta or feature manifest differs')
88:     # All paths and declared file identities checked before imports or payload opens.
89:     for role,path in expected_paths(a).items():
90:         if local:within(path,root,role)
91:         else:
92:             roots={'reference':FORMAL/'fits/own_base' if a.mode=='formal' else OUT,
93:                    'stat_inference':RUNTIME,'delta_lock':OUT,'features/MANIFEST.json':FEATURES,
94:                    'label/HEADER.json':FORMAL/'labels' if a.mode=='formal' else OUT}
95:             within(path,roots.get(role,FORMAL/'fits/own_base'),role)
96:         if role!='label/HEADER.json':checked(path,conf['files'][role],role)
97:     code=Path(a.code).resolve()
98:     files={p.relative_to(code).as_posix():p for sub in ('policy31','wfledger')
99:            for p in (code/sub).rglob('*.py') if p.is_file()}
100:     if (code/'score_store.py').is_file():files['score_store.py']=code/'score_store.py'
101:     if set(files)!=set(conf['code']):
102:         raise ValueError('bound runtime module inventory mismatch')
103:     for rel,p in files.items():checked(within(p,code,'runtime'),conf['code'][rel],rel)
104:     # Authorize before even inspecting a real header.
105:     authority=None
106:     if a.mode=='formal':
107:         if not all((a.authority,a.authority_sha,a.access_snapshot,a.unlock)):
108:             raise PermissionError('D2-B needs new, explicit owner authority and reservation')
109:         for p in (a.authority,a.access_snapshot,a.unlock):within(p,OUT,'authority input')
110:         authority=json_bytes(a.authority,a.authority_sha,'authority')
111:         if not (authority.get('stage')=='wayformer_d2_b' and authority.get('approved') is True and
112:                 authority.get('config_sha256')==a.config_sha and authority.get('label_header_sha256')==conf['files']['label/HEADER.json']):
113:             raise PermissionError('owner authority identity or stage mismatch')
114:         checked(a.access_snapshot,authority['access_snapshot_sha256'],'access snapshot')
115:         checked(a.unlock,authority['unlock_sha256'],'explicit unlock')
116:         res=authority['reservation']
117:         n,off=res['byte_count'],res['byte_offset']
118:         if type(n) is not int or type(off) is not int or not (0<n<=65536 and off>=0):
119:             raise ValueError('invalid access reservation range')
120:         with Path(a.access_snapshot).open('rb') as f:
121:             f.seek(off); b=f.read(n)
122:         if len(b)!=n or hashlib.sha256(b).hexdigest()!=res['record_sha256']:
123:             raise PermissionError('pre-open reservation differs')
124:     hd=json_bytes(Path(a.labels)/'HEADER.json',conf['files']['label/HEADER.json'],'label header')
125:     manifest=json.loads((Path(a.features)/'MANIFEST.json').read_bytes())
126:     if (hd.get('format')!='cl162-label-table-v1' or
127:         hd.get('binding')!={k:manifest[k]['sha256'] for k in ('index_oi.npy','eval_windows.csv','windows_index.csv','x_oi.npy','x_o.npy')}):
128:         raise ValueError('label header feature or format mismatch')
129:     if a.mode=='formal':
130:         if hd.get('synthetic') is not False or hd.get('real_marker')!='CL173-REAL-DEV-LABELS-FROM-SCORING-OUTPUTS':
131:             raise PermissionError('not the expected formal table type')
132:         u=json_bytes(a.unlock,authority['unlock_sha256'],'explicit unlock')
133:         verify_unlock(u,conf['files']['label/HEADER.json'],hd)
134:     elif hd.get('synthetic') is not True or hd.get('synthetic_marker')!='CL162-SYNTHETIC-LABELS-NOT-DERIVED-FROM-ANY-LEDGER':
135:         raise PermissionError('synthetic mode refuses this header')
136:     lock=json_bytes(a.delta_lock,DELTA_SHA,'Delta lock')
137:     delta=lock['delta_wf_mm']
138:     if type(delta) not in (int,float) or not math.isfinite(delta) or delta!=2.4881979157507845:
139:         raise ValueError('invalid Wayformer Delta')
140:     a.unlock=a.unlock or ''
141:     return delta,DELTA_SHA,conf
142: 
143: def verify_unlock(u,sha,header):
144:     if (u.get('format')!='cl162-real-label-unlock-v1' or u.get('accept_real_labels') is not True or
145:         u.get('label_header_sha256')!=sha):
146:         raise PermissionError('explicit unlock names another table or is not approved')
147:     sl=header.get('slices',[])
148:     if [x.get('system') for x in sl]!=list(SEEDS) or u.get('slice_header_sha256')!=[x.get('header_sha256') for x in sl]:
149:         raise PermissionError('explicit unlock slice binding mismatch')
150: 
151: def check_loaded(conf, shas):
152:     for n in MODULES:
153:         rel=n.replace('.','/')+'.py'
154:         if shas[n]!=conf['code'][rel]:raise ValueError('loaded module SHA mismatch '+n)
155: 
156: def mark_preopen(a, stage):
157:     with (Path(a.out)/'OPEN_BOUNDARY.json').open('x',encoding='utf8') as f:
158:         json.dump({'stage':stage,'mode':a.mode,'intent':'Table open requested; this record does not assert a payload was read.',
159:                    'config_sha256':a.config_sha},f)

======== FILE T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_lib.py | sha256 75cd37398255d566cef150852365dcaca2a6194a76c924001f2c582a40619a8f | lines 1-129 of 129 | code: shared library (frozen-module loader, action rebuild, independent aggregation) ========
1: """CL966 D2 shared helpers (label-free except where a caller passes an opened label table).
2: 
3: - load_frozen(code_dir): import the frozen cl162 package (v1.2, the CL231 code) from code_dir; returns (core, labels, report)
4:   and the SHA-256 of each module file actually imported.
5: - rebuild_actions(...): rebuild a CL231 Actions object from its stored actions CSV, checking every row against the
6:   label-free Dev structure; digest() is compared with the run-time oof_actions_sha256 by the caller.
7: - indep_agg(...): an aggregation written here, independent of core.agg3: window -> recording mean, recording ->
8:   vehicle-day mean (recordings equal), vehicle-day equal mean.  weight_by_windows=True is the deliberate wrong variant
9:   (recordings weighted by their window count inside a day) used only by the self-test to show the check can fail.
10: """
11: import csv
12: import hashlib
13: import importlib
14: import json
15: import math
16: import os
17: import sys
18: 
19: import numpy as np
20: 
21: SYS = (20261006, 20261007, 20261008)
22: SYS_S = tuple(str(s) for s in SYS)
23: # theta name -> (policy, family, report key)   (run_pipeline.py lines 239-240; report.py lines 114-115)
24: THETA = (('theta1', 'P_del', 'del', '4_theta1'), ('theta2', 'P_del', 'del', '4_theta2'),
25:          ('theta3', 'G_direct', 'swap', '4_F_excess'), ('theta4', 'G_direct', 'swap', '4_F'))
26: # component of core.components used by each report key
27: COMPONENT = {'4_theta1': 'U', '4_theta2': 'theta2_term', '4_F_excess': 'F_excess', '4_F': 'F'}
28: CSV_HEADER = ['window_id', 'fold', 'replaceable', 'act', 'o', 'i', 'score', 'tau', 'T', 'pred_mm']
29: 
30: 
31: def sha256_file(p):
32:     h = hashlib.sha256()
33:     with open(p, 'rb') as f:
34:         for b in iter(lambda: f.read(1 << 22), b''):
35:             h.update(b)
36:     return h.hexdigest()
37: 
38: 
39: def load_frozen(code_dir):
40:     code_dir = os.path.abspath(code_dir)
41:     if code_dir not in sys.path:
42:         sys.path.insert(0, code_dir)
43:     C = importlib.import_module('policy31.variants_v12.core')
44:     LB = importlib.import_module('policy31.cl1012_r1.labels_r4')
45:     RP = importlib.import_module('policy31.cl1012_r1.report_r4')
46:     if C.K != 31 or RP.K != 31 or LB.K != 31:
47:         raise RuntimeError("expected the Wayformer 31-slot package")
48:     shas = {}
49:     for m in (C, LB, RP):
50:         f = os.path.abspath(m.__file__)
51:         if not f.startswith(code_dir + os.sep):
52:             raise RuntimeError('module %s imported from %s, not from %s' % (m.__name__, f, code_dir))
53:         shas[m.__name__] = sha256_file(f)
54:     return C, LB, RP, shas
55: 
56: 
57: class ActionsMismatch(RuntimeError):
58:     pass
59: 
60: 
61: def rebuild_actions(C, dev, csv_path, kind):
62:     """Actions(dev, kind) with g, row, o (the three digest fields) rebuilt from a CL231 actions CSV."""
63:     with open(csv_path, newline='', encoding='utf-8') as f:
64:         rd = csv.reader(f)
65:         hdr = next(rd)
66:         rows = list(rd)
67:     if hdr != CSV_HEADER:
68:         raise ActionsMismatch('%s: header %r' % (csv_path, hdr))
69:     if len(rows) != dev.n:
70:         raise ActionsMismatch('%s: %d rows, dev has %d evaluation windows' % (csv_path, len(rows), dev.n))
71:     a = C.Actions(dev, kind)
72:     lookup = None
73:     if kind == 'swap':
74:         lookup = {}
75:         for r in range(dev.n_oi):
76:             lookup[(int(dev.row_window[r]), int(dev.row_o[r]), int(dev.row_i[r]))] = r
77:     for e, r in enumerate(rows):
78:         if r[0] != dev.window_id[e] or int(r[1]) != int(dev.fold[e]) or int(r[2]) != int(dev.repl[e]):
79:             raise ActionsMismatch('%s row %d: window_id / fold / replaceable differ from Dev' % (csv_path, e))
80:         act = int(r[3])
81:         if act not in (0, 1):
82:             raise ActionsMismatch('%s row %d: act %r' % (csv_path, e, r[3]))
83:         if act == 0:
84:             if r[4] != '' or r[5] != '':
85:                 raise ActionsMismatch('%s row %d: o/i set on an abstention' % (csv_path, e))
86:             continue
87:         if not dev.repl[e]:
88:             raise ActionsMismatch('%s row %d: action on a non-replaceable window' % (csv_path, e))
89:         a.g[e] = True
90:         a.o[e] = int(r[4])
91:         if kind == 'swap':
92:             key = (int(dev.widx[e]), int(r[4]), int(r[5]))
93:             if key not in lookup:
94:                 raise ActionsMismatch('%s row %d: (widx, o, i) %r not in index_oi' % (csv_path, e, key))
95:             a.row[e] = lookup[key]
96:         else:
97:             if r[5] != '':
98:                 raise ActionsMismatch('%s row %d: i set on a deletion' % (csv_path, e))
99:             if not 1 <= a.o[e] <= C.K:
100:                 raise ActionsMismatch('%s row %d: slot %d' % (csv_path, e, a.o[e]))
101:     return a
102: 
103: 
104: def indep_agg(dev, values, weight_by_windows=False):
105:     """Day-equal mean of per-window values; returns (mean, {day index: day value})."""
106:     values = np.asarray(values, dtype=np.float64)
107:     n_rec = len(dev.rec_names)
108:     n_day = len(dev.day_names)
109:     rec_sum = np.zeros(n_rec)
110:     rec_cnt = np.zeros(n_rec)
111:     np.add.at(rec_sum, dev.rec, values)
112:     np.add.at(rec_cnt, dev.rec, 1.0)
113:     rec_mean = rec_sum / rec_cnt
114:     w = rec_cnt if weight_by_windows else np.ones(n_rec)
115:     day_num = np.zeros(n_day)
116:     day_den = np.zeros(n_day)
117:     np.add.at(day_num, dev.rec_day, w * rec_mean)
118:     np.add.at(day_den, dev.rec_day, w)
119:     day_val = day_num / day_den
120:     return float(np.mean(day_val)), {d: float(day_val[d]) for d in range(n_day)}
121: 
122: 
123: def load_json(p):
124:     with open(p, encoding='utf-8') as f:
125:         return json.load(f)
126: 
127: 
128: def finite(x):
129:     return isinstance(x, float) and math.isfinite(x)

======== FILE T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_compare.py | sha256 2a0a5bc47f7f927394b2ca5fe14a9c4368430e16e48d6f274065a503fcfdae7e | lines 1-58 of 58 | code: comparator ========
1: """CL966 script 3: comparator.  Reads the four theta point values of the three systems and their three-system mean from a
2: P7-shaped reference (CL231 report_P7.json in segment B) and compares them with the recomputed values.
3: 
4: reference_points(p7) -> {(theta, scope): value}, scope in ('20261006', '20261007', '20261008', 'mean')
5: compare(ref, rec, tol) -> (ok, rows); ok only if every pair is finite and |ref - rec| <= tol.
6: The tolerance is the dispatch's 1e-9 mm (DISPATCH_CL966 section 2, third bullet).
7: Standalone use: python d2_compare.py REFERENCE.json RECOMPUTED.json TOL  (RECOMPUTED = {"theta|scope": value}).
8: """
9: import json
10: import math
11: import sys
12: 
13: from d2_lib import SYS_S, THETA
14: 
15: SCOPES = SYS_S + ('mean',)
16: 
17: 
18: def reference_points(p7):
19:     out = {}
20:     for th, pol, _fam, key in THETA:
21:         for s in SYS_S:
22:             out[(th, s)] = float(p7['policies'][pol]['per_system'][s][key]['value'])
23:         out[(th, 'mean')] = float(p7['theta'][th]['value'])
24:         # inside the reference: the theta block must be the policy block's mean_of_systems (run_pipeline 237-240)
25:         mos = float(p7['policies'][pol]['mean_of_systems'][key]['value'])
26:         if not (mos == out[(th, 'mean')]):
27:             raise ValueError('reference: theta.%s %r != policies.%s.mean_of_systems.%s %r'
28:                              % (th, out[(th, 'mean')], pol, key, mos))
29:     return out
30: 
31: 
32: def compare(ref, rec, tol):
33:     rows, ok = [], True
34:     for th, _p, _f, _k in THETA:
35:         for sc in SCOPES:
36:             r, x = ref[(th, sc)], rec.get((th, sc), float('nan'))
37:             fin = math.isfinite(r) and math.isfinite(x)
38:             d = abs(r - x) if fin else float('inf')
39:             p = fin and d <= tol
40:             ok = ok and p
41:             rows.append({'theta': th, 'scope': sc, 'reference': r, 'recomputed': x, 'abs_diff': d, 'tol': tol,
42:                          'pass': p})
43:     return ok, rows
44: 
45: 
46: def main(argv):
47:     ref = reference_points(json.load(open(argv[1], encoding='utf-8')))
48:     raw = json.load(open(argv[2], encoding='utf-8'))
49:     rec = {tuple(k.split('|')): float(v) for k, v in raw.items()}
50:     ok, rows = compare(ref, rec, float(argv[3]))
51:     for r in rows:
52:         print('%s %s %s ref=%r rec=%r diff=%r' % ('PASS' if r['pass'] else 'FAIL', r['theta'], r['scope'],
53:                                                  r['reference'], r['recomputed'], r['abs_diff']))
54:     return 0 if ok else 3
55: 
56: 
57: if __name__ == '__main__':
58:     sys.exit(main(sys.argv))

======== FILE T5\wayformer_posttraining_ports\policy31\cl1025_postfit\d2_f1.py | sha256 03de7b7f54462eea32d46540de4442c8c569fe88fd8efb574e8a81208d31a1a7 | lines 1-293 of 293 | code: F1 (label-free) ========
1: """CL966 script 2: F1 descriptive dependence diagnostic (F1_SPEC_v1 sections 2-7, RULINGS 2026-11-02 14:40, dispatch
2: CL966 section 2) on the day table written by script 1.  Reads no label, no result file other than the day table.
3: 
4: Scopes: each system separately, and the three-system mean (days present for all three systems; the three day
5: contributions averaged day by day first; the mean scope is the reviewer's addition, dispatch section 2 bullet 2).
6: Schemes (global, unstratified): 2A literal vehicle-ID clusters, 2B literal date clusters, day reference (vehicle-days).
7:   Each scheme of each scope gets a fresh numpy Generator(PCG64(20261021)); one index matrix
8:   Generator.integers(0, G, size=(10000, G)) per scheme, shared by the four thetas.
9:   replicate mean = sum of the day contributions of all drawn clusters (with multiplicity) / number of day instances drawn.
10: SE = sample standard deviation (ddof = 1) of the 10,000 replicate means.  DE_veh = SE_2A^2 / SE_day^2,
11: DE_date = SE_2B^2 / SE_day^2 ("descriptive variance ratio under this resampling design").
12: NA (with reason), nothing dropped, redrawn or zero-filled: global effective clusters < 2; non-finite input or replicate;
13: SE zero or non-finite; DE denominator not positive.  One scheme's NA does not change another scheme's result.
14: 2E: leave out one literal vehicle ID (all its days) or one date (all its days); recompute the day-equal mean; range of
15: the change and the unit with the largest absolute change (first in UTF-8 order on ties).  Not a confidence interval.
16: Cluster map: vehicle_day "DATE_VEH" split at the first '_' (date, vehicle), the rule of f1_facts/f1_cluster_structure.py;
17: analysis group = city_stratum, with the stratum '未认证' as the group '城市未知组' (f1_cluster_structure.json "note").
18: The map is checked against f1_cluster_structure.json (group sizes, clusters per group, clusters spanning groups):
19: mismatch -> rc 6, nothing computed.
20: """
21: import argparse
22: import csv
23: import hashlib
24: import json
25: import math
26: import os
27: import sys
28: import time
29: 
30: import numpy as np
31: 
32: THETAS = ('theta1', 'theta2', 'theta3', 'theta4')
33: SYSTEMS = ('20261006', '20261007', '20261008')
34: SEED = 20261021
35: B_DEFAULT = 10000
36: UNKNOWN_STRATUM, UNKNOWN_GROUP = '未认证', '城市未知组'
37: BOSTON_DISCLOSURE = 'Boston 仅 1 辆车；本结果不增加该城市的独立车辆证据，也不提供 Boston 特定的依赖估计。'
38: NAME_DE = '本重抽设计下的描述性方差比'
39: NOTE_COMPOSITION = '不按分析组份额合成；各组构成随 replicate 波动，这是本设计的特征。'
40: NOTE_2E = '2E 是留一影响范围，不是置信区间。'
41: NOTE_UNKNOWN = ('城市未知组保留，不猜城市、不删除；unauthenticated_test_archive 是来源状态，不是城市名。')
42: 
43: 
44: def ukey(s):
45:     return s.encode('utf-8')
46: 
47: 
48: def group_of(stratum):
49:     return UNKNOWN_GROUP if stratum == UNKNOWN_STRATUM else stratum
50: 
51: 
52: def split_vd(vd):
53:     date, veh = vd.split('_', 1)
54:     return date, veh
55: 
56: 
57: def read_day_table(path):
58:     with open(path, newline='', encoding='utf-8') as f:
59:         rows = list(csv.DictReader(f))
60:     tab = {}
61:     for r in rows:
62:         tab.setdefault(r['system'], {})[r['vehicle_day']] = (r['city_stratum'], [float(r[t]) for t in THETAS])
63:     return tab
64: 
65: 
66: def mapping_facts(vds, city):
67:     """The f1_cluster_structure.json quantities recomputed from the vehicle-day names and strata."""
68:     grp = {vd: group_of(city[vd]) for vd in vds}
69:     groups = sorted(set(grp.values()), key=ukey)
70:     out = {'group_vehicle_day_counts': {g: sum(1 for vd in vds if grp[vd] == g) for g in groups},
71:            'within_group_cluster_counts': {g: {'vehicle_days': sum(1 for vd in vds if grp[vd] == g),
72:                                                'vehicles': len({split_vd(vd)[1] for vd in vds if grp[vd] == g}),
73:                                                'dates': len({split_vd(vd)[0] for vd in vds if grp[vd] == g})}
74:                                            for g in groups}}
75:     dates = sorted({split_vd(vd)[0] for vd in vds}, key=ukey)
76:     vehs = sorted({split_vd(vd)[1] for vd in vds}, key=ukey)
77:     out['clusters_spanning_groups'] = {
78:         'dates': [d for d in dates if len({grp[vd] for vd in vds if split_vd(vd)[0] == d}) > 1],
79:         'vehicles': [v for v in vehs if len({grp[vd] for vd in vds if split_vd(vd)[1] == v}) > 1]}
80:     return out
81: 
82: 
83: def clusters(vds, scheme):
84:     """vds in UTF-8 order; returns (cluster keys, list of member row index arrays)."""
85:     if scheme == 'day':
86:         key = {vd: vd for vd in vds}
87:     elif scheme == '2A':
88:         key = {vd: split_vd(vd)[1] for vd in vds}
89:     elif scheme == '2B':
90:         key = {vd: split_vd(vd)[0] for vd in vds}
91:     else:
92:         raise ValueError(scheme)
93:     keys = sorted(set(key.values()), key=ukey)
94:     members = [np.array([j for j, vd in enumerate(vds) if key[vd] == k], dtype=np.int64) for k in keys]
95:     return keys, members
96: 
97: 
98: def replicate_means(X, members, idx):
99:     """X (N, K) day contributions; members per cluster; idx (B, G) drawn cluster indices.
100:     Replicate mean = sum of all day contributions of the drawn clusters (with multiplicity) / drawn day instances."""
101:     T = np.stack([X[m].sum(axis=0) for m in members])            # (G, K) cluster sums
102:     n = np.array([len(m) for m in members], dtype=np.float64)    # (G,) cluster sizes in days
103:     return T[idx].sum(axis=1) / n[idx].sum(axis=1)[:, None]
104: 
105: 
106: def draw(G, B, seed):
107:     rng = np.random.Generator(np.random.PCG64(seed))
108:     idx = rng.integers(0, G, size=(B, G))
109:     rec = {'bit_generator': 'PCG64', 'seed': seed, 'fresh_generator': True, 'G': G, 'B': B,
110:            'draw': 'Generator.integers(0, G, size=(B, G)), row b = replicate b',
111:            'index_sha256': hashlib.sha256(np.ascontiguousarray(idx, dtype='<i8').tobytes()).hexdigest(),
112:            'state_after': str(rng.bit_generator.state['state']['state'])}
113:     return idx, rec
114: 
115: 
116: def run_scheme(X, members, B, seed):
117:     """Returns (per-theta results, stream record).  Nothing is dropped: a non-finite replicate makes that theta NA."""
118:     G = len(members)
119:     res = {}
120:     if G < 2:
121:         for k, th in enumerate(THETAS):
122:             res[th] = {'se': None, 'na': 'global effective clusters < 2 (G = %d)' % G}
123:         return res, {'G': G, 'drawn': False}
124:     idx, srec = draw(G, B, seed)
125:     reps = replicate_means(X, members, idx)
126:     for k, th in enumerate(THETAS):
127:         col = X[:, k]
128:         if not np.isfinite(col).all():
129:             res[th] = {'se': None, 'na': 'non-finite input (%d day values)' % int(np.sum(~np.isfinite(col)))}
130:             continue
131:         r = reps[:, k]
132:         nf = int(np.sum(~np.isfinite(r)))
133:         if nf:
134:             res[th] = {'se': None, 'na': 'non-finite replicate (%d of %d)' % (nf, B), 'replicates': B}
135:             continue
136:         se = float(np.std(r, ddof=1))
137:         if not math.isfinite(se) or se == 0.0:
138:             res[th] = {'se': None, 'na': 'SE zero or non-finite (%r)' % se, 'replicates': B}
139:             continue
140:         res[th] = {'se': se, 'na': None, 'replicates': B, 'replicate_mean_of_means': float(np.mean(r))}
141:     return res, srec
142: 
143: 
144: def leave_one_out(X, vds, point, scheme):
145:     keys, members = clusters(vds, scheme)
146:     out = {}
147:     for k, th in enumerate(THETAS):
148:         if not np.isfinite(X[:, k]).all():
149:             out[th] = {'na': 'non-finite input'}
150:             continue
151:         ch = []
152:         for key, m in zip(keys, members):
153:             keep = np.ones(len(vds), dtype=bool)
154:             keep[m] = False
155:             if not keep.any():
156:                 ch.append((key, None, None))
157:                 continue
158:             est = math.fsum(X[keep, k].tolist()) / int(keep.sum())
159:             ch.append((key, est, est - point[th]))
160:         good = [c for c in ch if c[2] is not None]
161:         if not good:
162:             out[th] = {'na': 'no unit leaves a non-empty set'}
163:             continue
164:         big = max(good, key=lambda c: abs(c[2]))                  # first maximum in UTF-8 key order
165:         out[th] = {'units': len(keys), 'change_min': min(c[2] for c in good), 'change_max': max(c[2] for c in good),
166:                    'estimate_min': min(c[1] for c in good), 'estimate_max': max(c[1] for c in good),
167:                    'max_influence_unit': big[0], 'max_influence_change': big[2],
168:                    'units_leaving_empty_set': [c[0] for c in ch if c[2] is None]}
169:     return out
170: 
171: 
172: def analyse_scope(X, vds, city, B, seed):
173:     N = len(vds)
174:     point = {th: (math.fsum(X[:, k].tolist()) / N if np.isfinite(X[:, k]).all() else None)
175:              for k, th in enumerate(THETAS)}
176:     sch, streams = {}, {}
177:     for scheme in ('2A', '2B', 'day'):
178:         _, members = clusters(vds, scheme)
179:         sch[scheme], streams[scheme] = run_scheme(X, members, B, seed)       # fresh generator per scheme
180:         if scheme == '2A':
181:             for th in THETAS:
182:                 sch[scheme][th]['fixed_disclosure'] = BOSTON_DISCLOSURE
183:     de = {}
184:     for th in THETAS:
185:         dd = sch['day'][th]['se']
186:         for name, scheme in (('DE_veh', '2A'), ('DE_date', '2B')):
187:             sn = sch[scheme][th]['se']
188:             if dd is None or not (dd * dd > 0.0) or not math.isfinite(dd * dd):
189:                 r = {'value': None, 'na': 'DE denominator not positive or day-reference SE NA (%s)'
190:                      % sch['day'][th]['na']}
191:             elif sn is None:
192:                 r = {'value': None, 'na': 'numerator SE NA (%s: %s)' % (scheme, sch[scheme][th]['na'])}
193:             else:
194:                 v = (sn * sn) / (dd * dd)
195:                 r = {'value': v, 'na': None} if math.isfinite(v) else {'value': None, 'na': 'non-finite ratio'}
196:             r['name'] = NAME_DE
197:             if name == 'DE_veh':
198:                 r['fixed_disclosure'] = BOSTON_DISCLOSURE
199:             de.setdefault(th, {})[name] = r
200:     loo = {'vehicle': leave_one_out(X, vds, point, '2A'), 'date': leave_one_out(X, vds, point, '2B')}
201:     unk = [j for j, vd in enumerate(vds) if group_of(city[vd]) == UNKNOWN_GROUP]
202:     unknown = {'group': UNKNOWN_GROUP, 'n_vehicle_days': len(unk), 'vehicle_days': [vds[j] for j in unk],
203:                'note': NOTE_UNKNOWN, 'per_theta': {}}
204:     for k, th in enumerate(THETAS):
205:         vals = X[unk, k].tolist()
206:         unknown['per_theta'][th] = {'group_mean': (math.fsum(vals) / len(vals)) if vals else None,
207:                                     'contribution_to_point': math.fsum(vals) / N}
208:     return {'n_vehicle_days': N, 'points': point, 'schemes': sch, 'DE': de, '2E': loo, 'city_unknown': unknown,
209:             'streams': streams}
210: 
211: 
212: def scope_matrices(tab):
213:     out = {}
214:     for sc in SYSTEMS:
215:         vds = sorted(tab[sc], key=ukey)
216:         out[sc] = (vds, {vd: tab[sc][vd][0] for vd in vds}, np.array([tab[sc][vd][1] for vd in vds], dtype=np.float64))
217:     common = sorted(set.intersection(*[set(tab[sc]) for sc in SYSTEMS]), key=ukey)
218:     Xm = np.array([[math.fsum(tab[sc][vd][1][k] for sc in SYSTEMS) / 3.0 for k in range(4)] for vd in common],
219:                   dtype=np.float64)
220:     out['mean3'] = (common, {vd: tab[SYSTEMS[0]][vd][0] for vd in common}, Xm)
221:     return out
222: 
223: 
224: def main(argv=None):
225:     ap = argparse.ArgumentParser()
226:     ap.add_argument('--day-table', required=True)
227:     ap.add_argument('--facts', required=True, help='f1_facts/f1_cluster_structure.json (b7ad2b86...)')
228:     ap.add_argument('--out', required=True)
229:     ap.add_argument('--replicates', type=int, default=B_DEFAULT)
230:     ap.add_argument('--seed', type=int, default=SEED)
231:     a = ap.parse_args(argv)
232:     os.makedirs(a.out, exist_ok=False)
233:     t0 = time.strftime('%Y-%m-%dT%H:%M:%S%z')
234:     with open(a.day_table, 'rb') as f:
235:         tsha = hashlib.sha256(f.read()).hexdigest()
236:     with open(a.facts, 'rb') as f:
237:         fb = f.read()
238:     facts = json.loads(fb.decode('utf-8'))
239:     tab = read_day_table(a.day_table)
240:     mats = scope_matrices(tab)
241:     vds, city, _ = mats[SYSTEMS[0]]
242:     mine = mapping_facts(vds, city)
243:     mcheck = {k: {'observed': mine[k], 'expected': facts[k], 'pass': mine[k] == facts[k]} for k in mine}
244:     for sc in SYSTEMS[1:] + ('mean3',):
245:         mcheck['same_days_and_strata_' + sc] = {'pass': mats[sc][0] == vds and mats[sc][1] == city}
246:     res = {'inputs': {'day_table': a.day_table, 'day_table_sha256': tsha, 'facts': a.facts,
247:                       'facts_sha256': hashlib.sha256(fb).hexdigest(), 'replicates': a.replicates, 'seed': a.seed,
248:                       'numpy': np.__version__, 'start': t0},
249:            'mapping_check': mcheck,
250:            'notes': {'DE_name': NAME_DE, 'composition': NOTE_COMPOSITION, '2E': NOTE_2E,
251:                      'mean3': 'three-system mean scope: added by the reviewer session (dispatch CL966 section 2), '
252:                               'to be confirmed at the gate'}}
253:     if not all(v['pass'] for v in mcheck.values()):
254:         res['stop'] = 'cluster map differs from f1_cluster_structure.json; nothing computed'
255:         with open(os.path.join(a.out, 'f1_results.json'), 'w', encoding='utf-8') as f:
256:             json.dump(res, f, indent=1, ensure_ascii=False, sort_keys=True)
257:         print('[d2_f1] STOP rc=6 cluster map mismatch', file=sys.stderr)
258:         return 6
259:     res['scopes'] = {}
260:     for sc in SYSTEMS + ('mean3',):
261:         v, c, X = mats[sc]
262:         res['scopes'][sc] = analyse_scope(X, v, c, a.replicates, a.seed)
263:     res['inputs']['end'] = time.strftime('%Y-%m-%dT%H:%M:%S%z')
264:     with open(os.path.join(a.out, 'f1_results.json'), 'w', encoding='utf-8') as f:
265:         json.dump(res, f, indent=1, ensure_ascii=False, sort_keys=True, allow_nan=True)
266:         f.write('\n')
267:     with open(os.path.join(a.out, 'f1_summary.csv'), 'w', newline='', encoding='utf-8') as f:
268:         w = csv.writer(f, lineterminator='\n')
269:         w.writerow(['scope', 'theta', 'point', 'SE_2A', 'SE_2B', 'SE_day', 'DE_veh', 'DE_date', 'NA_reasons',
270:                     '2E_vehicle_change_min', '2E_vehicle_change_max', '2E_vehicle_max_unit',
271:                     '2E_date_change_min', '2E_date_change_max', '2E_date_max_unit', 'fixed_disclosure_2A_DE_veh'])
272:         for sc, R in res['scopes'].items():
273:             for th in THETAS:
274:                 S = R['schemes']
275:                 nas = '; '.join('%s: %s' % (k, x) for k, x in (('2A', S['2A'][th]['na']), ('2B', S['2B'][th]['na']),
276:                                                                ('day', S['day'][th]['na']),
277:                                                                ('DE_veh', R['DE'][th]['DE_veh']['na']),
278:                                                                ('DE_date', R['DE'][th]['DE_date']['na'])) if x)
279:                 lv, ld = R['2E']['vehicle'][th], R['2E']['date'][th]
280:                 w.writerow([sc, th, repr(R['points'][th]), repr(S['2A'][th]['se']), repr(S['2B'][th]['se']),
281:                             repr(S['day'][th]['se']), repr(R['DE'][th]['DE_veh']['value']),
282:                             repr(R['DE'][th]['DE_date']['value']), nas,
283:                             repr(lv.get('change_min')), repr(lv.get('change_max')), lv.get('max_influence_unit'),
284:                             repr(ld.get('change_min')), repr(ld.get('change_max')), ld.get('max_influence_unit'),
285:                             BOSTON_DISCLOSURE])
286:     with open(os.path.join(a.out, 'DONE'), 'w', encoding='utf-8') as f:
287:         f.write('rc 0\n')
288:     print('[d2_f1] done rc=0', file=sys.stderr)
289:     return 0
290: 
291: 
292: if __name__ == '__main__':
293:     sys.exit(main())

======== FILE T5\wayformer_posttraining_ports\policy31\cl1025_postfit\timed_d2_b_host_cl1044.py | sha256 526c44c497fefc4b5bbcbe1fee8f37a37097681e059f1fbc6cd13e722721ce90 | lines 1-53 of 53 | code: timing wrapper used only by the rehearsal ========
1: """Wall-clock stage measurement for the authorized host-synthetic rehearsal only."""
2: import functools, json, sys, time
3: from pathlib import Path
4: 
5: def timed(key, fn, totals):
6:     @functools.wraps(fn)
7:     def wrapped(*args, **kwargs):
8:         start=time.perf_counter()
9:         try:
10:             return fn(*args, **kwargs)
11:         finally:
12:             totals[key]=totals.get(key,0.0)+time.perf_counter()-start
13:     return wrapped
14: 
15: def main(argv):
16:     if argv.count('--mode')!=1 or argv[argv.index('--mode')+1]!='host-synthetic':
17:         raise ValueError('host-synthetic only')
18:     import run_d2_b_chain_cl1044 as chain
19:     import d2_dayseries_b as b
20:     totals={}
21:     def load(code):
22:         c,l,r,shas=original_load(code)
23:         c.Dev.__init__=timed('feature_verify',c.Dev.__init__,totals)
24:         l.open_label_table=timed('label_open_validate',l.open_label_table,totals)
25:         for name in ('__init__','policy','average'):
26:             setattr(r.Reporter,name,timed('reporter',getattr(r.Reporter,name),totals))
27:         return c,l,r,shas
28:     original_load=b.load_frozen
29:     b.load_frozen=load
30:     b.rebuild_actions=timed('rebuild_six_actions',b.rebuild_actions,totals)
31:     b.CMP.compare=timed('comparator',b.CMP.compare,totals)
32:     call=chain.subprocess.call
33:     def observe(command):
34:         target=Path(command[2]).name
35:         if target=='d2_dayseries_b.py':
36:             return b.main(command[3:])
37:         if target=='d2_f1.py':
38:             return timed('F1_wall_including_startup',call,totals)(command)
39:         return call(command)
40:     chain.subprocess.call=observe
41:     try:
42:         rc=chain.main(argv)
43:     finally:
44:         chain.subprocess.call=call
45:         print('CL1044_STAGE_SECONDS '+json.dumps(totals,sort_keys=True),flush=True)
46:     out=Path(argv[argv.index('--out')+1])
47:     if rc==0:
48:         record=json.loads((out/'run_record.json').read_bytes())
49:         print('CL1044_LOADED_MODULE_SHA256 '+json.dumps(record['module_sha256'],sort_keys=True),flush=True)
50:     return rc
51: 
52: if __name__=='__main__':
53:     sys.exit(main(sys.argv[1:]))

======== FILE T5\wayformer_posttraining_ports\policy31\cl1025_postfit\prepare_d2_b_host_synthetic_cl1075_r2.py | sha256 11fc0e2e28e55df62f752335f113787b4a3fe679e30054c0999629ae7ace67f3 | lines 1-143 of 143 | code: rehearsal preparation (dry run, synthetic table, synthetic reference) ========
1: """CL1039 stage 2 only: synthesize targets from verified Wayformer features after fit exit0."""
2: import argparse, json, os, shutil, subprocess, sys
3: from pathlib import Path
4: from d2_b_entry import OUT,RUNTIME,FEATURES,FORMAL,HOME,DELTA_SHA,FEATURE_SHA,checked,expected_paths,digest
5: from types import SimpleNamespace
6: 
7: RUNTIME_MANIFEST_SHA='cc34e4ca16b3ea9b755c0e984a3ebef39e549cbb876c2f433d938adf18ebef49'
8: def main():
9:     q=argparse.ArgumentParser()
10:     q.add_argument('--fresh',required=True)
11:     q.add_argument('--delta-lock',required=True)
12:     a=q.parse_args()
13:     if 'CL162_REAL_LABEL_UNLOCK' in os.environ:raise PermissionError('no unlock in rehearsal')
14:     if json.loads((HOME/'wayformer_nuplan_policy31_fit_cl1019_a01/EXIT.json').read_bytes())['returncode']!=0:
15:         raise RuntimeError('CL1019 fit has not exited zero')
16:     own=FORMAL/'fits/own_base'
17:     root=Path(a.fresh).resolve()
18:     if root.parent!=OUT or not root.name.startswith('cl1039_b_synth_'):
19:         raise ValueError('one fresh task-specific root required')
20:     checked(FEATURES/'MANIFEST.json',FEATURE_SHA,'feature manifest')
21:     delta=Path(a.delta_lock).resolve(strict=True)
22:     if not delta.is_relative_to(OUT):raise ValueError('delta outside task')
23:     checked(delta,DELTA_SHA,'delta')
24:     mf=RUNTIME/'RUNTIME_SHA256.txt'
25:     checked(mf,RUNTIME_MANIFEST_SHA,'runtime manifest')
26:     manifest={name:h for h,name in (x.split('  ',1) for x in mf.read_text(encoding='utf8').splitlines())}
27:     for name,h in manifest.items():
28:         p=(RUNTIME/name).resolve()
29:         if not p.is_relative_to(RUNTIME):raise ValueError('manifest path outside runtime')
30:         checked(p,h,name)
31:     code={n:h for n,h in manifest.items() if n.endswith('.py') and
32:           (n.startswith(('policy31/','wfledger/')) or n=='score_store.py')}
33:     lab,ref=root/'synth_table',root/'reference.json'
34:     actions,select=own/'actions',own/'selection'
35:     stats=RUNTIME/'inputs/stat_inference.py'
36:     m=json.loads((FEATURES/'MANIFEST.json').read_bytes())
37:     n_eval=int(m['x_o.npy']['shape'][0])
38:     n_oi=int(m['x_oi.npy']['shape'][0])
39:     estimate=(1<<30)+256*(n_oi+n_eval)
40:     available=shutil.disk_usage(Path('/home')).free
41:     print('CL1044_HOME_FREE_BYTES',available,'ESTIMATE_BYTES',estimate,flush=True)
42:     if available<estimate:raise OSError('estimated rehearsal writes exceed /home free space')
43:     sys.path.insert(0,str(RUNTIME))
44:     from d2_lib import COMPONENT,SYS,SYS_S,THETA,indep_agg,load_frozen,rebuild_actions
45:     import math
46:     C,LB,RP,shas=load_frozen(str(RUNTIME))
47:     import csv, importlib, torch, numpy
48:     import d2_b_entry, d2_dayseries_b, d2_compare, d2_f1, run_d2_b_chain_cl1044, timed_d2_b_host_cl1044
49:     rel='policy31/features_v1.py'
50:     feature_module=importlib.import_module('policy31.features_v1')
51:     path=(RUNTIME/rel).resolve()
52:     if Path(feature_module.__file__).resolve()!=path:
53:         raise RuntimeError('loaded feature module path differs')
54:     checked(path,manifest[rel],rel)
55:     print('CL1075_DRY_FEATURE_MODULE',str(path),'expected',manifest[rel],'observed',digest(path),flush=True)
56:     for f,names in [('x_oi.npy',feature_module.X_OI_NAMES),('x_o.npy',feature_module.X_O_NAMES)]:
57:         observed=len(names); expected=m[f]['shape'][1]
58:         print('CL1075_DRY_FEATURE_COLUMNS',f,'expected',expected,'observed',observed,flush=True)
59:         if observed!=expected:raise ValueError('feature column count mismatch: '+f)
60:     sys.modules['policy31.cl1012_r1.features_v1']=feature_module
61:     for n,h in shas.items():
62:         want=code[n.replace('.','/')+'.py']
63:         print('CL1075_DRY_LOADED',n,'expected',want,'observed',h,flush=True)
64:         if h!=want:raise ValueError('loaded module SHA mismatch: '+n)
65:     print('CL1075_DRY_IMPORTS', 'expected numpy and torch importable', 'observed',numpy.__version__,torch.__version__,flush=True)
66:     if os.environ.get('CL1075_DRY_RUN')=='1':
67:         keys=d2_b_entry.KEYS
68:         files={'stat_inference':stats,'delta_lock':delta,'features/MANIFEST.json':FEATURES/'MANIFEST.json',
69:                'folds.csv':FEATURES.parent/'folds.csv'}
70:         for k in keys[5:]:
71:             folder,name=k.split('/')
72:             files[k]=(actions if folder=='actions' else select)/name
73:         for k,v in files.items():
74:             exists=v.is_file()
75:             print('CL1075_DRY_PATH',k,str(v),'expected file=True observed',exists,flush=True)
76:             if not exists:raise FileNotFoundError(v)
77:         for folder in ('actions','selection'):
78:             n=sum(k.startswith(folder+'/') and v.is_file() for k,v in files.items())
79:             print('CL1075_DRY_BOUND_COUNT',folder,'expected 6 observed',n,flush=True)
80:             if n!=6:raise ValueError('bound file count mismatch')
81:         actual={p.relative_to(RUNTIME).as_posix() for sub in ('policy31','wfledger')
82:                 for p in (RUNTIME/sub).rglob('*.py') if p.is_file()}
83:         if (RUNTIME/'score_store.py').is_file():actual.add('score_store.py')
84:         print('CL1075_DRY_INVENTORY', 'expected',len(code),'observed',len(actual),'difference',sorted(set(code)^actual),flush=True)
85:         if set(code)!=actual:raise ValueError('bound runtime module inventory mismatch')
86:         RP.load_stat_inference(str(stats))
87:         print('CL1075_DRY_STAT_MODULE expected loadable observed loaded',flush=True)
88:         with (FEATURES/'eval_windows.csv').open(encoding='utf8',newline='') as f:
89:             table=csv.DictReader(f)
90:             wanted={'vehicle_day','city_stratum'}
91:             print('CL1075_DRY_EVAL_HEADER','expected subset',sorted(wanted),'observed',table.fieldnames,flush=True)
92:             if not wanted.issubset(table.fieldnames or []):raise ValueError('feature column mismatch')
93:             city={}
94:             window_count=0
95:             for rec in table:
96:                 window_count+=1
97:                 day,stratum=rec['vehicle_day'],rec['city_stratum']
98:                 if city.setdefault(day,stratum)!=stratum:raise ValueError('multiple strata for a vehicle-day')
99:         absent=not root.exists()
100:         print('CL1075_DRY_FRESH',str(root),'expected absent=True observed',absent,flush=True)
101:         if not absent:raise FileExistsError(root)
102:         dev=C.Dev(str(FEATURES),verify=True,load_x=False)
103:         print('CL1075_DRY_FEATURE_LOAD', 'expected CSV windows',window_count,'observed',dev.n,flush=True)
104:         if dev.n!=window_count:raise ValueError('eval CSV window count mismatch')
105:         for pol,fam in [('P_del','del'),('G_direct','swap')]:
106:             for seed in SYS:
107:                 name=f'{pol}_s{seed}.csv'
108:                 ac=rebuild_actions(C,dev,str(actions/name),fam)
109:                 print('CL1075_DRY_ACTION_REBUILD',name,'expected row count',dev.n,'observed',len(ac.g),flush=True)
110:                 if len(ac.g)!=dev.n:raise ValueError('action row count mismatch')
111:         print('CL1075_DRY_PASS no label table opened',flush=True)
112:         return 0
113:     root.mkdir(exist_ok=False)
114:     LB.make_synthetic(str(FEATURES),str(lab),'noise',966)
115:     dev=C.Dev(str(FEATURES),verify=True,load_x=False)
116:     y=LB.open_label_table(str(lab),str(FEATURES),real_unlock=None)
117:     assert y['header']['synthetic'] is True
118:     doc={'SYNTHETIC_REHEARSAL_REFERENCE':'CL1039, no real targets','policies':{},'theta':{}}
119:     for th,pol,fam,key in THETA:
120:         p=doc['policies'].setdefault(pol,{'per_system':{},'mean_of_systems':{}})
121:         vs=[]
122:         for i,s in enumerate(SYS):
123:             ac=rebuild_actions(C,dev,str(actions/f'{pol}_s{s}.csv'),fam)
124:             v,_=indep_agg(dev,C.components(dev,y,i,ac)[COMPONENT[key]])
125:             p['per_system'].setdefault(SYS_S[i],{})[key]={'value':v}
126:             vs.append(v)
127:         pt={'value':math.fsum(vs)/len(vs)}
128:         doc['theta'][th]=pt
129:         p['mean_of_systems'][key]=pt
130:     with ref.open('x',encoding='utf8') as f:json.dump(doc,f,allow_nan=False,sort_keys=True)
131:     paths=expected_paths(SimpleNamespace(features=FEATURES,labels=lab,reference=ref,
132:                 stat_inference=stats,delta_lock=delta,actions_dir=actions,selection_dir=select))
133:     con=root/'config.json'
134:     with con.open('x',encoding='utf8') as f:
135:         json.dump({'mode':'host-synthetic','files':{n:digest(p) for n,p in paths.items()},'code':code},f,sort_keys=True)
136:     print('CL1039_HOST_SYNTHETIC_CONFIG',con,digest(con),flush=True)
137:     shell=Path(__file__).with_name('run_d2_b_cl1044_r2.sh')
138:     return subprocess.call(['bash',str(shell),'--mode','host-synthetic','--code',str(RUNTIME),
139:         '--config',str(con),'--config-sha',digest(con),'--features',str(FEATURES),'--labels',str(lab),
140:         '--actions-dir',str(actions),'--selection-dir',str(select),'--reference',str(ref),
141:         '--stat-inference',str(stats),'--delta-lock',str(delta),'--out',str(root/'day'),
142:         '--f1-out',str(root/'day_f1')])
143: if __name__=='__main__':sys.exit(main())

======== FILE T5\wayformer_posttraining_ports\policy31\cl1012_r1\labels_r4.py | sha256 e0e2a60345a9d0ffc332d466ad117d8cf0039a1b48fd0ede6e87aae633add9be | lines 1-275 of 275 | frozen runtime: label module (open_label_table at 112-155) ========
1: """CL162 label table: the single entry through which the policy pipeline touches labels, and the synthetic generator.
2: 
3: A label table is a directory:
4:   HEADER.json   {"format": "cl162-label-table-v1", "synthetic": true, "synthetic_marker": SYNTHETIC_MARKER, ...,
5:                  "binding": {feature manifest SHAs}, "arrays": {name: {"sha256", "shape", "dtype"}}}
6:   D.npy         float64 (3 systems, 3 metrics, n_oi)   replacement gain D_w(o, i), mm, feature row order
7:   Gdel.npy      float64 (3, 3, n_o)                    deletion gain G_del,w(o), mm, (widx, o) order
8:   JS0.npy       float64 (3, 3, n_eval)                 S0 loss J_w(S0), mm, eval_windows.csv order
9:   switch.npy    int8    (3, n_eval)                    1 if the exact Top-1 argmax swap switches the Top-1 mode, 0 if
10:                                                        not, -1 if the window has no positive argmax
11: systems = (20261006, 20261007, 20261008); metrics = (top1, pw, min6) = Top-1 ADE, probability-weighted ADE, minADE@6.
12: 
13: open_label_table() refuses every table whose header does not carry "synthetic": true and the exact marker, except
14: (v1.1, CL173) a real table carrying REAL_MARKER read with the explicit unlock switch - see the comment above
15: open_label_table().
16: """
17: import hashlib
18: import json
19: import os
20: 
21: import numpy as np
22: 
23: from ..contract import K
24: 
25: FORMAT = 'cl162-label-table-v1'
26: SYNTHETIC_MARKER = 'CL162-SYNTHETIC-LABELS-NOT-DERIVED-FROM-ANY-LEDGER'
27: SYSTEMS = (20261006, 20261007, 20261008)
28: METRICS = ('top1', 'pw', 'min6')
29: ARRAYS = ('D', 'Gdel', 'JS0', 'switch')
30: BINDING_FILES = ('index_oi.npy', 'eval_windows.csv', 'windows_index.csv', 'x_oi.npy', 'x_o.npy')
31: KINDS = {'noise': 1, 'planted': 2, 'heavy': 3}
32: 
33: 
34: class LabelRefused(RuntimeError):
35:     pass
36: 
37: 
38: def sha256_file(path):
39:     h = hashlib.sha256()
40:     with open(path, 'rb') as f:
41:         for chunk in iter(lambda: f.read(1 << 22), b''):
42:             h.update(chunk)
43:     return h.hexdigest()
44: 
45: 
46: def feature_binding(feat_dir):
47:     with open(os.path.join(feat_dir, 'MANIFEST.json'), encoding='utf-8') as f:
48:         man = json.load(f)
49:     return {name: man[name]['sha256'] for name in BINDING_FILES}
50: 
51: 
52: # v1.1 (CL173): real-label entry.  A real table ("synthetic": false + REAL_MARKER, written by the CL173 assembler) is
53: # accepted only when the caller passes the unlock switch: open_label_table(..., real_unlock=PATH) or, for the unchanged
54: # run_pipeline entry, the environment variable CL162_REAL_LABEL_UNLOCK=PATH.  PATH is a JSON file
55: #   {"format": "cl162-real-label-unlock-v1", "accept_real_labels": true, "label_header_sha256": <SHA-256 of HEADER.json>}
56: #   plus "slice_header_sha256": [the three slice HEADER.json SHAs, system order], copied by the person who signs it
57: # naming the one table it unlocks.  Without the switch a real table is refused exactly as in v1.0.  A real header must
58: # bind the three system slices: header['slices'][s] = {system, header_sha256, arrays {name: SHA-256}, sources
59: # {actions_csv / windows_csv / store: {sha256}}}; each slice array SHA must equal the SHA-256 of the np.save bytes of
60: # table[name][s].  Synthetic tables behave exactly as in v1.0 (the switch is not consulted).
61: REAL_MARKER = 'CL173-REAL-DEV-LABELS-FROM-SCORING-OUTPUTS'
62: REAL_UNLOCK_ENV = 'CL162_REAL_LABEL_UNLOCK'
63: REAL_UNLOCK_FORMAT = 'cl162-real-label-unlock-v1'
64: REAL_SOURCE_KEYS = ('actions_csv', 'windows_csv', 'store')
65: 
66: 
67: def _is_sha(s):
68:     return isinstance(s, str) and len(s) == 64 and all(c in '0123456789abcdef' for c in s)
69: 
70: 
71: def _check_real_unlock(header_sha256, real_unlock):
72:     """header_sha256: SHA-256 of the HEADER.json bytes that open_label_table read and parsed (read once, CL175)."""
73:     src = real_unlock if real_unlock is not None else os.environ.get(REAL_UNLOCK_ENV)
74:     if not src:
75:         raise LabelRefused('label table header lacks the synthetic marker; real labels need the explicit unlock '
76:                            '(real_unlock= or %s)' % REAL_UNLOCK_ENV)
77:     try:
78:         with open(src, encoding='utf-8') as f:
79:             u = json.load(f)
80:     except (OSError, ValueError) as e:
81:         raise LabelRefused('real-label unlock file %s unreadable: %s' % (src, e))
82:     if not isinstance(u, dict) or u.get('format') != REAL_UNLOCK_FORMAT or u.get('accept_real_labels') is not True:
83:         raise LabelRefused('real-label unlock file %s is not a valid unlock' % src)
84:     if u.get('label_header_sha256') != header_sha256:
85:         raise LabelRefused('real-label unlock names a different label table (HEADER.json SHA)')
86:     return u
87: 
88: 
89: def _check_slice_binding(header, out, unlock):
90:     import io
91:     sl = header.get('slices')
92:     if not isinstance(sl, list) or len(sl) != len(SYSTEMS) or not all(isinstance(x, dict) for x in sl):
93:         raise LabelRefused('real label table does not bind three system slices')
94:     if unlock.get('slice_header_sha256') != [ent.get('header_sha256') for ent in sl]:
95:         raise LabelRefused('real-label unlock does not name the slice headers this table binds')
96:     for s, ent in enumerate(sl):
97:         src, arr = ent.get('sources'), ent.get('arrays')
98:         if not (isinstance(src, dict) and isinstance(arr, dict) and all(isinstance(v, dict) for v in src.values())):
99:             raise LabelRefused('real label table slice %d: malformed binding' % s)
100:         if ent.get('system') != SYSTEMS[s] or not _is_sha(ent.get('header_sha256')):
101:             raise LabelRefused('real label table slice %d: system / header SHA' % s)
102:         for k in REAL_SOURCE_KEYS:
103:             if not _is_sha(((ent.get('sources') or {}).get(k) or {}).get('sha256')):
104:                 raise LabelRefused('real label table slice %d: source %s SHA missing' % (s, k))
105:         for name in ARRAYS:
106:             b = io.BytesIO()
107:             np.save(b, np.ascontiguousarray(out[name][s]), allow_pickle=False)
108:             if hashlib.sha256(b.getvalue()).hexdigest() != (ent.get('arrays') or {}).get(name):
109:                 raise LabelRefused('real label table slice %d: %s differs from the bound slice SHA' % (s, name))
110: 
111: 
112: def open_label_table(path, feat_dir, real_unlock=None):
113:     """The only label entry.  Returns {'header', 'D', 'Gdel', 'JS0', 'switch'} or raises LabelRefused.
114:     v1.1: real tables need the unlock switch (see REAL_MARKER above); synthetic tables as in v1.0."""
115:     hp = os.path.join(path, 'HEADER.json')
116:     if not os.path.isfile(hp):
117:         raise LabelRefused('no HEADER.json in %s' % path)
118:     with open(hp, 'rb') as f:                      # CL175: read once; parse and hash the same bytes
119:         header_bytes = f.read()
120:     header = json.loads(header_bytes.decode('utf-8'))
121:     real = isinstance(header, dict) and header.get('synthetic') is False and header.get('real_marker') == REAL_MARKER
122:     if real:
123:         unlock = _check_real_unlock(hashlib.sha256(header_bytes).hexdigest(), real_unlock)
124:     elif header.get('synthetic') is not True or header.get('synthetic_marker') != SYNTHETIC_MARKER:
125:         raise LabelRefused('label table header lacks the synthetic marker; this candidate refuses non-synthetic labels')
126:     if header.get('format') != FORMAT:
127:         raise LabelRefused('unknown label table format %r' % header.get('format'))
128:     if header.get('binding') != feature_binding(feat_dir):
129:         raise LabelRefused('label table is bound to a different feature table')
130:     out = {'header': header}
131:     for name in ARRAYS:
132:         p = os.path.join(path, name + '.npy')
133:         spec = header['arrays'][name]
134:         # First actual payload open, after binding and header checks; log before the first read.
135:         with open(p, 'rb') as src:
136:             if name == ARRAYS[0]:
137:                 print('WF31_ACTUAL_FIT_TABLE_OPEN', os.environ.get('WF31_MODE', ''), flush=True)
138:             h=hashlib.sha256()
139:             for chunk in iter(lambda: src.read(1 << 22), b''):
140:                 h.update(chunk)
141:         if h.hexdigest() != spec['sha256']:
142:             raise LabelRefused('%s.npy SHA differs from the header' % name)
143:         arr = np.load(p, allow_pickle=False)
144:         if list(arr.shape) != spec['shape'] or str(arr.dtype) != spec['dtype']:
145:             raise LabelRefused('%s.npy shape/dtype differs from the header' % name)
146:         out[name] = arr
147:     if not (np.isfinite(out['D']).all() and np.isfinite(out['Gdel']).all() and np.isfinite(out['JS0']).all()):
148:         raise LabelRefused('non-finite label (P3: stop, no filling)')
149:     if real:
150:         for name in ARRAYS:                        # CL175: a real table holds exactly the three systems
151:             if out[name].ndim == 0 or out[name].shape[0] != len(SYSTEMS):
152:                 raise LabelRefused('real label table %s has first dimension %s, need %d systems'
153:                                    % (name, out[name].shape[:1], len(SYSTEMS)))
154:         _check_slice_binding(header, out, unlock)
155:     return out
156: 
157: 
158: def write_label_table(path, arrays, header_extra, feat_dir):
159:     os.makedirs(path, exist_ok=False)
160:     header = {'format': FORMAT, 'synthetic': True, 'synthetic_marker': SYNTHETIC_MARKER, 'systems': list(SYSTEMS),
161:               'metrics': list(METRICS), 'binding': feature_binding(feat_dir), 'arrays': {}}
162:     header.update(header_extra)
163:     for name in ARRAYS:
164:         p = os.path.join(path, name + '.npy')
165:         np.save(p, arrays[name], allow_pickle=False)
166:         header['arrays'][name] = {'sha256': sha256_file(p), 'shape': list(arrays[name].shape),
167:                                   'dtype': str(arrays[name].dtype)}
168:     with open(os.path.join(path, 'HEADER.json'), 'w', encoding='utf-8') as f:
169:         json.dump(header, f, indent=1, sort_keys=True)
170:     return header
171: 
172: 
173: # ------------------------------------------------------------------------------------------------ synthetic
174: PLANTED = {
175:     # D = A1 tanh(z(c1)) + A2 z(c2) + A3 z(c3) * 1[z(c4) > 0] + B + N(0, SD); z = window-equal standardization
176:     'D': {'cols': ('hd05_dist_last', 'rank_ri_div_Nw', 'ho11_speed_last2', 'hi11_speed_last2'),
177:           'A': (30.0, -20.0, 15.0), 'B': -25.0, 'SD': 40.0},
178:     # G_del = A1 tanh(z(c1)) + A2 z(c2) + B + N(0, SD) on x(o)
179:     'G': {'cols': ('ho05_dist_last', 'ho11_speed_last2'), 'A': (25.0, -10.0), 'B': -20.0, 'SD': 30.0},
180: }
181: 
182: 
183: def _z(col, weights):
184:     m = float(np.sum(weights * col) / np.sum(weights))
185:     s = float(np.sqrt(np.sum(weights * (col - m) ** 2) / np.sum(weights)))
186:     return (col - m) / s
187: 
188: 
189: def make_synthetic(feat_dir, out_path, kind, seed):
190:     """Fixed-seed synthetic labels from the features; kinds: noise (a), planted (b), heavy (c)."""
191:     import csv
192:     from .features_v1 import X_OI_NAMES, X_O_NAMES
193:     if kind not in KINDS:
194:         raise ValueError(kind)
195:     with open(os.path.join(feat_dir, 'windows_index.csv'), newline='', encoding='utf-8') as f:
196:         win = list(csv.DictReader(f))
197:     with open(os.path.join(feat_dir, 'eval_windows.csv'), newline='', encoding='utf-8') as f:
198:         n_eval = sum(1 for _ in csv.DictReader(f))
199:     n_rows = [int(r['n_rows']) for r in win]
200:     n_oi, n_o = sum(n_rows), K * len(win)
201:     w_oi = np.concatenate([np.full(n, 1.0 / n) for n in n_rows])       # window-equal standardization weights
202:     w_o = np.full(n_o, 1.0 / K)
203:     D = np.empty((3, 3, n_oi)); G = np.empty((3, 3, n_o)); J = np.empty((3, 3, n_eval)); S = np.empty((3, n_eval), np.int8)
204:     if kind == 'planted':
205:         X = np.load(os.path.join(feat_dir, 'x_oi.npy'), mmap_mode='r')
206:         P = PLANTED['D']
207:         z = [_z(np.asarray(X[:, X_OI_NAMES.index(c)], dtype=np.float64), w_oi) for c in P['cols']]
208:         fD = P['A'][0] * np.tanh(z[0]) + P['A'][1] * z[1] + P['A'][2] * z[2] * (z[3] > 0) + P['B']
209:         XO = np.load(os.path.join(feat_dir, 'x_o.npy'), mmap_mode='r')
210:         Q = PLANTED['G']
211:         zo = [_z(np.asarray(XO[:, X_O_NAMES.index(c)], dtype=np.float64), w_o) for c in Q['cols']]
212:         fG = Q['A'][0] * np.tanh(zo[0]) + Q['A'][1] * zo[1] + Q['B']
213:         del X, XO, z, zo
214:     for si in range(3):
215:         def rng(part):
216:             return np.random.Generator(np.random.PCG64(np.random.SeedSequence([seed, KINDS[kind], si, part])))
217:         if kind == 'noise':
218:             d1 = rng(1).normal(0.0, 40.0, n_oi)
219:             g1 = rng(2).normal(0.0, 30.0, n_o)
220:         elif kind == 'planted':
221:             d1 = fD + rng(1).normal(0.0, PLANTED['D']['SD'], n_oi)
222:             g1 = fG + rng(2).normal(0.0, PLANTED['G']['SD'], n_o)
223:         else:
224:             r1, r2 = rng(1), rng(2)
225:             d1 = 15.0 * r1.standard_t(2.0, n_oi) - 5.0
226:             big = r1.random(n_oi) < 0.001
227:             d1 = d1 + big * r1.uniform(300.0, 1500.0, n_oi)
228:             g1 = 10.0 * r2.standard_t(2.0, n_o) - 5.0
229:             bigg = r2.random(n_o) < 0.002
230:             g1 = g1 + bigg * r2.uniform(200.0, 800.0, n_o)
231:         D[si, 0] = d1
232:         D[si, 1] = 0.6 * d1 + rng(3).normal(0.0, 20.0, n_oi)
233:         D[si, 2] = 0.3 * d1 + rng(4).normal(0.0, 20.0, n_oi)
234:         G[si, 0] = g1
235:         G[si, 1] = 0.6 * g1 + rng(5).normal(0.0, 15.0, n_o)
236:         G[si, 2] = 0.3 * g1 + rng(6).normal(0.0, 15.0, n_o)
237:         j0 = 800.0 + 400.0 * np.abs(rng(7).normal(0.0, 1.0, n_eval))
238:         J[si, 0] = j0
239:         J[si, 1] = 1.1 * j0
240:         J[si, 2] = 0.5 * j0
241:         S[si] = (rng(8).random(n_eval) < 0.3).astype(np.int8)
242:     # switch = -1 where the window has no positive Top-1 argmax (H_w = 0)
243:     import csv as _csv
244:     with open(os.path.join(feat_dir, 'eval_windows.csv'), newline='', encoding='utf-8') as f:
245:         ev = list(_csv.DictReader(f))
246:     off = {int(r['widx']): (int(r['row_offset']), int(r['n_rows'])) for r in win}
247:     for si in range(3):
248:         for e, r in enumerate(ev):
249:             wi = int(r['widx'])
250:             if wi < 0:
251:                 S[si, e] = -1
252:                 continue
253:             a, n = off[wi]
254:             if float(D[si, 0, a:a + n].max()) <= 0.0:
255:                 S[si, e] = -1
256:     header = {'generator': {'kind': kind, 'seed': seed, 'module': 'cl162.labels.make_synthetic',
257:                             'planted': PLANTED if kind == 'planted' else None,
258:                             'note': 'synthetic labels generated from label-free features with a fixed seed'}}
259:     return write_label_table(out_path, {'D': D, 'Gdel': G, 'JS0': J, 'switch': S}, header, feat_dir)
260: 
261: 
262: def main(argv=None):
263:     import argparse
264:     ap = argparse.ArgumentParser(description='CL162: write a synthetic label table')
265:     ap.add_argument('--features', required=True)
266:     ap.add_argument('--out', required=True)
267:     ap.add_argument('--kind', required=True, choices=sorted(KINDS))
268:     ap.add_argument('--seed', type=int, required=True)
269:     a = ap.parse_args(argv)
270:     h = make_synthetic(a.features, a.out, a.kind, a.seed)
271:     print(json.dumps({k: v['sha256'] for k, v in h['arrays'].items()}))
272: 
273: 
274: if __name__ == '__main__':
275:     main()

======== FILE T5\wayformer_posttraining_ports\policy31\cl1012_r1\report_r4.py | sha256 09c340c540cb5c76bd1adc90479bcc00042be2402197f62831739bc09a178b78 | lines 1-431 of 431 | frozen runtime: reporter ========
1: """CL162 FREEZE CANDIDATE: dev reporting of POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md P7 (with ADDENDUM_01) and P8.
2: 
3: Nominal resampling bands call the registered stat_inference.py (f102a34b..., SHA-checked at load) with B == 1
4: (A13 point 5): analyze_effect() on one row per vehicle-day {city, vehicle_day, B: 1.0, D: day value}.
5: """
6: import hashlib
7: import importlib.util
8: import math
9: import os
10: 
11: import numpy as np
12: 
13: from ..core import (K, METRICS, SYSTEMS, agg3, components, fsum_mean, quantile7, window_values)
14: 
15: STAT_INFERENCE_SHA256 = 'f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df'
16: MATCHED_SHA256 = 'fcbe0c2d94d85558d448c0eee92b1fbfba409a09bef02d74159d5a2fbc313c3d'
17: from .l_contract import CUTS
18: 
19: def strata(cuts):
20:     a,b=cuts
21:     return (('L=0',0,0),(f'L=1-{a}',1,a),(f'L={a+1}-{b}',a+1,b),(f'L>={b+1}',b+1,float('inf')))
22: 
23: L_STRATA = strata(CUTS)
24: V_STRATA = (('v0<0.5', -math.inf, 0.5), ('0.5<=v0<5', 0.5, 5.0), ('v0>=5', 5.0, math.inf))
25: QUANTILES = (0.01, 0.05, 0.10, 0.50, 0.90)
26: CONC_Q = (0.01, 0.05, 0.10)
27: P8_GRID = ('1', '5', '10', '5%', '10%', '25%')
28: 
29: 
30: class Options:
31:     """Switches for readings the registration leaves open (REPORT_CL162 section 'ambiguities').
32:     band_scope: 'listed' (default) bands only the quantities P7 enumerates; 'all_day_means' also bands the
33:       action-rate indicator mean and the item-5 indicator means.
34:     band_strata: 'dev' (default) passes the five dev strata as expected_cities, so a conditional mean whose kept days
35:       miss a stratum is unusable under the registered code; 'present' passes only the strata present."""
36: 
37:     def __init__(self, band_scope='listed', band_strata='dev', replicates=10000, seed=20261021):
38:         assert band_scope in ('listed', 'all_day_means') and band_strata in ('dev', 'present')
39:         self.band_scope, self.band_strata, self.replicates, self.seed = band_scope, band_strata, replicates, seed
40: 
41:     def as_dict(self):
42:         return dict(band_scope=self.band_scope, band_strata=self.band_strata, replicates=self.replicates, seed=self.seed)
43: 
44: 
45: def load_stat_inference(path):
46:     with open(path, 'rb') as f:
47:         data = f.read()
48:     if hashlib.sha256(data).hexdigest() != STAT_INFERENCE_SHA256:
49:         raise RuntimeError('stat_inference.py SHA differs from the registered f102a34b...')
50:     spec = importlib.util.spec_from_file_location('cl162_registered_stat_inference', path)
51:     mod = importlib.util.module_from_spec(spec)
52:     import sys
53:     sys.modules[spec.name] = mod                 # dataclasses resolve the module through sys.modules
54:     spec.loader.exec_module(mod)
55:     return mod
56: 
57: 
58: class Reporter:
59:     def __init__(self, dev, lab, delta, si_module, opts):
60:         self.dev, self.lab, self.delta, self.SI, self.opts = dev, lab, delta, si_module, opts
61:         self.strata = sorted(set(dev.day_city.values()), key=lambda s: s.encode('utf-8'))
62:         D, G = lab['D'], lab['Gdel']
63:         n = dev.n
64:         self.H = np.zeros((3, 3, n)); self.W = np.zeros((3, 3, n)); self.Hdel = np.zeros((3, n))
65:         for e in np.flatnonzero(dev.repl):
66:             w = dev.widx[e]
67:             a, m = dev.row_off[w], dev.n_rows[w]
68:             self.H[:, :, e] = np.maximum(0.0, D[:, :, a:a + m].max(axis=2))
69:             self.W[:, :, e] = np.maximum(0.0, (-D[:, :, a:a + m]).max(axis=2))
70:             self.Hdel[:, e] = np.maximum(0.0, G[:, 0, w * K:(w + 1) * K].max(axis=1))
71: 
72:     # ------------------------------------------------------------------ bands and quantities
73:     def band(self, day_values):
74:         dev = self.dev
75:         rows = [{'city': dev.day_city[d], 'vehicle_day': dev.day_names[d], 'B': 1.0, 'D': float(y)}
76:                 for d, y in sorted(day_values.items())]
77:         if not rows:
78:             return {'usable': False, 'reasons': ['no day with kept windows']}
79:         exp = self.strata if self.opts.band_strata == 'dev' else sorted({r['city'] for r in rows}, key=lambda s: s.encode())
80:         r = self.SI.analyze_effect(rows, replicates=self.opts.replicates, seed=self.opts.seed, expected_cities=exp)
81:         out = {'usable': bool(r['usable']), 'reasons': r['reasons'], 'n_days': r['n_days'], 'estimate': r['theta_hat'],
82:                'se': r['se']}
83:         if r['usable']:
84:             out.update(low=r['ci_low'], high=r['ci_high'], q=r['q'], bootstrap_index_sha256=r['bootstrap_index_sha256'])
85:         return out
86: 
87:     def mean_q(self, vals, keep=None, band=True):
88:         a = agg3(self.dev, vals, keep)
89:         q = {'value': a['mean'], 'n_windows': a['n_windows'], 'n_recordings': a['n_recordings'], 'n_days': a['n_days'],
90:              '_days': a['day_values']}
91:         if band and a['n_days'] > 0:
92:             q['band'] = self.band(a['day_values'])
93:         return q
94: 
95:     # ------------------------------------------------------------------ per policy
96:     def policy(self, s, acts, name, kind_family):
97:         """P7 items 1-10 for one system.  kind_family: 'swap' (H_cv, G_direct, forced, G_rank) or 'del' (P_del)."""
98:         dev, lab, dl = self.dev, self.lab, self.delta
99:         bl = self.opts.band_scope == 'all_day_means'
100:         comp = components(dev, lab, s, acts)
101:         U = comp['U']
102:         R = {}
103:         # 1, 2
104:         R['1_U'] = self.mean_q(U)
105:         R['2_action_rate_count'] = {'value': float(np.sum(acts.g)) / dev.n, 'acted': int(np.sum(acts.g)), 'windows': dev.n}
106:         R['2_action_rate_day_mean'] = self.mean_q(acts.g.astype(float), band=bl)
107:         # 3
108:         H = self.H[s, 0] if kind_family == 'swap' else self.Hdel[s]
109:         Hq = self.mean_q(H, band=False)
110:         R['3_oracle_mean'] = {'value': Hq['value'], 'oracle': 'H (replacement)' if kind_family == 'swap' else 'H^del'}
111:         R['3_regret'] = self.mean_q(H - U)
112:         R['3_realization_ratio'] = {'value': ratio(R['1_U']['value'], Hq['value'])}
113:         if kind_family == 'del':
114:             R['3_U_over_Hswap_cross_space'] = {'value': ratio(R['1_U']['value'], self.mean_q(self.H[s, 0], band=False)['value']),
115:                                                'note': 'cross-action-space scale comparison'}
116:         # 4
117:         for c in (('Del', 'F', 'F_excess') if kind_family == 'swap' else ('Del', 'F')):
118:             R['4_' + c] = self.mean_q(comp[c])
119:         if kind_family == 'del':
120:             R['4_theta1'] = R['1_U']
121:             R['4_theta2'] = self.mean_q(comp['theta2_term'])
122:             R['4_Del_rand'] = self.mean_q(comp['Del_rand'])
123:         # 5
124:         real = U
125:         on = acts.g
126:         for key, ind in (('D<0', on & (real < 0)), ('D<-Delta', on & (real < -dl)), ('D>Delta', on & (real > dl))):
127:             R['5_ind_' + key] = self.mean_q(ind.astype(float), band=bl)
128:             R['5_share_of_acted_' + key] = {'value': ratio(float(np.sum(ind)), float(np.sum(on)))}
129:         acted_vals = np.sort(real[on])
130:         R['5_quantiles_acted'] = {('q%g' % q): (quantile7(acted_vals, q) if len(acted_vals) else math.nan) for q in QUANTILES}
131:         R['5_quantiles_acted']['min'] = float(acted_vals[0]) if len(acted_vals) else math.nan
132:         R['5_quantiles_acted']['n_acted'] = int(len(acted_vals))
133:         # 6
134:         R['6_concentration'] = self.concentration(U)
135:         R['6_leave_one_day_out'] = loo_range(R['1_U']['_days'])
136:         # 7
137:         for m in ('pw', 'min6'):
138:             R['7_U_' + m] = self.mean_q(window_values(dev, lab, s, acts, m))
139:         # 8 (replaceable windows)
140:         kr = dev.repl
141:         R['8_repl_U'] = self.mean_q(U, kr)
142:         R['8_repl_oracle'] = self.mean_q(H, kr, band=False)
143:         R['8_repl_regret'] = self.mean_q(H - U, kr)
144:         R['8_repl_ratio'] = {'value': ratio(R['8_repl_U']['value'], R['8_repl_oracle']['value'])}
145:         for c in (('Del', 'F', 'F_excess') if kind_family == 'swap' else ('Del', 'F')):
146:             R['8_repl_' + c] = self.mean_q(comp[c], kr)
147:         # 10
148:         R['10_strata'] = self.strata_table(s, U)
149:         return R, comp
150: 
151:     def item9(self, s, acts):
152:         """Predicted vs realized on acted windows (MSE models); per-system bands only (addendum 1)."""
153:         U = window_values(self.dev, self.lab, s, acts)
154:         on = acts.g
155:         pred = np.where(on, acts.pred, 0.0)
156:         return {'9_pred_mean_acted': self.mean_q(pred, on), '9_real_mean_acted': self.mean_q(U, on),
157:                 '9_pred_minus_real_acted': self.mean_q(pred - U, on)}
158: 
159:     def concentration(self, U):
160:         dev = self.dev
161:         c = dev.alpha * np.maximum(U, 0.0)
162:         order = sorted(range(dev.n), key=lambda e: (-c[e], dev.window_id[e].encode('utf-8')))
163:         tot = math.fsum(c.tolist())
164:         out = {}
165:         for q in CONC_Q:
166:             k = int(math.ceil(q * dev.n))
167:             out['top%g' % q] = ratio(math.fsum(c[order[:k]].tolist()), tot)
168:         return out
169: 
170:     def strata_table(self, s, U):
171:         dev = self.dev
172:         rows = {}
173:         for label, lo, hi in L_STRATA:
174:             rows[label] = self._stratum(s, U, (dev.L >= lo) & (dev.L <= hi))
175:         for label, lo, hi in V_STRATA:
176:             rows[label] = self._stratum(s, U, (dev.v0 >= lo) & (dev.v0 < hi))
177:         return rows
178: 
179:     def _stratum(self, s, U, keep):
180:         dev = self.dev
181:         n_w = int(np.sum(keep))
182:         n_d = len(set(dev.day[keep].tolist()))
183:         r = {'windows': n_w, 'vehicle_days': n_d}
184:         if n_w >= 30 and n_d >= 5:
185:             r['S0_loss'] = agg3(dev, self.lab['JS0'][s, 0], keep)['mean']
186:             r['H'] = agg3(dev, self.H[s, 0], keep)['mean']
187:             r['W'] = agg3(dev, self.W[s, 0], keep)['mean']
188:             r['U'] = agg3(dev, U, keep)['mean']
189:         else:
190:             r['display'] = 'counts only (fewer than 30 windows or 5 vehicle-days)'
191:         return r
192: 
193:     # ------------------------------------------------------------------ R_swap
194:     def rswap_window(self, s):
195:         dev, lab, dl = self.dev, self.lab, self.delta
196:         out = {k: np.zeros(dev.n) for k in ('U', 'U_pw', 'U_min6', 'Del', 'F', 'F_excess', 'f_neg', 'f_negD', 'f_posD')}
197:         for e in np.flatnonzero(dev.repl):
198:             w = dev.widx[e]
199:             a, m = dev.row_off[w], dev.n_rows[w]
200:             D = lab['D'][s, 0, a:a + m]
201:             out['U'][e] = fsum_mean(D.tolist())
202:             out['U_pw'][e] = fsum_mean(lab['D'][s, 1, a:a + m].tolist())
203:             out['U_min6'][e] = fsum_mean(lab['D'][s, 2, a:a + m].tolist())
204:             out['Del'][e] = fsum_mean(lab['Gdel'][s, 0, w * K:(w + 1) * K].tolist())   # each o has L_w swaps
205:             out['F'][e] = out['U'][e] - out['Del'][e]
206:             out['f_neg'][e] = float(np.mean(D < 0))
207:             out['f_negD'][e] = float(np.mean(D < -dl))
208:             out['f_posD'][e] = float(np.mean(D > dl))
209:         return out
210: 
211:     def rswap(self, s):
212:         dev = self.dev
213:         wv = self.rswap_window(s)
214:         R = {'1_U': self.mean_q(wv['U'])}
215:         for c in ('Del', 'F', 'F_excess'):
216:             R['4_' + c] = self.mean_q(wv[c])
217:         bl = self.opts.band_scope == 'all_day_means'
218:         R['share_D<0'] = self.mean_q(wv['f_neg'], band=bl)
219:         R['share_D<-Delta'] = self.mean_q(wv['f_negD'], band=bl)
220:         R['share_D>Delta'] = self.mean_q(wv['f_posD'], band=bl)
221:         R['6_concentration'] = self.concentration(wv['U'])
222:         R['6_leave_one_day_out'] = loo_range(R['1_U']['_days'])
223:         R['7_U_pw'] = self.mean_q(wv['U_pw'])
224:         R['7_U_min6'] = self.mean_q(wv['U_min6'])
225:         kr = dev.repl
226:         R['8_repl_U'] = self.mean_q(wv['U'], kr)
227:         R['8_repl_oracle'] = self.mean_q(self.H[s, 0], kr, band=False)
228:         R['8_repl_regret'] = self.mean_q(self.H[s, 0] - wv['U'], kr)
229:         R['8_repl_ratio'] = {'value': ratio(R['8_repl_U']['value'], R['8_repl_oracle']['value'])}
230:         for c in ('Del', 'F', 'F_excess'):
231:             R['8_repl_' + c] = self.mean_q(wv[c], kr)
232:         return R, wv
233: 
234:     # ------------------------------------------------------------------ averages over systems
235:     def average(self, per_system, paired_band=True):
236:         """Arithmetic mean over the three systems (NA if any is NA); for mean quantities whose day sets agree the band
237:         is computed on the day-wise average series (P7); paired_band=False gives the point only (addendum 1)."""
238:         out = {}
239:         for key in per_system[0]:
240:             vals = [ps.get(key) for ps in per_system]
241:             if any(v is None for v in vals):
242:                 continue
243:             v0 = vals[0]
244:             if isinstance(v0, dict) and 'value' in v0:
245:                 xs = [v['value'] for v in vals]
246:                 rec = {'value': nan_mean(xs)}
247:                 if paired_band and all('_days' in v for v in vals) and all('band' in v for v in vals):
248:                     days = [v['_days'] for v in vals]
249:                     if all(set(d) == set(days[0]) for d in days) and days[0]:
250:                         avg_days = {d: math.fsum(dd[d] for dd in days) / 3.0 for d in days[0]}
251:                         rec['band'] = self.band(avg_days)
252:                         rec['_days'] = avg_days
253:                     else:
254:                         rec['band'] = {'usable': False, 'reasons': ['day sets differ across systems: point only']}
255:                 out[key] = rec
256:             elif isinstance(v0, dict):
257:                 sub = {}
258:                 for k2 in v0:
259:                     xs = [v.get(k2) for v in vals]
260:                     if all(isinstance(x, (int, float)) for x in xs):
261:                         sub[k2] = nan_mean([float(x) for x in xs])
262:                     elif all(isinstance(x, dict) for x in xs):
263:                         sub[k2] = {k3: nan_mean([float(x[k3]) for x in xs]) for k3 in xs[0]
264:                                    if all(isinstance(x.get(k3), (int, float)) for x in xs)}
265:                 out[key] = sub
266:         return out
267: 
268:     # ------------------------------------------------------------------ B11, positive control, B*
269:     def b11(self, s, U):
270:         dev = self.dev
271:         Hd = agg3(dev, self.H[s, 0])['day_values']
272:         Ud = agg3(dev, U)['day_values']
273:         days = sorted(set(Hd) & set(Ud))
274:         return {'spearman': spearman([Hd[d] for d in days], [Ud[d] for d in days]), 'n_days': len(days)}
275: 
276:     def bstar(self, U_by_policy, matched_recs):
277:         """U_by_policy: {name: [U array per system]} for S0, R_swap, H_cv, G_direct (nested OOF / exact expectation)."""
278:         dev = self.dev
279:         keep = np.isin(np.array([dev.rec_names[r] for r in dev.rec]), sorted(matched_recs))
280:         out = {}
281:         for name in ('S0', 'R_swap', 'H_cv', 'G_direct'):
282:             per = [agg3(dev, self.lab['JS0'][s, 0] - U_by_policy[name][s], keep)['mean'] for s in range(3)]
283:             out[name] = {'per_system_top1_ade': per, 'mean': nan_mean(per)}
284:         finite = [(out[n]['mean'], i, n) for i, n in enumerate(('S0', 'R_swap', 'H_cv', 'G_direct'))
285:                   if math.isfinite(out[n]['mean'])]
286:         best = min(finite)[2] if len(finite) == 4 else None
287:         return {'table': out, 'B_star': best, 'matched_windows': int(np.sum(keep)),
288:                 'matched_recordings': len(set(dev.rec[keep].tolist())), 'note': 'descriptive only'}
289: 
290:     # ------------------------------------------------------------------ P8
291:     def p8(self, s, scores, estimator):
292:         """E-sel / E-prox: within-window Spearman and budget metrics on both sides; per metric."""
293:         dev, lab = self.dev, self.lab
294:         res = {}
295:         for mi, metric in enumerate(METRICS):
296:             n = dev.n
297:             sp = np.full(n, np.nan); share = np.full(n, np.nan)
298:             best = {k: {g: np.full(n, np.nan) for g in P8_GRID} for k in ('hit', 'real')}
299:             worst = {k: {g: np.full(n, np.nan) for g in P8_GRID} for k in ('hit', 'real')}
300:             cost_b = np.full(n, np.nan); cost_w = np.full(n, np.nan)
301:             for e in np.flatnonzero(dev.repl):
302:                 w = dev.widx[e]
303:                 a, M = dev.row_off[w], int(dev.n_rows[w])
304:                 D = lab['D'][s, mi, a:a + M]
305:                 sc = scores[a:a + M]
306:                 fin = np.isfinite(sc)
307:                 share[e] = float(np.mean(fin))
308:                 if dev.L[e] >= 2:
309:                     sp[e] = spearman(sc[fin].tolist(), D[fin].tolist()) if fin.sum() >= 2 else math.nan
310:                 pos = np.arange(M)
311:                 filled = np.where(fin, sc, 0.0)
312:                 Hw, Ww = max(0.0, float(D.max())), max(0.0, float((-D).max()))
313:                 grid = p8_grid(M)
314:                 if Hw > 0:
315:                     order = np.lexsort((pos, -filled, ~fin))
316:                     top = D == D.max()
317:                     for g, m in grid:
318:                         best['hit'][g][e] = float(top[order[:m]].any())
319:                         best['real'][g][e] = float(D[order[:m]].max()) / Hw
320:                     cost_b[e] = 1 + int(np.flatnonzero(top[order])[0])
321:                 if Ww > 0:
322:                     order = np.lexsort((pos, filled, ~fin))
323:                     bot = D == D.min()
324:                     for g, m in grid:
325:                         worst['hit'][g][e] = float(bot[order[:m]].any())
326:                         worst['real'][g][e] = float((-D[order[:m]]).max()) / Ww
327:                     cost_w[e] = 1 + int(np.flatnonzero(bot[order])[0])
328:             r = {'spearman': self._pt(sp), 'scored_share': self._pt(share)}
329:             sides = (('best', best, cost_b), ('worst', worst, cost_w)) if metric == 'top1' else (('best', best, None),)
330:             for side, dct, cost in sides:
331:                 for k in ('hit', 'real'):
332:                     r['%s_%s' % (side, k)] = {g: self._pt(dct[k][g]) for g in P8_GRID}
333:                 if cost is not None:
334:                     r['%s_cost' % side] = self._pt(cost)
335:             if metric == 'top1':
336:                 strat = {}
337:                 sw = lab['switch'][s]
338:                 for lab_, keep in (('argmax_switch=1', sw == 1), ('argmax_switch=0', sw == 0)) + tuple(
339:                         (l, (dev.L >= lo) & (dev.L <= hi)) for l, lo, hi in L_STRATA[1:]):
340:                     strat[lab_] = {'best_hit': {g: self._pt(best['hit'][g], keep) for g in P8_GRID},
341:                                    'best_real': {g: self._pt(best['real'][g], keep) for g in P8_GRID},
342:                                    'best_cost': self._pt(cost_b, keep), 'spearman': self._pt(sp, keep)}
343:                 r['strata'] = strat
344:             res[metric] = r
345:         return res
346: 
347:     def _pt(self, vals, keep=None):
348:         ok = np.isfinite(vals)
349:         if keep is not None:
350:             ok &= keep
351:         if not ok.any():
352:             return {'value': math.nan, 'n_windows': 0, 'n_days': 0}
353:         a = agg3(self.dev, np.where(ok, vals, 0.0), ok)
354:         return {'value': a['mean'], 'n_windows': a['n_windows'], 'n_days': a['n_days']}
355: 
356: 
357: def p8_grid(M):
358:     vals = (1, 5, 10, math.ceil(0.05 * M), math.ceil(0.10 * M), math.ceil(0.25 * M))
359:     return [(g, min(int(m), M)) for g, m in zip(P8_GRID, vals)]
360: 
361: 
362: def ratio(a, b):
363:     if b is None or a is None or not math.isfinite(a) or not math.isfinite(b) or b == 0:
364:         return math.nan
365:     return a / b
366: 
367: 
368: def nan_mean(xs):
369:     xs = [float(x) for x in xs]
370:     if any(not math.isfinite(x) for x in xs):
371:         return math.nan
372:     return math.fsum(xs) / len(xs)
373: 
374: 
375: def loo_range(day_values):
376:     days = sorted(day_values)
377:     if len(days) < 2:
378:         return {'min': math.nan, 'max': math.nan}
379:     vals = [fsum_mean([day_values[d] for d in days if d != x]) for x in days]
380:     return {'min': min(vals), 'max': max(vals)}
381: 
382: 
383: def avg_ranks(x):
384:     x = np.asarray(x, dtype=np.float64)
385:     order = np.argsort(x, kind='mergesort')
386:     ranks = np.empty(len(x))
387:     i = 0
388:     while i < len(x):
389:         j = i
390:         while j + 1 < len(x) and x[order[j + 1]] == x[order[i]]:
391:             j += 1
392:         ranks[order[i:j + 1]] = (i + j) / 2.0 + 1.0
393:         i = j + 1
394:     return ranks
395: 
396: 
397: def spearman(x, y):
398:     """Spearman with average ranks; NA (NaN) with fewer than two points or a constant variable."""
399:     if len(x) < 2 or len(set(x)) < 2 or len(set(y)) < 2:
400:         return math.nan
401:     rx, ry = avg_ranks(x), avg_ranks(y)
402:     rx -= rx.mean(); ry -= ry.mean()
403:     den = math.sqrt(float(rx @ rx) * float(ry @ ry))
404:     return float(rx @ ry) / den if den > 0 else math.nan
405: 
406: 
407: def read_matched(path):
408:     import csv
409:     with open(path, 'rb') as f:
410:         data = f.read()
411:     if hashlib.sha256(data).hexdigest() != MATCHED_SHA256:
412:         raise RuntimeError('development_v2_matched_recordings.csv SHA differs')
413:     with open(path, newline='', encoding='utf-8') as f:
414:         return {r['recording_id'] for r in csv.DictReader(f)}
415: 
416: 
417: def strip_private(obj):
418:     """Drop internal '_days' series and make NaN / inf strict-JSON strings."""
419:     if isinstance(obj, dict):
420:         return {str(k): strip_private(v) for k, v in obj.items() if not str(k).startswith('_')}
421:     if isinstance(obj, (list, tuple)):
422:         return [strip_private(v) for v in obj]
423:     if isinstance(obj, (np.floating,)):
424:         obj = float(obj)
425:     if isinstance(obj, (np.integer,)):
426:         return int(obj)
427:     if isinstance(obj, (np.bool_,)):
428:         return bool(obj)
429:     if isinstance(obj, float) and not math.isfinite(obj):
430:         return 'NaN' if math.isnan(obj) else ('Infinity' if obj > 0 else '-Infinity')
431:     return obj

======== FILE T5\wayformer_posttraining_ports\policy31\variants_v12\core.py | sha256 7f4c7e0bcba4961109a8f559de6557499754ac41ce0e1112a12c9c315b51c38b | lines 56-305 of 853 | frozen runtime: core, data structures, aggregation (agg3 at 183-207), components ========
56:     return h.hexdigest()
57: 
58: 
59: def fsum_mean(values):
60:     values = list(values)
61:     return math.fsum(values) / len(values)
62: 
63: 
64: # ================================================================================================ data
65: class Dev:
66:     """Label-free dev structure: evaluation windows, replaceable windows, features, H_cv geometry."""
67: 
68:     def __init__(self, feat_dir, verify=True, load_x=True):
69:         self.feat_dir = feat_dir
70:         with open(os.path.join(feat_dir, 'MANIFEST.json'), encoding='utf-8') as f:
71:             self.manifest = json.load(f)
72:         if verify:
73:             for name, ent in sorted(self.manifest.items()):
74:                 if sha256_file(os.path.join(feat_dir, name)) != ent['sha256']:
75:                     raise RuntimeError('feature file %s differs from MANIFEST.json' % name)
76:         with open(os.path.join(feat_dir, 'eval_windows.csv'), newline='', encoding='utf-8') as f:
77:             ev = list(csv.DictReader(f))
78:         with open(os.path.join(feat_dir, 'windows_index.csv'), newline='', encoding='utf-8') as f:
79:             wi = list(csv.DictReader(f))
80:         self.window_id = [r['window_id'] for r in ev]
81:         if self.window_id != sorted(self.window_id, key=ukey):
82:             raise RuntimeError('eval_windows.csv not in window_id byte order')
83:         self.n = len(ev)
84:         self.day_names = sorted({r['vehicle_day'] for r in ev}, key=ukey)
85:         self.rec_names = sorted({r['recording_id'] for r in ev}, key=ukey)
86:         dpos = {d: j for j, d in enumerate(self.day_names)}
87:         rpos = {r: j for j, r in enumerate(self.rec_names)}
88:         self.day = np.array([dpos[r['vehicle_day']] for r in ev], dtype=np.int64)
89:         self.rec = np.array([rpos[r['recording_id']] for r in ev], dtype=np.int64)
90:         self.rec_day = np.full(len(self.rec_names), -1, dtype=np.int64)
91:         for e in range(self.n):
92:             if self.rec_day[self.rec[e]] not in (-1, self.day[e]):
93:                 raise RuntimeError('recording in two vehicle-days')
94:             self.rec_day[self.rec[e]] = self.day[e]
95:         self.day_city = {}
96:         self.day_fold = {}
97:         for r in ev:
98:             d = dpos[r['vehicle_day']]
99:             if self.day_city.setdefault(d, r['city_stratum']) != r['city_stratum'] or \
100:                     self.day_fold.setdefault(d, int(r['fold'])) != int(r['fold']):
101:                 raise RuntimeError('day with two strata or folds')
102:         self.fold = np.array([int(r['fold']) for r in ev], dtype=np.int64)
103:         self.L = np.array([int(r['L_w']) for r in ev], dtype=np.int64)
104:         self.repl = np.array([int(r['replaceable']) for r in ev], dtype=bool)
105:         self.widx = np.array([int(r['widx']) for r in ev], dtype=np.int64)
106:         self.v0 = np.array([float(r['ego_speed_t0_mps']) for r in ev], dtype=np.float64)
107:         # recording / day membership (lists of eval indices) for the exact (fsum) aggregation
108:         self.rec_members = [[] for _ in self.rec_names]
109:         for e in range(self.n):
110:             self.rec_members[self.rec[e]].append(e)
111:         self.day_recs = [[] for _ in self.day_names]
112:         for r in range(len(self.rec_names)):
113:             self.day_recs[self.rec_day[r]].append(r)
114:         n_rec_day = np.array([len(self.day_recs[d]) for d in range(len(self.day_names))], dtype=np.float64)
115:         n_win_rec = np.array([len(m) for m in self.rec_members], dtype=np.float64)
116:         # alpha_w: the window's share in the three-level aggregation over all dev evaluation windows
117:         self.alpha = 1.0 / (len(self.day_names) * n_rec_day[self.day] * n_win_rec[self.rec])
118:         # P5 window share inside a training day: 1 / (recordings of the day x evaluation windows of the recording)
119:         self.win_share = 1.0 / (n_rec_day[self.day] * n_win_rec[self.rec])
120:         # replaceable windows
121:         self.n_repl = len(wi)
122:         self.repl_eval = np.empty(self.n_repl, dtype=np.int64)
123:         pos = {w: e for e, w in enumerate(self.window_id)}
124:         self.row_off = np.array([int(r['row_offset']) for r in wi], dtype=np.int64)
125:         self.n_rows = np.array([int(r['n_rows']) for r in wi], dtype=np.int64)
126:         self.cand_off = np.array([int(r['cand_offset']) for r in wi], dtype=np.int64)
127:         for j, r in enumerate(wi):
128:             if int(r['widx']) != j:
129:                 raise RuntimeError('windows_index.csv widx order')
130:             self.repl_eval[j] = pos[r['window_id']]
131:             if self.widx[pos[r['window_id']]] != j:
132:                 raise RuntimeError('eval_windows widx mismatch')
133:         self.n_oi = int(self.n_rows.sum())
134:         self.n_o = K * self.n_repl
135:         self.row_window = np.repeat(np.arange(self.n_repl), self.n_rows)        # widx of each x_oi row
136:         idx = np.load(os.path.join(feat_dir, 'index_oi.npy'))
137:         self.row_o = idx[:, 1].astype(np.int64)
138:         self.row_i = idx[:, 2].astype(np.int64)
139:         if not np.array_equal(idx[:, 0].astype(np.int64), self.row_window):
140:             raise RuntimeError('index_oi.npy window column differs from windows_index.csv')
141:         # H_cv geometry
142:         self.m_o = np.load(os.path.join(feat_dir, 'hcv_m_o.npy'))
143:         self.m_i = np.load(os.path.join(feat_dir, 'hcv_m_i.npy'))
144:         self.hcv_s, self.hcv_row = self._hcv()
145:         # E-prox per action: m(o) - m(i), NaN when either side is not scoreable
146:         self.prox = self.m_o[self.row_window, self.row_o - 1] - self.m_i[self.cand_off[self.row_window] + self.row_i]
147:         self.x_oi = self.x_o = None
148:         if load_x:
149:             self.x_oi = np.load(os.path.join(feat_dir, 'x_oi.npy'))
150:             self.x_o = np.load(os.path.join(feat_dir, 'x_o.npy'))
151:             if self.x_oi.shape != (self.n_oi, 111) or self.x_o.shape != (self.n_o, 43):
152:                 raise RuntimeError('feature table shapes')
153:             if not (np.isfinite(self.x_oi).all() and np.isfinite(self.x_o).all()):
154:                 raise FitStopped('non-finite feature value (P3: stop)')
155: 
156:     def _hcv(self):
157:         """Per replaceable window: s_w (NaN = H_cv unscoreable) and the x_oi row of (o*, i*) (-1 if unscoreable)."""
158:         s = np.full(self.n_repl, np.nan)
159:         row = np.full(self.n_repl, -1, dtype=np.int64)
160:         for w in range(self.n_repl):
161:             mo = self.m_o[w]
162:             L = int(self.n_rows[w] // K)
163:             mi = self.m_i[self.cand_off[w]:self.cand_off[w] + L]
164:             so = np.flatnonzero(np.isfinite(mo))
165:             si = np.flatnonzero(np.isfinite(mi))
166:             if len(so) == 0 or len(si) == 0:
167:                 continue
168:             o = int(so[np.argmax(mo[so])])           # first maximum = smallest slot on ties
169:             i = int(si[np.argmin(mi[si])])           # first minimum = earliest in ledger order on ties
170:             s[w] = mo[o] - mi[i]
171:             row[w] = self.row_off[w] + o * L + i
172:         return s, row
173: 
174:     def days_mask(self, days):
175:         """Evaluation-window mask of a set of day indices."""
176:         return np.isin(self.day, np.asarray(sorted(days), dtype=np.int64))
177: 
178:     def fold_days(self, a):
179:         return {d for d, f in self.day_fold.items() if f == a}
180: 
181: 
182: # ================================================================================================ aggregation
183: def agg3(dev, values, keep=None):
184:     """Three-level aggregation (window -> recording -> vehicle-day, equal day weight) with exact fsum means.
185: 
186:     values: per evaluation window.  keep: boolean mask of the windows that enter (None = all).  A recording with no
187:     kept window and a day with no kept recording drop out (conditional mean).  Returns
188:     {'mean', 'day_values' {day index: value}, 'n_windows', 'n_recordings', 'n_days'}; mean is NaN when nothing is kept.
189:     """
190:     values = np.asarray(values, dtype=np.float64)
191:     if keep is None:
192:         keep = np.ones(dev.n, dtype=bool)
193:     rec_val = {}
194:     for r, members in enumerate(dev.rec_members):
195:         kept = [values[e] for e in members if keep[e]]
196:         if kept:
197:             if not all(math.isfinite(v) for v in kept):
198:                 raise FitStopped('non-finite window value in aggregation')
199:             rec_val[r] = fsum_mean(kept)
200:     day_val = {}
201:     for d, recs in enumerate(dev.day_recs):
202:         kept = [rec_val[r] for r in recs if r in rec_val]
203:         if kept:
204:             day_val[d] = fsum_mean(kept)
205:     mean = fsum_mean(day_val.values()) if day_val else math.nan
206:     return {'mean': mean, 'day_values': day_val, 'n_windows': int(np.sum(keep)), 'n_recordings': len(rec_val),
207:             'n_days': len(day_val)}
208: 
209: 
210: # ================================================================================================ thresholds and selection
211: def quantile7(sorted_s, p):
212:     """Hyndman-Fan type 7 on an ascending array (window-equal)."""
213:     n = len(sorted_s)
214:     if n == 1:
215:         return float(sorted_s[0])
216:     h = (n - 1) * p
217:     lo = int(math.floor(h))
218:     if lo >= n - 1:
219:         return float(sorted_s[-1])
220:     return float(sorted_s[lo] + (h - lo) * (sorted_s[lo + 1] - sorted_s[lo]))
221: 
222: 
223: def grid_thresholds(S):
224:     """The 12 P6 grid points for the score set S (finite scores).  Returns [(grid number 1..12, tau)].
225:     S empty: no quantile is computed and every point is full abstention (+inf), so the selection rule ends at point 1."""
226:     S = np.sort(np.asarray(S, dtype=np.float64))
227:     if len(S) == 0:
228:         return [(g, math.inf) for g in range(1, N_GRID + 1)]
229:     out = [(1, math.inf)]
230:     for j, rho in enumerate(RHOS):
231:         out.append((j + 2, -math.inf if rho == 1.00 else quantile7(S, 1.0 - rho)))
232:     out.append((12, 0.0))
233:     return out
234: 
235: 
236: def select_candidate(cands):
237:     """cands: dicts with U, rate, T (None for H_cv -> treated as 0), grid.  P6 selection rule."""
238:     if not cands:
239:         raise ValueError('no candidates')
240:     u_max = max(c['U'] for c in cands)
241:     kept = [c for c in cands if u_max - c['U'] <= SEL_TOL_MM]
242:     return min(kept, key=lambda c: (c['rate'], c['T'] if c['T'] is not None else 0, c['grid']))
243: 
244: 
245: # ================================================================================================ policy actions
246: class Actions:
247:     """One policy's actions over all evaluation windows (abstention: g = 0, row = -1, o = 0)."""
248: 
249:     def __init__(self, dev, kind):
250:         self.kind = kind                                   # 'swap' or 'del'
251:         self.g = np.zeros(dev.n, dtype=bool)
252:         self.row = np.full(dev.n, -1, dtype=np.int64)      # x_oi row of the chosen swap
253:         self.o = np.zeros(dev.n, dtype=np.int64)           # chosen slot (swap: o of the row; del: deleted slot)
254:         self.score = np.full(dev.n, np.nan)               # s_w (NaN: no score / not replaceable / unscoreable)
255:         self.pred = np.full(dev.n, np.nan)                # predicted score of the chosen action (mm; MSE models)
256:         self.tau = np.full(dev.n, np.nan)                 # threshold applied in this window
257:         self.T = np.zeros(dev.n, dtype=np.int64)          # budget of the snapshot that scored the window (0: none)
258: 
259:     def digest(self):
260:         b = io.BytesIO()
261:         for a in (self.g.astype(np.int8), self.row, self.o):
262:             b.write(np.ascontiguousarray(a).tobytes())
263:         return sha256_bytes(b.getvalue())
264: 
265: 
266: def window_values(dev, lab, s, acts, metric='top1'):
267:     """U_w (zero-extended) of the actions under system index s's labels for one metric."""
268:     mi = METRICS.index(metric)
269:     u = np.zeros(dev.n)
270:     on = np.flatnonzero(acts.g)
271:     if acts.kind == 'swap':
272:         u[on] = lab['D'][s, mi, acts.row[on]]
273:     else:
274:         u[on] = lab['Gdel'][s, mi, dev.widx[on] * K + acts.o[on] - 1]
275:     return u
276: 
277: 
278: def components(dev, lab, s, acts):
279:     """P4 component arithmetic (Top-1 ADE): U, Del, F, F_excess, Del_rand (P_del), theta2 term (P_del)."""
280:     U = window_values(dev, lab, s, acts)
281:     on = np.flatnonzero(acts.g)
282:     Del = np.zeros(dev.n); F = np.zeros(dev.n); Fx = np.zeros(dev.n); Dr = np.zeros(dev.n); t2 = np.zeros(dev.n)
283:     G = lab['Gdel'][s, 0]
284:     w = dev.widx[on]
285:     if acts.kind == 'swap':
286:         gdel = G[w * K + acts.o[on] - 1]
287:         Del[on] = gdel
288:         F[on] = U[on] - gdel
289:         L = dev.n_rows[w] // K
290:         start = dev.row_off[w] + (acts.o[on] - 1) * L
291:         D = lab['D'][s, 0]
292:         rowmean = np.array([fsum_mean(D[a:a + l]) for a, l in zip(start, L)])
293:         Fx[on] = U[on] - rowmean
294:         return {'U': U, 'Del': Del, 'F': F, 'F_excess': Fx}
295:     Gw = G.reshape(-1, K)
296:     Del[on] = U[on]
297:     mean_slots = np.array([fsum_mean(Gw[j]) for j in w])
298:     Dr[on] = mean_slots
299:     t2[on] = U[on] - mean_slots
300:     return {'U': U, 'Del': Del, 'F': F, 'Del_rand': Dr, 'theta2_term': t2}
301: 
302: 
303: def apply_threshold(dev, kind, scores, best, tau, eval_idx, pred=None, T=0):
304:     """Actions for the evaluation windows `eval_idx` from per-window scores (aligned with eval_idx; NaN = no score),
305:     the best action per window (x_oi row for swap, slot for del) and a numeric threshold: act iff s_w > tau."""

======== FILE T5\wayformer_posttraining_ports\policy31\cl1012_r1\run_pipeline_r4.py | sha256 d4db6cda1e5f90ba724c093fda5edda932ae3a23076174dcac918c9f46dfe574 | lines 130-310 of 310 | frozen runtime: fit pipeline, the part that writes CONFIG.json and report_P7.json ========
130:     rep = RP.Reporter(dev, lab, delta, SI, opts)
131:     policies = [p for p in a.policies.split(',') if p]
132:     systems = [int(x) for x in a.systems.split(',')]
133:     for d in ('actions', 'selection', 'final'):
134:         os.makedirs(os.path.join(a.out, d))
135:     config = {'config': cfg.as_dict(), 'options': opts.as_dict(), 'delta_mm': delta, 'delta_source': a.delta,
136:               'policies': policies, 'systems': [C.SYSTEMS[s] for s in systems], 'final': not a.no_final,
137:               'label_header': lab['header'], 'test_shuffle_fold': a.test_shuffle_fold,
138:               'features_manifest_sha256': C.sha256_file(os.path.join(a.features, 'MANIFEST.json')),
139:               'platform': {'python': sys.version, 'numpy': np.__version__, 'torch': torch.__version__,
140:                            'cuda': torch.version.cuda, 'device': a.device,
141:                            'device_name': torch.cuda.get_device_name(0) if a.device.startswith('cuda') else platform.processor(),
142:                            'machine': platform.machine(), 'system': platform.platform(),
143:                            'cublas_workspace_config': os.environ.get('CUBLAS_WORKSPACE_CONFIG')}}
144:     jdump(os.path.join(a.out, 'CONFIG.json'), config)
145:     fitlog = []
146:     results = {s: {} for s in systems}
147:     failures = []
148:     for s in systems:
149:         sysv = C.SYSTEMS[s]
150:         for p in policies:
151:             try:
152:                 r = C.nested(dev, lab, s, p, cfg, fitlog)
153:                 if p == 'H_cv':
154:                     wins = np.sort(dev.widx[dev.repl])
155:                     e, sc, best = C.hcv_scored(dev, wins)
156:                     r['tau0'] = C.apply_threshold(dev, 'swap', sc, best, 0.0, e)
157:                 if not a.no_final:
158:                     r['final'] = C.final_policy(dev, lab, s, p, cfg, fitlog, os.path.join(a.out, 'final'))
159:                 results[s][p] = r
160:                 write_actions(os.path.join(a.out, 'actions', '%s_s%d.csv' % (p, sysv)), dev, r['oof'])
161:                 if 'forced' in r:
162:                     write_actions(os.path.join(a.out, 'actions', 'forced_s%d.csv' % sysv), dev, r['forced'])
163:                 if 'tau0' in r:
164:                     write_actions(os.path.join(a.out, 'actions', 'H_cv_tau0_s%d.csv' % sysv), dev, r['tau0'])
165:                 if 'esel' in r:
166:                     np.save(os.path.join(a.out, 'actions', 'Esel_scores_s%d.npy' % sysv), r['esel'])
167:                 jdump(os.path.join(a.out, 'selection', '%s_s%d.json' % (p, sysv)),
168:                       {'nested': r['selections'], 'final': r.get('final'), 'oof_actions_sha256': r['oof'].digest()})
169:             except C.FitStopped as exc:
170:                 failures.append({'system': sysv, 'policy': p, 'reason': str(exc)})
171:             mark('system %d %s' % (sysv, p))
172:     with open(os.path.join(a.out, 'fits.jsonl'), 'w', encoding='utf-8') as f:
173:         for r in fitlog:
174:             f.write(json.dumps(RP.strip_private(r), sort_keys=True) + '\n')
175:     # ----------------------------------------------------------------------------------- P7
176:     report = {'delta_mm': delta, 'failures': failures, 'policies': {}, 'notes': {
177:         'G_rank': 'exploration table only; not in confirmatory comparison, positive control, B*, theta',
178:         'forced': 'diagnostic only, not a deployable gain',
179:         'H_cv_tau0': 'not threshold-tuned (Q2 rule tau = 0)',
180:         'selected_not_nested': 'U of the final (T*, tau*) on the five-fold held-out scores: selected, not nested, optimistic'}}
181:     U_for = {}
182:     blocks = []
183:     for p in policies:
184:         if p == 'H_cv':
185:             blocks += [('H_cv', 'H_cv', 'oof', 'swap'), ('H_cv_tau0', 'H_cv', 'tau0', 'swap')]
186:         elif p == 'G_direct':
187:             blocks += [('G_direct', 'G_direct', 'oof', 'swap'), ('forced', 'G_direct', 'forced', 'swap')]
188:         elif p == 'P_del':
189:             blocks += [('P_del', 'P_del', 'oof', 'del')]
190:         else:
191:             blocks += [('G_rank', 'G_rank', 'oof', 'swap')]
192:     for name, p, key, fam in blocks:
193:         per, i9 = [], []
194:         for s in systems:
195:             if p not in results[s]:
196:                 per.append(None)
197:                 continue
198:             acts = results[s][p][key]
199:             R, comp = rep.policy(s, acts, name, fam)
200:             if name in ('H_cv', 'G_direct'):
201:                 R['11_B11'] = rep.b11(s, comp['U'])
202:             if name in ('G_direct', 'P_del'):
203:                 i9.append(rep.item9(s, acts))
204:             if name in ('H_cv', 'G_direct', 'P_del'):
205:                 U_for.setdefault(name, {})[s] = comp['U']
206:             if 'final' in results[s][p] and key == 'oof':
207:                 fin = results[s][p]['final']
208:                 R['selected_not_nested'] = {'T_star': fin['chosen']['T'], 'tau_star': fin['chosen']['tau'],
209:                                             'grid': fin['chosen']['grid'], 'U_optimistic': fin['selected_not_nested_U'],
210:                                             'rate': fin['chosen']['rate']}
211:             per.append(R)
212:         entry = {'per_system': {str(C.SYSTEMS[s]): R for s, R in zip(systems, per)}}
213:         if len(systems) == 3 and all(x is not None for x in per):
214:             entry['mean_of_systems'] = rep.average(per)
215:             if '11_B11' in per[0]:
216:                 entry['mean_of_systems']['11_B11'] = {'spearman': RP.nan_mean([x['11_B11']['spearman'] for x in per])}
217:             if i9:
218:                 for s, x in zip(systems, i9):
219:                     entry['per_system'][str(C.SYSTEMS[s])].update(x)
220:                 entry['mean_of_systems'].update(rep.average(i9, paired_band=False))
221:         elif i9:
222:             for s, x in zip(systems, i9):
223:                 entry['per_system'][str(C.SYSTEMS[s])].update(x)
224:         report['policies'][name] = entry
225:         mark('report %s' % name)
226:     # R_swap
227:     per, rsU = [], {}
228:     for s in systems:
229:         R, wv = rep.rswap(s)
230:         per.append(R)
231:         rsU[s] = wv['U']
232:     report['policies']['R_swap'] = {'per_system': {str(C.SYSTEMS[s]): R for s, R in zip(systems, per)}}
233:     if len(systems) == 3:
234:         report['policies']['R_swap']['mean_of_systems'] = rep.average(per)
235:     # theta
236:     if len(systems) == 3 and 'P_del' in report['policies'] and 'G_direct' in report['policies']:
237:         m_pd = report['policies']['P_del'].get('mean_of_systems', {})
238:         m_gd = report['policies']['G_direct'].get('mean_of_systems', {})
239:         report['theta'] = {'theta1': m_pd.get('4_theta1'), 'theta2': m_pd.get('4_theta2'),
240:                            'theta3': m_gd.get('4_F_excess'), 'theta4': m_gd.get('4_F')}
241:     # positive control and B*
242:     if len(systems) == 3:
243:         need = ('H_cv', 'G_direct', 'P_del')
244:         incomplete = [f for f in failures if f['policy'] in need] or [p for p in need if p not in policies]
245:         vals = {'S0': 0.0, 'R_swap': report['policies']['R_swap']['mean_of_systems']['1_U']['value']}
246:         for p in need:
247:             if p in report['policies'] and 'mean_of_systems' in report['policies'][p]:
248:                 vals[p] = report['policies'][p]['mean_of_systems']['1_U']['value']
249:         mx = max(vals.values())
250:         report['positive_control'] = {'values': vals, 'max': mx, 'delta_mm': delta,
251:                                       'status': 'incomplete' if incomplete else ('pass' if mx > delta else 'fail'),
252:                                       'incomplete_reason': incomplete}
253:         if all(p in U_for and len(U_for[p]) == 3 for p in ('H_cv', 'G_direct')):
254:             Ub = {'S0': [np.zeros(dev.n)] * 3, 'R_swap': [rsU[s] for s in range(3)],
255:                   'H_cv': [U_for['H_cv'][s] for s in range(3)], 'G_direct': [U_for['G_direct'][s] for s in range(3)]}
256:             report['B_star'] = rep.bstar(Ub, matched)
257:     jdump(os.path.join(a.out, 'report_P7.json'), report)
258:     mark('P7 written')
259:     # ----------------------------------------------------------------------------------- P8
260:     p8 = {'E_prox': {}, 'E_sel': {}, 'migration': {}}
261:     for s in systems:
262:         p8['E_prox'][str(C.SYSTEMS[s])] = rep.p8(s, dev.prox, 'E_prox')
263:         if 'G_direct' in results[s]:
264:             p8['E_sel'][str(C.SYSTEMS[s])] = rep.p8(s, results[s]['G_direct']['esel'], 'E_sel')
265:     if len(systems) == 3:
266:         for p in ('H_cv', 'G_direct', 'P_del'):
267:             if all(p in results[s] for s in systems):
268:                 M = [[C.agg3(dev, C.window_values(dev, lab, s2, results[s1][p]['oof']))['mean'] for s2 in systems]
269:                      for s1 in systems]
270:                 p8['migration'][p] = {'rows_selector_system': [C.SYSTEMS[s] for s in systems],
271:                                       'cols_predictor_system': [C.SYSTEMS[s] for s in systems], 'U': M}
272:     jdump(os.path.join(a.out, 'report_P8.json'), p8)
273:     np.save(os.path.join(a.out, 'actions', 'Eprox_scores.npy'), dev.prox)
274:     mark('P8 written')
275:     # manifest of everything under --out
276:     man = {}
277:     for root, _, files in os.walk(a.out):
278:         for fn in sorted(files):
279:             pth = os.path.join(root, fn)
280:             rel = os.path.relpath(pth, a.out).replace(os.sep, '/')
281:             man[rel] = {'sha256': C.sha256_file(pth), 'bytes': os.path.getsize(pth)}
282:     with open(os.path.join(a.out, 'MANIFEST.json'), 'w', encoding='utf-8') as f:
283:         json.dump(dict(sorted(man.items())), f, indent=1, sort_keys=True)
284:     # ----------------------------------------------------------------------------------- v1.2 label-variant diagnostic
285:     if a.label_variant != 'own':
286:         main_oof = {}
287:         for s in systems:
288:             if 'G_direct' in results[s]:
289:                 main_oof[s] = results[s]['G_direct']['oof']
290:             elif 'G_direct' not in policies:              # main G_direct not requested: nested only, nothing written
291:                 try:
292:                     main_oof[s] = C.nested(dev, lab, s, 'G_direct', cfg, [])['oof']
293:                 except C.FitStopped:
294:                     main_oof[s] = None
295:             else:                                          # main G_direct failed: kept as NA
296:                 main_oof[s] = None
297:         dcfg = {k: config[k] for k in ('config', 'options', 'delta_mm', 'delta_source', 'label_header',
298:                                        'features_manifest_sha256', 'platform', 'test_shuffle_fold')}
299:         dcfg['systems'] = [C.SYSTEMS[s] for s in systems]
300:         dfail = LV.run_diagnostic(dev, lab, systems, cfg, rep, delta, a.label_variant, main_oof, a.diag_out, dcfg,
301:                                   write_actions, jdump, mark)
302:         failures = failures + dfail
303:     mark('done')
304:     with open(a.timing, 'w', encoding='utf-8') as f:
305:         json.dump({'timing': timing, 'fits': len(fitlog), 'failures': failures}, f, indent=1)
306:     return 1 if failures else 0
307: 
308: 
309: if __name__ == '__main__':
310:     sys.exit(main())

======== FILE T5\wayformer_posttraining_ports\policy31\cl1012_r1\wrap_fit_241_r2.sh | sha256 5da520baad8d32fc4d3b20b3136717c6dfdd4472c28a615802740e0bc0aba5a1 | lines 1-6 of 6 | fit wrapper (interpreter path used by the fit) ========
1: #!/usr/bin/env bash
2: set -eu
3: here="$(cd "$(dirname "$0")" && pwd)"
4: export PYTHONPATH="$(cd "$here/../.." && pwd)"
5: export CUDA_VISIBLE_DEVICES=""
6: exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -m policy31.cl1012_r1.stage_wrapper_r2 fit "$@"

======== FILE T5\cl1019_wf31_fit_release\AUTHORITY_CL1019_WF31_FIT.json | sha256 2f26a79acbf53f5ec4fb496ca5a62cee3a43fa0451214d841a264736a2260c28 | lines 1-1 of 1 | authority file of the fit (format precedent; the D2-B authority does not exist yet) ========
1: {"access_reservations": {"additive": {"byte_count": 1242, "byte_offset": 397738, "record_sha256": "29c49a86f56f0c9a2b2816765424b87642f3599bfc87faedc17213069c2973e6"}, "loso_mean": {"byte_count": 1243, "byte_offset": 399040, "record_sha256": "182b110e33f0073994a6ef0c2c42cd9ca9fc40cd26069f80e418a13dddf2dedf"}, "own": {"byte_count": 1237, "byte_offset": 396441, "record_sha256": "5bb20ac9b9cf9cbb7db59a76155946761e58db7fd36d9c46fbd785985124ee9c"}}, "access_snapshot_bytes": 400284, "access_snapshot_sha256": "bcfab7953882bd2d0b8d9ccf70e2e3f1e6bf3e25fd61364c260bea5e2a09eaa7", "approved": true, "instruction_record_sha256": "bdaada0a3739a8e4b4a32673cff0782e5c29a3a2b0a6fa1f41f33aeb2d2b60ec", "label_header_sha256": "d6aaa008ed94494d199f7976a18825b2986e6590b538aac9b34567c21efa5568", "mode": "all", "note": "CL1019 fit-stage authority, written by coordinator \u79d1\u7814\uff087\uff09 under the owner instruction of 2026-12-12 13:24; forwarding the release counts as his signature", "profile_sha256": "d576452a7cad5de61ebfc5860a0052b1716a1d1ff23ca68f2887d0f72aba1cd0", "reservation_numbers": {"additive": 89, "loso_mean": 90, "own": 88}, "runtime_manifest_sha256": "cc34e4ca16b3ea9b755c0e984a3ebef39e549cbb876c2f433d938adf18ebef49", "stage": "fit", "unlock": "/home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015/inputs_fit/UNLOCK_CL1019_WF31_FIT.json", "unlock_sha256": "6e8d6ff60fbdb458cb90d4ef3136b52aa94908250b216846f27afc43c3450baa"}

======== FILE T5\cl1019_wf31_fit_release\UNLOCK_CL1019_WF31_FIT.json | sha256 6e8d6ff60fbdb458cb90d4ef3136b52aa94908250b216846f27afc43c3450baa | lines 1-1 of 1 | unlock file of the fit (format precedent) ========
1: {"accept_real_labels": true, "format": "cl162-real-label-unlock-v1", "label_header_sha256": "d6aaa008ed94494d199f7976a18825b2986e6590b538aac9b34567c21efa5568", "slice_header_sha256": ["ef3cbe7c62b82842013860cb4b590a6f2cf380db58ebd2d1f82abdb20c900eca", "e979634158d5ad9610dd4777ae1eee20f143dc75516361dc81ca89a439603976", "adc75954ae6ef06be7a8652131ada07695a55e9d21ffc9350f1749a9acd3cf71"]}

======== FILE T5\wayformer_posttraining_ports\policy31\cl1025_postfit\REPORT_CL1075_D2B_241_REHEARSAL_r3.md | sha256 0371e1b8c48c08fed07d0b3aba6697daf4ad51c6974c518cbc09c023086b266d | lines 1-46 of 46 | executor report: label-free dry run and synthetic rehearsal on the target host ========
1: # CL1075 D2-B: 241 dry-run and synthetic rehearsal passed
2: Tier 1 - CPU rehearsal with generated labels.
3: Action: none
4: 
5: The CL1075 authorization and its adjacent PASS were verified before execution [C01]. The frozen runtime, B entry, scientific code, criteria, and real-label scope were unchanged. All prior directories were retained. The rehearsal process loaded the parent feature module, checked its digest against the frozen manifest, verified both feature widths (111 and 43), and aliased it under the child namespace for synthesis [C04][C09]. The reported relative-import defect is specific to the synthetic generator and was not repaired in the frozen runtime [C01][C04][C09].
6: 
7: ## Attempts and exact changes
8: 
9: 1. CL1075 r1, host record 7274, exited 1 before synthetic execution. Import, two feature widths and module bindings succeeded. My outer dry-run wrongly expected 59,365 evaluation windows from the action-feature matrix's first dimension [C02]; the Dev loader reported 2,915. This was an outer check using the wrong unit, not a failed scientific criterion [C02][C03][C08].
10: 2. CL1075 r2, host record 7275, took the window count from the already-read eval CSV rows and verified 2,915 against Dev.n. The new package and synthetic root used fresh suffix 02. The old and new outer scripts and their diffs are retained [C07][C08][C09][C10][C11][C12][C13].
11: 3. Dry run passed before any synthetic or real target table opened. It verified the manifest/module inventory, imports, statistics module, six action files, six selection files, both grouping columns, a fresh output root, and six complete action reconstructions of 2,915 rows each [C04].
12: 4. The approved synthetic chain ran next. Its explicit stage record says the opened table was synthetic, the day-series comparator path returned 0 and F1 returned 0. Whole SSH run 11:54:19–11:54:54 Taipei, host rc 0. There was no GPU or real label access. This is the full-sized synthetic rehearsal, not real-scoring authorization [C04][C05][C06][C01].
13: 
14: ## Measured seconds from the inner run
15: | Stage | Seconds |
16: |---|---:|
17: | Feature verification [C04] | 1.172735 |
18: | Six action reconstructions [C04] | 2.745072 |
19: | Synthetic label open and validation [C04] | 0.420679 |
20: | Reporter [C04] | 0.509133 |
21: | Comparator [C04] | 0.000010321 |
22: | F1, including startup [C04] | 0.137769 |
23: 
24: The stage timer omits other setup, synthesis and reference construction; neither the inner table nor the 35-second total is a guaranteed real-label runtime [C04][C06].
25: 
26: The raw stdout preserves the literal CL1044_LOADED_MODULE_SHA256 receipt, which is also checked against its complete exact line [C04][C14].
27: 
28: Read CL1075, its receipt and prior CL1044 requirements, the two wrapper revisions and outer prep, and host records 7274 and 7275. No real labels or unrelated output read for this delivery [N01].
29: 
30: ```claims
31: C01 | sha | T5\cl1075_release_d2b_241_closure_and_dryrun\GATE_CL1075_D2B_241_CLOSURE_AND_DRYRUN.md | d9c0e70235aee1eb22c802f857f49c83618042396fab22366cadcbaac6895cd6
32: C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7274_10.4.42.241\stdout.txt | 40c105d2a7e975b424b3c7bf967e3f5e381f20b637c7e5aedaa42fb23c229936
33: C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7274_10.4.42.241\stderr.txt | e7608f6c733d69bf1998313e5dbfab5f1c83bfc6487b4203665b6e98835869ae
34: C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7275_10.4.42.241\stdout.txt | 0483ffdc2ea260aba7f66d8afd0c169af11a614a17c0b9196e64d467bf164cf9
35: C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7275_10.4.42.241\stderr.txt | 87fee643b4152f2d9217c61b247785335326ab0d24f25e114b360fdc31b945f3
36: C06 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7275_10.4.42.241\meta.json | d8bd3d755bf6ea33dce9e3804d8a526f01f5cc0d2ad128800c6145758b871907
37: C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\RUN_ONCE_CL1075_HOST_CPU_STAGE_r2.sh | dd8a78a8443782d8e087215383c077039ba53a70e2e814de06b6e8b8abbb4aeb
38: C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\DIFF_CL1075_OUTER_PREP_r1_TO_r2.diff | f39641e4fd181a8ea4ad7baa407946e5ea30484cb908dfe3e9696a2c3a453cdc
39: C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\DIFF_CL1075_OUTER_PREP.diff | 62da3e36f5433231396068f7ba9b49b3e97a53c15843040063a1b5b0153e32e8
40: C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\prepare_d2_b_host_synthetic_cl1044_r3.py | bd3eb18ad5d3237ae9cfe56a1c4064f606d34b3943f43c69cba09879e6c1aa06
41: C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\prepare_d2_b_host_synthetic_cl1075.py | e5f8331def4976bb0e6aa4112ea13a57e98f9407cebda4304747afd87901bd57
42: C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\prepare_d2_b_host_synthetic_cl1075_r2.py | 11fc0e2e28e55df62f752335f113787b4a3fe679e30054c0999629ae7ace67f3
43: C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\RUN_ONCE_CL1075_HOST_CPU_STAGE.sh | 476e106e2eadc2ed2e599466877c6fce62c8c14d9c347f003a121669854bae00
44: C14 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7275_10.4.42.241\stdout.txt | regex ^CL1044_LOADED_MODULE_SHA256 \{"policy31\.cl1012_r1\.labels_r4": "e0e2a60345a9d0ffc332d466ad117d8cf0039a1b48fd0ede6e87aae633add9be", "policy31\.cl1012_r1\.report_r4": "09c340c540cb5c76bd1adc90479bcc00042be2402197f62831739bc09a178b78", "policy31\.variants_v12\.core": "7f4c7e0bcba4961109a8f559de6557499754ac41ce0e1112a12c9c315b51c38b"}$ | exactly 1
45: N01 | nocode | Reading statement
46: ```

======== FILE T5\cl131_post_seed2_tools\phase_b\ssh_log\7275_10.4.42.241\stdout.txt | sha256 0483ffdc2ea260aba7f66d8afd0c169af11a614a17c0b9196e64d467bf164cf9 | lines 1-148 of 148 | raw output of the rehearsal (stdout) ========
1: 0, 7906 MiB
2: 1, 22706 MiB
3: 2026-12-13T11:54:20+08:00
4:  11:54:20 up 86 days, 18:56, 23 users,  load average: 6.15, 7.25, 7.45
5:                total        used        free      shared  buff/cache   available
6: Mem:     134408056832 29508186112  2554384384   364638208 102345486336 103253909504
7: Swap:              0           0           0
8: Filesystem         1B-blocks          Used     Available Use% Mounted on
9: /dev/sdb1      7937302376448 5995015987200 1862253993984  77% /home
10: CL1019_EXIT0 {'ended_at': '2026-12-13T03:20:13.187+08:00', 'first_error': None, 'returncode': 0, 'started_at': '2026-12-12T13:33:33.752+08:00'}
11: CL1044_PREFLIGHT_HOME_FREE_BYTES 1862253993984 ESTIMATE_BYTES 1725017600
12: d2_b_entry.py: OK
13: d2_dayseries_b.py: OK
14: d2_lib.py: OK
15: d2_compare.py: OK
16: d2_f1.py: OK
17: run_d2_b_chain_cl1044.py: OK
18: timed_d2_b_host_cl1044.py: OK
19: prepare_d2_b_host_synthetic_cl1044_r3.py: OK
20: run_d2_b_host_synthetic_cl1044_r3.sh: OK
21: run_d2_b_cl1044_r2.sh: OK
22: DELTA_WF.json: OK
23: 2026-12-13T11:54:20+08:00
24: Sun Dec 13 11:54:20 2026       
25: +-----------------------------------------------------------------------------------------+
26: | NVIDIA-SMI 610.57.04              KMD Version: 610.57.04     CUDA UMD Version: 13.3     |
27: +-----------------------------------------+------------------------+----------------------+
28: | GPU  Name                 Persistence-M | Bus-Id          Disp.A | Volatile Uncorr. ECC |
29: | Fan  Temp   Perf          Pwr:Usage/Cap |           Memory-Usage | GPU-Util  Compute M. |
30: |                                         |                        |               MIG M. |
31: |=========================================+========================+======================|
32: |   0  NVIDIA GeForce RTX 5090        Off |   00000000:02:00.0 Off |                  N/A |
33: | 67%   72C    P1            588W /  600W |    7906MiB /  32607MiB |    100%      Default |
34: |                                         |                        |                  N/A |
35: +-----------------------------------------+------------------------+----------------------+
36: |   1  NVIDIA GeForce RTX 5090        Off |   00000000:04:00.0 Off |                  N/A |
37: | 30%   50C    P1            339W /  600W |   22706MiB /  32607MiB |     64%      Default |
38: |                                         |                        |                  N/A |
39: +-----------------------------------------+------------------------+----------------------+
40: 
41: +-----------------------------------------------------------------------------------------+
42: | Processes:                                                                              |
43: |  GPU   GI   CI              PID   Type   Process name                        GPU Memory |
44: |        ID   ID                                                               Usage      |
45: |=========================================================================================|
46: |    0   N/A  N/A            1698      G   /usr/lib/xorg/Xorg                        4MiB |
47: |    0   N/A  N/A         1983599      C   ...ynecheng191/env/WC/bin/python       3706MiB |
48: |    0   N/A  N/A         2276269      C   ...ynecheng191/env/WC/bin/python       2406MiB |
49: |    0   N/A  N/A         2288064      C   ...ynecheng191/env/WC/bin/python       1748MiB |
50: |    1   N/A  N/A            1698      G   /usr/lib/xorg/Xorg                        4MiB |
51: |    1   N/A  N/A         2304126      C   ...envs/unitraj_cu128/bin/python      22676MiB |
52: +-----------------------------------------------------------------------------------------+
53: 2026-12-13T11:54:20+08:00
54:  11:54:20 up 86 days, 18:56, 23 users,  load average: 6.15, 7.25, 7.45
55:                total        used        free      shared  buff/cache   available
56: Mem:     134408056832 29529903104  2526572544   364638208 102351581184 103232217088
57: Swap:              0           0           0
58: Filesystem         1B-blocks          Used     Available Use% Mounted on
59: /dev/sdb1      7937302376448 5995016077312 1862253903872  77% /home
60: CL1044_HOME_FREE_BYTES 1862253903872 ESTIMATE_BYTES 1725017600
61: CL1075_DRY_FEATURE_MODULE /home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015/policy31/features_v1.py expected c3ddc603dcdf54f1e73695b4a4056bbdbffebcec1ffee9166ffe9fe5a7aba9e3 observed c3ddc603dcdf54f1e73695b4a4056bbdbffebcec1ffee9166ffe9fe5a7aba9e3
62: CL1075_DRY_FEATURE_COLUMNS x_oi.npy expected 111 observed 111
63: CL1075_DRY_FEATURE_COLUMNS x_o.npy expected 43 observed 43
64: CL1075_DRY_LOADED policy31.variants_v12.core expected 7f4c7e0bcba4961109a8f559de6557499754ac41ce0e1112a12c9c315b51c38b observed 7f4c7e0bcba4961109a8f559de6557499754ac41ce0e1112a12c9c315b51c38b
65: CL1075_DRY_LOADED policy31.cl1012_r1.labels_r4 expected e0e2a60345a9d0ffc332d466ad117d8cf0039a1b48fd0ede6e87aae633add9be observed e0e2a60345a9d0ffc332d466ad117d8cf0039a1b48fd0ede6e87aae633add9be
66: CL1075_DRY_LOADED policy31.cl1012_r1.report_r4 expected 09c340c540cb5c76bd1adc90479bcc00042be2402197f62831739bc09a178b78 observed 09c340c540cb5c76bd1adc90479bcc00042be2402197f62831739bc09a178b78
67: CL1075_DRY_IMPORTS expected numpy and torch importable observed 2.2.6 2.11.0+cu128
68: CL1075_DRY_PATH stat_inference /home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015/inputs/stat_inference.py expected file=True observed True
69: CL1075_DRY_PATH delta_lock /home/thsxw/cl788/wayformer_nuplan_postfit_cl1025/cl1075_b_rehearsal_package_02/DELTA_WF.json expected file=True observed True
70: CL1075_DRY_PATH features/MANIFEST.json /home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/MANIFEST.json expected file=True observed True
71: CL1075_DRY_PATH folds.csv /home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/folds.csv expected file=True observed True
72: CL1075_DRY_PATH actions/P_del_s20261006.csv /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/fits/own_base/actions/P_del_s20261006.csv expected file=True observed True
73: CL1075_DRY_PATH actions/P_del_s20261007.csv /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/fits/own_base/actions/P_del_s20261007.csv expected file=True observed True
74: CL1075_DRY_PATH actions/P_del_s20261008.csv /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/fits/own_base/actions/P_del_s20261008.csv expected file=True observed True
75: CL1075_DRY_PATH actions/G_direct_s20261006.csv /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/fits/own_base/actions/G_direct_s20261006.csv expected file=True observed True
76: CL1075_DRY_PATH actions/G_direct_s20261007.csv /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/fits/own_base/actions/G_direct_s20261007.csv expected file=True observed True
77: CL1075_DRY_PATH actions/G_direct_s20261008.csv /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/fits/own_base/actions/G_direct_s20261008.csv expected file=True observed True
78: CL1075_DRY_PATH selection/P_del_s20261006.json /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/fits/own_base/selection/P_del_s20261006.json expected file=True observed True
79: CL1075_DRY_PATH selection/P_del_s20261007.json /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/fits/own_base/selection/P_del_s20261007.json expected file=True observed True
80: CL1075_DRY_PATH selection/P_del_s20261008.json /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/fits/own_base/selection/P_del_s20261008.json expected file=True observed True
81: CL1075_DRY_PATH selection/G_direct_s20261006.json /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/fits/own_base/selection/G_direct_s20261006.json expected file=True observed True
82: CL1075_DRY_PATH selection/G_direct_s20261007.json /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/fits/own_base/selection/G_direct_s20261007.json expected file=True observed True
83: CL1075_DRY_PATH selection/G_direct_s20261008.json /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/fits/own_base/selection/G_direct_s20261008.json expected file=True observed True
84: CL1075_DRY_BOUND_COUNT actions expected 6 observed 6
85: CL1075_DRY_BOUND_COUNT selection expected 6 observed 6
86: CL1075_DRY_INVENTORY expected 39 observed 39 difference []
87: CL1075_DRY_STAT_MODULE expected loadable observed loaded
88: CL1075_DRY_EVAL_HEADER expected subset ['city_stratum', 'vehicle_day'] observed ['window_id', 'vehicle_day', 'recording_id', 'city_stratum', 'fold', 'N_w', 'L_w', 'replaceable', 'widx', 'ego_speed_t0_mps']
89: CL1075_DRY_FRESH /home/thsxw/cl788/wayformer_nuplan_postfit_cl1025/cl1039_b_synth_cl1075_02 expected absent=True observed True
90: CL1075_DRY_FEATURE_LOAD expected CSV windows 2915 observed 2915
91: CL1075_DRY_ACTION_REBUILD P_del_s20261006.csv expected row count 2915 observed 2915
92: CL1075_DRY_ACTION_REBUILD P_del_s20261007.csv expected row count 2915 observed 2915
93: CL1075_DRY_ACTION_REBUILD P_del_s20261008.csv expected row count 2915 observed 2915
94: CL1075_DRY_ACTION_REBUILD G_direct_s20261006.csv expected row count 2915 observed 2915
95: CL1075_DRY_ACTION_REBUILD G_direct_s20261007.csv expected row count 2915 observed 2915
96: CL1075_DRY_ACTION_REBUILD G_direct_s20261008.csv expected row count 2915 observed 2915
97: CL1075_DRY_PASS no label table opened
98: 
99: CL1075_SYNTHETIC_START
100: Sun Dec 13 11:54:40 2026       
101: +-----------------------------------------------------------------------------------------+
102: | NVIDIA-SMI 610.57.04              KMD Version: 610.57.04     CUDA UMD Version: 13.3     |
103: +-----------------------------------------+------------------------+----------------------+
104: | GPU  Name                 Persistence-M | Bus-Id          Disp.A | Volatile Uncorr. ECC |
105: | Fan  Temp   Perf          Pwr:Usage/Cap |           Memory-Usage | GPU-Util  Compute M. |
106: |                                         |                        |               MIG M. |
107: |=========================================+========================+======================|
108: |   0  NVIDIA GeForce RTX 5090        Off |   00000000:02:00.0 Off |                  N/A |
109: | 67%   72C    P1            591W /  600W |    7906MiB /  32607MiB |    100%      Default |
110: |                                         |                        |                  N/A |
111: +-----------------------------------------+------------------------+----------------------+
112: |   1  NVIDIA GeForce RTX 5090        Off |   00000000:04:00.0 Off |                  N/A |
113: | 30%   53C    P1            208W /  600W |   22706MiB /  32607MiB |      0%      Default |
114: |                                         |                        |                  N/A |
115: +-----------------------------------------+------------------------+----------------------+
116: 
117: +-----------------------------------------------------------------------------------------+
118: | Processes:                                                                              |
119: |  GPU   GI   CI              PID   Type   Process name                        GPU Memory |
120: |        ID   ID                                                               Usage      |
121: |=========================================================================================|
122: |    0   N/A  N/A            1698      G   /usr/lib/xorg/Xorg                        4MiB |
123: |    0   N/A  N/A         1983599      C   ...ynecheng191/env/WC/bin/python       3706MiB |
124: |    0   N/A  N/A         2276269      C   ...ynecheng191/env/WC/bin/python       2406MiB |
125: |    0   N/A  N/A         2288064      C   ...ynecheng191/env/WC/bin/python       1748MiB |
126: |    1   N/A  N/A            1698      G   /usr/lib/xorg/Xorg                        4MiB |
127: |    1   N/A  N/A         2304126      C   ...envs/unitraj_cu128/bin/python      22676MiB |
128: +-----------------------------------------------------------------------------------------+
129: 2026-12-13T11:54:40+08:00
130:  11:54:40 up 86 days, 18:56, 23 users,  load average: 6.82, 7.33, 7.47
131:                total        used        free      shared  buff/cache   available
132: Mem:     134408056832 29526560768  8974516224   362274816 95906979840 103237877760
133: Swap:              0           0           0
134: Filesystem         1B-blocks          Used     Available Use% Mounted on
135: /dev/sdb1      7937302376448 5995016323072 1862253658112  77% /home
136: CL1044_HOME_FREE_BYTES 1862253871104 ESTIMATE_BYTES 1725017600
137: CL1075_DRY_FEATURE_MODULE /home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015/policy31/features_v1.py expected c3ddc603dcdf54f1e73695b4a4056bbdbffebcec1ffee9166ffe9fe5a7aba9e3 observed c3ddc603dcdf54f1e73695b4a4056bbdbffebcec1ffee9166ffe9fe5a7aba9e3
138: CL1075_DRY_FEATURE_COLUMNS x_oi.npy expected 111 observed 111
139: CL1075_DRY_FEATURE_COLUMNS x_o.npy expected 43 observed 43
140: CL1075_DRY_LOADED policy31.variants_v12.core expected 7f4c7e0bcba4961109a8f559de6557499754ac41ce0e1112a12c9c315b51c38b observed 7f4c7e0bcba4961109a8f559de6557499754ac41ce0e1112a12c9c315b51c38b
141: CL1075_DRY_LOADED policy31.cl1012_r1.labels_r4 expected e0e2a60345a9d0ffc332d466ad117d8cf0039a1b48fd0ede6e87aae633add9be observed e0e2a60345a9d0ffc332d466ad117d8cf0039a1b48fd0ede6e87aae633add9be
142: CL1075_DRY_LOADED policy31.cl1012_r1.report_r4 expected 09c340c540cb5c76bd1adc90479bcc00042be2402197f62831739bc09a178b78 observed 09c340c540cb5c76bd1adc90479bcc00042be2402197f62831739bc09a178b78
143: CL1075_DRY_IMPORTS expected numpy and torch importable observed 2.2.6 2.11.0+cu128
144: WF31_ACTUAL_FIT_TABLE_OPEN 
145: CL1039_HOST_SYNTHETIC_CONFIG /home/thsxw/cl788/wayformer_nuplan_postfit_cl1025/cl1039_b_synth_cl1075_02/config.json 60a0b48c49136a7363f6dd8b8db19d7a4571501e71f2bb2cfb0523de2b391423
146: WF31_ACTUAL_FIT_TABLE_OPEN 
147: CL1044_STAGE_SECONDS {"F1_wall_including_startup": 0.1377694383263588, "comparator": 1.0320916771888733e-05, "feature_verify": 1.1727349441498518, "label_open_validate": 0.4206791613250971, "rebuild_six_actions": 2.7450716737657785, "reporter": 0.5091334627941251}
148: CL1044_LOADED_MODULE_SHA256 {"policy31.cl1012_r1.labels_r4": "e0e2a60345a9d0ffc332d466ad117d8cf0039a1b48fd0ede6e87aae633add9be", "policy31.cl1012_r1.report_r4": "09c340c540cb5c76bd1adc90479bcc00042be2402197f62831739bc09a178b78", "policy31.variants_v12.core": "7f4c7e0bcba4961109a8f559de6557499754ac41ce0e1112a12c9c315b51c38b"}

======== FILE T5\cl131_post_seed2_tools\phase_b\ssh_log\7275_10.4.42.241\stderr.txt | sha256 87fee643b4152f2d9217c61b247785335326ab0d24f25e114b360fdc31b945f3 | lines 1-5 of 5 | raw output of the rehearsal (stderr) ========
1: [d2_dayseries] 2026-12-13T11:54:50+0800 features verified: 2915 windows, 40 days
2: [d2_dayseries] 2026-12-13T11:54:53+0800 label table opened (synthetic=True)
3: [d2_dayseries] 2026-12-13T11:54:54+0800 reporter done
4: [d2_dayseries] 2026-12-13T11:54:54+0800 done rc=0
5: [d2_f1] done rc=0

