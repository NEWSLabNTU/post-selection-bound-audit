# P09 第 3 条　登记、持有回执及父端独立接收 [C1101][C1133]
Tier 1 - 旧实例或先前回执可能误入本次确认。本机已接原回执，现场身份与授权仍须原方独立提供 [C1101][C1111][C1137]。
Action: none

交统筹的程序为 29n2/bind29n2.py，新增差异见 records/addition.diff。原 29N 的 live 与 returned 均由本版生成。程序只核已经过来源认证的三方记录，既不签发也不把字段一致当作来源认证。本机一次验收通过 [C1118][C1132][C1133][C1137][C1143]。

## 0　第零步与授权 [C1101][C1102]

新单、上单和 29N 读端交接的相邻回执均核填时摘要及末行 PASS。本条点名件、统筹独核中本岗三项与本地摘要相符。沿原任命、两技能第 07 版和纪律 v4 全文，原组合作为接口依据。上轮证据明确使用人工投影，未见与本条理由相反的原证。29n2 原未占用，本次仅新增本机候选，未接站、部署、填签、读实物或评分 [C1101][C1102][C1103][C1104][C1105][C1106][C1107][C1108][C1109][C1110][C1111][C1112][C1113][C1114][C1117][C1140][C1142]。

## 1　统筹登记最少外给项 [C1132][C1133]

先定三方接口及出处 SOURCES_29N2.txt。第一处现场缺证是绑定唯一原登记的已认证读取通道和本次有效授权。登记时填静态绑定，后续持有、比较和归还由各自原方随发生提供，不能预填完成 [C1101][C1111][C1132][N01]。

|出具人|登记前交给统筹或受托装载方的最少项|运行时由原方直接提供|
|---|---|---|
|统筹原登记方，科学许可另取负责人原批|唯一引用号、有效区间、原 Binding 的域、批、代、包、有序键、日期件、三系统与软件版本及双方主体。引入下两方核定的目录、锁、启动实例、预约号和持有代，不从主件反填 [C1101][C1118][C1123][C1126][C1132]|issuer(reference) 返回唯一 Registration，含当前允许用途、授权与撤回。统筹工程核准不得充作负责人科学许可 [C1101][C1133][N01]。|
|原 142 源与主机持有人、同机受托装载方|唯一预约号、持有代 epoch、写端启动实例、原批准绑定及实际同机锁身份。启动实例须含 PID 和不复用的启动代，持有代须来自本次原租约分配。锁绑定主机、锁目录及文件位置、设备与 inode [C1107][C1118][C1119][C1128][C1129][C1132]|holder(reference) 交唯一 Holding。Stamp 带原引用、完整绑定、预约号、持有代、实际写端实例及锁。并交源与物理租约当下状态。预约标记、进程号、调用成功均不足以单独证明归还 [C1128][C1129][C1133]。|
|独立保管及父端受托接收方|独立读端主体与启动实例，主件及读端管理目录的绝对位置、设备、inode，认证对端和原父端回执通道的来源。受托装载者另给可信时钟和原 parent 模块 [C1118][C1120][C1121][C1127][C1132]|receiver(reference) 交唯一 Reception。独立观察同一 Stamp 和读端实例，按原父端比较完成顺序交 compared。最终只取原父端返回第三项的有序四笔 Receipt。缺项不得自行补造 [C1122][C1126][C1127][C1133]。|

实际开始前，三方仍须交已核的原域读取实现及认证绑定、现场实例及目录观察、锁语义、有效授权和装载记录。本机未核具体签发历史、生产密钥、部署位置或操作系统启动代。新代码不指定另一个签名格式，不创建服务 [C1101][C1132][C1133][N01]。

## 2　可用接法与首证 [C1133][C1134][C1135]

受托入口为 bind29n2.load(reference=reference, principal=principal, pin=pin, issuer=issuer, holder=holder, receiver=receiver, parent=parent, clock=clock)。每个读取器只收引用号，返回该来源下所有匹配原件组成的元组，要求恰好一件。返回 port 和保管方私有 finish。写端沿 port.identity 与 port.lookup。原父端受托接收处对完整返回调用 project_parent(outcome)，仅保留 outcome[2]，核对端用原 Receipt 类型及逐项字段，再交原供给程序核实际读回 [C1118][C1122][C1124][C1125][C1126][C1127][C1133]。

初次按独立锁绑定取登记。领取和最终确认复用原临界区，读回期间每次实时取证单独取得同一把短锁，不跨主件读取持锁。三方投影只接受尚未占用、共同持有、共同归还所对应的三组状态。持有期核实际源租约和对端，不能把外层 Run 结束后才更新的 ownership 当作持有期观察。最终核当前授权、原回执及临落盘前的再次读取。原方状态发布与撤回也须同锁，读取器在锁内不得等待对端或重入 [C1118][C1119][C1120][C1121][C1123][C1128][C1132][C1133]。

按四行计划首轮一次退出 0，标准错误为空，无本轮首错。101 对观察相符，十七件摘要前后一致。Windows Python 3.9.13 下四个独立子进程使用原 parent.run 和原 Outputs，借用旧人工会话，不运行旧套件或争锁。每次均核第三项为原字典、跨进程接收后的四笔类型与内容、两项归还顺序。锁函数观测显示每次取证恰在一层锁内，正常例初取一次登记、领取两组三方读、四用途共十六组、最终三组，确认后已解锁 [C1126][C1127][C1130][C1134][C1135][C1136][C1137][C1138][C1139][C1142]。

无原父端返回直接拒绝。缺登记、重复登记、无持有回执、无接收、持有代不同、源端或接收端观察到旧写实例、已撤回共八例均未领取。正常例确认。缺共同归还、缺原字典或最后一次读取时首笔引用变化均未确认。测试用人工登记、启动代、状态及本机受控管道，未验证现场通道认证或真实业务 [C1134][C1137][N01]。

## 3　前提文件与命令扫描 [C1140][C1141][C1142]

records/commands.txt 按本轮 Codex 直接操作至验收读回归一，列出前提节号与工具。records/scan.txt 原样附人工目录、直接命令及两个新增程序的直接调用检查，所查破坏性或远端操作未命中。人工管道仅接本机自造子进程，函数观测仅限本次验收进程，已解除。未展开依赖、解释器和间接调用。快照后只作扫描、差分、交接、门核与读回，门按设计核普通绑定。无站端命令或转发 [C1134][C1137][C1140][C1141][C1142]。

SUPERSEDED-OK parent.py 采用原供给与 29L 人工接点对应的原父端类型和返回 [C1106][C1127][C1130]。
SUPERSEDED-OK first.txt 29N 与 29n2 两份首证各对应原接头和新增读取器 [C1113][C1137]。

```claims
C1101 | sha | cl_mainline_coord_resume_20261226/takeover/PRIMARY_BIND_AND_PREP_29N.md | 74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287
C1102 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_BIND_AND_PREP_29N.txt | d5696f6f4cf82a1d0365e4faf484eedbe0adcff98cee331ad13ac43b4f387fbb
C1103 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1104 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C1105 | sha | cl_mainline_coord_resume_20261226/takeover/P09_ENDPOINTS_29J.md | 7bd627ae2da17daa26db511337fbb61b826ecf4fcffaf33a59906204adcaf936
C1106 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/HANDOFF_P09_COMBO_29L.md | c48c08096ff3ed718eda03e819721339b275e6d8e300d123419efb86f108000b
C1107 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29l/HANDOFF_P09_RESERVATION_29L.md | 899ffc025a766302606962743962384828da930d560fad0eadee8238b48ac1e6
C1108 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C1109 | sha | cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C1110 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29N.txt | e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64
C1111 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/HANDOFF_P09_RELAY_29N.md | bc67e9cfc8d2ea042605de38d5c2311da462244d6ab6d37306d7e3d60e98f8d2
C1112 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/CLAIMS_HANDOFF_P09_RELAY_29N.txt | 4af8d349c05fd763540b49e155a65d3503c08d8843e91ee5cf39657ac8ee2cd8
C1113 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/records/first.txt | 2d5b316c0ba17e4d1a2b0b88bf76298433227a4e276265251321ed0390cbb481
C1114 | sha | cl_mainline_coord_resume_20261226/takeover/records/review_29n_dt_r2.txt | 0d86fcdf044f66c71563bcac5d02c225b91c4f11e964a06eb0b5783d84595eb1
C1117 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1118 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/relay29n.py | 04ac7ffe812b9bc648b61730a8d3a2f48869be320615980b52c0b596b6843846
C1119 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/mutex29j.py | 5fd370a78e160377bb6e6c96a2bde18045e79566208c7657bcae6ddc9c25aa41
C1120 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/critical/critical29i.py | d7c987a67c7f9495278c2035203a89104528634a4671b0f8eba6dc71cc7e8665
C1121 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/claim29i.py | 332b76f5f3024964ef14f55fcadfec84a260549e8d67f16832e013d169948d3a
C1122 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/supply29i.py | ffd2d810b250f9d543de76752061b1cd07ca6f4ce9d011b41a485330c306306f
C1123 | sha | cl_mainline_coord_resume_20261226/takeover/reg29i/registry29i.py | 6817457af0714ab7a617b98e3224180884636d5e00b4170f321c5d30a810a722
C1124 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/reader_edge29h.py | bf631bfed39ee001b532b4ad44a4dc50545807bc01cf1dbc7990d9a95bf408b5
C1125 | sha | cl1331_wf_nuplan_142/primary_29a/file29.py | a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205
C1126 | sha | cl1331_wf_nuplan_142/evidence_link_pc_1228/service_link.py | 054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b
C1127 | sha | cl1331_wf_nuplan_142/pc_parent_1228/parent.py | 0b368a6210c57a495f39d008d0371b388ddfc8a05cebaddaa98c13cadb61bbdd
C1128 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/runtime/producer29i.py | ae6ea17f37f6341559a1850064d3c526bec769790de6d64ed71351eab9c77bd4
C1129 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29l/reservation29l.py | 2eb884796c862338652709a0c494e17f95b9f157fcca3f93d0077edccfddc797
C1130 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/check_layers.py | cae648e2e2d01fdb095b9746fed73f13e4b9a4f3bfcb6b8c8d69e5ebe1dbff14
C1132 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n2/SOURCES_29N2.txt | ce4c392eb4b7149532af1a877383f524aaf27c9da939c9da40cd0e3d0e9dc99c
C1133 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n2/bind29n2.py | cbcc2a43fd4c7bde50a18977fa2d73117c0bbc389417fdcecf6eff3a2d11a863
C1134 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n2/check_bind.py | 80b426b9499eae14eb5d562f5e8a0321ac6f2fba200e7977dc44c39ce33ff246
C1135 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n2/PLAN_BIND.txt | 0ecf93bee0a5583aeac308fc3d42f8bd46715e432f1f93ffea4b96c381f89606
C1136 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n2/records/before.txt | f8976c7c0f272897f1d17f65649105c8db0b17283c7a1e198859c955d54e2596
C1137 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n2/records/first.txt | b84a55565beb3441bba9bd19269516aafa65dcb25e7d46a10d14c770e10587cc
C1138 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n2/records/stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C1139 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n2/records/after.txt | f8976c7c0f272897f1d17f65649105c8db0b17283c7a1e198859c955d54e2596
C1140 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n2/records/commands.txt | 1b209cea2110d68eba1be9dbe1c073e6499b00547ec94ac6b4fa8f69858de97e
C1141 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n2/audit_bind.py | 641e8744d68b58e3b825cb908807195b995e1c697b652622d48da33f54e45d58
C1142 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n2/records/scan.txt | 3458f6612935e104f301575cfc6952ef4810e8b351148dc951f27868a085079b
C1143 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n2/records/addition.diff | 75c2c95a261686f3b571198b9ade430029ae77875e0f088e0f91c44550d3ceb8
N01 | nocode | 工程验收不产生实际科学授权、部署、实名凭据或原域认证证据。
```
