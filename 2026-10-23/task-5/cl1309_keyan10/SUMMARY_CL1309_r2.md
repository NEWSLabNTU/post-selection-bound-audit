# CL1309 · 主线实收与 241 维护交接 [C001]
Tier 3 - Unverified premises could invalidate a one-time decision. Preserve the record and withhold new execution.
Action: none

科研（10） · 2026-12-16 15:27 台北 · T5 / cl635_skills_release_active · v6 · research-core 与 research-analysis · 原端回执与执行准备 [C002][C003][C001]


**本轮没有新增正式论文读数。** 科学口径保持 CL1308。Wayformer WOMD 仍最接近下一组正式数字，取决于训练私封、科学冻结生效、制表、顺序对照、分母与正式读取。DenseTNT 尚有生产和后续转运、验收、切源等分项。MTR 的训练身份核验与评估端 06 同精度诊断各自推进。[C001][C004][C005][C006][C007]

## MTR 原号及替代

**a01 永久锁停。** #9518 为提交成功。14:36:12.128556 已预记，0.494470 秒后记 HOLD，#9519 行政收货失败，#9520 核无 EXIT、CLOSED，PARENT 为空。此前静态复核漏查 CL829 整体迁移，13 件包也未覆盖外层收货脚本。原 issue.sh 第 39–41 行会在返回后向二进制流写文本，解释空回执。它不解释更早的 HOLD。若当时保留 #5520 所记的旧目录链接，原 launch_cpu.py 第 131 行最晚在第 308 项便拒绝。确切停因、实际读取次数与退出码未证，不按零次处理。[C008][C009][C010][C011][C012][C013][C014][C015][C016][C017][C018][C019][C020][C021][C022][C023][C024][C025]

**负责人直接批准替代一次。** OWNER_MT_A02_CL1309 第 1 行对应 REQUEST_MT_RECOVERY_CL1309_r2 第 14–20 行。a02 用独占新根，允许同一批训练输入再核一次。后续只改绑未执行阶段。原令与替代原文、回执均入绑定。实核 407 项逻辑承诺不变，307 项原位，100 个身份文件仅采用 CL829 已登记物理前缀。有效版本是 cl1309_mt_a02_bound，整链 22 项与包内 14 项相符，核对父子收货、阶段退出及实际内嵌字节。签发以 BOUND_MT_CL1308_A02.md 与相邻有效回执为据。#9523 的实际放置脚本与审定的 171,597 字节一致，已验 267 项运行依赖及无输入隔离探针，个人配额未知。[C001][C026][C027][C028][C007][C029][C030][C031][C032][C033][C034][C035][C036][C037][C038][C039][C040][C041][C042][C043][C044][C045][C046][C047][C048][C049][C050]

**a02 已完成的步骤。** 原端 #9524 于台北 14:54:07 返回父进程，#9525 核到 14:54:08 完成 407 项元数据检查后写入 START。#9527、#9528、#9529 确认同号进程继续读取。磁盘计数只用于选择查收时机。原收货入口 collect.sh 第 45–86 行绑定初始目录、签发、父子、终态、计数及先后次序。本机另核原端命令与输出字节。**台北 15:23:56 收货成功。** #9536 见四份行政记录齐备。#9537 确认工作进程 0、绑定成功，父进程 15:23:38 正常退出，收货退出码 0，无 HOLD。从预记至父端结束约 29 分 30 秒。原域核对 407 项、100 根、48,379 场景、486,484 正式成员、另 507 条排除，自车名单 36,854 条，尚未施加训练配对资格过滤。未取得误差或分数，不代表三颗训练预测和制表已完成。[C051][C052][C053][C054][C055][C056][C057][C058] [C028][C026][C023][C059][C037][C038][C060][C061][C062][C063][C064][C065][C066][C067][C068][C069][C070][C071][C072][C073][C074][C075][C076][C077][C078][C079][C080][C081][C082][C083][C084][C085][C086][C087][C088][C089][C090][C091]

**预测与配对。** calibration.py 第 35–45 行对历史与掩码直接取自车。GPU0 实际可用并核过 HP07、已排 WF-O 优先级后才预记历史与预测。维持 64 查询、原始首大、全 64 加权、实际 NMS 六路，预测闭合才可单独配对。旧账表 07、08 的路径是 139 副本，241 原回执 ssh241_08_s0708_files 第 14–19 行给出两份同摘要的原权重及张量侧件位置。后续只在 241 实核，不跨机。[C001][C026][C028][C092][C007][C093][C094][C095][C019][C020][C096][C097][C098][C099][C100][C101][C043]

**下游技术复核。** 原六件、描述符补丁八件及新增 mtr/current_snapshot.py 分别通过本机独审。若仅有预记的总摘要，无法还原逐件身份。新提供方法按原白名单核当前 407 件七字段元数据，原逻辑路径排序、同一登记映射及指纹完全一致才投影 100 个 H5 的五字段身份。不从原文件重取身份内容。重启后设备号等变化也会在预记前停住，不能用缓存替代。实际 Site 还须优先绑定这个方法、实际隔离进程与单向管道、租约、张量及构建证据。调度方等有卡位再进入，避免排队反复取元数据。父端负责保留预记前故障，未做现场取证，不授予额外访问。[C001][C026][C028][C098][C099][C102][C103][C104][C105][C106][C107][C108][C109][C110][C111][C112][C113][C114][C115][C116][C117][C118][C119][C032][C033][C034]

## 241 维护与接续

**本次由实验室重启。** 依 OWNER_241_CL1309.txt 第 7 行先收 a02。[C120][C028][C089] 接续须保留原盘、同机同卡与驱动构建。[C121][C122][C123]#9538 于 15:23:59 核对五件入口、进程及连续提交标记。GPU0 的 06 单行任务最后正式进度 2,950 窗、1,643,880 动作，占 3,150,786 的 52.17%。提交记录文件名从 0000 到 2966 连续共 2,967 个，只证明当时名称连续。[C124][C125][C126][C127]

**维护前复查。** #9539 先数暂存片后数提交，运行中两次取样差一件。#9540 在 15:26:36 改为先取三组名称，再核对应文件，末尾重数。连续提交 2,976、非空结果片 2,976、连续诊断 2,976，三组各自标识唯一且全能在暂存区匹配，首尾计数相符，运行五件与 #9452 相同。只核元数据，未读片内预测，未做实际重启演练。正式验收取恢复后逐片核验及终态。[C128][C129][C130][C131][C132][C133][C134][C135][C136][C137][C138]

SUPERSEDED-OK recheck241.sh 只记录 #9539 先数暂存片的次序，采用 recheck241_r2.sh 与 #9540 看维护前状态。[C131][C134][C137][C138]

实验室实际重启和开机后接续未获确认。 科研侧保持原跑，不停进程、不执行机器重启、不新排卡。[C120][C124][C088][C089][C090][C091][C125][C126][C127]

**重启后可以从已提交窗续算。** CL1286 原批准明确要求中断后续跑。原 #9452 的五件与提交入口相符。run86.sh 第 6–9、43–54、65–76 行只在父进程存活且子段收到指定信号时自动循环。整机重启会结束该会话。每次会重做首窗小批一致性检查，这不写入已提交窗。恢复前核原任务已退出、没有重复进程或成功终态、旧退出记录和日志、原环境与锁。原启动脚本 activate86.sh 第 10–21、636 行要求目录不存在且新建日志，不重发。若关机留下 EXIT.txt，原运行脚本会拒绝，保留原件和日志，先按实际中断证据处理，不能将异常改记成功。[C121][C139][C140][C122][C123][C141][C142][C143][C144][C128][C129][C130][C145][C146]

**进度与验收分开。** produce86.py 第 235–300 行只对无提交记录的窗做整窗前向，已提交的窗核片、原输入身份、动作和诊断。中断在已提交但未挂接成品之间时，用原暂存片挂接。损坏、不一致或原因未知先停。正常恢复主要成本为停机时间、原输入与已提交片核回、当时未提交窗重算及剩余工作。验收要求完整的 C 回读及零退出。a02 没有窗级恢复，不重发。[C026][C121][C139][C122][C123][C128][C125][C126][C127]

## Wayformer WOMD

**三颗私封仍在原跑。** 142 GPU0 MIG 于 12:27:47 一次启动。15:26:55 原收货 #3139 仍见外层及进程 989278，显存 27,212 MiB，已超过历史 1.39 卡时推算。没有可靠的逐颗或逐根进度可重估。继续用原端收货，核原始退出、公开及行政凭据、原三颗与分母，失败锁号。成功后立即同送 WOMD_WF_SIGN_CL1308 第 10–20 行两项，甲为科学全文、原私有登记和时间戳，乙为甲生效后的原域 CPU 制表。已审科学文本、制表和父端，未开封或读取评估集。[C001][C004][C005][C147][C148][C149][C150][C151][C152][C153][C154][C155][C156][C157][C158][C006][C159][C160][C161][C162][C163][C164][C165]


## AutoBot HP07 与 Wayformer WF-O

**逐件对账已接通到候选代码，未激活。** 原持有人 adapter.py 第 65–116、178–295 行与 PC 的 hp/pc_link_r2.py 按预记摘要 P、入场摘要 A、另记 P→A 的次序交接。15 项 H 共 24,104 成员，三颗 CPU 通过后另核三份权重。逐件扣次、核验、关闭分别核对。以 pending.pc 整件摘要对账，拒绝认证非布尔真或复开状态不明。最初 PC 适配已撤下，修订差异独审通过。原 FD r2 不变。尚须真实原端计次和首开时点、独立组合回执、拒绝与退出、持久签收及 PC 对账。行政分工的证据强度不变。[C001][C005][C166][C167][C168][C169][C170][C171][C172][C173][C174][C175][C176][C177][C178][C179][C180][C181]

**241 GPU0 接序。** 241 恢复后，MTR 06 完成原验收并实际释放后优先 HP07。过站时核现场余量、排他与原域隔离，H 三颗同一生命期核过才可前向。O、U 各 9,446,433 行，重选最多另 36,729 行。H→O、O→U、H→U 分列，仅界定两种收益点值偏移。中速约 30.38–30.48 卡时，慢速约 56.88，另计 CPU 和收货。WF-O 原号沿用每颗清洁解释器和独立回读，可用不延误 HP07 的空隙，三颗 445,404 动作约 0.182 卡时加读写和回读。MT 训练预测排在上述已安排工作之后，不抢卡。[C001][C004][C166][C167][C182][C183][C184][C185][C186][C187][C188][C189]

SUPERSEDED-OK hpv9.txt 仅记录初版退回事项，生效的本机修订复核见 hpv9b.txt，须与最新候选摘要同看。[C175][C177][C173]

## 118 空间与 lab Drive

**建议当前先 B2。** 14:43 两盘可用 48.159、62.276 GB，按 4,096 B 块、两盘合计 45 GB 留量及原规划，三颗合余 5.518 GB。13:49 同算法还差 15.780 GB。默认 B1 三颗先行时，按原整窗算法的目标值估第二盘余 19.239 GB，尚未计取整与峰值，低于 B2 每颗启动前的 20 GB。实际放卡后核有效容量、整窗摆放、索引、临时峰值及 inode。若条件相近且独立就绪，先办 B2 私域生产和独算，收货后重测，再优先 B1 三颗同批，必要时分 06/07 与 08。分批后 08 单独仍需两盘合约 65.356 GB，含原留量，不重扣既有写入。只用 r2 两个 package 和公用 parameters_r2，双卡 B1 加串行 B2 理想约 14.39 小时，再计读写核验。[C001][C184][C185][C004][C190][C191][C192][C193][C194][C195][C196][C197][C198][C199][C200][C201][C189][C202][C203]

**可以将我方暂不用且获准转存的文件放到 lab Drive。** 现有挂载只证共享可用量，未证个人额度和目标目录隔离。旧证最有价值的是第二盘 native_v1.tar，约 2.661 GB，12/3 在网盘完整回读。当前可恢复性、释放资格和实际块数均未复验。解包目录仍要用，先前 36 件已经处理，均不计入可释放量。按 CL815 第 20–28、36、41 行，大文件 20 GB 顺序写入加完整读回约 6.0–6.3 分钟，另计校验与争用。若实缺空间，原端只列本组可归档闲置文件，排除在跑、冻结依赖及受限私件。确认归属、用途、位置和权限后先复制，核两端长度、SHA 及恢复能力，取得对应清理许可才释放本机并复测。本轮没有传送、迁移或删除实验文件。[C001][C190][C191][C192][C204][C200][C189][C202][C203]

## 正文双基线

**K31 已接同次汇总，尚未正式读数。** k31/r2/main_candidate_CL1309.py 第 23–24、329–340、354–359 行将汇总模块绑定入代码清单，预记前取得接收函数，原次配对与独算后制表，并在成功返回前确认接收。paper1309.py 第 56–108 行保留逐颗和合格合并组，按 ADE 减少为正列 B、W3、W4、N6 相对 S0、W2、W1、S 相对 S0 和 B−W3。W1＝W4＋W2。F0-29 为主，沿用原配对重抽，不相加区间端点。缺训练来源时只留空受影响组的 W3 与 B−W3。两模型各八种过门组合构造核算通过，未增加两份 JSON 的披露。正式运行还须把原域 runtime.paper_summary 绑定至同进程 PaperSummary，随最终实际程序复核。DenseTNT 适配补丁未套用，CL1205 和原源保持。[C001][C004][C205][C206][C207][C208][C209][C210][C211][C212][C213][C214][C215][C216][C217]

## 原任务与接卡

台北 12/16 14:43 复核，241 另有下述更新。原命令、现场时间和输出见 YT00–YT14。以下为基于进度的计算结束估计，验收和放卡时间另计。[C001][C005][C200][C218][C219][C220][C201][C221][C222][C223][C188][C224][C225][C226][C227][C228][C229][C189][C202][C203]

| 现场 | 实际进度与接续 |
|---|---|
| 241 | #9526 至 #9538 持续推进。按 #9538 第 15、21 行的近 300 窗及自 SV11 第 19 行以来的累计动作速率，若不停机估 12/17 05:36、08:45 计算结束。后续应计停机与复核，原 06:00 只是检查点。原回读后核三类严格超 1 mm、离散变化、A/W、明细缺口及 32 窗。medium 不补算，07/08 不启动。GPU1 仍报错。[C230][C231][C232][C233][C120][C125][C001][C004][C146][C188][C224][C225][C226][C189][C203] |
| 118 | 原子集 96＋48＋0，共 144/288，四路近四、八片估 12/17 13:00–13:03。288 片、三总检、两路退出及实际放卡后接续。[C004][C200][C201][C189][C203] |
| 142 | GPU1 的 MTR nuPlan 07 第 10 轮 batch 9,003，按最近四轮与一轮估 12/20 06:25–17:08。保持原跑。Wayformer nuPlan 两机沿用上轮边界。[C004][C218][C221][C189][C203] |
| 243 | NDPNet 原 N1 为 48、4、0 片，N2 仅 06 为 19/48。最新两片 N1 s03、N2 s18 全长最大约 0.02290、0.07209 mm，N2 已累计 2,194 窗、1,243,934 动作。新片无新增首选变化或超 0.1 mm，原 s17 反例仍在，V 不变。按近一、二片估 N1 至 12/19 晚、N2 至 12/17 下午。[C004][C227][C228][C229][C189][C202] |
| 139、133 | 139 当时未见计算进程，133 为三个 CarlaUE4。均无新调度。[C219][C220][C222][C223] |

## 现在需要负责人决定的事项

本轮没有新的科研裁定。a02 无卡段已收，依原话可由实验室正常重启 241。待维护结束复核原环境、上次退出与断点，再接续原 06。WF-T 三颗原收货确认后再一并送科学冻结与训练制表，两个分项单独决定。已批的生产条件不重报。[C120][C001][C028][C089][C125][C121][C139][C006][C159]

## 原件定位

代号对应下列本机原件，行号从 1 起。表内脚本名为同目录候选，授权范围与实际执行分别列示。

YA00 [C001]　H91 [C002]　H92 [C003]　YA01 [C004]　XE00 [C005]　XW43 [C006]　XM23 [C007]　YM06 [C008]　YM23 [C009]　YM26 [C010]　YM27 [C011]　YS20 [C012]　YS22 [C013]　YS23 [C014]　YS25 [C015]　YS26 [C016]　YS27 [C017]　YS29 [C018]　YV04 [C019]　YV06 [C020]　YV08 [C021]　YV09 [C022]　YM30 [C023]　YM31 [C024]　YM33 [C025]　YA07 [C026]　YA08 [C027]　YA09 [C028]　XM24 [C029]　YB00 [C030]　YB01 [C031]　YB02 [C032]　YB03 [C033]　YB04 [C034]　YB05 [C035]　YB06 [C036]　YB07 [C037]　YB08 [C038]　YB09 [C039]　YB11 [C040]　YB12 [C041]　YB13 [C042]　YB14 [C043]　YB15 [C044]　YB16 [C045]　YV12 [C046]　YV13 [C047]　YJ00 [C048]　YJ01 [C049]　YJ02 [C050]　YF06 [C051]　YF07 [C052]　YF08 [C053]　YF09 [C054]　YF10 [C055]　YJ18 [C056]　YJ19 [C057]　YJ20 [C058]　YM32 [C059]　YB18 [C060]　YB19 [C061]　YB20 [C062]　YB21 [C063]　YB22 [C064]　YB23 [C065]　YB24 [C066]　YB25 [C067]　YB26 [C068]　YB27 [C069]　YB28 [C070]　YB29 [C071]　YJ03 [C072]　YJ04 [C073]　YJ05 [C074]　YJ06 [C075]　YJ07 [C076]　YJ08 [C077]　YJ09 [C078]　YJ10 [C079]　YJ11 [C080]　YJ12 [C081]　YJ13 [C082]　YJ14 [C083]　YJ15 [C084]　YJ16 [C085]　YJ17 [C086]　YU09 [C087]　YU19 [C088]　YF00 [C089]　YF01 [C090]　YF02 [C091]　XM00 [C092]　YM09 [C093]　YM10 [C094]　YM34 [C095]　YG00 [C096]　YG01 [C097]　YG02 [C098]　YG03 [C099]　YG06 [C100]　YG07 [C101]　YG08 [C102]　YG09 [C103]　YG10 [C104]　YG11 [C105]　YG12 [C106]　YG13 [C107]　YG14 [C108]　YG15 [C109]　YG16 [C110]　YV14 [C111]　YV16 [C112]　YV17 [C113]　YV18 [C114]　YV19 [C115]　YV20 [C116]　YV21 [C117]　YV22 [C118]　YV23 [C119]　YU10 [C120]　YU04 [C121]　YU07 [C122]　YU08 [C123]　YU11 [C124]　YF03 [C125]　YF04 [C126]　YF05 [C127]　YU16 [C128]　YU17 [C129]　YU18 [C130]　YU21 [C131]　YU22 [C132]　YU23 [C133]　YU24 [C134]　YU25 [C135]　YU26 [C136]　YU27 [C137]　YU28 [C138]　YU05 [C139]　YU06 [C140]　YU12 [C141]　YU13 [C142]　YU14 [C143]　YU15 [C144]　YU20 [C145]　SV11 [C146]　YW00 [C147]　YW01 [C148]　YW02 [C149]　YW03 [C150]　YW04 [C151]　YW05 [C152]　YW06 [C153]　YW07 [C154]　YW08 [C155]　YW09 [C156]　YW10 [C157]　YW11 [C158]　XW44 [C159]　XV00 [C160]　XV01 [C161]　XV03 [C162]　XV04 [C163]　XV15 [C164]　XV16 [C165]　YH04 [C166]　YH05 [C167]　YH06 [C168]　YH00 [C169]　YH01 [C170]　YH11 [C171]　YH12 [C172]　YH13 [C173]　YH14 [C174]　YH15 [C175]　YH16 [C176]　YH17 [C177]　YH18 [C178]　ZA88 [C179]　ZA89 [C180]　ZA95 [C181]　YH07 [C182]　YH08 [C183]　ZQ00 [C184]　ZM24 [C185]　ZQ43 [C186]　ZQ44 [C187]　YT08 [C188]　YT15 [C189]　YD00 [C190]　YD01 [C191]　YD02 [C192]　YD03 [C193]　YD04 [C194]　YD05 [C195]　XD04 [C196]　XD07 [C197]　XD15 [C198]　XS00 [C199]　YT00 [C200]　YT04 [C201]　YT16 [C202]　YS18 [C203]　YL01 [C204]　XR08 [C205]　XR09 [C206]　XR10 [C207]　XR12 [C208]　YK08 [C209]　YK09 [C210]　YK10 [C211]　YK11 [C212]　YK12 [C213]　YK13 [C214]　YK14 [C215]　YK06 [C216]　XD13 [C217]　YT01 [C218]　YT02 [C219]　YT03 [C220]　YT05 [C221]　YT06 [C222]　YT07 [C223]　YT09 [C224]　YT10 [C225]　YT11 [C226]　YT12 [C227]　YT13 [C228]　YT14 [C229]　YU00 [C230]　YU01 [C231]　YU02 [C232]　YU03 [C233]

```claims
C001 | sha | T5\cl1309_keyan10\OWNER_CL1309.txt | 4ab66b753f2476a93af6e57ccc06f4f745ee8b97bbefb2358943383f0d14b3c6
C002 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C004 | sha | T5\cl1308_keyan10\SUMMARY_CL1308_r3.md | d3e24d8d3564480bc5e8f670b3a455057a766d6f151ea14ccc224a0d97be2353
C005 | sha | T5\cl1308_keyan10\OWNER_CL1308.txt | ae0aa51dd8ac06502a26aa8df6302dc400c6f911c236d065b699e79657aee394
C006 | sha | T5\cl1308_keyan10\WOMD_WF_SIGN_CL1308.md | b42bd1541d4a8e4961a8d2dbe993d9b2c4f0dfe17ea87ca152d6c69044549c0d
C007 | sha | T5\cl1308_keyan10\REQUEST_MTR_T_CL1308.md | 5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a
C008 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\launch_cpu.py | e17c45efe49c66541646eb15b7b8f74a413a5ee2d790b8583b081995c5bc307f
C009 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\issue.sh | 8056ffd9c4fe79e9e4820774754e523e7f75e6320c45845f52edcac451cdc671
C010 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\REPORT_MT_HOLD.md | 68f86d6ab6f32de4e9b3981f8a7a93f4ff1bddd260cb0632d7a680f80d2869ed
C011 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\CLAIMS_REPORT_MT_HOLD.txt | d7e994a63fe887b6263b95373cc5119b52d45bba4e65a909c35edcfc9e930a0b
C012 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9518_10.4.42.241\stdout.txt | 3727e39b0cc41993489de161394c18341f9da1c69186fa18a6e913c3ebf4ec82
C013 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9518_10.4.42.241\meta.json | 78b76b4d5bc86456e210092a3cf9b1008658688238ddd9ecf4fd4d7ee1f6e4be
C014 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9519_10.4.42.241\stdout.txt | f146eb9989576f49076492fa2c11c7685b9f159ddf036a725d4c29758fefbb70
C015 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9519_10.4.42.241\meta.json | 66e53774623c6da3348e56cc25667f21f0e4adb726998af8540cdda2fe137165
C016 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9519_10.4.42.241\stderr.txt | c3ffa0e28371fcec20e2dc1adcbc89b24171863d9e5e866b243fc1da4e1fbec0
C017 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9520_10.4.42.241\stdout.txt | b75feb88a04c0867ee63f8c2dae95ed29d3bd1eebefa13e240f5e0f89a079975
C018 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9520_10.4.42.241\meta.json | dfd6d1994d2e108a6bf8407b101f946ebc5518e814ab978d921535ed5cc11fec
C019 | sha | T5\cl1309_mt_independent_review\REVIEW_MT_CL1308_CPU.md | cc5b799f39f2c17a84956be96eb0bb125ff37018cabbbc4bd6e97741e1a9a840
C020 | sha | T5\cl1309_mt_independent_review\CLAIMS_REVIEW_MT_CL1308_CPU_2.txt | 6cb9f9480e6c314ab5c0ce6f0d1fcfcae065722a41046f7b78874f0d956247f0
C021 | sha | T5\cl1309_mt_independent_review\POSTMORTEM_MT_CL1308_A01.md | fc01c3d08dbd7c027501f1c93bc909fba2b4bfc093db6a739e37c557d5a56ead
C022 | sha | T5\cl1309_mt_independent_review\CLAIMS_POSTMORTEM_MT_CL1308_A01.txt | 943298c307254a0f48f6c68a308953881be900326152fcd665d5760e87cc91c3
C023 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\MIGRATION_COMPLETION_SUMMARY.json | 9048bf53b03a410478f4195ed33c0d938061f1db428bc190f316e10999b96326
C024 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\completion_readback\COMPLETION_READBACK.json | 1eca843df879848b7a6603bbf123865b1d54896b471bbeb08623eda2ef349d7d
C025 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5520_10.4.42.241\stdout.txt | 356c6d316795d529d27a29fab96d833e64b21e56bb95292ea327b29cfab4c4b4
C026 | sha | T5\cl1309_keyan10\REQUEST_MT_RECOVERY_CL1309_r2.md | b3dc6f1052f93c67a136fe84ff031002f55fb049821f336581f79d752254e3d7
C027 | sha | T5\cl1309_keyan10\CLAIMS_REQUEST_MT_RECOVERY_CL1309_r2.txt | 23542887e7561970ad1a388a9e126511125db7d520ce424cfa1e16a6c52bc4b0
C028 | sha | T5\cl1309_keyan10\OWNER_MT_A02_CL1309.txt | 0fe9408e64ff68268d8d6cb8ed45b0302308924be71086bda0186245a138486b
C029 | sha | T5\cl1308_keyan10\CLAIMS_REQUEST_MTR_T_CL1308.txt | e6fc84f8483c88e990fd0a2747934c2b91a28573b135f67cd92a43c2b81b2afd
C030 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\CHAIN.tsv | 1e1e674efbe71329e35135e08e64f2f79c14a1cbf28176683e696491f3431748
C031 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\PACKAGE.tsv | 28a68fd2cfcbf6855a1fee674bbb5073cf59235edc0b2c0fd13d1ad5e892ce86
C032 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\metadata_only.py | 88fb6714f1d4d21a8631a3830e5588bd1e52dfce378e43f9bef8db1a9c09ac14
C033 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\launch_cpu.py | 2f9fa1230f38d0bd867e560b44a8e29055df14809ce94afe691814511edd806e
C034 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\cpu_origin.py | 415711a75133c7e0a9309f76fe1c0c49501fb25e1a824bdb5cbcc7c887f99bf8
C035 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\call_chain.py | e4ce9853f9f5da602a316ad7cc7abfb59643681a28b52fd7b0b7ad91baf3c20a
C036 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\stage.template | 6264f861af73ea2e25c5d79f12f0569d9bf2e4d17c63037ce160dda3c80c4da8
C037 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\issue.sh | 2ad2f5c32fd6de4ee8550ef54a082dd6b623232a1473c6004dee4cfe40eaf368
C038 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\collect.sh | 75916483b042a16c77c0b95718602dcf3a7ec7997e52f0b4647228dd347fa4ea
C039 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\PHYSICAL_SCOPE.json | 7039cdc8a1ddb96fc30a9e2b302a56e09506276ae4946890a931aaad6f76a358
C040 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\REVIEW_BOUND_A02_r2.md | 0a1cad9e48ffdd83603b6d73349081cf9a13acaac54cc4f09010997b938f9b04
C041 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\CLAIMS_REVIEW_BOUND_A02_r2.txt | 1dff7dface2dd92b1d0a3420fbace8c5eb214be5bd9fa90b0e6f08e7589c0f62
C042 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\stage.sh | 6d2a38177ee43770f870396d587f870c8530a673d7a9762f282faa59f3c3b341
C043 | sha | T5\cl1309_keyan10\work\verify_bound.py | 7fbb358867f05629d59fc886efbedf7f6ee83ef97fccef25bba0403deb05ed68
C044 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\PLACE02.md | 87889cbd7515caf1299482db2cce1e60ef2f86f164c3472b2ca61118b982fa3e
C045 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\CLAIMS_PLACE02.txt | 8687f401d042993331fd1ab45b9096d7f3cbd39a6a8bef99c70c4b66cfea15a5
C046 | sha | T5\cl1309_mt_independent_review\BOUND_MT_CL1308_A02.md | a4bd87cf66b635b59a7e26939776cae5b84b7c5888a539a3ac04d5a50f884d72
C047 | sha | T5\cl1309_mt_independent_review\CLAIMS_BOUND_MT_CL1308_A02.txt | 0046c5ed331212b45d5d5dd6e20f3c724e4c0f2a8876c3db7dbe312b3edb064a
C048 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9523_10.4.42.241\stdout.txt | bdbcdf02dd488ca2606447f33d3a6d673c2b79216a1b8611d2f16464d5079954
C049 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9523_10.4.42.241\request.txt | f811a3ab736884589a323418b035a58cbeaca622a9ec7de4b4f48198001b35ef
C050 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9523_10.4.42.241\meta.json | 92f0ce9e5177996926a5a90e99d137ac9e1dd43ec13eb6f2c2333ca34b57d096
C051 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9536_10.4.42.241\stdout.txt | 32f224c1094a0e03a77bb27da15c53c69dbb344024a1bd129c9bc401e913bb61
C052 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9536_10.4.42.241\request.txt | f29f2a438994cdc7f18e55ded89b6dfc0bd10184e97a0295aeead47f0595c65b
C053 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9536_10.4.42.241\meta.json | 18189349c9d1305db5e4c250e45bc9bf64a1359460ac2d212e177331f2e80fe2
C054 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\REPORT_MT_A02_CLOSED.md | b4a277056f903b863abeefd70944d1cb41376e1316383743b65c3cb7ad950e2e
C055 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\CLAIMS_REPORT_MT_A02_CLOSED.txt | cd2e049f2dcc5acb3d64d244a7db2b997887bb250b50ad198b7b9205ec3f18a4
C056 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9530_10.4.42.241\stdout.txt | d175ddb303dd93b7e6a8a064ca3fbf114f19d3a77f21a54f8905c6c22aa32bce
C057 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9530_10.4.42.241\request.txt | f29f2a438994cdc7f18e55ded89b6dfc0bd10184e97a0295aeead47f0595c65b
C058 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9530_10.4.42.241\meta.json | 12efe1147eeb823d3664946b1eb7fdf15da10818f0becf27699c510a36a173c2
C059 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\HANDOFF_CL829_WOMD_241_20261206.md | 3fc2fe3dce88982f313615f4472dd8eb7f39a9b2542788175d711d6e25cc8ae4
C060 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\SEND02.md | 819a44ba2a6d4bf244d3b01c2108618532d65569b6db5c2b6a9d2008f8a152d3
C061 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\CLAIMS_SEND02.txt | 605557dbd13370048d9dc111723cace3ed0184cdde944cfc31fa5cd7083e7faa
C062 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\send02.sh | 1b3d45a9f18c54ac6870993ce184f458fe1e6152d43f069ce76123f6f4866160
C063 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\STATUS02.md | 0d9fb91fa30e1ff5d7030f0f3ac76a2d6e329631e1ef0ea70127c3cc752a647d
C064 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\CLAIMS_STATUS02.txt | 2cccc7c99eaf55f94b8f777fdd6ea13c935d6b5d0390f2e1259637a1117ecc4d
C065 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\status02.sh | 35d5d31dc66d8b7a3df0bfb1e7b395083ab74f67ea32bc30edb5c52c0462e3e7
C066 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\RECEIVE02.md | f15515a1b95734874048b87766a85b44f7fc8a2bda3f01091cd3f9d0913bfbc0
C067 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\CLAIMS_RECEIVE02.txt | 507bd0cb954ce39ff85bbbf85794b001b99f7d415741529f2065f0ab4963f28c
C068 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\receive02.sh | 8cc26f73475440850ece4c09c99ac627d813d44beafa67ca7702a5dbbb81598c
C069 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\STARTED_A02.md | 4069e89bdddaee77c0cb2d86108fdac033ce9dc122a1cbaba453837a68b6d8bf
C070 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\CLAIMS_STARTED_A02.txt | 7694640810ffb6918fd2c36b79bb45c7ed2f402b1f8e9225d2d7bbd03b2bd9f0
C071 | sha | T5\cl1309_keyan10\work\msg_mt9h.json | 7d45f16f7edadfb871cf10e250aafa39a2a457cbb514358fda46e3badebd5ec0
C072 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9524_10.4.42.241\stdout.txt | eafccd279c3db90062eaece12faeda0a57aac9a5a550b21d8d1b3e0e9fbf0fd3
C073 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9524_10.4.42.241\request.txt | c89755210c070dbea3ef06b5ab7c2c2082d44e51f385f4bc49e2432662b56ae8
C074 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9524_10.4.42.241\meta.json | ae032af62af8ab829c573d5d1d664f47ac21e8e304c7ffa8103074f3bd5207c2
C075 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9525_10.4.42.241\stdout.txt | 68871e32df252eecaa26ca6227d20f3ba7d671bb6675753d620c04e02971125f
C076 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9525_10.4.42.241\request.txt | f29f2a438994cdc7f18e55ded89b6dfc0bd10184e97a0295aeead47f0595c65b
C077 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9525_10.4.42.241\meta.json | f85df3cd0f26c45248dbb3edc1f070e2f3717cb67dab3a3c1374b3da94e673d6
C078 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9527_10.4.42.241\stdout.txt | 58ed7dc0555cd05d8a95598cd81a13598c6daa0afb79c42f4fa577021c054cf7
C079 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9527_10.4.42.241\request.txt | f29f2a438994cdc7f18e55ded89b6dfc0bd10184e97a0295aeead47f0595c65b
C080 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9527_10.4.42.241\meta.json | fae0779370ac35f7556d3d69236b0843bcb3c16ea364e88dd2da178c9b7d02e5
C081 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9528_10.4.42.241\stdout.txt | 5fc9366180fc7c4504e1891334c4fb85285c3ef4fa482909652487f067c1face
C082 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9528_10.4.42.241\request.txt | f29f2a438994cdc7f18e55ded89b6dfc0bd10184e97a0295aeead47f0595c65b
C083 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9528_10.4.42.241\meta.json | e88c2820d764295a69702bb5cb13cc0ffcb90db1c12bd6b0956272220a305cf3
C084 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9529_10.4.42.241\stdout.txt | a98443f52e6b4ab9bdbd46866fbd5efb67e46c220e0304dd903697de7fb35609
C085 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9529_10.4.42.241\request.txt | f29f2a438994cdc7f18e55ded89b6dfc0bd10184e97a0295aeead47f0595c65b
C086 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9529_10.4.42.241\meta.json | 48d1c71097b1a39e009700150496ba4c98cb6e35513762ffe11b47548132b16d
C087 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a02_bound\code\origin241.py | 05a63fe7343fee59f023715b4e1430cbdbe59b90962423b5094405ac94dcc3f4
C088 | sha | T5\cl1309_keyan10\work\admin241.py | 0c3f14521d9f6ff44dfcec601ea1787b24111be99ed5330fd3859c03bf41d725
C089 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9537_10.4.42.241\stdout.txt | 266e7e1e717b53d55495cadea622b4ca47aa81d9b04e095a05c94bb6165714f7
C090 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9537_10.4.42.241\request.txt | 71677bb1c963429a144062263c20c458bc066be986bd1006d1110c8728bdaedf
C091 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9537_10.4.42.241\meta.json | 0ef7fa68521bd3e8b59e816c22522ff7a1d1764981aac85df435bb66724fa61a
C092 | sha | T5\cl1308_keyan10\mtr\BINDINGS.tsv | 9bcc1d57cc7d5b704651687eb2eae8ba33bf601d972384db406d50621ed57600
C093 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\calibration.py | c37496f5ef0a4447ca7594c9c1c50a9dd0ef2c002f0a8e5f4d454a86a6944efa
C094 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\parent241.py | 972b822c5e7b89650c131ab54c9d582e1c453c36b7aceab76e473d970d912f20
C095 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_08_s0708_files.txt | 939dcc9c80d1ebd78709f2752f7942422eb4ef7271d7cb755cbbe1cff87f7c32
C096 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\downstream\REVIEW_DOWNSTREAM.md | 8fb2bc3d84d7b0a49fde1832d89d938d01149faa2b15161b767486c79f3cc217
C097 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\downstream\CLAIMS_REVIEW_DOWNSTREAM.txt | 2a84d812fe7804d404c0e2e45effcc88954d103c0e8ed98e81878942ee8c4362
C098 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\downstream\controller.py | be5d0c3f9878c9c55d748281787ccade1ee3a8b0951a1a0159f85febf46e4b14
C099 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\downstream\roles.py | 1d371a5b5f71e1ff6b1496632eac6396d55a5ff07992ecfce194b7bbf48caf63
C100 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\downstream\original.py | a0eec973f3a23c61a405271edaccff0d049686a9d6c65122989e8a0b30dbd40c
C101 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\downstream\ORIGINAL241.tsv | 97e8dd6e139f1a577563748c574a43c05e8e16981edfefaf6acd8d834151d585
C102 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\downstream\LOCAL.tsv | dd94ebac541d16f562610dd2392fc2443c0a7ea661a6e7e50ed8db22b3a0fcf5
C103 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_descriptor_local\REVIEW_DESCRIPTOR.md | d04707f3e0869c317bf58cec0171bd7b40730803ae0facf2cefc2892c795c38e
C104 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_descriptor_local\CLAIMS_REVIEW_DESCRIPTOR.txt | 4803e748a5db581f97034b90f627d32bf1e7a063c4253f2f820299cf02576369
C105 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_descriptor_local\descriptor_bridge.py | b1d89eb552dfdaeab727357922aaa38d8478abed8b5362e63f3b77f925416596
C106 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_descriptor_local\DESCRIPTOR.tsv | d43d41b0719a108ae31e8e9537adbbf39a9e3bd0ece5c96faef82d3ebd5b2c7f
C107 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_descriptor_local\DESCRIPTOR.diff | 9be2721a3feedb95abc990fbcc2c6073d2a032feb266eeb53ee7c42f37af5f73
C108 | sha | T5\cl1309_keyan10\mtr\current_snapshot.py | 345bd47d0b1492722e81f4f3d805cf45154b8b1fccee70d6f4a3e87c82a3e63f
C109 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_descriptor_local\controller.py | bc916a23d67c1dfea17048779b1e9e6dcbd850685fdd7d7ac9236fb3df1ad403
C110 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_descriptor_local\roles.py | 80e8ab31fc02acda1f045416fca1cb630e44fbbc3ce043e61cffefd3e01f1741
C111 | sha | T5\cl1309_keyan10\work\msg_rv9g.json | dc840f55e58e10f494f7b830e77c41a8efc21d31ec1d8c579993c10d0ecd5781
C112 | sha | T5\cl1309_mt_independent_review\DOWNSTREAM_MT_CL1308_A02.md | 647bef80a5f4132beba78cc09a95e9e7652e8597fa4b86de685f9436f3f7e0b9
C113 | sha | T5\cl1309_mt_independent_review\CLAIMS_DOWNSTREAM_MT_CL1308_A02.txt | 7bc7fe56386dd3a6b177df31a53056fad10d3683b7abcad431cdd3ce07498856
C114 | sha | T5\cl1309_mt_independent_review\DESCRIPTOR_MT_CL1308_A02.md | d5369813014cca22cc07e8c937fb09f4078ab60ae03f44d2f1e8764fe2821391
C115 | sha | T5\cl1309_mt_independent_review\CLAIMS_DESCRIPTOR_MT_CL1308_A02.txt | 5a2fa3d079502fb9596e972ebbf2d159fa354049b6d7cd16ab4794e8db5a0b00
C116 | sha | T5\cl1309_keyan10\work\msg_rv9h.json | 793da2d09f1fe6d7b9bb04c648e74f99c3a67306a3ea59feee8e3638c2ea85e5
C117 | sha | T5\cl1309_keyan10\work\msg_rv9i.json | f51ab3534a9ace2ecd653eca92041b0292b52c2ffed8aa1b2684fb4f2951b9ea
C118 | sha | T5\cl1309_mt_independent_review\CURRENT_SNAPSHOT_MT_CL1308_A02.md | 98244ae33a4530ec8fd12174ec42a0a55eea72b6b2f2b8bf0e1ab755e9a19430
C119 | sha | T5\cl1309_mt_independent_review\CLAIMS_CURRENT_SNAPSHOT_MT_CL1308_A02.txt | 9c2871f2de01e526a6d108a410a6945287cf88ea0e964ca90bbd3c3b4bbed3dd
C120 | sha | T5\cl1309_keyan10\OWNER_241_CL1309.txt | e837b3e33b685daab7a875d7728cc693fd073a26487e9158df800524b692fb10
C121 | sha | T5\cl1286_mtr06_highest_certificate\OWNER_CL1286.txt | 86f400b2000381f4942bba0cc64ca802dd9f9292e7b84448a3ebac15391e1998
C122 | sha | T5\cl1286_mtr06_highest_certificate\run86.sh | 7222e794e5d9ea642ddaea356ed2df43dd2346417b84bc4677748310f338ae24
C123 | sha | T5\cl1286_mtr06_highest_certificate\produce86.py | 7cc9ef802c41b2ab5bafc7e70d078c66ed8f6d2d6a22fbd11781fc09c75e12e1
C124 | sha | T5\cl1309_keyan10\work\before241.sh | 5b33b532b83fde9796514e687972075474dfb0b36cd8c3042014fff10da411d6
C125 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9538_10.4.42.241\stdout.txt | cb9da3be81ed2de10d2e712f8d689e7ff8f4c33d5d817bd4704a4fbcdee3fe4d
C126 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9538_10.4.42.241\request.txt | b4dd66fb6aacecf5ca215fe1688c6ff66f24ffa7b5d68a356f9976b7206bad97
C127 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9538_10.4.42.241\meta.json | 104c5652cbaaf4d0fdcf2ccfbcdff7f365610b04609e7d8e8570b3ccec367c1a
C128 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9452_10.4.42.241\stdout.txt | da5f537ebf713b81f0f39ff94bb0ba93209ed065d2decfc55db537fef4c65d27
C129 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9452_10.4.42.241\request.txt | 51721b2be090eb0c71e5d03be9260e36989e7eee36ce5d7b24f4632d5ac42c0c
C130 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9452_10.4.42.241\meta.json | 22188065d97e04667646d09795afa9757a2ddc698b59ade1e0e45f25260cf91e
C131 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9539_10.4.42.241\stdout.txt | 31196d5fc5cef27c44e4ac9a6a82947ba838519bd02ff2e18874893d7e51d0d9
C132 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9539_10.4.42.241\request.txt | da441ac21fb285b868ed5077c293e9edae112250410df6a4dc81cafa17f079a8
C133 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9539_10.4.42.241\meta.json | 9ff565489e75259639a461e9490bd59fb12224c66c2ee240b2307118ec6c8afe
C134 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9540_10.4.42.241\stdout.txt | 9842c68d83cdf1b1d502cb6c3d0ae8d6f1ef742bf36211f9bf57ce73a64c6881
C135 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9540_10.4.42.241\request.txt | 556f4795338f5fe68074b1ee39b10d5125c1ae3816a2b2be111c99bc5c1f9deb
C136 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9540_10.4.42.241\meta.json | 157631be6e41a6542f4be05f35d7ffb0d025fc9146a6adb043dde5665c6c19c9
C137 | sha | T5\cl1309_keyan10\work\recheck241.sh | 37c98b547ec01614c9892826d7eb778d7f62fc91bb1447fe283116b31cc9ee1e
C138 | sha | T5\cl1309_keyan10\work\recheck241_r2.sh | 01447fad5d94585980c561c83572dcd5edd0b14b4bc55811bb44d401adbad7b4
C139 | sha | T5\cl1286_mtr06_highest_certificate\RELEASE_CL1286_C06.md | adb2bcabe01be703c3097a8ff81fe337471e8380c6716865c27965bb87e015fa
C140 | sha | T5\cl1286_mtr06_highest_certificate\CLAIMS_RELEASE_CL1286_C06.txt | 82addb7f65e7caee1bfdecb87afb0cb03052ecbd9ab9d80ea0a2f80f7874ff2a
C141 | sha | T5\cl1286_mtr06_highest_certificate\activate86.sh | 088bf684954e6a6ece34935a949a8314086cb602eb8718be22ad57cb01990b6b
C142 | sha | T5\cl1286_mtr06_highest_certificate\status86.sh | 04328fa72cfb9f262239f7e6748558ff9adf7efa6afc9234b822af9888365974
C143 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C144 | sha | T5\cl1284_mtr06_highest_full\run84.sh | 64194b34e9d601cc7e98f087036b199c23d04bd2b130f451d89bcedb524bd323
C145 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_throughput_gpu0.py | f46d41d7b0a308d1f1c68213b61c5a0399bc64b8fcb84791736b086c18422bb2
C146 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9492_10.4.42.241\stdout.txt | b4d84bfbcd957534f21cfe3e4524dae1c0e99b366076999b524dc95e91729077
C147 | sha | T5\cl1308_keyan10\wf\accept_public.py | 578d2939a6190963e7089b51edec5a8a10012d2edade4eb2603002fb83af94fa
C148 | sha | T5\cl1307_wf_womd_origin\a01\collect.py | 077ce65935b54f8048d5224f2b3124368827715235afd066cc1a233487baf879
C149 | sha | T5\cl1307_wf_womd_origin\train_private_r2.py | bb7c8cdba0d08dd1badde9554dcbc465083ef07e3892cc34e84c231e58076d34
C150 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C151 | sha | T5\cl1307_wf_womd_origin\a01\receipt_3138.json | 10a7fbbb9f5dccfbceeb70d57344fe49710313670d36f17fd09d00f7646b974f
C152 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3138_10.2.15.142\stdout.txt | 79fb55c93905323424c7adc3b709d8c8b0263f5cf77fb87654155ff2ed3d3525
C153 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3138_10.2.15.142\meta.json | 10a7fbbb9f5dccfbceeb70d57344fe49710313670d36f17fd09d00f7646b974f
C154 | sha | T5\cl1307_wf_womd_origin\a01\WF-T-CL1307-a01.STARTED.json | 463e3ba79620dfe20f9e2ab27cb0b92d1a0f7afaf5bf4dbc7554ae225854af1a
C155 | sha | T5\cl1307_wf_womd_origin\a01\collect.sh | 298528cbe132593873714c56ebae7ca52b630ab4720bb53e000898fb86dd303a
C156 | sha | T5\cl1307_wf_womd_origin\a01\receipt_3139.json | 7af68433231d7b47b63f1613ed681e7092d7fab187078755607aebcaf26d890c
C157 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3139_10.2.15.142\stdout.txt | bb3fd223dc60ea659470acb13cde16169108a79ccb8553cc77f0fa08672cd022
C158 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3139_10.2.15.142\meta.json | 7af68433231d7b47b63f1613ed681e7092d7fab187078755607aebcaf26d890c
C159 | sha | T5\cl1308_keyan10\CLAIMS_WOMD_WF_SIGN_CL1308.txt | 299b0e369b2c485968a135870d7493291790eee6e76657babf1e5d8d45cea3e9
C160 | sha | T5\cl1308_independent_womd_review\REVIEW_CL1308.md | f94750d43a691acc692213555508a001a49ad3037659ee48b6ce24770c64fd04
C161 | sha | T5\cl1308_independent_womd_review\CLAIMS_REVIEW_CL1308_2.txt | 2c9104e120357da77d7601e3854330749ed3a2246acdda2c78cf6988d26cac51
C162 | sha | T5\cl1308_wf_tables_independent_review\REVIEW_WF_TABLE_CL1308_r2.md | 196c1202706d798a740864243a2065cd6a474d132b5cb97c8e555abd088be9d1
C163 | sha | T5\cl1308_wf_tables_independent_review\CLAIMS_REVIEW_WF_TABLE_CL1308_r2.txt | ef80b7e02faa00441211a29ea0ff456b1e0beb20d2bfbb89ff0d6c44ef11f3e2
C164 | sha | T5\cl1308_wf_parent_independent_review_r2\REVIEW_WF_PARENT_CL1308_r2.md | f6f3d8cd78d7c231f40781ef79d019f4d716ccb75ecb2f2cacba37d6cc649619
C165 | sha | T5\cl1308_wf_parent_independent_review_r2\CLAIMS_REVIEW_WF_PARENT_CL1308_r2.txt | 48b8ebf9f56f98cb6ded8df60c366cab61a8cc0d935f27e4d6e133bfdd48a560
C166 | sha | T5\cl1307_keyan10\OWNER_HP_CL1307.txt | 694e88974a714099b6ee21c33d5b35c02273dbaeb25a4b229f271fab0ef949f6
C167 | sha | T5\cl1307_keyan10\REQUEST_HP_CL1307.md | 12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672
C168 | sha | T5\cl1307_keyan10\CLAIMS_REQUEST_HP_CL1307.txt | f3efd5d70aed206d75c21657b2d3409810e510a200268c1c4c437955b346e38e
C169 | sha | T5\cl1307_keyan10\hp\PLAN.tsv | 4c32df9542b47a563eca283bf3056d5bb80e18a31c0589b47670aac24193b83f
C170 | sha | T5\cl1308_keyan10\auto\HP_INPUTS.tsv | 33ac0f1c2071396f72d28bfcd8bbd61e75017587f173265172020689ec5607f0
C171 | sha | T5\cl1308_hp_origin\adapter.py | 1f03413a8bb23a6933f411841101f7261f9fd096ccec6b0a42deb25839eb15fa
C172 | sha | T5\cl1309_keyan10\work\hp9.txt | 0bc0b30f5db5070543b0c8943fce282d733230854192613c022fa4127ffa8dec
C173 | sha | T5\cl1309_keyan10\hp\pc_link_r2.py | ae98927747c423e1d835c225689e88b9db87da7e529e0dd18b77a08ec0b02fa4
C174 | sha | T5\cl1309_keyan10\hp\PC.diff | 9e7ba267e3e7e1aafc96a083c5baac99dc4159f1691c49c7662b93ff1273989e
C175 | sha | T5\cl1309_keyan10\work\hpv9.txt | ba90f7b2ff6c77692f52e38b706eb8ecd555adf3ce742cdfdba824718383e318
C176 | sha | T5\cl1309_keyan10\work\hp_check_r2.py | a19172a033e2e8745ff5545cf883304692caa0a51b1a1cb4d57fd40c6265dea2
C177 | sha | T5\cl1309_keyan10\work\hpv9b.txt | 04d94b83fea03409a6b1dd6f4678ed384d42e9f3f13cb8207aba64a8b8f2c0cb
C178 | sha | T5\cl1309_keyan10\work\msg_hpv9b.json | f5e6a3116d4044e916cc545d089dd1a6bb816c565ff8af5e04573517e49b1773
C179 | sha | T5\cl1307_hp_fd_r2\origin_outer.py | 417213896714f186f2e28a0bdcb1cc697b0ebe4096a9b4b34cd4ed686080c77c
C180 | sha | T5\cl1307_hp_fd_r2\pc_reconcile.py | 92e0ebe2aa9966009a14893bfc0bb3452fe2317feafd902b40e60498987cb11e
C181 | sha | T5\cl1307_keyan10\work\revhp5.txt | 0015160ab905b3dcacab73cd6f1eacc81e56f1ae9ff4a2f83083f028984bcde1
C182 | sha | T5\cl1307_keyan10\work\hpseq.txt | 9897b041120356e39bee48fdc47ed9247ecc3309951fc437553f52a4e11f7d71
C183 | sha | T5\cl1307_keyan10\work\oseq.txt | 24bdc3f04d7fdae2132c78603f629a0ff84c6c2d57d626c654cbde7fd3f94dc1
C184 | sha | T5\cl1307_keyan10\OWNER_NEXT_CL1307.txt | b24cf9247928eaad8b6341e24e3c1d9f8fec8171f1a439c47022777cbb0e65e5
C185 | sha | T5\cl1307_keyan10\REQUEST_NEXT_CL1307_r2.md | ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec
C186 | sha | T5\cl1307_wfo_a01\entry\run.py | dc7ec167361e171568a49061460ccf5ae8b8fb0eeb53f06dfbd84f19b25a97a5
C187 | sha | T5\cl1307_wfo_a01\entry\wayformer\site.py | ca87c0c1d418441daf7a32f4b40e6936fe46acabc37570836beb05db5668a386
C188 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9521_10.4.42.241\stdout.txt | fe4eace980eb702de17d3a1ff416d66a382f51dbe96c9a5173767127df758b66
C189 | sha | T5\cl1309_keyan10\ETA_CL1309.tsv | c2fa04affb2bb0271c1511b1026a7c7fbdb33fea441a7416b640a85c66786488
C190 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1309_disk118\RECEIPT_CL1309_118.md | 65a6628237861569ac7d889b6025240c4eb3da477e3e3dc19ec39a32a47bdd16
C191 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1309_disk118\CLAIMS_RECEIPT_CL1309_118.txt | b6bfac072203b717a35b2b3b83d5b035c61d196b8998529acc331e4e8692b20d
C192 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1309_disk118\EVIDENCE_CL1309_118.txt | a0b24c7673cc41ccbeda8b356fd78421066bb3346519c4cb3081fcbfb360e1f6
C193 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\cl1306_keyan10\dense\storage.py | 6e2fa831e03899bc2ac5ee53cb49c222f12d961cf3cc83685a300a9f6cd536c8
C194 | sha | T5\cl1309_keyan10\work\disk9.py | e74836293fad2dc22e2521d2cc6769663ee836648a1c93ce8fe892d0d583989e
C195 | sha | T5\cl1309_keyan10\work\volumes.tsv | b9226e607e12ebe9b4064fb98676525d91cbe3e4c73248205ec616d5e9448199
C196 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\parameters_r2.py | 6bc5807fb9673555c2012789be860d5ab25e339cbbcdcd99fd57cc30bd2f1f41
C197 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\A01_BINDINGS.tsv | d20874c81fd1ce99670d501a0957cd70ed6d18d147a6446f59e36e0a2f7b5305
C198 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B2_r2\package\boot.py | fb49f14c84153a04b06906e67c94ed550ae15a5130ff0131941187748aac32d5
C199 | sha | T5\cl1308_keyan10\work\obs118x.txt | 2e0613b8aa20b00c9ec5b8312d94b3a94ddabfd3d754a5ad48d028b54381dc48
C200 | sha | T5\cl1309_keyan10\work\obs118b.txt | 12ade0ae47909d8d7a1debf5fade1c634c659eca542f07f2535e5989a3d1074a
C201 | sha | T5\cl1309_keyan10\work\check118b.sh | db5f46396fb8802f56e1dc1d2ca338c065a6d84644cde902e70de2c78d90d2cf
C202 | sha | T5\cl1309_keyan10\work\current9.py | 306803d98f332fed578b2c17fdf98871aaf155ac2f42759b3f1f2496bf529558
C203 | sha | T5\cl1309_keyan10\work\ops9.py | c1b62f2c86aab99c75fce91a8eacb0f48cc8d955670bf8accdcdbd54c1114476
C204 | sha | T5\cl815_labdrive_speed\exec\DELIVERY_CL815_LABDRIVE_SPEED_20261201.md | ef01168307da372011d617d1d3c6e89f14da2311b10e2e28127396445b80ce74
C205 | sha | T5\cl1308_keyan10\k31\main_candidate_CL1308.py | 4254c283d37eaf1516a7be3b258bfc8b64b87bf74431353973ff957661134a46
C206 | sha | T5\cl1308_keyan10\k31\basis1308.py | cfb3a77bc6d4aec6f773dfb8f602e99d32a414598e34b42b5fc47ef5a49c99e9
C207 | sha | T5\cl1308_keyan10\k31\dual1308.py | 0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e
C208 | sha | T5\cl1308_keyan10\work\arithmetic_all.py | 970f816971795edc7fea1fd6bc228d78085ab1ea8aafa3a07b68e8d8bd8aa16b
C209 | sha | T5\cl1309_keyan10\k31\r2\main_candidate_CL1309.py | 59a958257b6065e1a994bfa28e6e830e88dc0aca26e1b14d3337939597922d53
C210 | sha | T5\cl1309_keyan10\k31\r2\paper1309.py | b5131c09da4522c27622458d7ff6a30297c2aaaca6f2e9625d1a5b725c65bcf2
C211 | sha | T5\cl1309_keyan10\k31\r2\PAPER.diff | 618770db99df82d207e20474365d334c4beb7b4bfe27c98c727e5fb013774926
C212 | sha | T5\cl1309_keyan10\k31\r2\DENSE_OPTION.diff | 7e8af6c1e94f3dc3c9dc8ff163253dcbc106c159107c2e885efe888316297cf7
C213 | sha | T5\cl1309_keyan10\k31\r2\DENSE_MERGED.sha256 | c53d5648cacf1feac7d66e5f873e064c2991947683b4c5bbf6056c4b957f95e6
C214 | sha | T5\cl1309_keyan10\k31\r2\ALGEBRA.txt | e324f54c1ee546530b31d141ea42d3958ec4949dca4d72551540675e59ddd6b8
C215 | sha | T5\cl1309_keyan10\work\paper_r2.py | f2684df78a1a4662475c258609f94ca92a8c7f0d6d5e176b5e7131ee39f89817
C216 | sha | T5\cl1309_keyan10\work\paper_check.py | 5d46a9798e16ffd83d4c293a7b4ac86a1be4198263c8ea7f09c67e58c13c3b54
C217 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\CL1308.diff | 98cbf63523c891cf4a4b4808ad6c90b3b33c6ad6dceae33ac30eafc8ad077beb
C218 | sha | T5\cl1309_keyan10\work\obs142b.txt | f901ceb41128784762a3811d28974666beebb4ce800d0793bf2150d2f7436d73
C219 | sha | T5\cl1309_keyan10\work\obs133b.txt | d299448ada1377044bc7acf0a11b34e87d49e9aa3d432402d5a988ec442d1da6
C220 | sha | T5\cl1309_keyan10\work\obs139b.txt | a7217201e0fde4144113b3399b8a9c9507def391ecfadaf5b8cb8b80ebd6ec5a
C221 | sha | T5\cl1309_keyan10\work\check142b.sh | cfe1d109c2e35d8ff9ab8b00a7028d3faa5a8f1e0bf18a264c36fe24f85763e4
C222 | sha | T5\cl1309_keyan10\work\check133b.sh | 43ce40836a515e9dd9508f04f780a42a0b2b15bfa683515c75f9652fd1d6cb51
C223 | sha | T5\cl1309_keyan10\work\check139b.sh | 06512c8305a8592b75c11da4c01bd84b2a59021f75ffdcd308713b78c1ce1ad5
C224 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9521_10.4.42.241\request.txt | bcd8fed463f2231be273a493b079e88feaee2b4c9d656e39c2b4e81e61e38960
C225 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9521_10.4.42.241\meta.json | f5427b5e8659d5fd4e5b29881a2c8029e9461d216cb56746972cf2ba9cf5453f
C226 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9521_10.4.42.241\stderr.txt | 6c2c26cf6cf669b78a718a3d8cb00a0407efc3eb1999954cf4804aebe845d039
C227 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9522_10.4.42.243\stdout.txt | 11dcd378f95418d7dcf09d50677706771e0d8d4940d6b094ea07b2f23e806533
C228 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9522_10.4.42.243\request.txt | a6b50b641c8953f330adc75c5ad9057fb9911dd17648b69345ef71e10a88a19d
C229 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9522_10.4.42.243\meta.json | 389f8bcbbed4cdf2bc871a4fc0639c3f1a5b97867af6814eb6b294b4e777a00d
C230 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9526_10.4.42.241\stdout.txt | 3ce323b0ab423198d68a5ba53f48fcf3118a74d4d02e2a3d7f58781a72bcedd9
C231 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9526_10.4.42.241\request.txt | bcd8fed463f2231be273a493b079e88feaee2b4c9d656e39c2b4e81e61e38960
C232 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9526_10.4.42.241\meta.json | 1bcf16183a8863884d56835a8dd02d624bc8a1564927944e6fe3200954775e91
C233 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9526_10.4.42.241\stderr.txt | 6c2c26cf6cf669b78a718a3d8cb00a0407efc3eb1999954cf4804aebe845d039
```
