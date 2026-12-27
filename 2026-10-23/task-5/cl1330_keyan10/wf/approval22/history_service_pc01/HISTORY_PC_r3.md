# Wayformer nuPlan 首段历史传输的本机接口与故障处置
Tier 0 - 本机工程候选，核对失误退回本稿。无站点指令，无签发、传输或研究访问。
Action: none

## 范围与结论

按原工作规程做本地设计。历史投影已经终收，原复核与文证保留，授权停在该段。[C01][C02][C03][C33]
首段候选在同一合成环境中连通两端控制流程、前台转发、双方独立收存和最终对账。物理受托服务、对端认证和真实作业生命周期仍待原岗确认，当前不能发起传输。[C04][C05][C06][C07][C08][C09]
既有行政依据为投影的 4817 窗、4975485 动作和 4818 个历史成员，首段 link 的全值按原行政核算输出第 4 行逐字核对。[C35][C36] 前序列表为空，原行政核算输出的 send_history_permit 和 truth_join 都为 False。测试用虚构的短记录，不载入这批成员。[C02][C03][C25][C34][C35][C06][C08]

## 原权限与新增边界

原 SCOPE13 第 11 节要求各段独立许可、双端确认 GO、分端保管、密文经 PC、双向确认和退出后核对。此稿拟议的 order、公件认证、GO、spent、terminal 与 PC 对账记录均为下一次审批的接口，不能凭本稿、导入检查或投影收件取得执行权。[C01][C02][C03][C04]
应由主线核定本段编号、确切程序、原投影实收、共同清单、前序、两端许可摘要、双命令摘要、时段、上限和保管人。原 241 岗及原 142 岗各自核身份、根、权限、软件、独占和余量，独立批准本段公件对。原 PC 保管岗另有本段受理和双句柄权限。任一角色无权替另一角色确认或签发。[C01][C04][C10][C11][C13][C14][C32]
两端实盘按当前已用、本段未体现增长、文件与目录、临时件和未兑现承诺核，已体现者不重扣。正文限额由双方单独签定，线上双向字节另按 relay30.bound 核，不把历史投影增量当净载荷。[C01][C14][C21][C23]

## 受理和等待

history.Order 接经过独立认证的规范字节和外部摘要。双方原票各自核原件字节、角色、阶段、attempt、truth_join、限额、transfer_links.project 和原三段 done。按七项 project_pin 与成员清单摘要核 link，不能把 INDEX 摘要当清单摘要，也不再对摘要字符串作成员散列。原 build 和 compare 的四元组作为 authenticated_rows，project 的完成摘要另进 prior。142 侧 compare.comparison.sha256 为实比摘要，build 和 project 用前序摘要引用。[C04][C15][C16][C17][C22][C25][C34]
原受托 authority.claim_once 先持久独占角色和段，原监督端先启动受托子进程，再由该子进程创建公件。子端发布本进程的公件，原行政通道分别认证 host、spec_sha256 与 keys，锁定两份原件。双方和 PC 均核两份 GO 的签发身份、订单、角色、本端许可和同一 session。authenticated_public、authenticated_go 和 authenticated_terminal 由受托端核签后给规范正文，候选只核字段与绑定，无签名发放能力。[C04][C10][C14][C15][C17][C19]
三个角色各自独占写 spent 并读回，才允许释放相应句柄。两端和 PC 的等待都传入绝对截止与单调时钟截止，沿原进程、原会话执行。单边 GO、改件、超时、撤回、未知和失联均持有原记录并停。占用已落后不能用旧号再起。端点不得为了等待 PC 结论而持有流。[C04][C06][C07][C10][C14][C20]

## 发送与接收

原 241 监督端通过 supervise 调其受托 start_child_once，子端在自身解释器中用 child 接 bindings.bind241，进入 ends13.enter241。原 tmux、隔离解释器、禁卡、禁 core、依赖导入次序及身份不变。行政锁与原 phase 所持 access.lock 分开，防止自锁。原 phase 的 SystemExit 交监督端据实等候，正常返回不作成功。核销前的发布、等待及核销异常由监督端保留 HOLD。[C04][C05][C10][C16][C17][C18]
原程序依自身设计核其绑定的源码与行政件。发送侧先核 inventory、运行环境、前序私域凭据，落 send_history.access。随后复核 comparison、清单、控制件和 INDEX，逐成员核摘要、长度，发送时再逐件读核。此段需要原域授权这些读取，未新增重开原场景、标签或前向。终态核原 access、ack、transport 和 done，原 ACK 文件为 send_history.ack.json。[C16][C17][C21][C23][C26]
原 142 监督端在原软件根下独占并留锁到本段收妥或停。child 接 bindings.bind142，经原 dependencies142.enter142 调用 bind，再入 ends13.enter142。Context142 限本地原根和原 profile，按 common_windows、SPEED_WINDOWS、inputs、project142 保存，排序紧凑 ASCII 加换行，逐件独占读回。原接收代码另管 project.intent、cache、B10_ORDERS 和 project.ack。接收前须确认这些落点未用，不预建 cache。[C04][C05][C10][C19][C20][C22][C23][C24][C26][C27][C32]
接收授权需覆盖原域 CPU 重建、分片再读、各窗动作核对、完整名单与控制次序，并为其保留时间和空间。两端路径均可能经 prechecks_r2 或 wfledger.preflight、ledger、adapter 导入 torch。不得据传输模块导入成功推定本阶段依赖已齐，亦不得据导入授权使用模型。须有真实模块路径，control04 核自身源码。[C21][C22][C26][C27][C28][C29][C30][C31]
142 以原 project.ack 读回核闭合件，独立保存 receive_history.transport.json，关流后核本地 project142 引用、access 及 done 所需的原件。通道内传回的 transport 规范字节无尾换行，落件有换行，ACK 摘要按有换行原件。两端监督分别核指定子进程的真实退出、无停标和本地原件，再封 terminal。PC 只接行政字段和闭合件，不收私有 ACK、done 正文或成员名。[C04][C05][C10][C15][C16][C17][C20][C22][C23][C24]

## PC 前台与保管边界

bindings.relay_pc 交原 join142_pc.relay_one，经 wire13.Single 和 custody.relay_stage 调 relay30.once、reconcile。原受托端按 241、142 次序交两条经认证的二进制作业。原程序核程序、参数摘要、端序和通道要求，转发后关输入、等两路正常退出、核输出及错误流尾部，逐向核帧数、字节和摘要。再与独立受托终态对齐，行政对账落件后读回。任何退出或保管异常均停，已存文件单独不能证明整段获采，更不启动后段。[C04][C05][C11][C12][C13][C14]
缺口仍在外层。真实服务须供各自已认证的本机原件和角色控制通道、核签和不可复用的原子登记、单链安全路径和写后同步、撤回及 STOP、真实子端与左右作业身份和退出凭据。put_exclusive 及 read_bound 限原岗核准的固定名称，spent 必须在有效期内原子核销并能独立核回。端侧 take_pair_once 和 PC 的 binary_jobs_once 需实际二进制通道，日志口不代替。监督端不得持有流副本，不得派生第二个持钥进程。若存在桥接，桥和受托子进程分别核退。[C01][C04][C05][C10][C11][C13][C14][C18][C19][C20]
真实端必须能中断阻塞的等待、进程和管道。原 Pipe 只能在读写前后检查截止，原转发线程超时也不能证明底层作业已退出。候选按每次操作前后核时并要求原端执行绝对截止、断流和失败留置。若服务不具备这些能力，或审批未覆盖新增读写及进程，不具备实发条件。[C04][C14][C15][C16]

## 隔离证据

首套在内存使用三个相互区分的角色、分片读写的假管道、合成公件占位和固定不透明测试帧。实接本机原 ends13 和 join142_pc 的控制路径，替换可执行文件身份检查的对象、作业、身份服务、文件保管、私域处理与退出来源。未建立真实握手，未产生正式密钥。正常贯通，另拒重复进入 2 例、订单 5 例、放柄前 13 例及中断等 25 例。包含单边批准、流中断、错退、尾部、异端闭合、读回失败和上下文退出失败。[C06][C07][C10][C11][C12][C13][C14]
增量套件接入本稿三处调用和原 split.projection142，模拟本地重建，正常贯通，另拒根、身份、写入次序、引用、共同清单和重建摘要 6 例。测试退出均为 0。该证据只覆盖本机接口与故障处理，现场锁、真实依赖、密钥、网络、真实负载和真实退出均未验证。[C04][C05][C08][C09][C25]

首稿把计算得到的 link 直接写成文件摘要式引证，文证拒收。次稿引用原行漏标外层双引号，解析失败。两版及退件保留，本版补齐引号核原行。[C37][C38][C39][C40] 程序、测试和权限范围均不变。[C04][C05][C06][C07][C08][C09][C35][C36][C37][C38]

```claims
C01 | sha | T5\cl1330_keyan10\wf\approval22\issue13_r3\SCOPE13.md | 88e509952bba3e27503b99f4d3c5f9fc42e341959842b1d62c3df86d42dac031
C02 | sha | T5\cl_mainline_operations_20261222\WF7B241_PROJECT_RECEIPT_20261222_r2.md | 93b5fddbf874f9eafaab4017615186d0459e84eb3b6bf3fa8d5e934fb887ab87
C03 | sha | T5\cl_mainline_operations_20261222\CLAIMS_WF7B241_PROJECT_RECEIPT_20261222_r2.txt | 2714d0e27d664abc5e4c83824784bb6d6698b157be2505a76a04cade25f377b8
C04 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc01\history.py | 40d1ef120f9eb091c1c5582bf24de0158a403f08a1ce62256fb66b164684836a
C05 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc01\bindings.py | 6dd04a52f8e9fe031da34228ab0bc59a73c09dd7f49f2bf9d30549cdbc7db121
C06 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc01\synthetic.py | a625a7f3e7f8fb11f706319fee44e9a7a343a340a910bdd690e7882343920eaa
C07 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc01\synthetic01.txt | 3c79748ccde1680b78fe0c5786bbe42f5c662aa1b6672ea5f226b8a66f91c99c
C08 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc01\binding_flow.py | 5cf63eeb87db515c0ea13d88a5c3721fe4ecabaceb233b513eda0a0ed134117a
C09 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc01\binding_flow01.txt | 3e5d18a99205607bff11811680553c48550eafebf1ea47cb0634565eada1d2c8
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\pc13\ends13.py | b60b7738e569c36b2556caa9027e3d67926785c808099f155599ff1ce6719fa6
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\pc13\join142_pc.py | 24ae4cbdb2013cb857d643024af3c1229c25e4b01b1c5e1e21412cb2a496dd19
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\pc13\wire13.py | 7f3681a5be15d8a41793d9bd4fa5266becb0701e3e524068b880f9a75112be67
C13 | sha | T5\cl1330_keyan10\wf\approval22\service_pc01\custody.py | 78bafd20279b5064ce31dc734cd7a5a6dafb9c25f9d0c14ed0390f738b37a932
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\relay30.py | 93ce833f7f938b47ee699fc11580038ab18ded9b82fcda7338c8689749f6286e
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\channel30.py | 4b9b956f6ebc5313631515b3c19ef7305b3f6567ef20f871867c0ce0ab6b2a87
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\phase.py | 0e5b94b219a6e4971a8fdb0c57658ecc47931c892b3ea6160ca9daa7923263fa
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\bind241_r4.py | 6cb0ceb9c8ac2d0ada718e6bcf5d824376ac6125af9aaf874143d5100bdefa7e
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\service241\bootstrap241.py | e595d37c1807cc93af81d646da1c5d3ab43f557ac2618e38afabecb26b96adf0
C19 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\service142\dependencies142.py | 16581843df098a85c02b5029443b13a5312cbb6a4149a85e4334133f72f86a46
C20 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\endpoint142.py | 6e319b5c46515043eae3ffe6af8457b58526ef8174ae42dba885e0278645813c
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\attach241.py | f111a1cb17a03967637c5481a561c12854a5258bf2d80a3720dea26a43cfa527
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\mig142_pc_r1\site142_r2\attach142.py | 7faead7c1ee838394f67381e432df84890876c876c39bc14d44964ab24908549
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\receive.py | e219a97b2543d74b7c6a04a8ae257966948a8179862ab3ee3ec905a36f28bd54
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\return_bridge.py | 1f371df1a8d78c3786f05bfd3818572882dc9ef96403023168613aeee932b1ee
C25 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\split.py | 7f2121a5217c4adacd0ff6788b01dd2a6c918db0da06f6feaa38a25b0a9552f3
C26 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\mig142_pc_r1\joint_lf\forward142.py | e37f483ba6d8101e3b8584fdcba9449e9e1ed4787fce623b6f3f55cf3311ca88
C27 | sha | T5\cl1302_keyan10_preparation\wf142\r3\code\control04.py | a0634055767746c77481681c0c78d0423182408c922e30b84eeb92f49b32de00
C28 | sha | T5\cl1302_keyan10_preparation\wf142\r3\code\prechecks_r2.py | 0bc38cc31031cedbf022877aef6c75b86c547c30e037488f3d2e353391b4262e
C29 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\preflight.py | bf9ff5ca60316a7da9fd128f114f93cc04af7e3c44f76e0223078ab32c49a3a2
C30 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C31 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\adapter.py | 21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a
C32 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\mig142_pc_r1\install_pc01\r2\put142.py | 9959461f5185acfe02c528d3892adf00f41b50bbaab6299d7983f9a9977f6744
C33 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C34 | sha | T5\cl1330_keyan10\wf\approval22\link_pc01\link_only.py | 7951ea17e5c77fcf318876902fae31da59b07d39765df6f9aedfa43840e5ecf1
C35 | sha | T5\cl1330_keyan10\wf\approval22\link_pc01\history_project_admin01.txt | a944c186c320c1f8fc5447118e3cbff387dc5880104782e53afbb49b8c55e81b
C36 | line | T5\cl1330_keyan10\wf\approval22\link_pc01\history_project_admin01.txt | 4 | contains "link 3980196cabfc2c78a7863559203c2250b8b3042d0309ec8b6d1aa5aa3f48473f send_history_permit False truth_join False"
C37 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc01\HISTORY_PC.md | e9fdedcec2176b2ff4cf5a4e4918cd69be239ef90c17180ddc53580f2ed989c1
C38 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc01\CLAIMS_HISTORY_PC.txt | 4a19a1e741d7bbd519dd8cf3e0a1c813ac44adf8f52518665708bf83f8fd4247
C39 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc01\HISTORY_PC_r2.md | c6d08a7022f5e6c567c591dd557ff4f32c41e6d54fada2920763f5b3f712b826
C40 | sha | T5\cl1330_keyan10\wf\approval22\history_service_pc01\CLAIMS_HISTORY_PC_r2.txt | 4c018e7c8647c8c90b780bb4a4abdae6afb249cdf3cfcb7955161a814f739a73
```
