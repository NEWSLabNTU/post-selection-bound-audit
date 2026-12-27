# HP07-a04 已开 H，三颗 CPU 待核，241 尚未接卡
Tier 1 - 本件只核实受理与首开，不能用于科学验收。
Action: none

台北 2026-12-19，CL635，v6。科研（10）在 241 独立受理，原保管端执行，CL253 供核。保留 a01 至 a03 原锁和失败账。负责人批准新号后明确 a04 优先，本号原 15 项 H 的同一批 24,104 成员各限再读一次，四号合计各至多三次。三份权重跨号各限一次。禁止自动重试、评分及 Q6。[C01][C02][C03][C04][C05][C06]

## 排程及差异核验

科研（10）依据负责人追加的优先指示直接排在尚未启动的竞用作业之前，已在科研（11）共享目录留排程通知，未取得其单独回签。现场排除已启动的冲突任务，不抢占。自本号入场至正常关闭或按失败实退交还，项目内排除 241 新 K6、MTR、Wayformer 等冲突生产。MTR 科学待查与资源交还分开。未取得校级独占，不能保证外部负载不变。[C03][C04][C06][C07][C10][C12][C13][C19][C22][C23]

原端与 CL253 已确认本号之外的新增承诺为零。H、O、U 仅子进程两处策略回归按历史四线程，调用后恢复单线程，保留严格判据。首轮合成检查在测试脚本输出处异常，保留原记录。修正脚本后三轮合成策略检查、异常恢复及受限诊断通过，实件仍待核验。安装回读 18 件与清单一致。[C01][C06][C07][C08][C09][C11][C26]

14:00:12 原卡无计算进程，显存空闲 32,135 MiB，主存可用 127,302,197,248 字节。连续订单预留 72 小时和入场 1 小时，主存预算 108 GiB，另留并发 4 GiB。新增线程栈已计入每颗私页增量。有效项目盘额 4 GiB。订单时段不能用作完成时间。[C06][C12][C13][C16][C23]

## 单次签发与原端核账

14:00:31 单次发令。外层 33189，受理父端 33197，原端 33589，隔离客端在宿主显示 34327。原订单占位和父端身份一致。14:00:46 核实 P、PA、计划、入场摘要和隔离绑定，预记 H 15 项共 24,104 成员、配对 3 件。预记数量不能当作完成数量。[C13][C14][C15][C16][C17][C24][C25][C27][C28][C29]

14:00:36 已见首开。14:01:13 原 H 计次文件已写至 136,505 字节。未见停止、三颗总收口、权重租用、退出或结算。三颗同次严格通过且设备核验通过后才可接卡。由原服务器自主接续，禁止重复发令。上一号约 36 分钟到达异常附近，若同速约 14:36 可核对该阶段，不能承诺届时通过或接卡。[C01][C04][C16][C17][C18][C20][C21]

```claims
C01 | sha | T5\cl1329_keyan10\HP07_A03_DIAGNOSIS29_r4.md | 05b5461ea03e77c19e94e57bfa2b7239bd95e9930611972792b6fd3f5b2408b6
C02 | sha | T5\cl1329_keyan10\a04\OWNER.txt | 991d8671a299e1e1d0a03f401bf7e345974ff99fd41930f84a95004d946d8ada
C03 | sha | T5\cl1329_keyan10\a04\PRIORITY.txt | e3bb6ddf80112d2e70c24d79c10854616808652fa5e2a5ea7943845faff2aaef
C04 | sha | T5\cl1329_keyan10\HP07_A03_FAILED_HANDBACK29_r3.md | a5860c885fd0787bd289708a418e37915d287d814f69af99ed7e2fe73a6608c1
C05 | sha | T5\cl1329_hp_origin\a04\lock_chain04.json | c8e937ce44d74333f6734ed04437745cf34d670dde4b71f7d069413190b53e30
C06 | sha | T5\cl1329_hp_combo\a04\review29.txt | 1a668c953b7f5d9b0e62fde861ec5a11cd86e4c78fdc1d2f066c0df9c06d9466
C07 | sha | T5\cl1329_hp_origin\a04\holder29.json | 184bd144ca08ce9fe70f530a9ccf79d3e2976abb50c102790a4f4ca2b958814f
C08 | sha | T5\cl1329_hp_origin\a04\check04_02.txt | 5a65c4f40497888b38fea3801bfee9b8e651779c95c99156668aa807abe246a1
C09 | sha | T5\cl1329_keyan10\a04\hp29\FILES.tsv | b58bf882c9f79a814a590afe705cd74ce7c945e4e2224c136f9668af3ebcaf5a
C10 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9863_10.4.42.241\stdout.txt | 9008f59de72807b05a4be69b8d742c577c62baeff3ef9355d938ca2beaaa664c
C11 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9864_10.4.42.241\stdout.txt | 7ddfbe21600c99b7deadfb3b9d31b0891badd3103aaf60003aa42a585212950f
C12 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9865_10.4.42.241\stdout.txt | cc7cd706d81c174edb46487d3793ceab5d4d507e61ba1460e6144eccd9193537
C13 | sha | T5\cl1329_keyan10\a04\decision.json | 54e0595a182c6eaf421181dc0020d6c98133a1545eca50a49460b2963ecf534e
C14 | sha | T5\cl1329_keyan10\a04\one29.sh | df407857b8aada99525360ca880860d0d3ca8881de69b27dab2f8a0b933bd1f2
C15 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9866_10.4.42.241\stdout.txt | 4ec3f9ed8b8d5bdec6f2df48590ab2a07df51fc69af0d2af1c4ff0ece6e6f608
C16 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9867_10.4.42.241\stdout.txt | edf96a10a4a60d8bd115fc8f5813fb178d409034ce645564f79d285aa064bb46
C17 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9868_10.4.42.241\stdout.txt | 6f8e4d2b32ccba45dddcc0b43d516b530e28e2651f4eea3b61e2248924659179
C18 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9869_10.4.42.241\stdout.txt | c57db9f95f0f77813a0897406e908fc148e6d979638accaabab158e1c20d30aa
C19 | sha | T5\cl1329_keyan10\a04\HP07_A04_SLOT_20261219.txt | 7c4b5d7076eefb625c7d3b5d006e7ca48adbc053ef820323cb382e65375087e0
C20 | sha | T5\cl1329_keyan10\a04\progress29.sh | 8123b32e805ce7378ceee2f9b6f59dcb07be92d138455daf29d03ddbf8535a0c
C21 | sha | T5\cl1329_keyan10\HP07_A03_START29_r2.md | 72cd44cf1498b4f3dc1864be8260a0ad54c8bf29aec2ea115a1f876d4768e9a9
C22 | sha | T5\cl1329_keyan10\a04\parent29.py | 9a1ce120558beb034daf528679268327f516514df0f1d031e51ef61c3dfca061
C23 | sha | T5\cl1329_keyan10\a04\schedule29.py | 987826cda2c45fafee5edfc106fdfbeecee34da6a3ee26a1433435abb5059ef3
C24 | sha | T5\cl1329_keyan10\a04\dispatch29.py | c9f3ed7f5e03a639175697f730d69513839f32197f8391e25b51ffdb50686156
C25 | sha | T5\cl1329_keyan10\a04\receipt.py | 33e27dc84282aa91134752e9a4a521d6da181bf326ba849c525eff33df4df932
C26 | sha | T5\cl1329_hp_origin\a04\check04_01.txt | 973de0cb0653956eecee5ac13db75085ddb64329698439bab4577f6f3172bdc6
C27 | sha | T5\cl1329_keyan10\a04\status29.sh | b5b239a5ab0f657b4fe80a2c579b3343383344c0e07688aafec9298908ff14f1
C28 | sha | T5\cl1329_keyan10\a04\audit29.sh | b9691cd5dbfec9b57ab2f4448eb43a1f6adf9f276fe4246f67b9f07cd65b51da
C29 | sha | T5\cl1329_keyan10\a04\files.json | 20d6fd2443a9260e3aee95146dd89b39639d65718f9f652eb65f504c590e4e93
```
