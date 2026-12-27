# CL1324 · 五模型实收及论文表 [C001][C002]
Tier 3 - Unverified evidence could invalidate a one-time comparison. Preserve originals and hold the affected stage.
Action: none

科研（10） · 2026-12-18 13:46 台北 · CL635 research-core 与 research-analysis · v6 [C003][C004]

**本轮新增正式模型读数为零**。[C001][C005][C006][C007][C008][C009]
DenseTNT 已完成三颗转运、联合验收、B4、B5 和统一 B 切源。[C010][C011][C012][C013]
a02 已由 241 独立接管，初始化 615.420 秒，13:39:58 采样进程累计峰值 19.666 GiB，首组决定待收。[C007][C014][C015][C016][C017]

## 论文读数，三秒首选 ADE，毫米 [C005][C018][C019]
**AutoBot WOMD 的 S 相对 N6 净改善 1.209，原 95% 配对区间为 [−0.573, 3.070]，跨零，维持未定[C005][C020][C021]。** [C005][C020][C021]

WOMD 三颗均过门，共 5,858 个场景，场景内合颗再等权，nuPlan 原留出各 4,817 窗，按日、记录、窗分层等权。[C022][C023]
WOMD 同一支持上，冻结校准相对原生改善 6.536，在此基础上，同信息输出修正 N6 改善 15.406，换对象 S 改善 16.615。[C005][C022]
按同一顺序给出三颗等权或原合格汇总，逐颗点值、两种原带及未列原因见 AUTOBOT_MAIN.tsv，空格未补零，算术和未借用分量区间。[C005][C021][C024]
| 域 | B | W3 | B−W3 | W4 | B＋W4 | W2 | W1 | B＋W1 | 依据 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| WOMD | 6.536 | 6.821 | −0.285 | 15.406 | 21.942 | 1.209 | 16.615 | 23.151 | [C005][C022] |
| nuPlan 既有留出 | 14.264 | 未设 | 未设 | 2.530 | 16.794 | 3.794 | 6.324 | 20.588 | [C005][C022] |

nuPlan 既有留出 W2 的名义 98.75% 日带 [1.981, 5.607]、聚类带 [1.755, 5.833] 都在零上方，多对象 HP07 仍无新增读数。[C005][C025][C009]
### 正负贡献如何抵消 [C018][C026]
| 颗 | 相对 N6 正贡献 | 反向损失 | 平均绝对变化 | 净多改善 | 净少损失 | 相对事后二选一正贡献 | 反向损失 | R | 依据 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 20261006 | 24.223 | 22.254 | 46.477 | 0.281 | 1.687 | 13.973 | 29.044 | -15.071 | [C018][C019][C021] |
| 20261007 | 24.941 | 25.011 | 49.952 | -1.662 | 1.593 | 13.944 | 32.007 | -18.063 | [C018][C019][C021] |
| 20261008 | 34.294 | 32.567 | 66.861 | 1.974 | -0.247 | 20.255 | 41.666 | -21.411 | [C018][C019][C021] |
| mean | 27.819 | 26.611 | 54.430 | 0.198 | 1.011 | 16.057 | 34.239 | -18.182 | [C018][C019][C021] |

贡献按全部场景原权重计算，正向 27.819 与反向 26.611 高度抵消，各列独立舍入。[C018][C027]
三颗中各有场景同时胜过校准与 N6，但相对每窗事后取优的平均差均为负，无法据此断言能提前找出这些场景，或优于随机替换。[C018][C026][C001]
07 净多改善为负，08 净少损失为负，贡献比例不支持稳定机制结论。[C018][C019]
附图 AutoBot_WOMD_CL1324 按同一行汇总作图，菱形标出净改善，图右为事后对照。[C018][C028]
AUTOBOT_SWINGS.tsv 保留四项、两项反向代价和负值，仅对既有汇总做描述运算，不重开逐窗旧表，不增加重抽或外推到五模型。[C024][C029][C021][C019][C001]

### 原实验环境和复现范围 [C030][C031]
- AutoBot WOMD 在 241 的两张 RTX 5090 上运行，三颗 F 卡位依次 0、0、1，highest，每窗连续至多 128，尾批按实际长。[C031][C030]
- 三颗沿同一 F 账比较两臂，V 复原原批，每颗 5,858 窗共 2,427,836 个动作相等。[C031][C030][C022]
- R 卡位依次 1、0、0，六模态最大单坐标差依次 0.293970、0.114441、0.129700 毫米，首选变化均为零，不能用该峰值代替平均收益的不确定性。[C031][C030]
- R 与 V 的 Torch 2.11.0+cu128、CUDA 12.8、cuDNN 91900 有记录，历史 F 的确切 Torch 和完整构建未从原头核实。[C031][C030]
- nuPlan 沿用历史同窗汇总，查 CL1278、CL1280 未查到足以逐颗绑定留出前向的完整主机、构建、Torch、精度、批位及两臂复现证据，未把开发记录外推到留出。[C031][C030][C032][C022]
  
## DenseTNT WOMD 实收及启用，12 月 18 日台北 [C001][C033]
- 07 在 02:41:03 合并旧前缀与补窗验收，08 采用两盘整窗，08:24:00 验收，06 沿原实收，118 保留 60 帧，241 收前 30 帧及原分数和身份。[C033][C001][C034][C035][C036]
- 首颗 06 于 09:45:16 开始，09:52:04 发完，145 个数据密文包共 9,678,245,617 B，含控制共 147 包 9,678,246,707 B，241 逻辑 9,676,711,982 B，09:52:59 已独立回读并确认。[C037][C038][C039][C040]
- 含发布约 23.746 MB/s，计至签收约 20.885 MB/s，均为十进制[C041][C040][C035][C036][C039][C037][C038]。三颗签收一致，约 10:07 双端结束。[C041][C040][C035][C036][C039][C037][C038]
- 09:35 原预备超时，未签发，旧子进程退出原因未查明，保留超时证据。[C042][C043]
- 首次联合提交时，我方中转脚本对四个纳秒整数造成 −41、−101、+9、−21 ns 的舍入，原函数前锁停。[C039][C044]
- 依专项批准保留 #9690 和故障锁，用原回执无损核验，未加容差、重传或重读研究件，10:14:28 首次联合验收通过，后续中转改用原始字节。[C045][C010][C046][C039][C035][C036]
- 10:17:12 B4 无标签重绑和独算内外退出 0，10:24:56 B5 原证核齐 13/13、三颗齐全，10:38:42 在 241 另行启用统一 B，选源以同源可比性为据。[C011][C012][C013][C047][C048]
- 241 10:29:53 可用 122,369,945,600 B，24 个逻辑 CPU，负载 2.29/2.17/2.33，无交换，内存过量分配模式 0。[C049][C050]
- K6 预留 70 GiB，Wayformer 预留 24 GiB，按快照另余约 21.44 GB，随有效余量复核，HP07 峰值错开。[C049][C051][C052][C048]
- 两端原 Python 环境保留 NumPy 2.2.6，按摘要定位已有系统加密库[C053][C054][C055]。故障注入改为与实用重抽行、实际训练排除掩码对照，在同组检查单项改错。[C053][C054][C055]

## 首次合成正控 a01，保留失败记录 [C056][C048]
- 10:53:25，241 已接一次性 E9 命令并核连接，使用合成目标[C057][C058][C059][C060][C061][C048][C056]。118 按 06、07、08 各交一次，仅限原批准的训练校准字段。[C057][C058][C059][C060][C061][C048][C056]
- 118 到 241 共 36,372 B，反向 3,105 B，含加密封装，原端核对一致[C062][C063][C064][C065][C055]。电脑只在内存转发密文，双向结束、两条 SSH 退出 0，118 原进程退出 0。[C062][C063][C064][C065][C055]
- 10:55:24，241 PID 504880 接管，本机已退出交接链路[C066][C067][C065][C068][C069][C055]。首组计时从绑定前开始，包含三颗输入、交接、匿名缓存、两视图和独算。[C066][C067][C065][C068][C069][C055]
- 原号旧算法已被 a02 取代，原计划向上取整 133.5 倍首组秒数，再加 7,200 秒[C056][C070][C061][C048]。首组计入 107 组，总计不超 48 小时，余下 106 组还受有效期及实时资源约束。[C056][C070][C061][C048]

**首个零档中断，未获得可用于预算的 t，未进入余下 106 组[C071][C072][C073][C068]。** [C071][C072][C073][C068]
- 11:11:48.997，首组在拟合的校准表步骤后触发 ResourceStop，11:11:49.992 外层记录 PID 504880 退出 1。[C072][C074][C075][C076]
- 11:11:50 首次计时查询返回故障但未见外层退出，11:13:04 独立核到真实退出，查询本身的退出 0 不代表 K6 通过。[C071][C077][C072][C074]
- 原端 13 个步骤含三次全扫和三次私表消费、验证，受限区仅见启动和三颗预记，未见组收货、预算决定或正式收尾。[C072][C073][C078]
- 这次调用在 score_ext 第 177 行、该次 Ridge 拟合前停下，rss_check 第 65 行表明进程常驻内存超过 12 GiB。[C075][C072][C076]
- 回执未给精确峰值、具体种子与视图，也不能认定整机内存耗尽、数值错误或正控信号不足。[C075][C072][C078]
- 70 GiB 是作业准入要求，旧函数另有进程内检查，我方在发令前漏核了这两处限制的衔接。[C079][C075][C049]
- 保留原号、原验收、切源和本次故障，不重开，不重发，不将合成目标当作真实读数。[C048][C072][C012][C013]

## 合成正控 a02 的实收和预算 [C017][C080][C081]
独立新号沿用已验 B5 和启用记录，保留原号、旧锁及退出，仅 E9 采用 32 GiB 常驻内存检查，检查位置不变。[C017][C080][C012][C013][C072][C082][C083]
准入按 70 GiB 作业额度和至少 24 GiB Wayformer 预留核算，全扫后先抵扣进程已占匿名页，封存后再计三颗已验缓存一次，文件映射不作抵扣。[C084][C085][C086][C083][C017]
初始化 I 包括绑定、全扫、交接和三颗缓存，G 从缓存就绪计至完整首个零档及独算回执写入。[C087][C088][C017]
总预算为 ceil(I + 133.5G) + 7,200 秒，另核实耗和剩余有效期，首组计入 107 组，48 小时封顶，实际资源不足即停。[C088][C017][C083][C085]
进程峰值来自 Linux 的 ru_maxrss，单位 KiB，另列三份未映射缓存约 27.064 GiB，不把二者相加当作整机实测峰值。[C089][C088][C090][C080][C084]

- 241 在 11:31:26 确认连接，11:34:25 由 PID 531296 独立接管。[C091][C092][C014][C093]
- 三颗按原序各交一次，本机仅转发密文，双向结束及两个通道退出 0，118 正常结束。[C094][C095][C096][C093]
- 11:41:41 已收初始化回执，I 为 615.419642186 秒，进程峰值 10,494,640 KiB，约 10.008 GiB。[C007][C097][C085][C093]
- 暂未收到完整首组 G 和全程峰值[C007][C098][C088][C099]。理论上 G 至多约 1,235.84 秒才可能通过，尚须核实际剩余期限，不用等候时间代填。[C007][C098][C088][C099]
- 241 由独立 tmux 托管，电脑中断连接只可能影响行政回执的接收[C089][C085][C014][C098][C017][C015]。原号未重发。[C089][C085][C014][C098][C017][C015]
- 断网前 #9726 仅留请求，退出未知[C015][C100]。12:26:57 复联核到原进程仍在运行，未重放原查询。[C015][C100]
- 13:38:19，#9728 等待 4,200 秒后返回，未见预算决定、正常返回、外层退出或终态故障[C015][C101][C088][C007]。缓存完成后已过约 6,998 秒，完整 107 组很可能超出预算，不能据此填写 G 或宣布已停。[C015][C101][C088][C007]
- 13:39:51 至 13:39:58，#9729 复核原会话、父子进程和命令，7.010 秒用掉 53.34 CPU 秒，约 7.61 核[C015][C016]。末次常驻内存 16.985 GiB，累计峰值 20,620,820 KiB，约 19.666 GiB。[C015][C016]
- 当时有效可用 67.458 GiB，扣除 Wayformer 预留后 43.458 GiB，尚须覆盖 K6 后续需求[C015][C016][C017]。保留资源承诺，HP07 峰值错开。[C015][C016][C017]


四格交叉评分在相同支持上保留两次拟合输出，按锚点列相同抽样的未打断增量、残余与衰减，只有 1–3 次与独立组有同抽配对，4–19 次不补配。[C056][C068][C102]
逐组保留通过名单，成员变化和始终不足两颗分开标记[C102][C103][C048][C056]。单颗诊断不能证明通过，19 次极差只作筛查，M 不作门槛，独算、故障覆盖与 CV 两分支另核。[C102][C103][C048][C056]

## 241 调度与其他原端，以下均为台北时间 [C001][C104]
| 线、接手人 | 实际收货及出处 | 仍须满足的条件、时间依据 |
|---|---|---|
| 241 MTR WOMD 06，MTR 原端 | 12/18 13:43，C 连续 5,107/5,858 窗、2,745,998/3,150,786 动作，GPU0 利用率 96%，仍有两个进程。[C105][C106][C107][C041][C108] | 最近 200/50 窗每秒 7.143/5.626 动作，按这两段速度推算，完算约在 12/19 05:26 至 12/19 09:41[C105][C106][C107][C041][C108][C001]。假设收尾两小时，约 12/19 07:26 至 12/19 11:41 才可能交卡，须 F/C 独立回读、退出、全窗和原 32 窗验收。[C105][C106][C107][C041][C108][C001] |
| 241 Wayformer WOMD，WF 原端 | #9691 核 81 件 CPU 首读绑定，#9703 至 #9705 已装并注册等待，12/18 10:45:43 PID 503574，未占卡。[C008][C109][C110][C111][C112][C113] | 仍须真实调度事件、空卡、独占时段、内存、隔离和有效期[C051][C001][C113]。估计三颗净前向 11 分钟，含装载和回读预排 120–150 分钟，尚无本轮实测。[C051][C001][C113] |
| 241 AutoBot HP07，科研（10）受理、保管端执行、CL253 供核 | 原六件 #9684，接续七件 #9706 于 10:50:16 装妥，仅代码[C114][C009][C115][C025]。未开 H，无 O/U 实测速率、动作数和峰值。[C114][C009][C115][C025] | 真实租约、独立受理、未用锁、进程及 15 阶段峰值、额度和描述符须现场核，净内存至少 107,045,211,160 B，排除 K6 峰值重叠，72 小时是排期建议。[C116][C117][C052][C118][C119] |
| 139 MTR WOMD 07、08，MTR 原端 | 10:14 已交接，38 件核符，停用桌面终收及签发[C120][C121][C122][C123][C124]。12:14 见 07 C 2,512 窗、1,403,548 动作，F 两阶段退出 0，未见终态。[C120][C121][C122][C123][C124] | 自 09:43 同机增 79,659 动作，8.824 动作/秒，按该段速度约 12/20 19:14 完算[C120][C123][C124][C125][C040][C001]。验 07、共性风险和最新 06 事实后，若无共同停因则按资源接 08，同速加 6.605 小时开销约 12/25 05:02 收齐。[C120][C123][C124][C125][C040][C001] |
| 243 NDPNet WOMD，NDPNet 原端 | 查上轮交接及引用原账，N1 三颗、N2 仅 06，未查到本轮新增签收。[C006][C126] | 保留原 V，噪声暂停，无噪声主读单独准备，不调往 133，未定正式读日。[C006][C001] |
| 142 nuPlan，各原端 | MTR 07 自然完训，08 不恢复，Wayformer 7b 三令暂停。[C006][C001] | 保留原成功锁号，不安排新发令。[C006][C001] |

### 交接次序 [C001][C104]
电脑端已停用 WF-O、HP07 和后续 WF 主读发令。[C104]
若均就绪且 WF 只缺 O 和签署，先 O，收齐直接交 HP07，若 WF 有实质阻塞且 HP07 就绪，先 HP07。[C001][C104]
仅 O 就绪时需确认全程放得下且不挤占 HP07，不共卡。[C001]
从上述交卡时点只加 11 分钟净前向，配对中速约 12/20 14:00 至 12/20 18:21，慢速约 12/21 16:30 至 12/21 20:45，还要另加 H、装载、回读和等待，未预订时段。[C040][C041][C001][C108][C105]
HP07 三颗 H 同次核准后，按顺序各用一次权重，O 和 U 计划各 9,446,433 动作，U 重选至多再加 36,729。[C001][C127][C025]
同账号无法排除改写，保留独立对账和实际读入字节摘要条件，不以无标签配对判定收益，不涉及 Q6。[C116][C104][C052][C128]
WF-O 收齐后合送冻结、时间戳及首读，误差和 S 用毫米，N6 阈值用原生投影单位，特征原单位，前缀容差无量纲，离散选择严格一致。[C001][C129][C109]
同流核 5,867 件、九例外和 5,858 成功窗，CV 配对带上端严格小于零才用本颗训练表及 12b，零颗留空，一颗只报该颗，至少两颗方可按原规合并。[C001][C130]

原端调度入口已接 WF 等待程序的调用约定，签收须比对六个退出和 39 项回执。[C131][C132][C133]
冻结稿绝对容差依次为误差和 S 的 1e-7 毫米、N6 的 1e-7 原生投影单位、特征的 1e-10 原单位、配对前缀的 1e-9 无量纲。[C133][C131]
真实协调进程、授权凭据和调度承诺必须随实际事件核验，不能从等待程序反推。[C132][C104]

WF 的调度确认与 HP07 的独立受理均已做代码差异复核，仍要核实实际承诺和作业退出。[C134][C135][C136]
241 在 11:13:43 将两个调度入口及确认程序 3 件共 28,612 B 装至 KEYAN10_CL1324_coord 并回验，只存代码，未签发。[C137][C138][C139][C073]
#9717 另装 HP07 受理程序修订版，核准原 K6 故障退出，同时仍要求核清包括 a02 在内的在运行作业和并发承诺，直至登记关闭都须避免冲突。[C140][C141][C142][C143][C144][C072][C017]

## 同流制表与证据保留 [C029][C145][C006]
五模型共用制表端，先保主表，补充量缺失单列[C029][C145][C001]。WOMD 用 C-eval，nuPlan 用 C-med，保留空集和弃权。[C029][C145][C001]
Wayformer 在 F0-36 合颗前，MTR 取实际 F 拟合定选输出，证书 C 另列[C001][C006][C146][C147][C148][C145]。DenseTNT 和 NDPNet 在各自 T1 取 F0-29[C001][C006][C146][C147][C148][C145]。AutoBot 多对象待 Q6 同次核供体，nuPlan 其他两线随原批准连接。[C001][C006][C146][C147][C148][C145]
现有 T1 目录表及六参数收表回调连同受理和主表先行落盘逻辑仅经静态审查，实际 K6 通过及专用授权之前不开真实评分。[C149][C150][C148][C048][C151][C152]
T1 另分交接与读取两份凭据，首颗开件前须取得三份确认、两端正常退出及中转结束证明，入口差异仅做静态复核，监督端实际绑定仍待新号。[C153][C154][C155]
DenseTNT T1 拟用 CL250 转换场景，历史名单对应 5,858 窗，按统一 B 的缓存顺序和折，仍需逐窗检查 SDC 原第 20 帧和第 21–50 帧有效性。[C156][C157][C158][C159]
原始世界坐标米为双精度，固定版本转换器存单精度，拟在原坐标系提升至双精度计算，不声称恢复原始精度。[C156][C157][C159]
原转换环境有版本及后续回读佐证，未见转换当时逐字节测量，实际使用还须独立绑定来源。[C156]
只有 K6 实测获验后，才合送三颗 T1 各一次定位与受限读取、完整转换场景临时反序列化后只取获准 SDC 字段，以及另一次逐颗私表用途，E9 授权至此为止。[C048][C056][C157][C160]
本轮没有新增跨环境论文比较，AutoBot 沿用原结果和原带，未新增底噪测量。[C005][C024][C021][C006]
Dense 执行端在本机误用 PowerShell 别名 rd 删除派发正文，已从先前捕获内容原样恢复，正文摘要和 41 项引用均与原回执相符。[C161][C001][C002]
WF 生产解释器缺少所需 Python 接口，已按现场 ABI 改用已有 libc 路径，注册实收以 #9705 为准。[C162][C163][C055][C112]
保留两次受阻记录、原件、恢复映射和计次，不追加腾盘。[C043][C164][C045][C001]

### 正式读取的资源兼容性 [C017][C165][C166]
- DenseTNT 和 NDPNet 的 T1、MTR 的正式 F 及 AutoBot WOMD 都能追溯到 12 GiB 检查，已完成的 AutoBot 不重跑。[C165][C167][C017]
- DenseTNT T1 独立进程候选会核验实际加载模块、函数引用、原摘要和 12 GiB 检查值，登记器同步绑定新版入口，均仅差异复核，未开真值。[C168][C169][C170][C171][C017]
- Wayformer WOMD 在校准表完成后、Ridge 拟合前也有同类检查，主要数组约 6.94 GiB，不能据此保证峰值[C166][C172][C173]。该条件适用于 CPU 首读，不影响 WF-O。[C166][C172][C173]
- 查 Wayformer nuPlan 的 43 件盲拟合和 39 件应用绑定，未见同类检查，最终连接仍待绑定。[C166][C173]
- 以上均不继承本次 E9 的 32 GiB，如需改线，随各自的正式申请合送。[C017][C166][C165]

## 附表 · 逐颗和合并，毫米 [C005][C022]
B 为冻结校准相对原生，W3 为训练校准相对原生，W4 为 N6 相对冻结校准，W1 为 S 相对冻结校准，W2 为 S 相对 N6，正值均指误差降低。[C005][C026][C022]
AF 沿用原表，日带和聚类带均保留，空缺原因逐行见原件栏及 AUTOBOT_MAIN.tsv。[C005][C022][C020]

### WOMD [C005][C022]

| 颗或合并 | 对照 | 点值 | 原带一 | 原带二 | 判读或限制 | 依据 |
|---|---|---:|---|---|---|---|
| 20261006 | B | — | — | — | 既有主表未列，留缺 | [C005][C022][C024] |
| 20261006 | W3 | — | — | — | 既有主表未列，留缺 | [C005][C022][C024] |
| 20261006 | B-W3 | — | — | — | 既有主表未列，留缺 | [C005][C022][C024] |
| 20261006 | W4 | 13.589 | — | — | W1 减 W2，同支持派生点 | [C005][C022][C024] |
| 20261006 | B+W4 | — | — | — | 既有主表未列，留缺 | [C005][C022][C024] |
| 20261006 | W2 | 1.968 | — | — | 未舍入原点 | [C005][C022][C024] |
| 20261006 | W1 | 15.558 | — | — | 沿 S-C 全分母贡献恒等式，未借用贡献带 | [C005][C022][C024] |
| 20261006 | B+W1 | — | — | — | 既有主表未列，留缺 | [C005][C022][C024] |
| 20261007 | B | — | — | — | 既有主表未列，留缺 | [C005][C022][C024] |
| 20261007 | W3 | — | — | — | 既有主表未列，留缺 | [C005][C022][C024] |
| 20261007 | B-W3 | — | — | — | 既有主表未列，留缺 | [C005][C022][C024] |
| 20261007 | W4 | 14.258 | — | — | W1 减 W2，同支持派生点 | [C005][C022][C024] |
| 20261007 | B+W4 | — | — | — | 既有主表未列，留缺 | [C005][C022][C024] |
| 20261007 | W2 | -0.070 | — | — | 未舍入原点 | [C005][C022][C024] |
| 20261007 | W1 | 14.189 | — | — | 沿 S-C 全分母贡献恒等式，未借用贡献带 | [C005][C022][C024] |
| 20261007 | B+W1 | — | — | — | 既有主表未列，留缺 | [C005][C022][C024] |
| 20261008 | B | — | — | — | 既有主表未列，留缺 | [C005][C022][C024] |
| 20261008 | W3 | — | — | — | 既有主表未列，留缺 | [C005][C022][C024] |
| 20261008 | B-W3 | — | — | — | 既有主表未列，留缺 | [C005][C022][C024] |
| 20261008 | W4 | 18.371 | — | — | W1 减 W2，同支持派生点 | [C005][C022][C024] |
| 20261008 | B+W4 | — | — | — | 既有主表未列，留缺 | [C005][C022][C024] |
| 20261008 | W2 | 1.727 | — | — | 未舍入原点 | [C005][C022][C024] |
| 20261008 | W1 | 20.098 | — | — | 沿 S-C 全分母贡献恒等式，未借用贡献带 | [C005][C022][C024] |
| 20261008 | B+W1 | — | — | — | 既有主表未列，留缺 | [C005][C022][C024] |
| pool | B | 6.536 | 95% [5.254, 7.820] | — | 描述 | [C005][C022][C024] |
| pool | W3 | 6.821 | 95% [5.554, 8.110] | AF [5.265, 8.404] | 甲 | [C005][C022][C024] |
| pool | B-W3 | -0.285 | 95% [-1.036, 0.470] | — | 描述 | [C005][C022][C024] |
| pool | W4 | 15.406 | 95% [13.007, 17.788] | AF [12.513, 18.208] | 甲 | [C005][C022][C024] |
| pool | B+W4 | 21.942 | — | — | 同支持算术点，未见原配对带 | [C005][C022][C024] |
| pool | W2 | 1.209 | 95% [-0.573, 3.070] | AF [-0.986, 3.466] | 丁 | [C005][C022][C024] |
| pool | W1 | 16.615 | 95% [14.385, 18.889] | AF [13.876, 19.376] | 甲 | [C005][C022][C024] |
| pool | B+W1 | 23.151 | — | — | 同支持算术点，未见原配对带 | [C005][C022][C024] |

### nuPlan held-out [C005][C022]

| 颗或合并 | 对照 | 点值 | 原带一 | 原带二 | 判读或限制 | 依据 |
|---|---|---:|---|---|---|---|
| 20261006 | B | 16.272 | — | — | 原生点，无原带 | [C005][C022][C024] |
| 20261006 | W3 | — | — | — | 该域未设此项 | [C005][C022][C024] |
| 20261006 | B-W3 | — | — | — | 该域未设此项 | [C005][C022][C024] |
| 20261006 | W4 | 1.587 | 名义98.75%日 [-1.416, 4.590] | 名义98.75%聚类 [-0.685, 3.859] | 0位置(日/聚) 内 / 内 | [C005][C022][C024] |
| 20261006 | B+W4 | 17.860 | — | — | 原生点，无原带 | [C005][C022][C024] |
| 20261006 | W2 | 5.001 | 名义98.75%日 [2.210, 7.791] | 名义98.75%聚类 [1.775, 8.226] | 0位置(日/聚) 下 / 下 | [C005][C022][C024] |
| 20261006 | W1 | 6.588 | 名义98.75%日 [3.758, 9.418] | 名义98.75%聚类 [3.458, 9.718] | 0位置(日/聚) 下 / 下 | [C005][C022][C024] |
| 20261006 | B+W1 | 22.860 | — | — | 原生点，无原带 | [C005][C022][C024] |
| 20261007 | B | 15.697 | — | — | 原生点，无原带 | [C005][C022][C024] |
| 20261007 | W3 | — | — | — | 该域未设此项 | [C005][C022][C024] |
| 20261007 | B-W3 | — | — | — | 该域未设此项 | [C005][C022][C024] |
| 20261007 | W4 | 2.866 | 名义98.75%日 [-0.097, 5.829] | 名义98.75%聚类 [0.279, 5.453] | 0位置(日/聚) 内 / 下 | [C005][C022][C024] |
| 20261007 | B+W4 | 18.563 | — | — | 原生点，无原带 | [C005][C022][C024] |
| 20261007 | W2 | 4.545 | 名义98.75%日 [1.789, 7.301] | 名义98.75%聚类 [2.038, 7.052] | 0位置(日/聚) 下 / 下 | [C005][C022][C024] |
| 20261007 | W1 | 7.411 | 名义98.75%日 [4.106, 10.716] | 名义98.75%聚类 [3.287, 11.535] | 0位置(日/聚) 下 / 下 | [C005][C022][C024] |
| 20261007 | B+W1 | 23.108 | — | — | 原生点，无原带 | [C005][C022][C024] |
| 20261008 | B | 10.822 | — | — | 原生点，无原带 | [C005][C022][C024] |
| 20261008 | W3 | — | — | — | 该域未设此项 | [C005][C022][C024] |
| 20261008 | B-W3 | — | — | — | 该域未设此项 | [C005][C022][C024] |
| 20261008 | W4 | 3.136 | 名义98.75%日 [1.190, 5.081] | 名义98.75%聚类 [0.864, 5.408] | 0位置(日/聚) 下 / 下 | [C005][C022][C024] |
| 20261008 | B+W4 | 13.958 | — | — | 原生点，无原带 | [C005][C022][C024] |
| 20261008 | W2 | 1.837 | 名义98.75%日 [-0.369, 4.043] | 名义98.75%聚类 [-1.466, 5.140] | 0位置(日/聚) 内 / 内 | [C005][C022][C024] |
| 20261008 | W1 | 4.973 | 名义98.75%日 [2.210, 7.736] | 名义98.75%聚类 [0.902, 9.044] | 0位置(日/聚) 下 / 下 | [C005][C022][C024] |
| 20261008 | B+W1 | 15.795 | — | — | 原生点，无原带 | [C005][C022][C024] |
| average | B | 14.264 | — | — | 原生点，无原带 | [C005][C022][C024] |
| average | W3 | — | — | — | 该域未设此项 | [C005][C022][C024] |
| average | B-W3 | — | — | — | 该域未设此项 | [C005][C022][C024] |
| average | W4 | 2.530 | 名义98.75%日 [0.396, 4.663] | 名义98.75%聚类 [0.738, 4.321] | 0位置(日/聚) 下 / 下 | [C005][C022][C024] |
| average | B+W4 | 16.794 | — | — | 原生点，无原带 | [C005][C022][C024] |
| average | W2 | 3.794 | 名义98.75%日 [1.981, 5.607] | 名义98.75%聚类 [1.755, 5.833] | 0位置(日/聚) 下 / 下 | [C005][C022][C024] |
| average | W1 | 6.324 | 名义98.75%日 [3.973, 8.675] | 名义98.75%聚类 [3.287, 9.361] | 0位置(日/聚) 下 / 下 | [C005][C022][C024] |
| average | B+W1 | 20.588 | — | — | 原生点，无原带 | [C005][C022][C024] |

## 现在需要负责人决定的事项 [C017][C001]
暂无新申请[C017][C085][C088][C001]。原预算按实收自动判定，不放宽、不补签[C017][C085][C088][C001]。未取得合成正控完整验收前不申请 T1，预算不够或异常时保留原号并停。[C017][C085][C088][C001]

```claims
C001 | sha | T5\cl_mainline_next_after1323_20261218\NEXT_KEYAN10_AFTER_CL1323.md | d122b2bd59ac0bd005e3386bb8018a6f473dfa9786bf3196c0da6e73718230dd
C002 | sha | T5\cl_mainline_next_after1323_20261218\CLAIMS_NEXT_KEYAN10_AFTER_CL1323.txt | 132b0d64ef545adc769ca434572afc538ea42da6f2d61ab2c22490097ff963cc
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C004 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C005 | sha | T5\cl1324_keyan10\AUTOBOT_MAIN.tsv | 748e54c6f6055651ea37b327bb23aab696728bb72f7d14184796404aabe4e090
C006 | sha | T5\cl1323_keyan10\SUMMARY_CL1323_r2.md | 18922f5593cc755bd06f9783217821ce6251bc2a919ed590a7cd68afad7d56e8
C007 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\e9_a02_r3\event\cached241.json | 1d16680cbefe5a6d73eda86aa720a2d498b77cc6af71e484cd633a68601da00c
C008 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9691_10.4.42.241\stdout.txt | 48ccbd9b4ec7453238523b70a49b05dce1e0bb5261b9890a5ef6f8b983012c52
C009 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9706_10.4.42.241\stdout.txt | 1f87bb7f28a644898674956af331b6be9a191f75e20239a983f0f3f9de796068
C010 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9693_10.4.42.241\stdout.txt | 50f5b507c32c8eee8e264a26833567a8f5e52fd5f926ed38bb87e1ad8078b733
C011 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9696_10.4.42.241\stdout.txt | 69b317719669e409d4d024b37c8a24e39d8b8e174b92a74f735d58d75f74cbab
C012 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9697_10.4.42.241\stdout.txt | 1164b5fdd2f141abc5b86a9c602c0b1e16122a5d25d9eb8b0b8ed6e26217f55e
C013 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9700_10.4.42.241\stdout.txt | 8f20b5d8c052533ea0f4c21a2fee3488177504f2ee3ce79a2467f9f6c2e988bc
C014 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\e9_a02_r3\event\detach241.json | 37c254237dad510e5efab5c1a8953e07863f51793644196f9bceadb6cfedcec6
C015 | sha | T5\cl1324_keyan10\STATUS_CL1324_E9_A02_r2.md | 3d8c583ec0abec613561b1c94eb17dee5828aad4cb4172ab289510eff2f9c966
C016 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9729_10.4.42.241\stdout.txt | 6e160cb65c906fef0194c7352f4cf2322f98fcbbeddf764ee47ab9ec0f6541d0
C017 | sha | T5\cl1324_keyan10\OWNER_E9_A02.txt | d2a33da4605c3139f1130398c370cc40760c72404ddf1ce5fd49fc88d609f30d
C018 | sha | T5\cl1324_keyan10\AUTOBOT_SWINGS.tsv | 9731577c2ba3efc9c657434a9c701f193036e2a018501a8a8e9306a807cf968f
C019 | sha | T5\cl1323_keyan10\AUTOBOT_WOMD.tsv | 4e160f8749c6b2256e95cef9e564c40af141e7ce924a844f55e01669d3372701
C020 | sha | T5\cl1303_keyan10_mainlines\paper\BANDS.tsv | e522b4c344582e938464cf8411bb5749c98971b2d1e58f7e71d9d3c122c4551f
C021 | sha | T5\cl1324_keyan10\work\rhpnext24.txt | a54f7839d067d7d99f35c111945108771ef01258af02c8cc94d345694c2172a2
C022 | sha | T5\cl1303_keyan10_mainlines\paper\REPORT_TABLE_r2.md | 9400e27c6d3454297ab72aabe7cd183ac561609d4fe06f581de8039891437422
C023 | sha | T5\cl1303_keyan10_mainlines\paper\DETAIL.tsv | c4e6b83dce9bfd2b02c1e9c690a6b96fd906502e93f535d3fbe501dd729bed7f
C024 | sha | T5\cl1324_keyan10\work\compile24.py | c4d20698b6e9a6383fb6da3988a7449d7d3b4833e010aa4c5c09e2a4262acf38
C025 | sha | T5\cl1324_keyan10\work\combo24.txt | e7f3969a0d63e59c9c8a16e52b60b942f2810228d959af0d2caa974006d1a2fc
C026 | sha | T5\cl1320_keyan10\RECORD_CL1320.md | e6a3a4876757d332b40d30d588b7fed81555041869a8d77de346c561394398bc
C027 | sha | T5\cl_mainline_next_after1323_20261218\CALC23.txt | 1758d5534799756b80c924ed601adc549540134839c6bfc510e2b28dbe5269ba
C028 | sha | T5\cl1324_keyan10\figure24.py | 0d22ec01e9409c1c810a919f661cf117d96f16ccd0bc2274f6f1a9cb7e3831f8
C029 | sha | T5\cl1324_keyan10\paper24.py | b9b5eb2f87fa240f72e5b548955609fa4f87d93f55dd064d3b5fb947ec8f3169
C030 | sha | T5\cl1278_cross_environment_review\ENV_CL1278_r2.tsv | 867c95cadd2bc6a0aa2bcd18828f80c8f69425bba8e5daa9161cfe2eb87b00d2
C031 | sha | T5\cl1280_environment_evidence\REVIEW_CL1280_PROCESSES.md | f036306a3a461f35046cc99105068d2ffe3742e5d15e11aca6b00af27be7cbd8
C032 | sha | T5\cl1278_cross_environment_review\GATE_CL1278_ENVIRONMENT.md | 922df640e674c1495c1906afcea2d6a386b5b3ea741b9618229b1ebb4aadaac0
C033 | sha | T5\cl_mainline_next_after1323_20261218\OBS_118.txt | f6806ed7eb2b4a66df3281fa810e3bb1cea55a0606b20bff8371b3e85b2d01c6
C034 | sha | T5\cl1312_keyan10\OWNER_WF_DT_CL1312.txt | 5d814a79caf8016eb0d25ddb7909fde2f6a2c4fc99c5cef6c38f3b104d4b014b
C035 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1324_r3close | 217d46b581875f50a67cb7f0cacaf0fc95844217ebb784287c8d2085b79bb9c5
C036 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9689_10.4.42.241\stdout.txt | da4535d5d50eafac0eeb6e2f626d35fd19b821911c64e7d6374e10b4c73111c1
C037 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1324_bytes | 737fab866231d8c44360d07756a561a48a47caa4bded1ed0781fec3c8dd8470e
C038 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9688_10.4.42.241\stdout.txt | 75a8553d31b717eed48c019b30a760d9ee434a349f6895f56a7abc0b35fdf4df
C039 | sha | T5\cl1324_keyan10\work\admin_audit.txt | 3080f197cf43bfaac8673ebe403cabee1fc048856cd23d5644aa97dfc4386b2a
C040 | sha | T5\cl1324_keyan10\work\forecast24.txt | cd6e845cbc1af5bfb772d8db948c877d2b3c75c646556fb9ea259c0481431a77
C041 | sha | T5\cl1324_keyan10\work\forecast24_r2.py | d7e81089e4f00c8d416d5fe961d0e5d657cbf523789af169e2cb868276f27ec6
C042 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1324_pane | 8bdfc9cd61db9da74250f230868a3b5973576f20abf7c1f4703cd7aa84f3a8c4
C043 | sha | T5\cl1324_keyan10\work\DT24_disposition.txt | 70da5ab76c826eb410496d6c1ac6a03b6431a2fd6cfbe191f343a99fd62e8eac
C044 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9690_10.4.42.241\stdout.txt | cae60b07aa372cf5b825c31231b5fb84556e19f74a799082a39fec317ec4d9ef
C045 | sha | T5\cl1324_keyan10\OWNER_ACCEPT24.txt | d6fa2b05dc73efec7fd3a6420c6b65d7aea9d8762e6aa08194821cc05e2c01b0
C046 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\receipt_bytes24.py | 79a1e21ad83ef673610f69da9a926323740d3b29c76474247d7b0be6efa431cb
C047 | sha | T5\cl1324_keyan10\work\B4_SCOPE.txt | bd2ff27090fe307373d23dc80e9b610658a18d33d0bcf765da11e5c3f3a843f0
C048 | sha | T5\cl1324_keyan10\OWNER_E9_24.txt | cef56dcfca4b2cdb87f7f48fe9f0e114656d6c158dec2c9d07009462ed62125c
C049 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9698_10.4.42.241\stdout.txt | 20af9ac6eae2bcb8bd7938969265468ed8850662f9adae636283acbf65af4d0d
C050 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9699_10.4.42.241\stdout.txt | 2670a3a461e108a1164a556234f16fe79f1f61335aebcf987ab93ee30a9b8c94
C051 | sha | T5\cl1324_keyan10\work\wf22_24.txt | b205332aa9c93b11bf1144138a13173e15f97cb0098f11ad218f0a039fdd934c
C052 | sha | T5\cl1324_keyan10\work\cl28_24.txt | 725b73d3e84222da0931d56938022ab9493e74da136ffc3e81d551fb97f82fb0
C053 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9702_10.4.42.241\stdout.txt | bc5172397a83964bbd43485f381c8e8ebaf933b41ba00bd5a3b8d84f0585e61e
C054 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1324_deps118 | a9708d68e798f89e2c511bdb6dc56e98ccab3e022d0309747752ebe2e7d17b3b
C055 | sha | T5\cl1324_keyan10\work\rv44_24.txt | 0cf9704c77e2f783524dde9efe46b83c260d847512afe4dcdbaef68ae2f8b79d
C056 | sha | T5\cl1324_keyan10\REQUEST_DENSE_CL1324.md | 618d2362278b5def271313d58e067619b38c0e3c59490024efe0c9a544c8a036
C057 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9711_10.4.42.241\meta.json | cc48c24a5caad6ba3edd1644b5bc1adab1121a4596b167c36c4d31a70025be54
C058 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\e9\event\issue.json | 42d119096a3311970adafb5f67c8cc17547ec843a74620cb1b60415b4a1e942f
C059 | sha | T5\cl1324_keyan10\work\guard_e9.py | 568d23fcef6d3b4fe3ab1e279d2524b54d408ba7c8369f764b1dd6684c330f49
C060 | sha | T5\cl1324_keyan10\dense\stage_e9.json | caff18c3c0ec016e380295864d78836a254a677371400482e3d60baae8b3675b
C061 | sha | T5\cl1324_keyan10\dense\grant_e9.json | 732df0098385f7a0822324b3d90a81de7f661378aaf56fa35a668b7df8b62e9a
C062 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\e9\event\transfer118.json | 28c766700149878ef6313006af04e7b56c89c2cb2c4bc02cc95f4cbfc2aa6b29
C063 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\e9\event\transfer241.json | ceb9c5dc2cc95223e9065faa7da7cde940a30b49fe256f00ae8538679dfac690
C064 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\e9\event\binary-exits.json | be5a8596193c00fbdf9d0e7da3e02153306bd6c6fe63f1da2b083756eaffabf8
C065 | sha | T5\cl1324_keyan10\work\events24.py | e7f6d36587020e0c145cb1dabf4e9041bb3624e8a40f6cf12a37d0004805845b
C066 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9713_10.4.42.241\meta.json | fe8cc61e8215a469b6909a77e1f38834687a10c2159395c79287f693d57fd708
C067 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\e9\event\detach241.json | 95228dc95034030d6542a5344710f5393da325c0978a31badcbe2fcb07d55f45
C068 | sha | T5\cl1319_keyan10\k6r3\series19.py | 3414480367a108bb27e4ff2c5111b0ac9a81e6e6c9fd1a5dde1409acb3334bdd
C069 | sha | T5\cl1324_keyan10\dense\runtime24.py | 93ea7aeb1c158dbd1c54e6822e352ecec0e8f96c5779eeadd7ded5b1688838b5
C070 | sha | T5\cl1321_keyan10\adapters\budget21_r2.py | 364b61a3bc44ca8186e2fb4cf1555417e452d12cb32e66491fdcc4831843cf10
C071 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9714_10.4.42.241\stdout.txt | 98bdf920e34faf238eaf721d312f4b9694c996c5134394acc4fc245867ab2b44
C072 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9715_10.4.42.241\stdout.txt | 03f7569936c9a10f33a35bb8c4f7f65def2d9f638127cab1103837a5c5eb3bcd
C073 | sha | T5\cl1324_keyan10\work\terminal24.py | 6f1285322f908fb35f4282179a3e2d5a3eff3e88b64dc4a3cb138cb1809d5945
C074 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9715_10.4.42.241\meta.json | b710d49f5b9bc8d900d850db278df7eb9cb5f077e4fc9faa5f9c6fe423da992d
C075 | sha | T5\cl1324_keyan10\dense\numeric_r3\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C076 | sha | T5\cl1324_keyan10\dense\numeric_r3\k6r3\capture19.py | a35a709093f17400952ff4894faea46b85293f9755069906d4fe1c56fb32c512
C077 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9714_10.4.42.241\meta.json | 0cb8bcf2985e21eae69569ac35c077707dc30084f10d1122977234865908e9e5
C078 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\e9\fault_admin241.sh | 22ce68b61b6f4ee0590bd52268d762b2db131f4e9dbab7e8d06617f934d4099a
C079 | sha | T5\cl1324_keyan10\dense\authority24_r2.py | 8be8491fa736845a6a98fb22f4807d59a5f877ba273a96c8a1ea31a6c80a7a03
C080 | sha | T5\cl1324_keyan10\REQUEST_K6_CL1324.md | 55ce6c39797f8aa1cc114ed57d27f3564d05fb5bc0fe3108f59df3af6e18c658
C081 | sha | T5\cl1324_keyan10\CLAIMS_REQUEST_K6_CL1324.txt | 698d066a79408a1ab6f7141ede982f5c052be2e995d0c13caaf879ad3e5fa70f
C082 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 86a21dc86c56e60a3065a674b97ef1758e834a86cc1b1b23cbd851f6accc9707
C083 | sha | T5\cl1324_keyan10\work\rv83_24.txt | 80f093ed9006314f8de44cf814767fd594f0793bc57f0d511b1bf0c2c0535e3d
C084 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\authority24.py | 781183ac706f127d408784931d5fbb4631d4810244fd5c1cc02ce4cdf3486d95
C085 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\e9_a02_r3\worker24.py | e6134311395420c5377391087615ef1af5da6dcfd305d88ea67ee2e3afbfdd3c
C086 | sha | T5\cl1324_keyan10\work\rv82_24.txt | 0b4066ddf75f8d62ca4039237e7d9d10190288a9a65cb855c67f15bb9951b7d7
C087 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\series19.py | 7d824dba106d9ded8785845cba078cad32a369b8037c70a18bf691e0f8eee231
C088 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\budget21_r2.py | 454af4eb3849f0c97e69e46c05374e49416fccf9ce9989982b2a6c5ab2573873
C089 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\e9_a02_r3\admin24.py | 9d3b95b34f933c0606585a00e9d0cef603bbe82fcb09a560db35c3d7492566e9
C090 | sha | T5\cl1324_keyan10\dense\numeric_r3\k6r3\bank19.py | 8c8aca011b5de95f48ab8ddf290e669f4180df668e71181c5a2eb6ee2fab84b1
C091 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9722_10.4.42.241\meta.json | b053ffe49bcb53f01fc7dda6c600a667efcf434a42c104ab9409e1f0a9143f25
C092 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\e9_a02_r3\event\issue.json | cf802ff663bbbeae09f341d2dcf84fcbf18fd62740afabc99cc97adc27823980
C093 | sha | T5\cl1324_keyan10\work\events_a02_r2.py | 2c521bf1d09d82a7dd3e32f38db2214a72a7a2edaa09af5486a1e5491a3b2afd
C094 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\e9_a02_r3\event\binary-exits.json | be5a8596193c00fbdf9d0e7da3e02153306bd6c6fe63f1da2b083756eaffabf8
C095 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\e9_a02_r3\event\transfer118.json | 018006f8ca18a217d9da1403afe30b56ec088842b4cdec9a44cf82f22701dbc6
C096 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\e9_a02_r3\event\transfer241.json | c78d4d6604edc08fe903cb34e4167d03f76be485d77e6a6b86d545019170e5b5
C097 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9725_10.4.42.241\stdout.txt | a2c75dd2e960e460ec9fcec862d3f352e90c7ad4a356541636ac0ebc73f665a9
C098 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\e9_a02_r3\event\timing241.sh | 179763ef91039b867a438d9a92414ce256f05138e6d6ffb5c98a4ea4b6254163
C099 | sha | T5\cl1324_keyan10\dense\grant_a02.json | bcab549e2c1bd982922a8c476040ed7cdcccee91bf0f02262203b42cdd84c69c
C100 | sha | T5\cl1324_keyan10\CLAIMS_STATUS_CL1324_E9_A02_r2.txt | e6af726146fc51f3eea0366cf450186cfc7904f58c12638fe1bcd1ba2ffb3bb8
C101 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9728_10.4.42.241\stdout.txt | b8cd377d3328347919ecb2831eacfbd291010106737c40c3fba09c779eb3a3fe
C102 | sha | T5\cl1324_keyan10\dense\closed_k6_24_r2.py | 2ad5a9fff58ad1e86cf697e9fb125acc0b2ed9696c5c0b6b725632021e71fc91
C103 | sha | T5\cl1324_keyan10\work\mt56_24.txt | 5c55e5fdc63e7aff69399071e76cbf79b516b05b745b90f3d734a5631cbbcf8e
C104 | sha | T5\cl1324_keyan10\PC_OFF_241.txt | cb79ea61a8992450516029dbb4a0a6e56de596f2575812879d4b742a41e53d49
C105 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9730_10.4.42.241\stdout.txt | db08ea9442251a0e251579e457bc4b3d5d5a1af856b1674f608ec085523a5352
C106 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9730_10.4.42.241\meta.json | 4b8c4ad0a3213b8209a6502374f0d88cb68fb7c47239130020c40609d345069b
C107 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9692_10.4.42.241\stdout.txt | e62fdf0a63e47f8963b7dd29f67982293463fd15ee91788c56e17e695d407e81
C108 | sha | T5\cl1324_keyan10\work\refresh24.py | d81e4d169434b60e93cf194b1ff2eaac6fcb187056d60ae81f06b498e3327f9d
C109 | sha | T5\cl1324_keyan10\work\rhp10_24.txt | 95c5959c615d288846e43145f4c24b84355971516a444ab602b7c3804af7dfe9
C110 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9703_10.4.42.241\stdout.txt | fa89c0a1b352f53d498530757ea7e31b6d9cd252e3841c63cb92c18e911ff50c
C111 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9704_10.4.42.241\stdout.txt | 506fcd4027edd886494293e3c027fd66ad760d85f1ced2b4354dbe7c240d6054
C112 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9705_10.4.42.241\stdout.txt | 99e0b4a7ff1c906ed7a1090c7130a4fc17091aa87181f337e4152e73e66e8a78
C113 | sha | T5\cl1324_keyan10\work\wf40_24.txt | 1c00a618d2a2e10f4e260650408ece2cf9f2e57722f0a8eb118204fa931248b0
C114 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9684_10.4.42.241\stdout.txt | dcc42b3393e61d0bdc1e055b9a27e406f7763b4f88bedd26d556710e9188002c
C115 | sha | T5\cl1324_keyan10\work\cl47_24.txt | afef628ac8cce4ef5d8e0820c7b00aca368e4e613f089c93cc05039f7e86cbf9
C116 | sha | T5\cl1324_keyan10\OWNER_HP24.txt | aaa216b6e4dc8b6c129a557554d48b14fc43b9cf1c7a064c81ac0c8992d6a11d
C117 | sha | T5\cl1324_keyan10\work\mt43_24.txt | 4a1851efaf602d8c4bd2eca7dbd6d9dc2170509b8bfa49b147cc0f855d58a508
C118 | sha | T5\cl1324_keyan10\work\cl40_24.txt | 658b45eaae0f72eb015973b091f4abff85d6cb883124a53c353e23a10a3adb8a
C119 | sha | T5\cl1324_keyan10\hp\event241_r2.py | 8dc54bbfc1670ac8d8853c261fe67d75a69c3f5461d96c1775d4c9e4322eb536
C120 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\collect07c1312013.out | 8230d5f2d97dd3ec8a994f0a47cb2d797c078a78361a269da93de36b58888b83
C121 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\handoff139\handoff.out | af6102a9e9d6378d9aa5360963f1c92b68325d5f7de5b59ac283de60e597d648
C122 | sha | T5\cl1324_keyan10\work\mt19_24.txt | 4cde67df78119dbd1b80310aac42743d405c8f38b53c1d6d27ae30319c57bfb3
C123 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\c1312014_139.out | 72398a64795b3d799fe1f1a0d474bad8826f851999e1c492c647dabcc1ae57d6
C124 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\c1312014_139.json | 763b23eb6e767b42a263251be512f5832fb6e1c59e5861179ebe42321b2f14da
C125 | sha | T5\cl1324_keyan10\work\update139.py | 6c6337916151082bc98fc524d0436174f5f3d71ebedbbd4a430002fb89fac66e
C126 | sha | T5\cl1321_keyan10\SUMMARY_CL1321_r2.md | 917dcf405f93924d9a480b1370c2211642fbef3fd807907fbf7f6c20cfca5a11
C127 | sha | T5\cl1307_keyan10\REQUEST_HP_CL1307.md | 12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672
C128 | sha | T5\cl1321_keyan10\OWNER_HP_BYTES_CL1321.txt | 2441bfab72f3310e7d4eb49bbd8389ba9a1da5480fcc4012ddb945bde0c09d1c
C129 | sha | T5\cl1323_keyan10\WF_AB_DRAFT.json | 49d456613a9303dee8f4ff5c944643bd8eb82fe5414c9e55b6124afbe6e283fc
C130 | sha | T5\cl1323_wf_origin\HANDOFF23.txt | 5398246ffbb47500d265d98836be6f7f05e72939e265ae8c3f59c8e3f95d41a8
C131 | sha | T5\cl1324_keyan10\work\wf53_24.txt | 018b18beb62daf33f5ce2b546ab29b0c6bad7dc21434c141ee01be673f6a4102
C132 | sha | T5\cl1324_keyan10\work\rv54_24.txt | d63fe91b6050f1c950ddbbb6422daadc8964bc59a65cc0a726b1166a5702ba9c
C133 | sha | T5\cl1324_wf_origin\operator24\schedule24\HANDOFF.txt | 33fcd8aeff2fb7716a34ac62a6c651a490d0a8a1d9c6b0fe074558c4988421ff
C134 | sha | T5\cl1324_keyan10\work\rv60_24.txt | 93c3c5e1015bb08bba18d1a11350ec0c63cfdbb23ac3f78089646a25f1fdd3ed
C135 | sha | T5\cl1324_keyan10\work\rv63_24.txt | b3678b1b0e2ca018f276f29005cda6413ffb2e3545bb70c4c71bdf6937b7be60
C136 | sha | T5\cl1324_keyan10\work\cl60_24.txt | e5b1531293acf3561694931d6f76599b87a731d7b18bed012c951003c819ff59
C137 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9716_10.4.42.241\stdout.txt | 943955238d0d8a1fb5beef3558aba01331aa57a65cc1e11ab5c73c9ed50beca7
C138 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9716_10.4.42.241\meta.json | 13af7f77871de26872f5f4ff8066a11725aead79509e8615b3483c77935ccaba
C139 | sha | T5\cl1324_keyan10\work\rv66_24.txt | 064774c0861b73098498f5a7ab189b42dfb677674beb7e54fb15fd1538911c83
C140 | sha | T5\cl1324_hp_origin\parent24_r2\coordinator24.py | 33b11c2d7ee13271aa2ba49356495a25835bb037bae2a51889ad73dd595daf91
C141 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9717_10.4.42.241\stdout.txt | e881ef2461e17d0c4764a9d88820530ba25d58895fed07a12d502cb32b6c9b19
C142 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9717_10.4.42.241\meta.json | 3e33c19e30f35ad245097d3da1f48f60ff064c03f344b8369765d2480ccb6a9f
C143 | sha | T5\cl1324_keyan10\work\rv78_24.txt | 5a51880387931b7592eab01357101351ab9a950c4efc36dd55f3ac8bb04ad02d
C144 | sha | T5\cl1324_keyan10\work\cl76_24.txt | b5d4b8d0824c9d38baa20484fc3578678e9c49adf74bd4bbb11cd571fa3fc954
C145 | sha | T5\cl1323_keyan10\paper_routes23.py | 69aa79a3c1a34a0d64b944d6147c48939dd30968f35cb423d8ba78cfadbffbec
C146 | sha | T5\cl1324_keyan10\work\mtfirst24.txt | 80067ac58d758fc69e16067934ab19f54c2732097202c232ecaefc05664c854c
C147 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\INTERFACE.md | b002a161101c1182e325a294dfb4234880538eae41f0768a423ff15f5edaac2c
C148 | sha | T5\cl1324_keyan10\dense\t1_receiver24.py | 568a65e62f73173024f55c4e686633624af1eff03d63cb34fc6c8d9c067fcc97
C149 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\t1_later\LAYOUT.tsv | 14ce4545b25aac7713fb4156a70e476b912d1f14fba5f7ddbc7ac7f4379ac8c8
C150 | sha | T5\cl1324_keyan10\work\mt41_24.txt | 22e989f6f72899b520d5c0de07ae30d14a18228dcd5f05d303b84b5a88e403a7
C151 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\t1_later\registrar_candidate\registrar24.py | 472f85811f227c6f410d2da99046a909b3555c47d4b510fe508283f76ecd0516
C152 | sha | T5\cl1324_keyan10\work\rv53_24.txt | dab620d9a4edfcefd004014a4ff8aa233907cc13d3a61bda3d8b402e3eb5f4a2
C153 | sha | T5\cl1324_keyan10\work\rv71_24.txt | a6f3fc8e58c7ed5b95103c2aeed15c730465c6de9f3a0e0f1bae8020970ca75f
C154 | sha | T5\cl1324_keyan10\work\mt67_24.txt | 4cd4d467df6066e39f0c4c533c83f3ffe45721e4d4e705263bfe73de3273779f
C155 | sha | T5\cl1324_keyan10\dense\t1_prepared\scope.diff | e30714e5d7350b3a3f948eb1873338bfcebd8f9f95961b0dbecfe8570f40b5f8
C156 | sha | T5\cl1324_dense_t1_source24\PROVENANCE_CL1324.txt | e3ba749b608966570f3ed78c19a499e3685b9f8b86a563193afb160e0d4bb0c3
C157 | sha | T5\cl1324_dense_t1_source24\SOURCE_SCOPE.txt | b9b146898ef8182eb7c7398bcc0544d19d69152da3a5789382d0d69471fc654c
C158 | sha | T5\cl1324_dense_t1_source24\provider24.py | 06cdb371f43a360f655cbb0ec686327a4548c74f836a9bc229a6179d3ee72372
C159 | sha | T5\cl1324_keyan10\work\mt65_24.txt | c57da1cb5024180c41268982603b4c1c6c1fd5d255056cbbb4662aca74c488cf
C160 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C161 | sha | T5\cl1324_keyan10\work\incident.txt | fe672b1de6458d5e66742c18b897c66050dc490ee1fdb5f07458018b78025e25
C162 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9701_10.4.42.241\stdout.txt | c0804b18b8cb3ed5abe61f4c6902d6722355bfd140a0c1dbba15e78e16213c06
C163 | sha | T5\cl1324_keyan10\work\wf38_24.txt | d69b39ba998ae056f1c02eafdcc3c8d6fb30165436fb39048dea3e25de6e067a
C164 | sha | T5\cl1324_keyan10\work\accept_review.txt | d30be4e2c7410f8cc4f757de660c3bdedf569156e98ed25a0a1685f30e56c1e8
C165 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\RSS_SCOPE_CL1324.tsv | 6117de89f3bd1378fe01d26b4c0fc58b4bf3ed24bc47a224e58ad32e9b8478e0
C166 | sha | T5\cl1324_wf_origin\resource24\SCOPE.txt | b0802e798070cf37f66f21dc0f3201cd0f1c429581bfd4fe627dd612274fce6a
C167 | sha | T5\cl1324_keyan10\work\mt82_24.txt | 3046bec88e88bb6b9f01b089a9ffaa6688556efada914ae36f4d2f468e43c395
C168 | sha | T5\cl1324_keyan10\dense\t1_prepared\entry24_isolated.py | 6be66bfe2fdbd26b15f8609f7f3602e0b474c08a1c55f92a419e2655d725c856
C169 | sha | T5\cl1324_keyan10\dense\t1_prepared\registrar24_isolated.py | 6a9cc0120a091e6f156fa3ef3212bb61864a2231a821f94812c2106a79b80ff1
C170 | sha | T5\cl1324_keyan10\work\mt83_24.txt | 9b90d0f125a25440e9a679be0b8af4efc56c3fdbffe8fa455c6d594dd38e0ec7
C171 | sha | T5\cl1324_keyan10\work\mt84_24.txt | 4492334b480909668e417cf0bb06eb9d75460a6b4c5c7e6bb6e483010e5e4e70
C172 | sha | T5\cl1324_wf_origin\resource24\plan_only.py | 6d30b3c2460356d6a239c04aa1fc083745dca505c997397545e588f86c304b36
C173 | sha | T5\cl1324_keyan10\work\wf82_24.txt | 7845971d4318250a8c311a6847604e168611fdc4cd8936740d78ae8105388051
```
