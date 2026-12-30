# P09 第 2 项　工程登记受托注入与父端直连准备 [C1201][C1240]
Tier 1 - 原授权或接收主体错配会误认回执。各原方仍须在原域证明来源与实际装载 [C1201][C1211][C1240]。
Action: none

本机新增 direct_n.py 和 parent_events_n.py 两件。前者交独立读端受托装载，后者供原写端装载方包住唯一生产调用。仅交候选和差异，旧程序原样保留。未申请身份、核发、部署、接站、开启服务或评分 [C1201][C1240][C1241][C1242][C1249][C1252][N01]。

## 0　依据和范围 [C1201][C1202]

本单、前单、29N2 交接均有相邻回执，填时摘要吻合，末行 PASS。原 29N 读端与统筹核收 C5956、C5957 对应的原交付一致。原程序要求外部取得三方投影，未发现与本次补接理由相反的证据。沿原第 07 版两技能和纪律 v4 全文，实测两技能摘要列在扫描底单第 14、15 项。工程保管由统筹负责，科学决定仍归负责人 [C1201][C1202][C1203][C1204][C1205][C1206][C1207][C1208][C1209][C1210][C1211][C1212][C1213][C1216][C1217][C1251]。

新位置 29n/ready_n 经 Test-Path 初查未占用。只取原单普通程序、指定行政依据及自造件。本轮未开实际控制、真实身份或业务材料。原绑定程序及交付门按其设计读取本次普通绑定 [C1201][C1243][C1249][C1251][N01]。

## 1　交统筹的最小字段、调用及部署差异 [C1240][C1241][C1242]

|归口|现场要给的最少内容|
|---|---|
|工程登记保管人|唯一 reference、已认证统筹主体 coordinator、原保管人指定的单一 control 绝对文件和原受托 verify。沿用 Registration 的原 Issue、独立管理目录 Store、持有代、当前用途、允许状态和撤回状态。Issue 包含 Activation、同机锁、预约引用和双方启动实例。Activation 绑定原 Binding 全字段、主件位置及设备与 inode、起止时间 [C1211][C1217][C1219][C1222][C1224][C1227][C1240]。|
|原控制文件及授权保管人|verify(raw, reference) 必须对这一次稳定读取的同一缓冲做来源认证，返回认证出的登记保管主体和全部匹配原记录元组。每次按原有效授权、撤回状态和当前允许用途出具。原登记、原主体及负责人许可不能由调用参数或程序自述替代。首缺为这个原验真器与原控制来源的已认证绑定。本单未给出可实核的原格式和信任锚，保留这一外部接口，未发明格式或自造密钥 [C1201][C1206][C1217][C1226][C1237][C1240][C1241][N01]。|
|原持有人及独立受托接收方|原 holder 给同号唯一 Holding，原 peer 直接观察本地和对端主体、本地启动实例与对端 Stamp，按同号、同代、同预约和同锁核。受托装载方另给时钟、锁 pin、独立 principal 和原父模块。原域认证通道、实际启动代及持有代、当次授权、时效、用途进度、归还和原回执均待真实发生，未预填 [C1217][C1219][C1220][C1237][C1240][C1241][N01]。|

1. 独立读进程调用 direct_n.attach(reference=..., principal=..., pin=..., parent=..., coordinator=..., control=..., verify=..., peer=..., holder=..., clock=...)。四项返回依次为原协议读口、私有比较通知、私有原字典接收、仅保管人持有的 finish。读口仅给原 lookup 通道。接收通知须限经过认证的原父端装载方。三方短观察在既有锁内进行，不得在锁内回调远端或再取锁 [C1217][C1219][C1220][C1221][C1223][C1225][C1240][C1241]。
2. 原写端受托装载方在原调用处用 parent_events_n.run(producer_run, services=services, compared=compared, returned=returned, **其余原参数)。两项通知使用已认证且逐笔应答的通道。物理 valid 成功且父端已经比较引用与正文后才传用途。该时点尚早于 connect29 内部后续检查及 Writer.confirmed，不能据此认定写端成功。当前用途保持到应答完成，原授权方才可按原规则推进下一项，末项保持到终核 [C1226][C1227][C1228][C1229][C1233][C1234][C1235][C1240][C1242]。
3. 原 producer29i.Run.run_once 正常返回后只交第三项原字典，完整原返回留写端。原通道须保持已核的父端 Receipt 类型，不接受对端自行构造的替代回执。事件逐笔与本端 lookup 配对，比较时源和物理租约均须在持，终收时均须归还。接收应答仅表示收件。由保管人独立调用 finish 后沿原路径复核四笔和最终授权。任一读、比较、接收或终核失败均不重试 [C1217][C1221][C1222][C1223][C1228][C1229][C1241][C1242]。

## 2　验收计划、首证与未核范围 [C1243][C1244][C1246]

冻结计划及程序见 PLAN_DIRECT.txt、records/before.txt。执行 python -IB -X utf8 运行本目录 check_direct.py，首次退出 0。46 项观察与预期相符，标准错误为空，24 项前后摘要底单相同。重复使用旧夹具的构造器，未调用旧验收入口 [C1218][C1230][C1231][C1232][C1243][C1244][C1245][C1246][C1247][C1248][C1249][C1251]。

- 控制单元八次交验原人工缓冲。错主体、多记录、撤回、无权、错用途、换代和有效期终点分别拒绝。接收单元拒绝错误对端、旧启动代、旧持有代、缺对应读回和物理未归还。正确的逐笔事件可达私有关闭回调 [C1217][C1224][C1241][C1243][C1244][C1246]。
- 生命周期单元实调原 producer29i.Run 与 parent.run，原四笔比较通知顺序正确，传出原第三项字典，观察到逻辑关闭、物理归还和源归还。物理拒绝无额外通知，拒收应答及缺字典均停止。使用人工会话、存取、业务口和租约。未跑完整写端加载器、实权 attach 或跨域传输，未重演三方联调。现场安全性及实际批准均未核 [C1228][C1229][C1233][C1242][C1243][C1244][C1246][N01]。

## 3　前提与命令底单 [C1249][C1250][C1251]

按本轮 Codex 工具记录归一为 records/commands.txt，附 records/scan.txt 原始输出。第 1 至 16 项对应第 0 节，17 至 35 项对应第 1、2 节，36 至 39 项为背景。40 至 48 项为接口、程序、计划和首轮证据。其余扫描与交接工具及门核列在底单尾部。audit_direct.py 生成扫描和 records/addition.diff，直接命令与三个新增程序的直接调用未见所查破坏性或连接动作。未展开间接调用和解释器内部。无服务器命令，无另行转发。原控制和身份来源留在原保管域，未作存在性探测 [C1201][C1249][C1250][C1251][C1252][N01]。

SUPERSEDED-OK parent.py 沿用原父端调用及回执类型 [C1211][C1228]。
SUPERSEDED-OK host29h.py 采用原 writer29i 对应的 edge_29h 版本观察比较时序 [C1233][C1234]。

```claims
C1201 | sha | cl_mainline_coord_resume_20261226/takeover/PRIMARY_ORIGIN_AND_SETUP_29N.md | 30b139d4419c2861a5fd13bf643df97b6cfa9d068f26e6f551ea1aa8abd222be
C1202 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_ORIGIN_AND_SETUP_29N.txt | f0aa76257eb8bf753407d312086dabe4c581456c5014986f7032cf4d635e91df
C1203 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1204 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C1205 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C1206 | sha | cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C1207 | sha | cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C1208 | sha | cl_mainline_coord_resume_20261226/takeover/PRIMARY_BIND_AND_PREP_29N.md | 74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287
C1209 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_BIND_AND_PREP_29N.txt | d5696f6f4cf82a1d0365e4faf484eedbe0adcff98cee331ad13ac43b4f387fbb
C1210 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/HANDOFF_P09_RELAY_29N.md | bc67e9cfc8d2ea042605de38d5c2311da462244d6ab6d37306d7e3d60e98f8d2
C1211 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n2/HANDOFF_P09_BIND_29N2.md | 5ea7e2598b9ff245db49ccda2144225a6a3588f13989646b2c4ff3341813f2af
C1212 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n2/CLAIMS_HANDOFF_P09_BIND_29N2.txt | ce24c6353f31ef20198b69e85a9f88505c5d85ca23faab464acc34c07268d8e8
C1213 | sha | cl_mainline_coord_resume_20261226/takeover/records/receipts_29n_hosts.txt | a875c02851e2e23cc50f1fe6345f76c9a284f709cf424fb843089e8f0b31be7a
C1216 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1217 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n2/bind29n2.py | cbcc2a43fd4c7bde50a18977fa2d73117c0bbc389417fdcecf6eff3a2d11a863
C1218 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n2/check_bind.py | 80b426b9499eae14eb5d562f5e8a0321ac6f2fba200e7977dc44c39ce33ff246
C1219 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/relay29n.py | 04ac7ffe812b9bc648b61730a8d3a2f48869be320615980b52c0b596b6843846
C1220 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/mutex29j.py | 5fd370a78e160377bb6e6c96a2bde18045e79566208c7657bcae6ddc9c25aa41
C1221 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/critical/critical29i.py | d7c987a67c7f9495278c2035203a89104528634a4671b0f8eba6dc71cc7e8665
C1222 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/claim29i.py | 332b76f5f3024964ef14f55fcadfec84a260549e8d67f16832e013d169948d3a
C1223 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/supply29i.py | ffd2d810b250f9d543de76752061b1cd07ca6f4ce9d011b41a485330c306306f
C1224 | sha | cl_mainline_coord_resume_20261226/takeover/reg29i/registry29i.py | 6817457af0714ab7a617b98e3224180884636d5e00b4170f321c5d30a810a722
C1225 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/reader_edge29h.py | bf631bfed39ee001b532b4ad44a4dc50545807bc01cf1dbc7990d9a95bf408b5
C1226 | sha | cl1331_wf_nuplan_142/primary_29a/file29.py | a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205
C1227 | sha | cl1331_wf_nuplan_142/evidence_link_pc_1228/service_link.py | 054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b
C1228 | sha | cl1331_wf_nuplan_142/pc_parent_1228/parent.py | 0b368a6210c57a495f39d008d0371b388ddfc8a05cebaddaa98c13cadb61bbdd
C1229 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/runtime/producer29i.py | ae6ea17f37f6341559a1850064d3c526bec769790de6d64ed71351eab9c77bd4
C1230 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/check_layers.py | cae648e2e2d01fdb095b9746fed73f13e4b9a4f3bfcb6b8c8d69e5ebe1dbff14
C1231 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29j/live29j.py | 3a7a76306ecbb4e457ffbc5cec4da46541dfbf47bf479d7b47279a90186859b8
C1232 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29k/cursor29k.py | d9440c4dcf77c086121fa5bcbff373bc5e1397ac1194e90c962ff4883136ce29
C1233 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/next/writer29i.py | a18b0efb3ffcf22493dca0eed2c0d2dbb961a19d583d269d28a90c63ec09fd7e
C1234 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/host29h.py | 6478df60a0acfb63f4cdda2688b15fa3dc74280b6646a1ad959599873016dc65
C1235 | sha | cl1331_wf_nuplan_142/primary_29a/connect29.py | 60170290a8ee6080e64b887a62488619043ba5ff7a8e16e3628c8cb1d96ab623
C1237 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n2/SOURCES_29N2.txt | ce4c392eb4b7149532af1a877383f524aaf27c9da939c9da40cd0e3d0e9dc99c
C1240 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/ready_n/DIRECT_PORTS.txt | 79978e2e6f333d525912ed36c60c7f1cb7db020780cfcac8343d23a5a85790f0
C1241 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/ready_n/direct_n.py | 978aa9346f7c7900a2f1b9fb3f6213dcc909e24908ef4a3bff4327e17d823ad5
C1242 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/ready_n/parent_events_n.py | 2da105112b57ec062616a4817388a978e0821b6269f5331f7db0d7d4afbab8b5
C1243 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/ready_n/check_direct.py | 27d689c324b2ffd96b09fe29e82edfa925c4dbff5752f4ca5aecd84148779a2a
C1244 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/ready_n/PLAN_DIRECT.txt | 6f66db420afe86c67002be0f484fb040e4486a1233735f9aaa409f9e2156aa45
C1245 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/ready_n/records/before.txt | bfb39aea9d709331481efb2cb03ddbd5d97c60fba6bb94a17c9eafc1c26ffa7a
C1246 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/ready_n/records/first.txt | 6753496aac4bb1db4348f35c9f407bc4e0fba82bdca2b74abae22e330bb939eb
C1247 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/ready_n/records/stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C1248 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/ready_n/records/after.txt | bfb39aea9d709331481efb2cb03ddbd5d97c60fba6bb94a17c9eafc1c26ffa7a
C1249 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/ready_n/records/commands.txt | 95310a19db91cc6576925eb8762f3c460db9e8393fa664b18ed1a06cb6d1f37a
C1250 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/ready_n/audit_direct.py | 65433060d4de0c57f6a1de47e850ae42f7a35afaf9e213c06f2b5360542bb4db
C1251 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/ready_n/records/scan.txt | c38e0cc300c19398a40f070c646881f4e5016bf70d15110319d82efb242ef179
C1252 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/ready_n/records/addition.diff | 629ef88d0c594818937878b83b32ec5fb2746d27d188d477ff2a1a2ace0de0f3
N01 | nocode | 工程交接不核发访问，不证明原域身份、科学许可和实装。
```
