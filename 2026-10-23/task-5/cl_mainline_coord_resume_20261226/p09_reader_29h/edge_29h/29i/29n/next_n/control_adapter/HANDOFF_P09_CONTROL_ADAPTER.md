# P09 第 2 项　原批、工程登记与当前状态分开读取 [C1401][C1436]
Tier 1 - 来源混用会使过期或被撤回的许可误入读回。受托文件读取已在本机用虚构件验收，现场未启用 [C1401][C1437][C1440]。
Action: none

交统筹 control_adapter.py、PORTS.txt 与新增差异。原验真器的 registrations 和 clearance 已各接一个真实文件读取器。原批整件仍由原 direct_n 稳定读取。三者只做本机合成验证，未填签、未接站、未读标签、未评分、未转交实权 [C1419][C1421][C1423][C1435][C1436][C1437][C1443][C1446][N01]。

## 0　接令、原权与版本 [C1401][C1402]

本单、前单、直连和原验真交接均核填时摘要与相邻回执末行 PASS。第 07 版两技能摘要见扫描第 8、9 项，纪律 v4 与原全文版本相符。按原任命分工，只在本人 next_n 下新建 control_adapter，初查未占用，原件不改。前版依赖两个外给零参读取器，本单补文件取值，未见与理由相反的原证 [C1401][C1402][C1403][C1404][C1405][C1406][C1407][C1410][C1413][C1414][C1416][C1417][C1418][C1419][C1420][C1421][C1443][C1445]。

唯一科学权源为负责人对本次用途的明确原批。复用原格式追溯，旧 R2 阶段和安装回执均不能作评分授权。原补页范围也不产生本次实际许可。所核条文未规定本项另一个科学权源或固定的 P09 许可文件格式。下述 JSON 仅为原程序类型的本地工程表示，不能证明签发身份或原件效力 [C1401][C1404][C1406][C1411][C1412][C1415][C1419][C1421][C1435][N01]。

## 1　统筹独立接收与交付的最少项 [C1401][C1435][C1436]

|来源与责任|需由原域独立交付的内容|文件与用途|
|---|---|---|
|负责人原批，受托方核原文与用途|原文不可变整件、独立认证的整件 SHA-256、唯一引用、获批用途集合和对应完整 Activation。三者形成内存 Approved。原文与获准范围须能逐项追溯，不从候选正文回填预期 [C1401][C1419][C1421][C1435]|control 绑定原件绝对路径。原 direct_n 读取同一缓冲，原 origin_n 核预期摘要。文件不参与自我授权 [C1421][C1423][C1432][C1436]。|
|统筹保管工程登记|受托装载方认证统筹主体。统筹接收 142 原岗的写端实例、主机和锁、预约号及持有代。独立读回方给读端实例和管理目录。统筹合入原 Issue、Store、epoch、当前用途和工程允许与撤回状态 [C1404][C1413][C1424][C1425][C1428]|ledger 仅容本号一行，含原件摘要和完整 Registration。登记读取器拒空或重复，不择优 [C1435][C1436]。|
|原批当前状态的独立保管来源|受托方按负责人原批提供该号当前有效状态与撤回。统筹接收独立来源的路径绑定，不以本身的工程允许位代填。具体原域出具身份仍待独立认证 [C1401][C1419][C1421][N01]|status 含原件摘要和原 Snapshot 的 Activation、purpose、authorized、revoked。须与原批和登记同时相符，原 Registry 逐次核半开有效区间 [C1421][C1430][C1435][C1436]。|

完整 Activation 含引用、Binding、主件目录及设备号与 inode、有效起止时刻。Binding 含域、批、代、包、有序键、日期件、三个成员、软件和外部版本及双方主体。三个路径各交绝对文件位置与父目录 Store 的绝对位置、设备号和 inode。三文件分离，工程和当前状态目录分离。登记和状态两侧都与独立核入的完整 Activation 比较。记录中的业务路径不由此适配器打开 [C1424][C1428][C1430][C1432][C1433][C1435][C1436]。

受托装载方在原锁下调用 control_adapter.sources，参数见 PORTS.txt。释放该次锁后，将返回的参数连同原 pin、parent、peer、holder 交 direct_n.attach。原登记、撤回与最终确认仍用同锁，保留原主体与实例检查。原域须另证目录独占、两方真实身份、变更同步及防回退。本轮未调用 attach，未领取或终认 [C1422][C1423][C1424][C1425][C1426][C1427][C1428][C1429][C1431][C1435][C1436][C1437][N01]。

## 2　新增验收及首证 [C1434][C1437][C1438]

先定范围再冻结脚本和计划。本目录 check_adapter.py 由 python -IB -X utf8 首次运行退出 0，13 项观察与预期一致。38 件前后摘要相同，标准错误为空。所测为新文件适配器经原 direct_n.inject 和 origin_n.bind 的读取路径，未跑旧回调验收 [C1421][C1423][C1434][C1436][C1437][C1438][C1439][C1440][C1441][C1442][C1443][C1445]。

- 同一虚构代的正确登记返回原类型等值对象。首读、到期、同路径撤回三次均由原 stable 实际依序读原件、登记、状态。到期与撤回均拒绝。测试在同锁下仅更新本轮自建临时状态，保留初版和末版，扫描确认只改撤回位 [C1432][C1437][C1440][C1445]。
- 同号换原文在登记和状态正文打开前即拒绝。共享文件、重复行、换包、换有序键及扩大用途均拒绝。本机文件分离与重读不证明原域权限隔离或现场签发 [C1436][C1437][C1440][N01]。

## 3　前提节及扫描 [C1443][C1444][C1445]

records/commands.txt 按本轮 Codex 操作归一，第 1 至 20 项为前件与权限，第 21 至 36 项为程序与接法，第 37 至 42 项为计划及首证。audit_adapter.py 生成 records/scan.txt 与 records/addition.diff，扫描列出人工文件摘要、直接命令和两件新增程序的调用。所查破坏性及连接调用无命中。人工状态改写已在上节列明，测试 connect 仅组装本机 inject。未展开间接调用、解释器或门程序内部。门按其设计读取普通绑定。无站端命令、现场路径探测或对外转发 [C1437][C1443][C1444][C1445][C1446][N01]。

```claims
C1401 | sha | cl_mainline_coord_resume_20261226/takeover/P06_08_P09_NEXT_29N.md | e0514c4260ee8b36bb33e63d172bc46a84f79bec64a8b999d41c189597fb1ad6
C1402 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_08_P09_NEXT_29N.txt | b9d0c19516afbe049f1e4a0f5838b5a4d89de55a5ea3f0df3ecded018544d821
C1403 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1404 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C1405 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C1406 | sha | cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C1407 | sha | cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C1410 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1411 | sha | cl_mainline_coord_resume_20261226/takeover/P09_SOFTWARE_29N_r4.md | d84c7a3d720caf5a017d35c41b817529cc1b807598fefb0d64a1cc60b5d45b97
C1412 | sha | cl_mainline_coord_resume_20261226/takeover/records/signed_heldout_29n.json | 30f1d64fdc49ebc26f069d52fff8b696c4ff44b597236743c2daf1d65eb3de8a
C1413 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/ready_n/HANDOFF_P09_DIRECT_29N.md | 208165ee21931233ac7d5af52bab6d4429319c6963e6e73ae08553f2d760c532
C1414 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/ready_n/CLAIMS_HANDOFF_P09_DIRECT_29N.txt | 35d0c053187894bdfbf0f187a698652cd5e947ae2fd58ec00138bcc710aac4bc
C1415 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/records/accepted.json | af1673264813004e40db0fe253a1565cbb518a506e2f43954ce378940f941ee3
C1416 | sha | cl_mainline_coord_resume_20261226/takeover/PRIMARY_SIGN_AND_ENGINE_29N.md | 201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52
C1417 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt | 84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9
C1418 | sha | cl_mainline_coord_resume_20261226/takeover/PRIMARY_BIND_AND_PREP_29N.md | 74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287
C1419 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/HANDOFF_P09_ORIGIN_NEXT_N.md | 6715dcde0756b1e149597f58cf0035d162ac09efa404fc22c35b53def543342b
C1420 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/CLAIMS_HANDOFF_P09_ORIGIN_NEXT_N.txt | 6090dfa9f757e400fe9970fcbdb6eea7b09f708da33ae57db077c88408de9203
C1421 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/origin_n.py | 3d7ff9614c904d9f58f8a230c64cb69273c4e546d45574614e4ca46993c5dec8
C1422 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/ready_n/DIRECT_PORTS.txt | 79978e2e6f333d525912ed36c60c7f1cb7db020780cfcac8343d23a5a85790f0
C1423 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/ready_n/direct_n.py | 978aa9346f7c7900a2f1b9fb3f6213dcc909e24908ef4a3bff4327e17d823ad5
C1424 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n2/bind29n2.py | cbcc2a43fd4c7bde50a18977fa2d73117c0bbc389417fdcecf6eff3a2d11a863
C1425 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/relay29n.py | 04ac7ffe812b9bc648b61730a8d3a2f48869be320615980b52c0b596b6843846
C1426 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/mutex29j.py | 5fd370a78e160377bb6e6c96a2bde18045e79566208c7657bcae6ddc9c25aa41
C1427 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/critical/critical29i.py | d7c987a67c7f9495278c2035203a89104528634a4671b0f8eba6dc71cc7e8665
C1428 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/claim29i.py | 332b76f5f3024964ef14f55fcadfec84a260549e8d67f16832e013d169948d3a
C1429 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/supply29i.py | ffd2d810b250f9d543de76752061b1cd07ca6f4ce9d011b41a485330c306306f
C1430 | sha | cl_mainline_coord_resume_20261226/takeover/reg29i/registry29i.py | 6817457af0714ab7a617b98e3224180884636d5e00b4170f321c5d30a810a722
C1431 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/reader_edge29h.py | bf631bfed39ee001b532b4ad44a4dc50545807bc01cf1dbc7990d9a95bf408b5
C1432 | sha | cl1331_wf_nuplan_142/primary_29a/file29.py | a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205
C1433 | sha | cl1331_wf_nuplan_142/evidence_link_pc_1228/service_link.py | 054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b
C1434 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/control_adapter/SCOPE_ADAPTER.txt | a23500d507c30f351660a89868f7b6941b00626a0f0f8a30392c3889ca15276d
C1435 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/control_adapter/PORTS.txt | dfcc78d30cc9f5647aeb68ddf80222511294ed51a5a6cd3723fc751e43790fbe
C1436 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/control_adapter/control_adapter.py | 6be700e4452c7a473fef06dfa68e9b452aa0fdcf50a2d86f6cab82b04b787eb8
C1437 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/control_adapter/check_adapter.py | 1561f701afa037674dfa0cb1b67845bf2884b87bf7067b293f1cd07504b3b5c8
C1438 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/control_adapter/PLAN_ADAPTER.txt | 20cd8c53b83328e61d302354752398d0ae86582cdbd413378928eeffb7c0b395
C1439 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/control_adapter/records/before.txt | 329bed182a56c20f3dde73e597d8c10efc6c835439eb7716118b80de10b8a136
C1440 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/control_adapter/records/first.txt | bd4387edeeaa8ff73bf76c4f229eb1fe7430b5bfa9e9e6d7b360330815930661
C1441 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/control_adapter/records/stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C1442 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/control_adapter/records/after.txt | 329bed182a56c20f3dde73e597d8c10efc6c835439eb7716118b80de10b8a136
C1443 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/control_adapter/records/commands.txt | 7ae4fe6887e5508e02c3967674a3357c1abc0f064196149bee18f5ccccade8b0
C1444 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/control_adapter/audit_adapter.py | c986a3fb704687fcb17dd9397202e0a7a5c49fc7bcfb686a934fc5feb39c3df8
C1445 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/control_adapter/records/scan.txt | a4bbf5b23cf1b08171625caf087c49e2f3b39f1b443451f53d26e9f35a17b3dd
C1446 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/control_adapter/records/addition.diff | 9d50d1b2a0ae21e25e8f75a981ade5b59afcf1ddf082cc3699391a68761dcea5
N01 | nocode | 本机工程记录不代签，实际原批、身份、部署及现场权限未核。
```
