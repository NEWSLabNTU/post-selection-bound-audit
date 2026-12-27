# HP07-a03 故障定位与后继最小申请
Tier 3 - 条件及证据见正文。 [C01][C04]
Action: none
Kind: supplement

台北 2026-12-19，CL635，v6。本号已按失败交还，原订单不续。06 与 07 的原进程各在 policy.py 第 74 行失败，08 仅有清理退出。第 74 行对 picks 和 predicted_gain_mm 做短路合并，分支与原值未留。a02 仍无首错定位。现有记录不能确认两个号同因，也不能证明实件仅有增益尾数差异。[C01][C02][C03][C04][C05][C06]

## 历史与适配路径 [C06][C07][C08][C09][C10][C11][C12]

历史 env.sh 第 3 行、ho_common.py 第 127–128 行及 ho_prelabel.py 第 92 行设定或验证 4 线程，后者第 133–142 行在可替换行上做回归和选择，第 203–205 行保存选择与增益。本号 one29.src、封包的 controller.py 第 66–67 行及 workers.py 第 65 行要求单线程父进程再分叉。原始回归、特征、贪心和决策代码逐件对照通过。实件未重新打开。[C06][C07][C08][C09][C10][C11][C12][C17][C18]

历史按 UTF-8 键顺序和非零 L 筛行，取窗口第一个槽位的 18 列上下文，接 N/100、L/100、锚定速度及 15 项 S0 输出摘要。适配器按同一顺序从只读投影拼接，系数复制为 C 连续。两路使用 float64 的 4081×36 矩阵，步幅 288、8，系数 36×60，步幅 480、8，结果 4081×30×2。历史读者与新路径对 S0 都取前 30 帧，采用同样的 Top-1 及首并列规则。这是代码与合成布局核对，未证明原进程内每行数值相同。[C06][C10][C11][C17][C18]

241 原环境有 [Python 和 NumPy 版本](D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b/ssh_log/9834_10.4.42.241/stdout.txt#L4) 及 Intel Core Ultra 7 270K Plus 的记录 [C14][C15][C16]。旧清单内 _multiarray_umath 与 libscipy_openblas64 的 SHA 和本次 WSL 实载两件相同。本机 Python 补丁版本和服务器不同，NumPy 版本相同。[本机实载 OpenBLAS](D:/Codex/2026-10-23/task-5/cl1329_keyan10/a03/threads29_01.txt#L10) 使用 Haswell 内核 [C18]。不能据旧清单倒推失败现场每个进程实际加载库和线程池。未调正式环境。[C13][C14][C15][C16][C18][C25]

## 合成对照 [C17][C18][C19][C20][C21][C22]

固定合成随机种子，同一批 4817 窗，4081 可替换，3,139,908 行。复用 28 个合成模板，逐窗模拟 Top-1 和上下文，走原 ridge、Decision、greedy 及适配 policy。单组人造系数，不代表三颗实件，不加载模型。两路径在同为 1 线程及同为 4 线程时，所比阶段逐字节一致。分别在任一路径切换 1 与 4 线程均复现下列差异。[C06][C17][C18]

F0、标准化和系数均相同。重算矩阵乘积首先有 96 / 244860 个元素字节不同，加截距后 80 个不同，[绝对差原值见 matmul 及 ridge 末列](D:/Codex/2026-10-23/task-5/cl1329_keyan10/a03/threads29_01.txt#L72) [C18]。选择 20405 项无差异，预测增益 5 项字节不同，[最大绝对差见 gains 末列，单位 mm](D:/Codex/2026-10-23/task-5/cl1329_keyan10/a03/threads29_01.txt#L76) [C18]。出手、组合键、N6 开关与输出均相同。矩阵乘积为同输入另算的中间值，回归结果取自原函数。不能用该误差量设置容差。[C17][C18]

单线程父进程分叉后，用历史 4 线程合成结果做参考。未调整时 4081 个可替换窗中 1 窗触发原第 74 行，5 项差异均在该窗。仅子进程的两次 ridge 调用期间切换已加载的 OpenBLAS 至 4 线程，返回即复原为 1，原拒绝降至 0 窗。回归结果、先验、选择、增益、出手、键与 N6 输出逐字节一致。父进程始终单线程。子进程还原后仍有 4 个系统线程，须计线程池和栈空间。组合输出使用合成占位，只验证比较逻辑。未试真实配对或 GPU。[C17][C18][C19][C20][C21][C22][C26][C27]

首版子进程合成检查在恢复后另算乘积，再与 4 线程参考比较，末项断言失败，原证保留。修订版把额外乘积分别与同一时段线程设置比对，域内匹配 4，复原后匹配 1。另将合成参考预载，未改原版锚定条件。诊断草案保留原异常，另分类型、形状、内容、数值偏差方向、次序、停止步、阈值两侧、各档出手和组合键，核 N6 及可比的最终输出。若组合键缺失，标记无法比对，不推算。历史私表本身没有每窗阈值轨迹，只能据绑定阈值核出手。[C06][C19][C20][C21][C22][C26][C27]

## 一次最小申请，未签发 [C01][C04][C05][C23][C24]

1. 请负责人仅就 HP07-a04 授权新号、新订单和新根，保留 a01 至 a03 全部失败、原锁及计次。仅限原 15 项 H 的同一批 24,104 个成员各再读一次，四号合计各至多三次。原三颗权重未用，跨号各至多一次。科研（10）逐项预记与独立对账，原保管端执行，CL253 供核。须由科研（11）另行确认不与在先任务冲突，原端重核空卡、时段、隔离、额度和并发。未批或未就绪不占时段。[C01][C02][C04][C05][C23][C24]

2. 仅在子进程的 H 及同口径 O、U 策略回归中，按固定库和原历史 4 线程做 N6 与 S 的 ridge，调用后恢复 1。父进程、GPU、精度、判据与原计次规则不变。保留上述首错分类，仅限原域固定布尔类别，禁止原值、窗号、误差量、摘要反查或异常正文出域。不额外计算实件对照，不用容差，不替换失败结果。承认实件仍可能不符。先完成受影响的绑定、差异独审和无实件子进程核验，原条件齐全后仅一次执行，三颗 CPU 同次全过才接权重与 GPU。异常即锁，按失败交还。无评分、Q6、自动重试或其他用途。[C04][C06][C07][C08][C19][C20][C23][C25][C26][C27]

```claims
C01 | sha | T5\cl1329_keyan10\HP07_A03_FAILED_HANDBACK29_r3.md | a5860c885fd0787bd289708a418e37915d287d814f69af99ed7e2fe73a6608c1
C02 | sha | T5\cl1329_keyan10\HP07_A03_STOP29.md | 7e3ad29bc59f4435af6b94f02b79672e08d1f5e24110ea28c5df43a1bd90cffa
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9861_10.4.42.241\stdout.txt | d0398d02d12951516e60a25f0c583ea8608729d283b5cbfb89c6ed885a987abe
C04 | sha | T5\cl1329_keyan10\HP07_RECOVERY29_r2.md | 8bd4ff08abfe401317041dfeaae37e09fd894fded067753b81a742c33e86241e
C05 | sha | T5\cl1329_keyan10\a03\OWNER.txt | 44e0f4332cb846279ab2f1fbd63cfe89f9bbbf0f3def79365bfbf892c60cf3da
C06 | sha | T5\cl1329_keyan10\a03\hp29\bound24_r2.zip | 78d9ae1b477bcd1f8f5418cf71207983836ad58f56e9e13f1a9660c1310c1fa0
C07 | sha | T5\cl1329_keyan10\a03\one29.src | 2cec2f83481997792dae5c9d6138e3383c7e01a45bd41859e8e4c146476d30f9
C08 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v1\env.sh | 3ae26d4f120a46974ef85f5eadbd4e3c58ba3994e528126f7ccf358af404b6bc
C09 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v1\make_config.py | 712651fbbd5b8e3440601acf99884b848b6b9db979bea8869a8c51880d7d1aa8
C10 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v1\ho_common.py | f3d6c0d5fa915f66c881dd671d3697b759a699796f79b26f08870afe7603408b
C11 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v1\ho_prelabel.py | b0b47e51338bd8196dcba36c3ef74fc972db330b23ba985a00ebb13b62ece4dc
C12 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v1\ho_tables.json | d0c2929def2eca410e4cf0e45ab15a0e912e4f2d348095f8c236e6081da0d98d
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9516_10.4.42.241\stdout.txt | 059b27cec52424f5188da9dbb843cf11f9111635f48d8dbbc6039a430af182bc
C14 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9702_10.4.42.241\stdout.txt | bc5172397a83964bbd43485f381c8e8ebaf933b41ba00bd5a3b8d84f0585e61e
C15 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9814_10.4.42.241\stdout.txt | db3d733057e3096f3d1dbde7f024c5eb84c6d6b3ddde6edc47bcef5c0d2ed86f
C16 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9834_10.4.42.241\stdout.txt | 7d77d533d0884ba69067b73e9346ddb79c05be0f357f511e8d5691e1f19cad1a
C17 | sha | T5\cl1329_keyan10\a03\threads29.py | 917217721057164c8433cdf900bff9b455d5e4a74b1a0286a58f16f39799c2e6
C18 | sha | T5\cl1329_keyan10\a03\threads29_01.txt | 4723eda8088e838fd52242f16dcc56b8002e8a33369a39cf2ff45341edf343cb
C19 | sha | T5\cl1329_keyan10\a03\scope29.py | 14db235a9529a43c4697d3235c132858e06b23ecf4d59d14c156a6327805ef0e
C20 | sha | T5\cl1329_keyan10\a03\split29.py | adf92143ea904f79019036cdf4b802ecf57621d154285e4c682117b5fc91e2c0
C21 | sha | T5\cl1329_keyan10\a03\child29.py | 36678bfd18486bc8fdb097e8acc5fcce39c3bdabc22c1c63e8d076c7c0ca44e3
C22 | sha | T5\cl1329_keyan10\a03\child29_01.txt | b9b7b654d09378db6eaa4a526e646ba4e798f3ad951e175f33a00163653d7cc1
C23 | sha | T5\cl1307_keyan10\REQUEST_HP_CL1307.md | 12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672
C24 | sha | T5\cl1329_keyan10\HP07_LOCK29_r2.md | 3b3e9ef18872d5a1a6007800f0e6ec310ba06e0998d675428cbaa7359a5297ab
C25 | sha | T5\cl1329_hp_origin\a03\environment29_r2.json | eb113826c849e89dccdd31327840186e487e2ff554f217094e30519d19b39f72
C26 | sha | T5\cl1329_keyan10\a03\child29_r2.py | 3912324824a5f4821e629d670e4311e2e5db63a85f4ca9ea7f00f3f44875c83c
C27 | sha | T5\cl1329_keyan10\a03\child29_r2_01.txt | 7da71430d3779ad4560b2845a55556720a31f3dbe90f57ffe74037f38bf35d60
```
