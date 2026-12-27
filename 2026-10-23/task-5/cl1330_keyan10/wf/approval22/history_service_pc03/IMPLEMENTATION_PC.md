# Wayformer 历史首段交接实装方案

Tier 0 - 本机接口审阅稿，非执行单。缺少真实受托能力时保持未发。
Action: none

## 决定与边界

建议采用双端各一名原受托人、各一个本段监督和本机桥，PC 前台负责双向转发，另由原受托保管人核 PC 外层退出并采纳。范围是从 241 的已收投影向 142 交一次历史。下文描述待批的接法，不设新账户、常驻服务、凭据体系或自动后继段。[C01][C02][C03][C04][C35]

**当前不能实发。** 原投影收件没有传输权，原导入单也不涵盖通信、造钥和研究输入。PC03 处于接口审阅阶段，原专项与主线联测均用替身，覆盖重叠，不能相加。此稿未重跑这两套，未开网络或实物。[C01][C02][C04][C06][C07][C10][C32][C33][C34][C36]

| 所需能力 | 已有可复用部分 | 实发前须由谁提供 |
|---|---|---|
| 许可与同段确认 | Order、barrier 核字段、摘要、前序、角色、同一对公件和两份 GO | 主线依原权源核准精确范围。两原岗各自认证本端、对端和本段，并各自给出一份确认。PC 不代签。原登记端须能核签、查撤回、登记和防重放。[C03][C10][C17][C27] |
| 双端保管 | PC03 调用 claim_once、capacity_lock、读回和保留接口，原 phase 和接收代码处理本域落件 | 两端原保管人各自提供真实锁、卷账、独立预算、即时实余、截止处置和停止记录。内存替身不承担这些职责。[C10][C18][C25][C31] |
| 实时交接 | 原 ends13、通道和 relay30 已处理端侧数据、帧序、确认、流尾与作业退出 | 须有经原权源认可的行政会话和两条专用二进制作业，前台交接原始句柄。现有两个日志口没有这种接口。[C08][C09][C12][C13][C14][C15][C16][C17] |
| 独立收讫 | PC03 按角色读取外部退出证据，核暂件并调用带条件采纳接口 | 原岗的外部等待者证明真实运行身份及退出，独立 PC 保管人核最终状态。现有代码没有提供现实中的身份登记、跨进程见证或最终原子登记服务。[C01][C10][C11][C32] |

## 谁先持有什么

**行政联系先建立。** 由原 5 岗管 241、原 8 岗管 142。两原岗先各自取得本端本号的独占登记、撤回和超时控制。启动监督时，原父端保留该监督的真实进程句柄。两端与 PC 的公件、GO 和退出凭据只经过原受托人认证的管理会话。原岗分工沿用，谁有权代表本端确认须由原授权方独立点名。每端各保留一个本段管理会话到退出证据交还，和数据流分离。此能力须先证实存在或单独获准，不能以两端同名系统账户、文件摘要或 PC 汇总替代来源认证。[C01][C03][C10][C13][C17][C19][C20][C21]

**两端先独立进入。** 两受托端核自己的许可、独占、程序、根和容量，各自原监督启动本段子端并持有等待权。241 用原 tmux 下的隔离进程，行政锁与原 phase 持有的 access.lock 分开。142 由原保管端在原软件根持住 access.lock，独立传输进程沿原 venv。两侧保持原解释器隔离、禁卡、禁转储和禁密钥日志。241 走 bind241 与 ends13.enter241，142 走 bind142 与 dependencies142.enter142 各一次。两端先分好监督与工作进程，再由工作进程创建本端会话对象，公件在原进程内发布一次，私有部分不跨进程。监督者不留数据柄副本。[C10][C11][C13][C17][C18][C19][C20][C21][C30]

**先发布，后等待。** 两端不等对方先准备好，各自先交本端公开记录。各岗从管理会话收到按 241、142 排序的同一对原记录，独立重建 session，核本段订单、两许可和公件来源。确认内容共同绑定 order 和 session，各自绑定 host、本端 permit 和 go。每岗核好就交本端 GO，不把先看到另一份 GO 作为本端确认条件。两端与 PC 分别核两份原 GO 并读回本角色 spent。两端均在启动前核定 `required_free_bytes`、`required_inodes` 及独立 `capacity_sha256`，按本段增量加同卷未体现承诺计，在核销前按原根实余复核并留额。142 在 take_pair_once 前复核并写 receive_history.access.json，241 则在取得句柄后由原 phase 再核并写本端 access。即便某方早到，也只能等待同号关联，不能自行发送下一段。[C10][C13][C17][C19][C21][C31]

## 避免相互等待的接点

**端侧等待点。** 每端的 `take_pair_once` 在本地登记锁下独占本号桥接落点并登记待接状态，由原管理会话回报该状态的认证摘要，然后才等待本机桥。此状态表示已核销并能接入，不要求桥已出现、正文已读或历史已传。发布后释放短时登记锁，保留本号占用及本地等待柄。两端都能先完成这一步。等桥期间保留原工作进程及会话对象，不能另起端点。若此时中断，142 可能已有访问记录，241 可能只有核销记录，两端分别按实留置。[C10][C13][C17][C19][C22]

**PC 启动点。** 原 PC03 的 Live 构造完成时已经过 barrier。approved_binary_handles 会先调 authenticated_runs，再调 binary_jobs_once。若后者才创建作业，前者就无法拿到真实运行身份。拟在原 Registrar.consume_once 与 join142_pc.relay_one 之间放一层经独立认证的本段适配，遵循以下顺序。[C10][C11][C12][C14][C15]
1. PC 原受托前台进入内层 consume_once。得到 live 时，再比对独立核准的规范 spec、订单、原两许可、同号公件、GO、session、PC 核销读回和两端待接证明。此时尚未向原转发程序交出 live。[C10][C12][C14][C15]
2. 原前台先核自身运行身份、指定可执行文件、主机绑定及完整参数，按分别获准的原两端命令各启动一个二进制作业。两条作业都要发出才等接入，不能等第一条传完、出首帧或退出才发第二条。实启后逐个取得本次 PC、两监督、两作业、两桥的真实引用，引用须落回原始进程身份与本次启动凭据，不能仅凭进程号。参数预先绑定固定入口与本号，不把依赖两份参数摘要才生成的 order 摘要再写回参数。[C10][C12][C16]
3. 两端本机桥接入后各自核同号、角色、受托身份和进程归属，由行政面独立交回接入凭据。两端均已接入后固定同一份运行登记，适配层才交出 live。authenticated_runs 仅读固定登记，binary_jobs_once 移交同批仍在运行的对象，bound_job 核原句柄，禁止启动补件。若一侧未就绪，停在本次已到位置。[C10][C12][C14][C16]
4. 原 join142_pc.relay_one 接上述登记适配，沿 wire13.Single、custody.relay_stage、relay30.once 运行。原 bindings.relay_pc 直接创建 Registrar，未包含这层实启动逻辑。此处提议单独绑定外层调用点，保留原文件与 PC03 代码，不在读回函数内藏启动动作。[C10][C11][C12][C14][C15][C16]

**数据柄归属。** 拟用每端原私根下本号独占、限本机的一次性 Unix 流套接字连接工作进程与桥，前提是获准该路径及原服务能认证对端。桥在本段专用作业内，以无终端的标准输入输出并行搬运不透明字节，工作进程从同一连接取得两个不同的读、写流对象，交给原接口。桥接身份确认通过本机受托管理面完成，禁止在二进制流头加任何握手前缀。桥不生成公件，不解释成员，不复用 tmux 终端字节。两端桥互不直连，PC 只持两条作业的管道。两条作业按 241、142 顺序交付不缓冲的二进制管道。原协议由 142 先发 READY，逐块双向确认，发送端等待接收端核完并返回 ACK，再走 SEAL 和 FINAL。各方向须能同时读写、处理短写和背压，传输等待不占用行政通道。[C03][C10][C13][C16][C17][C19][C22][C23][C24][C25]

**审阅限制。** 本机套接字、适配层和外部等待者均为待核实现。若原服务不具备管理会话、桥接和真实作业交付，不能假设已存在。不能改用转发端口、日志口传内容或跨段常驻代理来补足。[C03][C08][C09][C10][C12][C16]

## 退出与采纳

- 两个工作进程各自走完原收存、确认和闭合，按各端原调用关闭数据柄。桥按方向排空已收字节并关闭写侧，禁止等 PC 对账结论才关闭。原 PC 在 FINAL 后关闭两个作业的输入，再等两个退出和空尾。首个等候动作不能要求对方先取得最终行政回执。[C10][C13][C16][C17][C18][C19][C22]
- 原监督按同一子进程的实际退出状态和私域独立读回写 terminal.pending，不向 PC 发布。241 按原 phase 的 SystemExit 取实退。142 在私域重建并回读，经原端封存闭合记录、关闭句柄后才写阶段完成件，project.ack 单独不足以交接。端侧另有实际等待监督的原保管人。桥由专用作业的受托父端单独等待并留证，不能以 SSH 返回码代替桥或监督的退出。桥父端不得保留会拖延流尾的读写副本。两路作业由 PC 前台按原句柄等退，原始等待凭据由原受托登记端核回。[C10][C16][C32][C33][C34]
- 每份退出见证须绑定 order、session、角色和原运行引用，监督及 PC 还须绑定登记已闭与暂件摘要。原独立等待者须同时证明实际退出、退出码和无停标，退出异常和晚失败都不能发布该端终件。PC 按 closed_role 核作业、桥和监督，再由 read_released_terminal 交出核符的行政终件。两端及传输对账齐备，也只写 reconciled.pending。[C10][C16][C32][C34][C36]
- 原 PC 保管人从前台进程外等 PC 实退。独立采纳角色通过 accept_pc 核同号暂件、运行登记、两端退出及无停标，离开其核验上下文后才交原决定登记端。该端须在同一排他动作中复核授权、实退证据未变、时限、全局无 STOP 与未采纳，写入并读回决定。暂件、函数返回和独立结论各有自己的证据。最终写入不明须保留占用待原岗裁定，不重复采纳。[C10][C32][C34][C36]

## 审计与待签路径

| 位置 | 本次须独立点名的范围 |
|---|---|
| 241 原根 /home/thsxw/wf_nuplan_7b_241_a01 | 原 code、inventory.json、authority 下原件及新 send_history.json、原三段许可与 access、done 和停标、原环境与固定来源、实比和投影元数据、控制件、cache/INDEX.json 与清单绑定的全部分片。须准按原程序核成员后再读发送。新增 send_history 的 access、ack、transport、done 或 stop。原 H5、原场景、模型和标签不在数据交接范围。[C04][C05][C10][C18][C19][C20][C23][C25][C28][C38] |
| 142 原根 /tmp3/thsxw_wf/wf1206 | 核安装凭据、原软件、身份与锁，另核 receive_history 许可。新写 project.intent、cache 和其中的 INDEX 与分片、common_windows.json、SPEED_WINDOWS.json、B10_ORDERS.json、inputs.json、project.ack、project142.json、receive_history 的 access、transport、done 或停止件。须准逐件回读、CPU 重建及包括 torch 在内的原传递导入。原总动作数仍沿投影凭据。[C07][C10][C11][C21][C22][C24][C25][C26][C27][C28][C29][C30] |
| 两端新增管理落点 | 拟各在本端原根的 `authority/<本号>/` 下独立分隔，含排他登记、容量与保留、spent、本机桥接点 `io.sock`、终态暂件、真实退出与 STOP。需事先核目录模式、短路径长度、同卷归属、落件名和读回。该处为拟议权限，尚未建目录或确定本号。[C03][C10][C18][C30][C31] |
| PC 原受限保管端 | 只拟按本号保留经准的行政登记、占用、程序和命令摘要、运行引用、退出见证、暂件、停止及采纳决定。PC 的数据柄只在前台存活，原独立采纳岗不接这些句柄。原软件目录内不放真实登记、许可或传输件。[C01][C10][C11][C12][C14][C16] |

**原日志口保留原规则。** ssh_log.py 和 ssh142.py 的第 43–58 行或相邻行将请求、输出及错误保存，命令同步返回，不交付活管道。若另准短行政调用，仍用原编号、请求、时间、真实退出和摘要。请求与响应必须事先限定为可落盘的固定行政内容。不可把公件原文、授权载荷、凭据、私有记录或密文塞进这两口再删日志。[C08][C09][C16][C17]

**二进制口另批。** 拟按原审计制度在发前独占登记各次请求身份、原参数摘要、操作角色、阶段、主机和起时，完成后补退出、末时、双向帧计数、字节与摘要、EOF 及停止类别。密文和控制原文不落 PC 日志，错误流非空只作失败并留准许的行政证据。原包装器自身不能按此方式工作。若不能获准数据口的独立审计方式并建立与原行政编号的绑定，保持未发。原程序的主机校验、可执行文件来源、参数摘要和禁转发要求不得削弱。原 PC 作业要求错误流为空，禁止另一个读者先清空错误流。阻塞、流尾和时限由独立监督兜底。[C03][C08][C09][C10][C16]

**失败留置。** 本号任一角色遇撤回、超期、非空尾、断流、证据不明或身份变化，即通过独立行政面冻结本段。由实际持有人按本段明确获准的权限中断自己的阻塞操作、关闭所持句柄并收集真实退出。未获处置权或退出不明，保持待裁，不推定终止。各端留实际形成的登记、保留额、spent、半成品、暂件和故障类别，未消费一侧也不补发。容量按已落盘、未兑现与未归还分别结算。尚未写访问记录时原阶段异常处理可能没有停标，仍须由外层独立记录本号 HOLD。原轮次、权重、后继阶段及其他任务不动。[C03][C10][C14][C16][C18][C22][C25][C31]

签发前尚须核准全部实际脚本及出处、原受托角色和来源认证、确切参数与落点、每端管理调用次数及两受控作业、容量和时间、异常处置与独立采纳权限。当前未取得这些证据，不能从此前导入、投影、代码审阅或替身推断可发。[C01][C02][C03][C04][C06][C07][C10][C35][C37]


```claims
C01 | sha | T5\cl_mainline_operations_20261222\WF7B_HISTORY_REVIEW_20261222.md | 0c88a51cc92e5d538fe9b02789ebf751e4f717ca425731d1c672d09ffcbcb0cf
C02 | sha | T5\cl_mainline_operations_20261222\CLAIMS_WF7B_HISTORY_REVIEW_20261222.txt | fe8d801d6293cf892b15cb9e14e3a1d8601967761fca2f67827c6667ebe8ff97
C03 | sha | T5\cl1330_keyan10\wf\approval22\issue13_r3\SCOPE13.md | 88e509952bba3e27503b99f4d3c5f9fc42e341959842b1d62c3df86d42dac031
C04 | sha | T5\cl_mainline_operations_20261222\WF7B241_PROJECT_RECEIPT_20261222_r2.md | 93b5fddbf874f9eafaab4017615186d0459e84eb3b6bf3fa8d5e934fb887ab87
C05 | sha | T5\cl_mainline_operations_20261222\WF7B241_PROJECT_A01.md | 0f73c8c101f64202653595bd721045e7c83ba97f76a6369f56650919a2db3479
C06 | sha | T5\cl_mainline_operations_20261222\WF241_IMPORT_ONLY.md | 6cc2a209b4565b0553a168d3696bbd80a8bcff5398cfb17cfa0e218570430d5e
C07 | sha | T5\cl_mainline_operations_20261222\WF142_IMPORT_ONLY.md | bf1f829b04756f934b784add12e83a0240a11304f9c2f4bf3ba5e28c9f99ffbe
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C09 | sha | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C10 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc03\history.py | 50eb8c00ad3675ae3224beaaffa4aa5b9ce1fb4507fb05f95073aed6b5d668b4
C11 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc01\bindings.py | 6dd04a52f8e9fe031da34228ab0bc59a73c09dd7f49f2bf9d30549cdbc7db121
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\pc13\join142_pc.py | 24ae4cbdb2013cb857d643024af3c1229c25e4b01b1c5e1e21412cb2a496dd19
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\pc13\ends13.py | b60b7738e569c36b2556caa9027e3d67926785c808099f155599ff1ce6719fa6
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\pc13\wire13.py | 7f3681a5be15d8a41793d9bd4fa5266becb0701e3e524068b880f9a75112be67
C15 | sha | T5\cl1330_keyan10\wf\approval22\service_pc01\custody.py | 78bafd20279b5064ce31dc734cd7a5a6dafb9c25f9d0c14ed0390f738b37a932
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\relay30.py | 93ce833f7f938b47ee699fc11580038ab18ded9b82fcda7338c8689749f6286e
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\channel30.py | 4b9b956f6ebc5313631515b3c19ef7305b3f6567ef20f871867c0ce0ab6b2a87
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\phase.py | 0e5b94b219a6e4971a8fdb0c57658ecc47931c892b3ea6160ca9daa7923263fa
C19 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\bind241_r4.py | 6cb0ceb9c8ac2d0ada718e6bcf5d824376ac6125af9aaf874143d5100bdefa7e
C20 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\service241\bootstrap241.py | e595d37c1807cc93af81d646da1c5d3ab43f557ac2618e38afabecb26b96adf0
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\service142\dependencies142.py | 16581843df098a85c02b5029443b13a5312cbb6a4149a85e4334133f72f86a46
C22 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\endpoint142.py | 6e319b5c46515043eae3ffe6af8457b58526ef8174ae42dba885e0278645813c
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\attach241.py | f111a1cb17a03967637c5481a561c12854a5258bf2d80a3720dea26a43cfa527
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\mig142_pc_r1\site142_r2\attach142.py | 7faead7c1ee838394f67381e432df84890876c876c39bc14d44964ab24908549
C25 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\receive.py | e219a97b2543d74b7c6a04a8ae257966948a8179862ab3ee3ec905a36f28bd54
C26 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\return_bridge.py | 1f371df1a8d78c3786f05bfd3818572882dc9ef96403023168613aeee932b1ee
C27 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\split.py | 7f2121a5217c4adacd0ff6788b01dd2a6c918db0da06f6feaa38a25b0a9552f3
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\mig142_pc_r1\joint_lf\forward142.py | e37f483ba6d8101e3b8584fdcba9449e9e1ed4787fce623b6f3f55cf3311ca88
C29 | sha | T5\cl1302_keyan10_preparation\wf142\r3\code\control04.py | a0634055767746c77481681c0c78d0423182408c922e30b84eeb92f49b32de00
C30 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\mig142_pc_r1\install_pc01\r2\put142.py | 9959461f5185acfe02c528d3892adf00f41b50bbaab6299d7983f9a9977f6744
C31 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc02\CAPACITY_PC.md | a39c1044b4890e6aa05a95a5d5c22e65a7912fb1204ffd003e8741ba97819c29
C32 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc03\history.diff | 441b5e9fd0b419a4a50c4324e6e4fdbc6452c892feb907802f698ee5a08751e2
C33 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc03\lifecycle_delta.py | 35fa34564e6f9a4d3e9c5b520547a102df427299e3d7993e325a5accafb3a708
C34 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc03\lifecycle_delta01.txt | 815bdb8eac053cf674d4e915467a75cee1297b4f428edd713a7356c31dea75bc
C35 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C36 | sha | T5\cl_mainline_operations_20261222\records\wf_history_accept_pc03_01.txt | 438a4d833c39977bd9cbe31f19766a37e1ddddc667b68b68fb503f621226f9bd
C37 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc01\HISTORY_PC_r3.md | 9be826fb51bd1104fede067ba10b7d074c84ae1229caf1cc26fc6bc3560ce2b6
C38 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\service241\dependencies24.py | c446ea37020f75a89d03f70f9f2a1233270fd18aaf3acba7730beaf170c12acf
```
