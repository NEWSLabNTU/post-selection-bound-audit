# CL1318 · 八组合进展、来源与交卡 [C001][C002]
Tier 3 - Unverified evidence could invalidate a one-time comparison. Preserve originals and hold the affected stage.
Action: none

科研（10） · 2026-12-17 20:54 台北 · CL635 research-core 与 research-analysis · v6 [C003][C004]

**本轮新增正式论文数字为零。** DenseTNT 06 的三次正常退出是生产证据，Wayformer 与 HP07 的差异复核是准入准备，均未进入正式评分。[C005][C006][C007][C008][C009][C010]

可以写到 AutoBot 单次替换。匹配供体保留事后空间的大半，nuPlan 留出与 WOMD 比值各为 0.771、0.791，不能据此给可兑现收益定上限。[C011][C012] 同信息修正相对各自校准增加 2.530、15.406 mm，实际换对象再增 3.794、1.209 mm。[C011] 前者两种名义 98.75% 带 [1.981,5.608]、[1.755,5.834] 均高于零且含 Δ＝3.185，后者 A95 为 [−0.574,3.071]，含零且上端低于 3.789。[C011][C012] 仅支持留出合并增量为正，不支持三颗各自为正、两域差异显著或五模型一致。[C012][C011]

## 八组合与接续，均为台北时间，12 月 17 日观察 [C001][C012][C010]

|模型与数据、原端|实做与凭据|下一步、预计时间及正式读取条件|
|---|---|---|
|DenseTNT WOMD，118 与 241|06 两路生产、全量回读退出 0，5,858 窗、3,299,254 动作，20:22:41 收齐。[C012][C005] 07 自动接上，20:32:04 为 135 窗、87,958 动作，两路实载与 B2 相符。[C005]|原批在换颗时复核双盘，正常自动接 08，预计 12/18 02:12、08:01 含回读。[C013][C005] 两端满足容量与全收条件后立即 B3，再 B4，顺利约 12:00 转运完，另算核收。[C005][C014] 私表条件、B5、切源、K6 与 T1 仍分开。[C010][C015]|
|Wayformer WOMD，241 原端|WF9、六表交接、人工正控沿用。[C016][C017] 现场查出解释器缺接口，单文件修正及独审已收。[C018][C006][C019]|放卡后按下文择序。[C001] 若先 O，约 12/19 10:39 完净前向，三颗收齐即合送甲乙，首读 CPU 时间未测。[C013][C020][C019]|
|AutoBot nuPlan 留出，241、CL253|HP-M 已结，H 未开，实际预记前后调用增量独审通过。[C016][C007][C009][C021]|原端落实排写、峰值、额度与连续时段。[C022][C007] 若先 O 后 HP，中速约 12/20 17:02–17:08，慢速 12/21 19:32，均另计 H、装载、读写及验收，Q6 另签。[C013][C023]|
|MTR WOMD，241 与 139|20:33 原观察，06 C 连续 4,120 窗、2,266,659 动作，07 F 两次退出 0，C 稳定 1,323 窗、757,067 动作，均未科学收齐。[C024][C025]|06 按续跑累计推 12/19 08:28 纯计算。[C024] 139 保留 07 验收后接 08，顺排收尾推 12/24 07:21 或 17:57，独立训练预测与配对、主读仍待。[C024][C026][C001]|
|AutoBot WOMD，原端归档|多对象 k＝2、3、5 为 +1.671、+1.984、+1.560 mm，双带未定。[C011]|结项，保留原判读，不扩大。[C001][C011]|
|MTR nuPlan，142 GPU1|沿 20:07–08 记录，07 第 21 轮，epoch 20、batch 6761。[C012]|自然完训，原估 12/20 仅供排程，08 不恢复，留出未定。[C016][C001]|
|Wayformer nuPlan，241 与 142|7b 首次公开成功锁号，三令暂缓。[C001][C016]|原端保留归档和分阶段签署，未见放行日期。[C016][C001]|
|NDPNet WOMD，243 与原读者|沿 18:13 记录，N1 的 06、07 分别 48、28，N2 仅 06 为 41。[C016]|保留原队列、V 与噪声暂停，无噪声主读单办，不借 DenseTNT 的方法裁定，时间未定。[C010][C001]|

133 保留同环境要求，142、243、133 本表使用带时点旧证，没有用连接失败推断进程终止。[C016][C012][C001] 12/19–22、12/21–22 为争取出数的窗口，任何架构先合格先送，不按收益方向挑选。[C001]

## 118 与 241 收货条件 [C005][C027][C010]

118 原端 admin18_118.sh 和 241 的 admin18_241.sh（#9662，20:32:43）均退出 0。[C005][C013] 07 在 537 秒增 84,761 动作，157.84 动作/秒。[C005][C013] 以每颗 3,299,254、每次回读 54.06 秒更新，原等速基线为 02:15、08:08，14,291 秒为历史两段代理，窗组成、竞争和 I/O 都会影响时刻。[C005][C012][C013] 双盘扣完原预算后各余 727,667,712 和 6,233,201,152 B，沿用分盘、配额和 inode 检查，不再迁移。[C005][C028]

三颗 B1 九项退出、完整外层和未停证据，B2 a02 六退出三独算，逐颗权重和构建对齐后才发起。[C005][C016][C015] a01 失败保留。[C016] 已装配 AB 28 件，118 保留原生六路 60 帧与对数分数，241 只收前 30 帧。[C029][C030][C005][C001] 用原端 parent14 双端绑定及一次公钥对接，06→07→08 自主交付，分别独立全读、核签收、EOF 和外层退出，三颗全收后在 241 同流核 B4 两视图、身份、顺序、支持及折，不等 GPU0 或 C。[C005][C031][C014] 08 生产属原批自动接续，B3 仍由两端依上述实证接手，未预耗首次发起时限。[C005][C001]

241 可用 1,318,448,955,392 B、232,138,654 个 inode，扣三件块取整 29,030,141,952 B 后毛余 1,289,418,813,440 B，另核索引、峰值、保留量及九个 inode。[C005][C013] 两端私人盘挂载核过，毛余较小值 16,204,346,216,448 B，SSHFS 的 inode 零不触发本地 ext4 门。[C005][C032][C014] 原挂载和历史交接未证明账号有效额度及同期承诺，发起前须核初始有效 51.42 GB 加开销和竞争、每颗前至少 32 GB，三颗至双方退出共用最长 86,400 秒。[C005][C014][C033] 未确认这些条件前不能把中午估计写成到货承诺。[C005]

## DenseTNT 三项裁定与实效顺序 [C010][C034][C035]

以负责人 12/17 原话为准。[C010] 118、142 在 NEWSLAB215，133、139、241、243 在 NEWSLAB442，两网不直通，申请原第 10–12 行的 43134、直连与不经 PC 限制按新令取代，取消直连核验，不换端口，不改网络。[C010][C034] R3、附录 04、CL1257 决策稿和原 C 条款中没有查到另行禁止本次内存密文中转的冻结原文。[C036][C037][C038][C015][C010] 原 routes.py 第 54–55 行的直连判断属于实现，仅 C 差异处理，AB 保持原件。[C039][C010][C029]

C 沿 CL1313 Wayformer 已成功的端到端加密方式，复用 241 端原命令、118 端原 SSH 与 Dense 加密转发，PC 只在内存转发应用密文和公开握手信息，明确 direct=False。[C017][C040][C041][C042] 内层 13 件及 21 项引用静态独审通过，12/17 20:52:38–41 原端按 pc_exit.txt 命令执行一次 check_pc.py，约 2.845 秒。[C043][C040][C044][C045][C046] 唯一互验已耗，36 B 公开消息与签名确认，双方身份、两向密文摘要、认证及标准输入输出 EOF 一致，双 SSH 及 PC 退出 0。[C042][C045][C044][C047][C046] 复算只用旧回执，未复发，不能由公开消息推断真实使用已获准、私表内容正确或日后 VPN 不会断开。[C047][C046][C010] 正式 C 使用单独的 routes_c18.py 与 site18_pc.py 绑定该回执和父端受限认证、原始登记与实际退出，须按每次新用途中断即锁号处理。[C048][C049][C040][C010]

实际私表未交接。[C010][C005] 只有 B5、另签切源及相应读取分别满足，才按用途和种子各一次匹配 B2 a02 对应训练表，只传 9 切点、10×30×2 值、10 整数支持，每格至少 5，三颗数组净 14,856 B，仅主视图，受限内存。[C015][C034][C013][C010] PC 无解密能力、不落载荷，禁经普通 B3、共享盘或日志。[C010]

D 已有条件批准，以同源可比性预锁统一 B，保留 133、118 与 CL1205，禁止按收益选源。[C010][C015] B1–B4 闭合、构建与权重同源、私表链就绪、支持与排除一致、最终读者和独审、正控处置齐备后，凭实际证据执行一次 B5，13 项入口静态核过。[C010][C034][C050][C051][C052] B5 不等全规模实测，且不自动切源。[C010] 原读者固定写 T1 的问题已改，先核三颗作用域再合并，内码 E9 仅合成，合同 R3 第 63、101 行的真实安慰剂 E9 仍在 T1 同遍内做。[C053][C054][C055][C056][C036] T1 另需第 76 行最终读取器全规模 K6、独算、故障覆盖、E8、真实预记与授权，不能用其他架构的合成检查替代。[C036][C010][C015]

### 正控只定方法，未启动 [C010][C057][C058]

- 仅 DenseTNT。固定 100/3、100、200、300 mm，P1 横向，P2 沿同一实际菜单替换向量缩放 1/9、1/3、2/3、1。[C059][C010][C057][C060] P2 用横向符号决定纵向搜索，历史动机未记录，空菜单零位移仍计入，另报非零率、方向和含零实际剂量，不把 300 mm 搜索目标写成实际位移。[C059][C061]
- 逐颗、视图及合并同支持，19 次零档绝对最大值记 B₀，U>B₀、I>0、V>max(0,V_ref)，未舍入、向上封闭、三抽稳定、邻低档失败。[C062][C059][C057][C060] M 仅为最低恢复档三抽最小增量，绝不作门。[C010][C057] T1 后 D 可定义才报 L*/D、B₀/D、M/D、R/D，L*/D 大于 1 依原令标注分辨不足。[C062][C059]
- 组次清单是设计，不含运行。[C063][C064] 19 个共享 P0、24 个剂量组、57 个打断、7 个独立验收合计最多 107 组。[C064][C059][C010] P1a、P1b 的 W4 和 P2 的 W2 各用同剂量前三抽及独立验收，共 12 对，逐对交未打断增量 I、打断增量 r、I−r、|I|−|r| 和方向，其他 48 个打断只报相对各自 P0 的残余。[C064][C058][C065] 19 次零档极差仅筛查，另列最大绝对残余，不能推断归零、因果归属或错误率。[C010][C065] 映射未有效改变、已恢复锚点不衰减或打断后仍恢复均不认证，混合结果逐对列出，单例、同号和菜单错配分列，弱信号与代码分歧分报，强弱锚、实际出手、独算、故障和 CV 双分支沿用。[C010][C061][C058][C065][C038]
- 既有单组 CPU 计时许可保留，方法可沿用、旧输入身份不可沿用。[C062][C010][C059][C038] 旧 R9 主件与清单不代表统一 B，源切换及相应受限使用生效后，以 241 同一最终入口、配置、三颗两视图、零档合成未来、嵌套、联合、独算全流程计 t，避开 7b，非零档结果出现前依实测定预算。[C010][C038][C059][C054][C053] 同配同抽可复用则计入首个零档，不自动增设第 108 组或按 107 组复开私表。[C064][C010] 107t 为等时成本代理，另计故障和等待，旧输入扫描约 37 CPU 秒不能代替 t。[C059][C038] 当前缺切源、实际受限调用、同抽绑定及全链故障证据，代码只作静态准备。[C051][C065][C010]

## Wayformer 首读送签时的唯一部署修订 [C066][C020][C067][C068][C006]

CL1315 申请第 15 行的 READS 76 件留作方法基线，实际部署只按 CL1316 布局加本次第 81 行替换，完整摘要列在 WF_CL1318_BINDING.json 和下方引用。[C066][C020][C067][C069][C068] #9665 于 20:33:12 证实生产 Python 缺 memfd 及封写绑定，#9666 于 20:34:09 核 libc 符号及八个常量。[C018][C013] supervisor.py 仅以同机 libc 提供相同四封印并即时校验，匿名文件与接收复验保留，未实创。[C070][C071][C006] 原端已接独审通过的 83 行，7 件仅审，运行 69＋7，plan.code 另含 3 份行政摘要，外部 bootstrap 单独核。[C072][C068][C073][C006][C019] 第 247 行早期失败即使未写 HOLD 文件也保留原号。[C006][C019]

已核账户、目录、14 个待用名称和独算接口。[C018][C006] 真实执行时原端从独立认证授权取得信封摘要，核原入口目录、受限出口、父进程隔离、实际 PID、五角色时段、各层真实等待和受限汇总，签前不虚构退出。[C074][C073][C018] 暂无新发现的非 O 代码阻塞，资源和现场仍须复核。[C006][C019][C018]

O 每颗独立解释器和独立回读，对齐每颗 F 3,150,786 与 O 148,468，核空窗、末槽、同输入参照和实际批摆放。[C020][C001] O 三颗收齐即送甲锁三读代码和判句、乙逐颗一次主读，仅 #1–8、11–15 无噪声项，不等辅助结果，交 GPU 不等签署。[C020][C075][C001] 获准且三颗非标签条件全过，才逐颗预记，同遍主独算核 5,867 候选自车第 21–50 帧有效性、排除前分母、九例只选身份和有效位、5,858 评分窗及标注覆盖，异常不补扫。[C020][C075] 原生减 CV 配对 95% 带上端严格小于零才同次用本颗私表与 12b，至少两颗过门才合并，一颗仅单报，零颗留门与缺失。[C020][C075] 原生六路 minADE6、首选 FDE、minFDE6 仅作描述，按 ADE 已选动作，弃权沿 S0，末帧不重选。[C020]

## 241 连续时段与 HP07 [C001][C007][C076][C024]

#9663 20:32:44 见 GPU0 两进程 1002362 与 3356882，空闲 20,100 MiB，#9664 两者仍在。[C007][C024][C025] 没有第二进程退出时点或连续时段凭据，不打断、不借用 MTR 共卡例外。[C001][C022][C007] MTR 06 自续跑累计 6.819 动作/秒，同段 61,886/7,482＝8.271，近 200 窗 7.596。[C024] 假设收尾两小时，按累计约 12/19 10:28、近 200 窗约 06:47，仍取 F/C 原回读、退出、科学验收、实际空卡及连续时段最晚者。[C024][C001]

两项均就绪且首读只余 O、相应绑定和签署，优先 O 共 445,404 动作、净 0.182 卡时，核外层和每颗空卡。[C001][C077][C020] 若 HP 已就绪而 O 或首读另有实质阻塞则 HP 先，只有 O 就绪以空档能覆盖装载到交还为限，都未就绪不预记。[C001][C077] HP 预记前再查，实际按各阶段净峰值错开接收和 CPU 主读。[C001][C078][C079]

主存 20:32:44 与 20:33:12 两次快照扣 HP 已知 74,987,715,475、WF 单颗 7,144,328,420、组合增量 42,229,316 B 和严格边界后，分别余 39,079,487,812 和 34,342,910,276 B。[C013][C007][C072][C030] CL253 查到 A1 理论可复用 113,245,455 B，实际驻留释放才抵，不重复计。[C080] 需再减有效额度收紧及未计模型、解包、库、通信、接收等并发峰值，尚无实际正下界。[C022][C081][C007][C072] 管理进程可用描述符 1,021 不能代替外层 10、父端 17、各子端 7 的最低余量或实际峰值。[C007][C008][C079]

pre_p 与同一持有人在 P 前后调用的差异均通过静审。[C079][C078][C008][C009][C021] 原端须以实际域控覆盖 18 项、成员、父目录、别名替换、已有写句柄及写映射至关闭，只读挂载或瞬时进程表不足。[C022][C081] HP07-a01 未用，原持有人满足条件再逐件预记，同次三颗 CPU 核 56 项、17 键、23 投影全过才逐颗接权重。[C023][C007][C021] 原摆放 O 与统一 U 各 9,446,433 行，重选最多加 36,729，分列 H→O、O→U、H→U，固定选择、首选、出手、组合重选及 k＝2、3、5 相对 N6 和 S 的独算点值偏移界。[C023] 缺 H 不代填，S 比较仅描述，无标签不判真实收益或双带。[C001][C023]

## MTR 与正文口径 [C001][C024][C082]

20:31 原 241 #9661 与 139 c1312007 连接超时，保留两次失败，未据此重启。[C083][C084][C025] 20:33:05–11 用原 status241.sh #9664 和 observeC.py c1312008 收到新回执。[C024][C025] 139 在 7,515.824 秒增 161 窗、78,111 动作，10.393 动作/秒，前段 5.339，同段进程 CPU 7,415.88 秒，等待计数增零，读写各 1,688,846,336 与 1,365,839,872 B。[C024][C001] NVMe 与 home 忙时各 2,922 与 1,649 秒，GPU 两端利用率 96% 到 89%，进程数 5 到 3。[C024] 窗大小和同机负载也变了，等待计数为零不能排除等待，无充分依据改序或迁移。[C024][C001]

同段与累计 9.699 两种速度推 07 C 为 12/20 12:32、17:07，08 总收尾含两次各 2 小时收尾、0.25 小时交接、1.855 小时 F 和半小时 F 回读。[C024] 07 走原 A 末次收货，科学验收、共性排除后立即 08，无需等 06，不拿 08 试速。[C016][C026][C001] 原 a0008、a0004 的 epoch 40，F 128 加尾批、C 单行、同机 highest 和精度设置保持。[C001][C016] 保留首选、六路按位、64 同号严格超 1 mm 的边际、并集、离散变化、A/W 和缺口，聚合不能倒推交集，06 回核原 32 窗，medium 的 718 同机与 5,140 混机分开、不补算。[C016][C001] 两项 GPU0 前序都结束再接 a02，原训练预测约 0.94 卡时，闭合才配对。[C016][C001]

正文仍按同颗同窗同折同支持，ADE 降低为正，单位 mm。[C001][C082] 同一抽样索引给 B、W3、B−W3、W4、B＋W4、W2、W1、B＋W1，逐抽核 W1＝W4＋W2，B 为评估折校准相对原生，W3 单列训练校准。[C082][C001] WF 和 MTR 的 F0-36 与 K31 主视图 F0-29 各按原合同，逐颗与过门合并分别列带和 Δ，负值、未定与缺格不删，不拼边际带。[C082][C075][C036] 大位移不等同大收益，同窗均匀替换、收益集中性仅随既有结果，不新增读取。[C001][C082]

## 证据与例外 [C030][C013]

独立复核指令 28 项、总表复核 50 项、Dense 原端 41 项和状态稿 5 项，以及现场 #9662–9666 回执。[C013][C005][C027][C007][C076] HP 首稿因工具同名版本规则被拒，保留拒件，r2 只证状态，原通道未变。[C085][C007][C076] 本机早期路径查询未命中、手抄摘要误带前缀被比较拦下，均未据此发布，实际改动以复核摘要为准。[C018][C056][C030][C013] 有效版本按本轮索引、原端指定位置和本次裁定引用，旧申请中被替代部分不再执行。[C010][C068][C066][C020][C034]

## 现在需要负责人决定的事项 [C010][C001]

目前没有需要重复批准的事项。[C010] O 收齐后提交 Wayformer 甲乙，B5 通过后凭实证单独提交切源，按实测成本和正控条件再送后续执行，正式首读分别授权。[C010][C001][C015][C020]

```claims
C001 | sha | T5\cl_mainline_next_after1316_20261217\NEXT_KEYAN10_AFTER_CL1316_r2.md | 6d381a6729ec5acb3b76f911656cdd6953e10417c44f3d099bd522a47a89b37f
C002 | sha | T5\cl_mainline_next_after1316_20261217\CLAIMS_NEXT_KEYAN10_AFTER_CL1316_r2.txt | a625232e45e499ed1e52c1af86c2ea346af908fe97a7c9a408598cfc8b859801
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C004 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C005 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1318_dense\HANDOFF_CL1318_DENSE.md | b39fcd5f7f1666feed5a18bef4ff345d932ef3df59fb4c6b4128af9357aeca5a
C006 | sha | T5\cl1318_keyan10\work\reviewWF.txt | d93570f014a770e1100c4d63a5ef3b68dd67da0dcba249a9d59bf44910b2e2ad
C007 | sha | T5\cl1318_hp_origin\STATUS_CL1318_r2.md | 0a683c7deff3081f55073c1059250b8625e29c9441981c907c0613c2ff4deb00
C008 | sha | T5\cl1318_keyan10\work\reviewHP.txt | bb450e336c56320458ab83e32f4b8d9f7b8421e11565deb01cb56e97c7787973
C009 | sha | T5\cl1318_keyan10\work\reviewCall.txt | c491be9fdb97ed7a6d610dbfcdb675995fc4cc39e29734a2d78f2fdcb5d16c01
C010 | sha | T5\cl1318_keyan10\OWNER_CL1318.txt | 07e49057beb1ba5c3d6370c167729af02d0a0ae565aa78b88657e63cfe4a8fe3
C011 | sha | T5\cl_mainline_board_20261215\MAINLINE_BOARD_20261215_r2.md | c3e166f65a6f26a6ad73b55e95e1f0c5dfce6b8f64927e8f6177abe5d14defed
C012 | sha | T5\cl_mainline_review_1316_20261217\REVIEW_CL1316_r2.md | f62531faa8c27b3423079d279551eab6110135605e65a186b6f98aa997174dee
C013 | sha | T5\cl1318_keyan10\work\check18.txt | 1f2dce3515e6e7167564e5364e88cf5256f33eb90b411b367f1a44b51101f937
C014 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1318_dense\AB\parent14.py | 996205095f028398ef984d3320423db53b97d53144caad49379a70071994607a
C015 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_118\DECISIONS.txt | 0a518eee7b43fb6cb351eba25ac4d0b1c415a37825dba0081837bc84bc0d082d
C016 | sha | T5\cl1316_keyan10\SUMMARY_CL1316_r2.md | 83dc1706ab028fa70a06602b911534504f4f45b5452c7d8568e66e870b93c038
C017 | sha | T5\cl1313_keyan10\SUMMARY_CL1313.md | bf1792d099f360ef642187710e0d55464c746ce9f9d33a0984e788473327f02c
C018 | sha | T5\cl1318_keyan10\work\wf_end.txt | b0468a1e1685e424f67e7308fcd1f1b9e65819af9c80cc17144d12a4319c560f
C019 | sha | T5\cl1318_keyan10\work\w2.txt | a5ef357c080d9d1d0f8516e59eebc8f1fe916ddb5febb66f95fcf69a8c5e2475
C020 | sha | T5\cl1315_keyan10\REQUEST_WF_CL1315_r2.md | 257401b2a6a4c477f7d6653f986a06ec34686d1eac9d9071d3020970c2f78684
C021 | sha | T5\cl1318_keyan10\work\hp3.txt | a5bba0ccb5350bfad34b327c3428629841495ca5e829598d3d406814c3eddcb3
C022 | sha | T5\cl1318_hp_origin\review18\REVIEW_SCOPE.txt | 569bd50c448d6ab3736fe3d371dfa111988f032327b85f1f85d2607bd3035d5e
C023 | sha | T5\cl1307_keyan10\REQUEST_HP_CL1307.md | 12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672
C024 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1318_mt\records\interval.txt | e23e3c627efc00b25224fed80713081f479d35919715fd4c7c29e857ffb34ced
C025 | sha | T5\cl1318_keyan10\work\mt_end.txt | 11c44eb95a50a7bf709af002e1133ca708186a4a091f5939894dc595b3a44d7a
C026 | sha | T5\cl1311_keyan10\REQUEST_139_CL1311.md | 31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994
C027 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1318_dense\CLAIMS_HANDOFF_CL1318_DENSE.txt | 48a9880878bec4f4cd94a794270c4b16d5e18e5808d0b2a953dffba9611da4cb
C028 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cl1317_release\remote.txt | a4007b2db0068188a2662830ffc323dccec0a2fd8e47dcdd20758aead77f77e0
C029 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1318_dense\AB.sha256 | fc962dd7c3194900d7c6e072e4841e6e88b11c4c49b71ea3cbf60f694a392cb1
C030 | sha | T5\cl1318_keyan10\work\check18.py | 094dd639c03633935db757fe561bbe0e0a6b7ae821ed35a9e84952d590bb22ac
C031 | sha | T5\cl1312_keyan10\OWNER_WF_DT_CL1312.txt | 5d814a79caf8016eb0d25ddb7909fde2f6a2c4fc99c5cef6c38f3b104d4b014b
C032 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1318_dense\AB\vault.py | 77861ee14def26a0a3111f4598248f4af94592f70d7134edeecebd1ed23f56e1
C033 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1316_dense\CAPACITY_CL1316_DENSE_r2.md | 0c72343947db2a8a13a939034826f54e55269d73d25a236de37dc62da9d0da77
C034 | sha | T5\cl1318_keyan10\REQUEST_DT_CL1318.md | 9cbe2fd824ec4e17ae4cff3ff753d8ed6cc9ec13a374dfc5ab0d49d2b44162e7
C035 | sha | T5\cl1318_keyan10\CLAIMS_REQUEST_DT_CL1318.txt | c20599296b6665201f1438deb184ddc2e0ae7fe6adaff0f9f6d04f0c7c6dc983
C036 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C037 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C038 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\DECISION_DenseTNT_r2.md | 1372cc595ae9027ac39c2e460503b256a793a85c300adb3c103845c7bd40bb69
C039 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_118\bridge\routes.py | 8a381b48b0247744ca58ea540821832af25b4cdc05c60e15caba1e43f42c4614
C040 | sha | T5\cl1318_keyan10\work\reviewC.txt | 95a6371991a7b8a4279489fecdc3736787c7be1a5a7a8dab5100bb5652f81575
C041 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1318_dense\C18\pins.txt | b2d154fe4146d12ea949aeabf01f26d718f6bbf3b74dc70536ca0b57a855a2ca
C042 | sha | T5\cl1318_keyan10\work\d2.txt | ce60c78e7d85d138a530346ed47d7126d3627a0c235747db96de189263b059af
C043 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1318_dense\CDE.sha256 | 85efb6cf26ae821bdb7b741ba49da2594b70103b482b95f063a57bbbb68b7a4e
C044 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1318_dense\C18\pc_exit.txt | e6d5d395f72bf88eb467dbaae2888f3dec2808cbe4df1b90963e6e9da00d80a0
C045 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1318_dense\C18\public_once.jsonl | 89254cc20f7f006f45722b8d62a3e0bea74cd8ef95ae5d55f92d21b7f12d42a0
C046 | sha | T5\cl1318_keyan10\work\confirm18.txt | 5ba2297f7c0bc082a2471d0a1e98d7511c877a896b26b81761e0bacfefcb785c
C047 | sha | T5\cl1318_keyan10\work\confirm18.py | e1f59415a8ea3ec5ee7762848e38593216e91f1b3eb0fd770638779a47d6b14a
C048 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1318_dense\C18\bridge\routes_c18.py | 98b40d732752114ced46979ed06a282a9aa05dace69fe7e48e500ec34693df7d
C049 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1318_dense\C18\bridge\site18_pc.py | bf5991449e7c9d6135a73bc9bd6e3e16e50e889e8512afe234666bd588c3cb54
C050 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1318_dense\site18.py | 654f2d848757f23d5982047e7a383c694e7b84b8041b8da660c0d6fff39d1ddc
C051 | sha | T5\cl1318_keyan10\work\reviewDT.txt | e99e369de33c1f4c6fd7b46d6c494f566a4cfb121ceb9fc1fcfe3f8a5cae47c9
C052 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_118\bridge\downstream.py | deb77c63bf49c364a755ec4d510fdfe2190b64ccbdc510695a9db9765b3900b5
C053 | sha | T5\cl1318_keyan10\dense\main_candidate_CL1318.py | ddbbb97939d45eee55732c912ffdd601bccae112066bd08edbac49439f3b3c8c
C054 | sha | T5\cl1318_keyan10\dense\link18.py | aefb6181e1c5151fd5fe495da14941f4026e4e85802fad61d5dcae6641413522
C055 | sha | T5\cl1318_keyan10\dense\change.diff | 78396c4aedefc3c5a396dc2e16f56250c7b090f71e3fc5de995b29a139eb2508
C056 | sha | T5\cl1318_keyan10\work\review2.txt | 65fdb5bd4a778d075044cea6cdcbb2386c47f73ea6e6ad92d4c27801d8554f59
C057 | sha | T5\cl1318_keyan10\dense\k6_method18.py | 57c284483f060090ea76d1bbbccf59bb528010d48d519e8c6041aea3643a39bb
C058 | sha | T5\cl1318_keyan10\dense\k6_pairs18.py | 612640d8dca5e0a8dfc355c03a3840fc8c2c1da84efd40a1af589e904ba77e7e
C059 | sha | T5\cl1276_k6_physical\SIGN_CL1261_K6_METHODS_SEPARATE_r3.md | 272e1dba3612c8a68a625a6c0f1a6516fd1f450ffae280c082a4815ff0d41081
C060 | sha | T5\cl1318_keyan10\work\reviewK.txt | 9fb225582d069a59d0c14a69ed8cb844c69d8b4f021bc5806114087b20c96eaf
C061 | sha | T5\cl1276_k6_physical\REVIEW_CL1276_AFTER_OPINION.md | 71028ae31ecfd5dbe7cfd7077ecb0d3f50c78f60c88e8b451a8d9202d8bd2944
C062 | sha | T5\cl1273_wayformer_full_standin\OWNER_CL1273.txt | 8d2d4ba958a0d17c3561a3d9f2799d8c93d1585743abfea4dcef2c7d299c9dca
C063 | sha | T5\cl1318_keyan10\work\group_plan.py | 4cc2617ff4deccbc28a3bb194f98c7bf98fed82ed716811a4beb3d7a96f00e98
C064 | sha | T5\cl1318_keyan10\dense\GROUPS_CL1318.tsv | 55a7608372c08aaafd3dfcb8ab2c4556d967dab8472f8a1381c1bdca521b1952
C065 | sha | T5\cl1318_keyan10\work\reviewPairs.txt | 10957c2a20d71408602d0156b79e2bdcac4c265f5311db27af74adcd7dd0ae8e
C066 | sha | T5\cl1318_keyan10\WF_CL1318_BINDING.json | 9bab22002e9dc6c0815349caeb81d154c266e6d1fa648b167f17964fce0cf67d
C067 | sha | T5\cl1316_keyan10\wf\LAYOUT.tsv | b5978e57804682fe8ac268ae8d6d4b293501f5bcca6d1b6387ad2c3791e1779d
C068 | sha | T5\cl1318_wf_main\LAYOUT.tsv | 841150c31cfe20a06413b4f1ce2f878332baf3c2fb348e5f394aad2df8df4119
C069 | sha | T5\cl1316_keyan10\work\layout16.py | de5dafc8b51b444f4c8c994b9ffc67bac65f1494a22f02fc15e5062eca295d38
C070 | sha | T5\cl1318_wf_main\supervisor.py | ad60d96ded2501ea736e719e91542e22cd2a8d40db66b55e5e13f46544292579
C071 | sha | T5\cl1318_wf_main\DELTA.diff | 98cff5ee2a91602b4e59f2d30175d75dc1e831d48a95574007dccb6537df4476
C072 | sha | T5\cl1318_wf_main\PREPARED.json | 8ee2770a469a784526b3f7cca8730a256d5391b0c7e3a652cd4f94309c99ed65
C073 | sha | T5\cl1316_wf_main\bootstrap.py | f4d7bd1827cc2abd29dbfa29a02feb608ca85cd00a0da999b54572ef14aa353c
C074 | sha | T5\cl1316_wf_main\ADMISSION.txt | a5614d0dda008ff58569d064852d341a3896bf164d867516163f9633f9d785b7
C075 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C076 | sha | T5\cl1318_hp_origin\CLAIMS_STATUS_CL1318_r2.txt | cb01f00e7c4b796bd5d49c229339ceba1d8413f177b25980e23439d3efc52455
C077 | sha | T5\cl1314_wfo\entry\run.py | 2eaaa4be5a9297ace8673b8af71a9c81970dac4e630591d0349d578ad3b06310
C078 | sha | T5\cl1318_hp_origin\review18\holder_call.py | a071a3736ae22aea94a78bfb9f8ca27746f2cb651910a7d37aa8a86a3e9cf32a
C079 | sha | T5\cl1318_hp_origin\limits18.py | fe6b7653d22c888abcab107df12946a777c335fbfff85ebeaa35ef13d5f1862d
C080 | sha | T5\cl1318_keyan10\work\combo.txt | d987fb94e1b298bac3b219065c8f78762823f9e3fdacdf4a9e9956f27a2209fe
C081 | sha | T5\cl1316_hp_origin\STATUS_CL1316.md | 17cc5e36d2d48e8c18c384d038f5e086b0d30f8d845eafe326480836c413aaf8
C082 | sha | T5\cl_mainline_next_after1314_20261217\NEXT_KEYAN10_AFTER_CL1314_r2.md | 8c6c41d8527382fff80a29263613c3fc462ad0a21f686fef0d2806302e445d36
C083 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9661_10.4.42.241\meta.json | 1797fb0c5d63601f093f2987098e781dedb39e3768dc142bd01fac1692a1ab3b
C084 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\collect07c1312007.status | 451a9a9b2b1ff9cf34ad763cfb001011d743103c88a236ab14bb5cc2c6ffb4a4
C085 | sha | T5\cl1318_hp_origin\records\gate18.txt | 1b75ba53adde65548640cc9f357d47ec38edecbfe46b5d3cda3bce1f33a7e24d
```
