# 29O 第 2 项　Wayformer nuPlan 开发 CG(F0) 独立监督与私存核收 [C1501][C1503]
Tier 1 - 误收会重复占用开发读取。只交本机候选和虚构接线验收，实际运行仍须统筹核齐后逐颗核发 [C1501][C1505][C1523]。
Action: none

接入文件 cg_supervisor_o.py，参数及受托回调见 INTERFACE_O.txt，差异见 records/addition.diff。原程序无改动。首轮合成接线通过。真实开发读取、拟合、封存和站点动作均未执行 [C1506][C1522][C1524][C1525][C1528][C1531][C1534][N01]。

## 0　原批及边界 [C1501][C1502]

生效派发、申请第三版、单颗交接和原岗位交接四对相邻回执均核正文摘要、填时摘要和末行 PASS。沿第 07 版两技能、纪律 v4 全文，两技能摘要在扫描第 15、16 项。原批为“同意按此范围，核齐后逐颗执行”。原合同的实际签发栏仍空，后到的原批解决范围决定，未代填现场证据。未见与本次派发理由冲突的原证。本岗 next_n 下 cg_ready_o 初查未占用，旧件原样保存，原保护拒绝保留 [C1501][C1502][C1503][C1504][C1505][C1507][C1508][C1509][C1511][C1512][C1513][C1514][C1517][C1518][C1519][C1531][C1533]。

开发单臂使用专用目录、凭据、用途和新号，不引入留出读取器、旧锁、旧封存件或原全入口。负责人不必重复决定同一范围。三颗原批上限为各一次开发整件身份核验、一次受控启用、逐颗 2915 个不同键各取一次，共 8745 窗次、去重 2915 窗、40 车日。仅前 30 帧目标平面坐标及有效位。整件核验与逻辑取窗分列，不据此推断物理打开次数 [C1501][C1503][C1505][C1506][C1507][C1521][C1522]。

## 1　可接调用及现场必核清单 [C1501][C1522][C1524]

原计划第 351、353 行约束进程内读回、封存后撤读和外显边界。旧回执载明逐颗成功锁定和两端对账。为逐颗观察真退，候选采用每颗一个新进程，统一批的约束由跨进程原子占用和完整前序记录承接。每个新进程内各建一个原 Cohort，未在进程间传递拟合对象或重开私件。此为实现选择，旧回执只作时序依据 [C1501][C1506][C1520][C1521][C1524]。

|原方|需交的最少行政证据和交接点|
|---|---|
|统筹、独立监督|原批及第三版范围、另核的同批 Plan、按序三个独立 Ticket、已认证的逐颗放行与撤回源、首占及当前有效状态。Plan 含 batch、profile、runtime、tickets、两处 Root。Ticket 含 seed、新 issue 与独立 expected_sha256。两目录各独立固定绝对路径、设备号、inode，跨进程保持对应，不能换根重领 [C1503][C1505][C1507][C1522][C1524]。|
|142 原程序岗及原输入保管方|原合同 12 项共用绑定，逐颗 checkpoint、账首、账索引、投影、授权、预记六项。核原程序实际装载、解释器及数值依赖、原键序、槽和菜单对应、无菜单窗及开发 H5 源。传预核行、原绑定字节和 open_source。受托装载方须在子进程中认证 engine 实际源码和运行环境，程序自身声明不足 [C1506][C1507][C1508][C1522][C1524]。|
|开发源独立记账方|open_source(seed, binding_sha256) 在首个 fetch 前才启用。只读同号游标，finish(n) 关闭与覆盖不符须抛错，若返回假也拒绝。audit_source 按原私域只追加记录核启用、整件核验、实际取窗、不同键数、键序摘要及关闭。中断次数由原源方保留，监督占用或预计数不能代填 [C1503][C1507][C1520][C1522][C1524]。|
|独立保管与监督|核开发私域持久排他、进程身份、保护双流、权控和保密时序、首份成功锁定、时间及完整摘要的原域留证、撤读权限、真退与两端签收。seal 执行实际封存，confirm_seal 独立核封存证据，reconcile 核双方账。外部不得传出私件、模型字段、可辨认结果的摘要或失败细节。本单不推送 [C1501][C1503][C1520][C1521][C1522][C1524]。|

监督端调用 supervise(plan, seed, authorize=..., launch=..., confirm_seal=..., reconcile=...)。launch 返回真实 multiprocessing.Process，子端由已核装载者在受控域内调用 worker_exit，参数同 run_member。父端先排他写 slot，子端落 consumed，核共用项及前序再准接源。原 fit_one 触发私存回调，关闭与计数核符后独占新建、同步并完整读回字节，再由原入口核实际序列化结果。返回后仅在私域执行封存与留证。父端等待真退，逐笔核 PID、退出、登记、访问和原绑定，核独立封存与对账后才写 closed。任一不明停报，不自动重试。监督函数内部异常必须受保护，只有成功行政投影可交原核准出口 [C1501][C1506][C1522][C1524][N01]。

## 2　新增验收和首证 [C1523][C1525][C1526]

先锁范围与正反例，再冻结程序及计划。按原三项线程设置，python -IB -X utf8 执行本目录 check_supervisor_o.py，首次退出 0。56 项观察符合预期，26 件前后摘要一致，标准错误为空。原软件按同一缓冲核摘要后装载。只验新增接线，未复跑既有 175 项及旧读回 [C1506][C1508][C1510][C1523][C1524][C1525][C1526][C1527][C1528][C1529][C1530][C1531][C1533]。

- 正常组 06、07、08 分进程按序各用 10 个虚构键，均实退 0，回执只含 seed 和 status。提前 07、重复 06、跨颗共用项变化、沿用授权均阻断。后两项止于启源前 [C1525][C1528][C1533]。
- 关闭失败、整件核验计数不符、启源时撤回、私存位置占用、表面完成后退出 7、封存缺证和对账不明七组均留占用，不能重试或推进。独占冲突保留原人工字节，读回比较另拒一字节差异 [C1525][C1528][C1533]。
- 仅合成源、合成审计和封存回调。未核真实认证、H5、权限撤销、生产存储断电语义、完整外显隔离或现场计时。真实输入方须保留中断日志、独立取得读取计数及撤回状态，并保证授权覆盖实际操作。首轮成功不能代替现场证据 [C1501][C1507][C1520][C1522][C1525][N01]。

## 3　前提文件及扫描 [C1531][C1532][C1533]

records/commands.txt 按本轮 Codex 操作归一，1 至 21 为派发、程序及前件，22 至 30 为接线、计划、程序与首证。audit_supervisor_o.py 生成 records/scan.txt 和 records/addition.diff。列直接命令、两件新增程序的调用与合成行政标记，未打开私件。列出的破坏性和连接动作、双流所查模型字段及整段摘要均无命中。手工补明合成程序动态编译仅限已核原 cg_single 字节，spawn 仅启本机合成子进程。未展开依赖和间接调用，未证明网络或进程边界隔离。原门按设计核普通绑定。无站端命令或转发 [C1506][C1525][C1531][C1532][C1533][C1534]。

SUPERSEDED-OK plan.md 仅取 C6184 的开发原计划，沿进程内读回和私域约束 [C1501][C1520]。
SUPERSEDED-OK WF241_RECEIPT_r2.md 只核旧三颗串行时序及旧锁不复用 [C1501][C1521]。

```claims
C1501 | sha | cl_mainline_coord_resume_20261226/takeover/CG_DEV_PREP_AFTER_DECISION_29O.md | bb1cd75d1f713700acc92fcbd15bbfad0d10fc0116d24a8a607e86f068305833
C1502 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_CG_DEV_PREP_AFTER_DECISION_29O.txt | 9302fef8310a4ae587d66333a23638deec789142af3bd631c32f3b169b64171e
C1503 | sha | cl_mainline_coord_resume_20261226/takeover/ASK_P09_CG_DEV_ONLY_29O_r3.md | b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370
C1504 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt | ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92
C1505 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_CG_real_29o.json | 39c4ba35b2fdbea4eebca9f6c3c01a8ccd07cca00f8f484b446da900884b0760
C1506 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/step_o/cg_single.py | 7c33b337283449fda040972c7aa44bc34f882b60f4eaf7759802460784cc0ae6
C1507 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/step_o/INPUT_CONTRACT_O.json | 222eacbd10c7a0e6c4b6fcf7e061d70f276714c61d5eba0a60e70e867633d979
C1508 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/step_o/HANDOFF_SINGLE_CG_29O.md | 481efadb0ba842457d12934630960777c94cb25ede7067f3945809ef8f5772e1
C1509 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/step_o/CLAIMS_HANDOFF_SINGLE_CG_29O.txt | 726f18617dbcf0d98203be8bb1b4bba49d17b6d1778761e60d1b94f3be30f56e
C1510 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/step_o/records/calls_o.json | fb6b25557c6fc1ae298c211e75cdf0ba52215b65f00629e96c764305119f4dd0
C1511 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1512 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C1513 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C1514 | sha | cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C1517 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1518 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/control_adapter/HANDOFF_P09_CONTROL_ADAPTER.md | e489708d97b5b5fe30f99d596b7f1f1de7862fc6f86f1e4b66cb29ab0b3d4501
C1519 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/control_adapter/CLAIMS_HANDOFF_P09_CONTROL_ADAPTER.txt | dbf2e4cbd55ca88eef3d4a499cc4467ed0999ee6f35a228eff31906b46d40d1b
C1520 | sha | wayformer_posttraining_ports/policy31/cl1206_7b/fit241/plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C1521 | sha | cl1330_keyan10/wf/WF241_RECEIPT_r2.md | 612f6c8dcfa465b254dff36dfe5b93021344540810793d066f13be969196d9ce
C1522 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/INTERFACE_O.txt | 129959834cd4c29c6d17cdf009cc378bca2e436752b466bef1963d4b8c6cb8ff
C1523 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/SCOPE_O.txt | 4f65ab471417a6559b0e677c63fabebaa2363538dd4cb990bd918d6453159eb4
C1524 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/cg_supervisor_o.py | dcc37be53d382f88281427b37d72a8e2bce6462d5e7e572251a39f0f4b37c64d
C1525 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/check_supervisor_o.py | 6b064b01e1efe93d8c580557ccf95dc65493977ae311f725edca33aa39c8088e
C1526 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/PLAN_SUPERVISOR_O.txt | 371c2033653762837349cc73e6eb0d1c00e36df80ef515f4330e13492290a1a8
C1527 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/records/before.txt | 25e844bbe1e29b2e0bc2d1b7a1afad27146e041071b31afc82922ddd48210d65
C1528 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/records/first.txt | 682fb7ac669d068688bbaa3a56c1944e1b2b902e2cbad41d3e172bda97af7462
C1529 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/records/stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C1530 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/records/after.txt | 25e844bbe1e29b2e0bc2d1b7a1afad27146e041071b31afc82922ddd48210d65
C1531 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/records/commands.txt | cda8e763ac6e4dc1b62e290262c29ec06d472faea22344ee1c86ef63d1429f77
C1532 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/audit_supervisor_o.py | f9fea9c5430b27e88cfac37d619bf922b3c62bb9c1bdf24148555780b5bc8356
C1533 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/records/scan.txt | 9240a3ba770ae9fcd452f2e40a544e649a563fbfecb2adb5cac616824a08e983
C1534 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/records/addition.diff | d6418d5708a8abf4de2897f39bfd92e037439ecbc7498abe740880497a175d6a
N01 | nocode | 工程候选未核发实权，合成行政证据不能证明原域许可、访问或实际封存。
```
