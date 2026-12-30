# P09 独立读回端　29N 第 3 项同锁交接 [C1001][C1030]
Tier 1 - 用不同的锁或接收前一进程的返回会造成误认。本机已验指定程序组合，原域授权待原方提供 [C1001][C1012][C1034]。
Action: none

供独立保管方审查的接头是 29n/relay29n.py。原 C5430 的 reservation29l.bind 已接本机分进程读端。正常件登记成功。八组领取后的反例都留未确认，另有旧读端在领取前被拒。现场第一处缺证是原签发登记与当前进程实例、同代预约的可信对应 [C1012][C1014][C1030][C1031][C1034][N01]。

## 0　接令和缺证归口 [C1001][C1002]

生效派发、相邻回执的摘要、回执填时正文及末行 PASS 相符。原任命、工程权限、纪律 v4 和第 07 版两技能沿核符全文。两端 29L 正文和相邻回执分别核符。原读端联调直接接 29K 游标，原源端预约只验独立人工来源。未见两者同锁全程交接的原证或与本次派发理由相反的材料。新目录起初未占用，原件不改 [C1001][C1002][C1003][C1004][C1007][C1008][C1009][C1010][C1011][C1012][C1013][C1015][C1029][C1041]。

|原域待交方|最小权源与待接程序|
|---|---|
|原签发登记方及独立保管方|需认证本号 Activation、完整绑定、有效区间、主体及唯一预约引用。缺从原签发登记验证并取得 Issue 的程序，以及按同一把锁同步撤回和读取当前 View 的 live() 实现。Registry 只校验传入投影 [C1023][C1030][N01]。|
|原生产源持有人及受托装载方|需认证同机唯一源目录、锁文件和协议，两个进程的不可复用启动实例，提供同代 observe、reserve、head、正文回调、有效性及归还观察。C5430 的占用标记不能替代持有人认证。读端不从源目录推定许可 [C1012][C1014][C1016][C1018][C1019][C1030][N01]。|
|原父端回执保管方及独立收件方|需认证调用对端、逐用途原父端比较进度、两项归还结果与原完整回执。缺将该证据投到 live() 和 returned() 的原域传送与验真程序，以及对应装载证明。具体签发人、现场程序位置和实例未由本轮材料证实 [C1010][C1022][C1026][C1027][C1030][N01]。|

## 1　同锁接法 [C1014][C1030]

1. 由独立保管方把已核的 host、专用锁目录 Store、文件绝对位置、设备号及 inode 绑定为 LockFile。各进程各自调用 open_mutex()，按原 Mutex 打开同一既有文件。主件、读端管理、源预约及锁分目录。写端只接本端锁与源目录等原参数。读端不接生产源目录 [C1014][C1016][C1020][C1021][C1030][C1031]。
2. 写端将 reservation29l.bind(order, scope, mutex=pin.open_mutex(), source_root=root, observe=observe, reserve=reserve, head=head, from_live=live29j.from_live) 的返回值接 producer29i.Run.run_once 的 acquire。使用原预约和游标源码。锁仅覆盖受托短操作，未贯穿投递与独立读回 [C1014][C1017][C1018][C1019][C1031]。
3. 独立读端调用 relay29n.load(issued=issue, principal=principal, store=admin, live=live, returned=returned, receipt_type=parent.Receipt, clock=clock)，得原 port 和私有 finish。Issue 绑定 Activation、LockFile、唯一预约引用及双方 Process。进程号与不可复用的启动实例均须核符。外部提供方独立确认每次真实调用方与原签发的对应，不能照填请求字段 [C1020][C1021][C1022][C1023][C1024][C1025][C1030]。
4. live() 返回 View，按领取前 ISSUED、读回时 HELD、物理与源租约均归还后 RETURNED 逐次核实。原 Snapshot 继续检查用途、身份、有效期、授权、目录及代次。returned() 返回经核的来源 Issue 和原有序四笔 Receipt 字典。finish 在同锁内核来源、原读回与投影，最后再核实时登记才写确认。回调不重取同锁或等待另一进程。实际锁与权源由原方提供，程序不自签 [C1016][C1020][C1021][C1022][C1023][C1027][C1030]。

## 2　增量计划与首证 [C1031][C1032]

预先固定四项计划、程序和手例，首轮一次退出 0，标准错误为空，无本轮首错。十七件前后摘要相同。Windows Python 3.9.13 采用独立写进程，九组共 207 对观察与预期相符。仅复用 29L 人工会话、管道、原参照构造等组件。未重跑旧套件或争锁试验 [C1015][C1031][C1032][C1033][C1034][C1035][C1036][C1041]。

- 正常组读端 42608 与写端 40928 对同一文件设备和 inode 核符。旧读实例先被拒，未占号。有效实例领取后，C5430 在源端预约，控制程序另核标记与本代相合。一次预约、一次取窗，四用途逐一回读并由父端比较，先归还物理再归还源租约，仅一次私有见证，最终 CONFIRMED [C1014][C1025][C1026][C1027][C1031][C1034]。
- 首次读回时改锁文件、调用实例、预约号或代次均被拒。主件待确认，未返回回执。已取得四笔正确回执后，缺归还状态、回执来自旧实例、取证后代次漂移或少末笔均未登记。八组都保留源端占用与读端 .taken，未写 .ok [C1031][C1034]。
- 本机使用真实分进程和文件锁，启动实例替换沿同一 PID 人工注入，未制造操作系统 PID 复用。登记、当前状态和回执来源是人工投影，测试控制程序直接观察人工标记。没有验证签名、实际撤回源、现场主体、POSIX 语义、真实部署或原域传送，未接站、取实物或评分 [C1001][C1015][C1016][C1030][C1031][C1034][N01]。

## 3　前提与扫描 [C1037][C1041]

records/commands.txt 按本轮 Codex 操作至首证回读及取模板归一，逐行列角色及支撑节号。records/scan.txt 留本机人工目录底单及原始扫描。首扫前预读发现本地函数 connect，保留未运行模板并先记原因。scan_bound.py 保留全部词项和两处原始命中。第 135、137 行均指向 127 行局部定义，仅调用 relay.load。其余所查直接命令和新增程序调用无未解命中 [C1031][C1037][C1038][C1039][C1040][C1041]。

手核九个写端子进程均作本机人工投递后退出，旧主机和旧运行作业未触及。未展开解释器、依赖内部与间接调用。快照后仅制作并核读扫描、程序差异 records/addition.diff、本文及相邻回执。门工具按设计核普通绑定。本会话留交，无站端命令或外转 [C1001][C1031][C1034][C1041][C1042]。

SUPERSEDED-OK parent.py 取原 29L 使用的父端回执及确认顺序 [C1010][C1015][C1027]。
SUPERSEDED-OK first.txt 上轮核回首证仅作范围依据，本轮原证另存 29n [C1029][C1034]。

```claims
C1001 | sha | cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C1002 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29N.txt | e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64
C1003 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1004 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C1007 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1008 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C1009 | sha | cl_mainline_coord_resume_20261226/takeover/P06_P09_NEXT_29L.md | 9878618d2c98e1c4a3213b0df53872c6cfcc8bf1b83f2f7d383c015ee8af8363
C1010 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/HANDOFF_P09_COMBO_29L.md | c48c08096ff3ed718eda03e819721339b275e6d8e300d123419efb86f108000b
C1011 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/CLAIMS_HANDOFF_P09_COMBO_29L.txt | 471e5571f35e12f00f6d67ce8a6df7f7d1893247a231c8932c534d32afee4396
C1012 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29l/HANDOFF_P09_RESERVATION_29L.md | 899ffc025a766302606962743962384828da930d560fad0eadee8238b48ac1e6
C1013 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29l/CLAIMS_HANDOFF_P09_RESERVATION_29L.txt | a820d76d305c40960db199ce4b6a4f6ec6b66a06b69c87de3545fa87a5ada090
C1014 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29l/reservation29l.py | 2eb884796c862338652709a0c494e17f95b9f157fcca3f93d0077edccfddc797
C1015 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/check_layers.py | cae648e2e2d01fdb095b9746fed73f13e4b9a4f3bfcb6b8c8d69e5ebe1dbff14
C1016 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/mutex29j.py | 5fd370a78e160377bb6e6c96a2bde18045e79566208c7657bcae6ddc9c25aa41
C1017 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29j/live29j.py | 3a7a76306ecbb4e457ffbc5cec4da46541dfbf47bf479d7b47279a90186859b8
C1018 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29k/cursor29k.py | d9440c4dcf77c086121fa5bcbff373bc5e1397ac1194e90c962ff4883136ce29
C1019 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/runtime/producer29i.py | ae6ea17f37f6341559a1850064d3c526bec769790de6d64ed71351eab9c77bd4
C1020 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/critical/critical29i.py | d7c987a67c7f9495278c2035203a89104528634a4671b0f8eba6dc71cc7e8665
C1021 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/claim29i.py | 332b76f5f3024964ef14f55fcadfec84a260549e8d67f16832e013d169948d3a
C1022 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/supply29i.py | ffd2d810b250f9d543de76752061b1cd07ca6f4ce9d011b41a485330c306306f
C1023 | sha | cl_mainline_coord_resume_20261226/takeover/reg29i/registry29i.py | 6817457af0714ab7a617b98e3224180884636d5e00b4170f321c5d30a810a722
C1024 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/reader_edge29h.py | bf631bfed39ee001b532b4ad44a4dc50545807bc01cf1dbc7990d9a95bf408b5
C1025 | sha | cl1331_wf_nuplan_142/primary_29a/file29.py | a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205
C1026 | sha | cl1331_wf_nuplan_142/evidence_link_pc_1228/service_link.py | 054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b
C1027 | sha | cl1331_wf_nuplan_142/pc_parent_1228/parent.py | 0b368a6210c57a495f39d008d0371b388ddfc8a05cebaddaa98c13cadb61bbdd
C1029 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/records/layers/first.txt | 1e064dd6abec8450e661f9e6b0ec161e7a31c51d8088a0155980a2e07785e13a
C1030 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/relay29n.py | 04ac7ffe812b9bc648b61730a8d3a2f48869be320615980b52c0b596b6843846
C1031 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/check_relay.py | 689934152a6542c86b47d7fb6bbdb7a18f20cf03a0957eb2b08d0b22b012e102
C1032 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/PLAN_RELAY.txt | 754f30905c8ad43925b7a9ec2fea630b3615f7a8b66ecec89bee9c8e49a1089e
C1033 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/records/before.txt | 68fc0d8592488b695ffdb1bb39e42367ad33bcdf2650c8d91c42bc755150b78c
C1034 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/records/first.txt | 2d5b316c0ba17e4d1a2b0b88bf76298433227a4e276265251321ed0390cbb481
C1035 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/records/stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C1036 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/records/after.txt | 68fc0d8592488b695ffdb1bb39e42367ad33bcdf2650c8d91c42bc755150b78c
C1037 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/records/commands.txt | dfbac039fefa03235e8a4c51d7284fc5ee3c16c12b6fb465d1cc07bd8d0a6f74
C1038 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/scan_relay.py | 25f31075f56a78a76384b53b1b6a1f090c9e94914ccfad3682f19f152a9fb291
C1039 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/records/scan_basis.txt | 3d51f6deb338ac584e725e1b879a81e8d2e565b669f666a2c43c94d9396a3bb0
C1040 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/scan_bound.py | acb7f398fe44cd028fb8eba69c4893ffacf1502720db95ae445319da291e5ebc
C1041 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/records/scan.txt | 890c2b2b77826dd8c7be0ca308d0e8856eff3e927d56de26a907f23eb3645879
C1042 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/records/addition.diff | 2f60ff07c47bcaf37e2bb3cbe8b24e8542670e5003637400ca4285d27a1030f4
N01 | nocode | 原域登记、签发与保管方的实际身份、软件部署和证据接口仍待外方提供。
```
