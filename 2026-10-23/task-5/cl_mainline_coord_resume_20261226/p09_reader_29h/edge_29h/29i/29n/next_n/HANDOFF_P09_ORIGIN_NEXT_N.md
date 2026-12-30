# P09 独立读回　原控制来源与受托验真增量 [C1301][C1343]
Tier 1 - 混用阶段许可会造成越权。旧阶段件不受理，真实签发来源未核前不得启用 [C1304][C1312][C1320][C1343]。
Action: none

交统筹一件 origin_n.py 和新增差异。只接原 direct_n 的 verify 参数。已能按独立取得的原件摘要比对同一缓冲、登记和实时许可。第一处缺证仍是原保管方将具体 P09 原控制字节、本人明确许可及独立登记绑定在一起的认证依据。当前材料未证明 P09 的签名格式、原验签程序或实际出具人身份 [C1313][C1316][C1317][C1329][C1330][C1342][C1343][C1353][N01]。

## 0　接令与范围 [C1301][C1302]

新单及原直连交接的相邻回执均核末行 PASS、填时摘要和实件。原任命限定独立读回，工程代批沿原令，负责人保留科学许可。主线补页末项确认口径和范围，无本次 P09 放行。软件安装单只准普通安装，回执为 SOFTWARE_ONLY。未见与派发理由相反的证据。沿原第 07 版两技能与纪律 v4 全文，两技能摘要见扫描第 8、9 项。原 29N 目录新建 next_n，初查空位，前版保留 [C1301][C1302][C1303][C1304][C1305][C1306][C1307][C1310][C1311][C1312][C1313][C1314][C1315][C1322][C1350][C1352]。

## 1　格式、来源及出具角色 [C1316][C1317][C1320]

|证据|本次能核的边界|
|---|---|
|原通道 R2|29A 所引 phase.py 的 verified、load、_run 对阶段 JSON 核外给摘要、拒重复键。使用 scope、phase、owner、signed_at、item13_sha256、inventory_sha256、truth_join、attempt，另有资源和阶段绑定。该路径要求 truth_join 为假、尝试为一。owner 与时间字段有值不足以证明签名。原说明将签名、签发者及范围交外部核验 [C1316][C1320][C1344][C1347]。|
|原 241 传输|bootstrap241.station 受既有引导方约束。bind241_r4 从外部服务取得当进程传输授权，核 send_history 或 receive 阶段和前序。该程序未给出 P09 主件读回许可。未调用旧通道或其一次性入口 [C1316][C1318][C1319][C1320][C1350]。|
|提案及安装|原 REQUESTS 的 S 项为行政比对提案，authority 为空。第 12832 号交回软件 56 件、内外退码零。两者均不能出具业务读回许可 [C1311][C1315][C1317][C1347]。|
|本岗原接口|Registration 和 Snapshot 是程序内投影。Registry 负责原主体、用途、时间和撤回核对。原 direct_n 将稳定读取的整件交 verify。原源预约只证明相应占用，不能代替工程登记或负责人许可 [C1321][C1323][C1324][C1329][C1330][C1332][C1338][C1340][C1341]。|

最小软件接法为在受托装载方创建 verify = origin_n.bind(reference=..., coordinator=..., principal=..., approval_sha256=..., registrations=..., clearance=..., clock=...)，将返回值作为原 direct_n.attach 的 verify，其余原参数和同锁读法不变。新模块不取路径、不创建许可、不调用业务 [C1329][C1330][C1333][C1334][C1335][C1336][C1337][C1339][C1343]。

1. 负责人另批实际用途。受托原控制保管方先依原格式验明签发者、整件、P09 作用域及与唯一引用的联系，由独立渠道给已验原件的 approval_sha256。该值不得从待核文件、写端自述或安装回执反填。具体原域保管人和认证实现未由本单证实，不能据旧传输角色推定 [C1304][C1306][C1316][C1317][C1319][C1329][C1342][N01]。
2. 统筹为工程登记保管人。registrations() 在原锁内返回已认证主体和本号全部匹配项组成的元组，每项为原控制摘要与原 Registration 二元组。仅收一项。独立受托方按负责人原批和实时权源给 clearance()，返回同一原控制摘要及当前 Snapshot。两个零参数读取器均由原受托装载方绑定，不接收待验正文、请求主体或写端预期。签发认证须在原域完成，不能把两个本机函数视为来源独立的证据 [C1306][C1313][C1321][C1322][C1329][C1332][C1338][C1343][N01]。
3. 校验后只透传原登记。两侧原件摘要、完整 Activation 与当前用途须合，原授权有效且未撤回。原读端继续核锁、启动实例和持有代。此接法限不可变控制原件与另行实时状态，若原协议随状态改变控制字节则须先补原协议依据。未知格式不从正文推导授权。原域签名认证、受托通道和部署均未验证 [C1329][C1330][C1332][C1333][C1338][C1342][C1343][N01]。

## 2　验收计划与首证 [C1342][C1344][C1345]

先定 SCOPE_NEXT.txt，再冻结 PLAN_ORIGIN.txt 和 check_origin.py。首次运行 python -IB -X utf8 执行本目录 check_origin.py，退出 0，标准错误为空，29 项观察与预期一致，45 件摘要前后一致。无旧模拟复跑。原门程序按其设计核本次普通绑定 [C1342][C1344][C1345][C1346][C1347][C1348][C1349][C1350][C1352]。

核阶段字段与来源、旧通道角色及行政状态。新接口仅以既有 18 字节人工缓冲和内存投影验收。原登记对象按原引用透传，换字节、错号、缺可信摘要、登记不唯一、两方摘要失配、许可缺失、换目录身份、用途冲突、撤回及到期均拒绝。阶段、安装、提案三种已知形状即使摘要匹配也拒绝。未运行 attach，未取得真实登记、原签名、密钥或现场身份，未做原域认证或端到端验收 [C1331][C1343][C1344][C1347][C1352][N01]。

## 3　前提与扫描 [C1350][C1351][C1352]

records/commands.txt 由本轮 Codex 操作归一。第 1 至 15 项为派发、权限和前件，第 16 至 41 项为原接口、依据、背景和已有人工件，第 42 至 49 项为新增范围、程序与首证。audit_origin.py 产出 records/scan.txt 及 records/addition.diff，直接命令与新增程序直接调用未见所查破坏性或连接动作。未展开解释器和间接调用。原 phase 按模块名引入 apply_session，仅对该阶段程序旁同名文件 Test-Path 返回假，不推断原装载位置或其他目录。原域实件未探查。无服务器命令、启用、评分或转发 [C1320][C1344][C1350][C1351][C1352][C1353][N01]。

SUPERSEDED-OK bind241_r4.py 仅核原 29A 指向的传输授权来源 [C1316][C1319]。
SUPERSEDED-OK phase.py 仅核同版阶段控制格式 [C1316][C1320]。
SUPERSEDED-OK PLAN.md 仅核原统筹登记接口依据 [C1321][C1338]。

```claims
C1301 | sha | cl_mainline_coord_resume_20261226/takeover/PRIMARY_SIGN_AND_ENGINE_29N.md | 201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52
C1302 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt | 84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9
C1303 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1304 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C1305 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C1306 | sha | cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C1307 | sha | cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C1310 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1311 | sha | cl_mainline_coord_resume_20261226/takeover/P09_SOFTWARE_29N_r4.md | d84c7a3d720caf5a017d35c41b817529cc1b807598fefb0d64a1cc60b5d45b97
C1312 | sha | cl_mainline_coord_resume_20261226/takeover/records/signed_heldout_29n.json | 30f1d64fdc49ebc26f069d52fff8b696c4ff44b597236743c2daf1d65eb3de8a
C1313 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/ready_n/HANDOFF_P09_DIRECT_29N.md | 208165ee21931233ac7d5af52bab6d4429319c6963e6e73ae08553f2d760c532
C1314 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/ready_n/CLAIMS_HANDOFF_P09_DIRECT_29N.txt | 35d0c053187894bdfbf0f187a698652cd5e947ae2fd58ec00138bcc710aac4bc
C1315 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/records/accepted.json | af1673264813004e40db0fe253a1565cbb518a506e2f43954ce378940f941ee3
C1316 | sha | cl1331_wf_nuplan_142/primary_29a/HANDOFF_P09_29A.md | 9d28590e250b80f4eec0f9692a05fa2979a29b4aa8c1b6af6a9334655cf1839d
C1317 | sha | cl1331_wf_nuplan_142/evidence_link_pc_1228/REQUESTS.json | 4ae4701eb877e493c89fd344908e1849752d4248bb20abbbacf742ca2b7a14b7
C1318 | sha | cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_wf_channel/service241/bootstrap241.py | e595d37c1807cc93af81d646da1c5d3ab43f557ac2618e38afabecb26b96adf0
C1319 | sha | cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_wf_channel/r2/bind241_r4.py | 6cb0ceb9c8ac2d0ada718e6bcf5d824376ac6125af9aaf874143d5100bdefa7e
C1320 | sha | cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_wf_channel/r2/phase.py | 0e5b94b219a6e4971a8fdb0c57658ecc47931c892b3ea6160ca9daa7923263fa
C1321 | sha | cl_mainline_coord_resume_20261226/takeover/reg29i/PLAN.md | be709b0e2a26ad2f9b4697312b3e27a145b4845473ed574f95ffe4349b6fa6a4
C1322 | sha | cl_mainline_coord_resume_20261226/takeover/P09_P06_APPOINTMENTS_29H.md | 11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35
C1323 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29l/HANDOFF_P09_RESERVATION_29L.md | 899ffc025a766302606962743962384828da930d560fad0eadee8238b48ac1e6
C1324 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29l/reservation29l.py | 2eb884796c862338652709a0c494e17f95b9f157fcca3f93d0077edccfddc797
C1329 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/ready_n/DIRECT_PORTS.txt | 79978e2e6f333d525912ed36c60c7f1cb7db020780cfcac8343d23a5a85790f0
C1330 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/ready_n/direct_n.py | 978aa9346f7c7900a2f1b9fb3f6213dcc909e24908ef4a3bff4327e17d823ad5
C1331 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/ready_n/records/fiction.bin | 98628ab7198bb4609428311c499acb8ad4a066bf939be2de281518ab4dd392a9
C1332 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n2/bind29n2.py | cbcc2a43fd4c7bde50a18977fa2d73117c0bbc389417fdcecf6eff3a2d11a863
C1333 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/relay29n.py | 04ac7ffe812b9bc648b61730a8d3a2f48869be320615980b52c0b596b6843846
C1334 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/mutex29j.py | 5fd370a78e160377bb6e6c96a2bde18045e79566208c7657bcae6ddc9c25aa41
C1335 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/critical/critical29i.py | d7c987a67c7f9495278c2035203a89104528634a4671b0f8eba6dc71cc7e8665
C1336 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/claim29i.py | 332b76f5f3024964ef14f55fcadfec84a260549e8d67f16832e013d169948d3a
C1337 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/supply29i.py | ffd2d810b250f9d543de76752061b1cd07ca6f4ce9d011b41a485330c306306f
C1338 | sha | cl_mainline_coord_resume_20261226/takeover/reg29i/registry29i.py | 6817457af0714ab7a617b98e3224180884636d5e00b4170f321c5d30a810a722
C1339 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/reader_edge29h.py | bf631bfed39ee001b532b4ad44a4dc50545807bc01cf1dbc7990d9a95bf408b5
C1340 | sha | cl1331_wf_nuplan_142/primary_29a/file29.py | a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205
C1341 | sha | cl1331_wf_nuplan_142/evidence_link_pc_1228/service_link.py | 054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b
C1342 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/SCOPE_NEXT.txt | 4ab2aab6efd03f95b4a70635b964ac6bc72c9407fb3e8387376f36df0f62a8e6
C1343 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/origin_n.py | 3d7ff9614c904d9f58f8a230c64cb69273c4e546d45574614e4ca46993c5dec8
C1344 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/check_origin.py | a1934d1b79c202ce4125e8c02495ebf080a2af462a59e2f101ca956a695f7e2a
C1345 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/PLAN_ORIGIN.txt | be489a64fb4cfd3f7d8081a77e6e0bed18efab91ac929e0ec5eaf86e958b8674
C1346 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/records/before.txt | 00ab7b12b5b226e5df2afc0aac7bf8fd97c5cb7787fa7d163793531a6cd498ea
C1347 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/records/first.txt | fb8980b4a080adb24261584fb081ab87cf5e40487c3857c06103de15f5b77b0e
C1348 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/records/stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C1349 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/records/after.txt | 00ab7b12b5b226e5df2afc0aac7bf8fd97c5cb7787fa7d163793531a6cd498ea
C1350 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/records/commands.txt | 875364af543a40ea16e6cf2a211ebc40b0a6dbdf7d506abda4fae1c8705ee616
C1351 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/audit_origin.py | e31f987e645822fa7ac262a4882339cfe4a255dc17b703ba4f332570ac2b6d40
C1352 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/records/scan.txt | 91fd9c43e82350af70cec845e5d50ec0813916cee833c8966f7db84cc4978283
C1353 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/records/addition.diff | a8b16676a268c48996f31e4ce1dcc5611ff2e9c58167eed6e9c046b653104b15
N01 | nocode | 本轮只证明本机软件接法，实际权源、签发身份与部署不在验收结论内。
```
