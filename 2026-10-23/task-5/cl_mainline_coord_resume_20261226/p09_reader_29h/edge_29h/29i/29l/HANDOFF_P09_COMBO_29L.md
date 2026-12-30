# P09 独立主件核回　29L 第 3 项 [C901][C945]
Tier 1 - 共用内存可能掩盖交接错误。以本机分进程人工件核对既有接头，保留工具首错与唯一复验 [C901][C939][C949]。
Action: none

本机组合通过。正常例四用途依次完成，私有确认一次。反例在主件交付后撤回，读端未打开主件，原占用和未确认状态保留。可核版本为 29l/check_layers.py，人工联调程序新增差异见 records/addition.diff。原业务软件无修改 [C945][C949][C954][C955]。

## 0　第零步与范围 [C901][C902]

新单相邻回执的填时摘要及末行 PASS、原 29J 和写端 29K 交接与旁证相符。核第 3 项各引件和原任命，沿第 07 版两技能及纪律 v4 同摘要全文。先前同进程联调只接早版供给，29J 是文件锁竞争，29K 是人工投递。未见已经覆盖同一组合或与本项理由相反的原证。本次未运行旧检查、争锁套件或第 2 项服务 [C901][C902][C903][C904][C905][C906][C907][C910][C911][C912][C913][C914][C915][C916][C917][C918][C932][C933][C954]。

## 1　可接入的接口与实接前提 [C912][C915][C945]

- 写端沿 cursor29k.bind(order, scope, reserve=reserve, head=head, from_live=live29j.from_live)，所得 acquire 交 producer29i.Run(session).run_once。首窗前领取人工源租约，按头、正文、投递各一次生成最小主件。父端以原 parent.run、service_link.Outputs 与 file29.Writer 逐件交件，原父端比对返回身份、摘要及原字节后才推进 [C911][C912][C913][C919][C929][C930][C931][C945]。
- 保管方独立注入原 Activation、Store、主体、实时投影和原回执投影。mutex29j.Mutex 交 critical29i.Custody，critical29i.load 返回 port 和私有 finish。读端只按原绑定与用途查询，地址和版本期望取自保管方。原 Reader.lookup 对已交件独立打开 attempt、commit、body。仅在同号完整回执返回后核对并登记。撤回走保管侧 exclusive，读端锁不覆盖整个源租约 [C905][C915][C921][C924][C925][C927][C928][C929][C945]。
- 人工例在读端预置绑定与参照字节、独立计算各项预期，再启动写端。两进程分开构造对象，查询只传序列化绑定和用途，响应由独立读取形成。交件停点和父端比较后的阶段通知另行传送。保管方核四笔回执字段与预置参照后才取私有确认。进程间用本机管道传 JSON，未共用内存主件。文件打开审计限定各例的主件目录 [C945][C949]。

实际仍须原方提供经核的生产独占预约、当前窗同源回调、物理租约、装载与部署，保管方提供真实登记、独立身份、固定目录及受托锁、当前权限、可信时钟和经认证的父端阶段及完整返回。此次源租约、外层会话、主机、捕获、数组形状和数值令牌、编码、阶段及回执传送均为人工。管道不作现场认证。未测正式生产主机、现场平台、真实输入或评分。没有接站、发令或接触运行中作业 [C901][C904][C906][C912][C915][C945][C952][N01]。

## 2　验收计划、工具首错及原证 [C903][C936][C947]

按原计划两行固定正常例和仅在主件提交后、查询前撤回的反例。首版 check_combo.py 在正常例四用途比对后，审计器将同一次排他打开记录两次，退出 1，未到私有确认与反例。首轮程序、计划、原始输出、错误及前后十四件摘要均保留 [C935][C936][C937][C938][C939][C940][C954]。

按纪律 E 单列本机观测工具修正。独立诊断未导入业务程序，人工文件一次 Path.open 写或读均有 open、_opener 两层事件，分别同旗标 34177、32896。先留原因，再另存 check_layers.py 和计划。仅调整观测器按层成对校验、取回观测序列的调用和新输出目录，原次数、顺序、字节及所有预期未改。差分见 records/audit.diff。仅复验一次，两轮十二件业务依赖一致 [C903][C941][C942][C943][C944][C945][C946][C947][C954]。

复验 Windows Python 3.9.13 退出 0，标准错误为空，50 对观察相符，十五件运行前后摘要一致。原始输出在 records/layers/first.txt [C948][C949][C950][C951][C954]。

- 正常例读端 28192、写端 15900。写端九次排他创建。读端四用途各三次只读打开，顺序为 primary、prior、forced、bilateral。每项先交件、再独立打开、后父端比对。两个租约按物理、源顺序归还。私有确认前 UNCONFIRMED，之后 CONFIRMED，仅取证一次 [C945][C949]。
- 撤回例读端 28192、写端 7832。主件 body 和 commit 已在盘，保管方撤回后原查询拒绝。读端在主件目录零次打开。写端保留 attempt 与首对文件，primary 待确认、确认数零、状态 HOLD，两个租约按序归还。无父端回执返回或私有确认，读端仍 UNCONFIRMED [C945][C949]。

## 3　前提与命令扫描 [C952][C953][C954]

records/commands.txt 按本轮 Codex 操作至复验回读及取扫描模板归一，标明前提节号、工具或背景。records/scan.txt 原样附两轮人工目录底单、命令及三个新增 Python 程序的直接调用扫描，所查破坏性或站端动作无命中。手核首轮一个、复验两个本机写端子进程，均由人工管道同步。差异工具仅读两版脚本并独占写出差异。未展开解释器、导入库和间接调用。快照后仅制作扫描、差分、交接和相邻回执并读回。门工具按设计读普通绑定 [C935][C938][C941][C945][C946][C949][C952][C953][C954]。

SUPERSEDED-OK parent.py 沿用原父端回执和逐字节比对 [C931][C945]。
SUPERSEDED-OK pair.py 仅核上轮人工父端形状和先前范围 [C932][C933]。
SUPERSEDED-OK PLAN.md 仅核先前组合的原验收计划 [C933]。
SUPERSEDED-OK first.txt 29J 原证、29L 工具首错与分层复验分别置于原目录、records 和 records/layers [C914][C938][C949]。
SUPERSEDED-OK before.txt 两轮各自运行前摘要分目录保留 [C937][C948]。
SUPERSEDED-OK after.txt 两轮各自运行后摘要分目录保留 [C940][C951]。
SUPERSEDED-OK stderr.txt 两轮各自错误流分目录保留 [C939][C950]。

```claims
C901 | sha | cl_mainline_coord_resume_20261226/takeover/P06_P09_NEXT_29L.md | 9878618d2c98e1c4a3213b0df53872c6cfcc8bf1b83f2f7d383c015ee8af8363
C902 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_P09_NEXT_29L.txt | 60c1075f9176c34cac588d54ee70499f00c0adb2010fe1b649283aadd69e9fa9
C903 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C904 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C905 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/mutex29j.py | 5fd370a78e160377bb6e6c96a2bde18045e79566208c7657bcae6ddc9c25aa41
C906 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/HANDOFF_P09_MUTEX_29J.md | 90ee24434f2eb88ed150263991a90597bf04da7ba538d5b4f958d068c1135bf3
C907 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/CLAIMS_HANDOFF_P09_MUTEX_29J.txt | 3a4a1f3eec296b7bdd864f37ce210161a0f5530fd1447e0eae630aafb4e0b2f1
C910 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C911 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29j/live29j.py | 3a7a76306ecbb4e457ffbc5cec4da46541dfbf47bf479d7b47279a90186859b8
C912 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29k/HANDOFF_P09_ORIGIN_29K.md | 7a830f1731610e4f521b72e9c6f017b372286ed06901c89a09c5b7b0e3b1d8e9
C913 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29k/cursor29k.py | d9440c4dcf77c086121fa5bcbff373bc5e1397ac1194e90c962ff4883136ce29
C914 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/records/first.txt | 5c2d32cb49c4e3f49e7df4d741543bd91db087cbb80a59f275088d5a18136d12
C915 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/critical/HANDOFF_P09_CRITICAL_29I.md | dc5431f6f675fe77fb2e73165b0cbd467500178e6ff50d60a34a6c1696428b6a
C916 | sha | cl_mainline_coord_resume_20261226/takeover/P09_ENDPOINTS_29J.md | 7bd627ae2da17daa26db511337fbb61b826ecf4fcffaf33a59906204adcaf936
C917 | sha | cl_mainline_coord_resume_20261226/takeover/P06_P09_ORIGIN_29K.md | 1c499e9671f60f26cbda58f5e810cf26cc6a15fb1a7e8a86b7d69baaf863976d
C918 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29k/CLAIMS_HANDOFF_P09_ORIGIN_29K.txt | b895eac957d3058743c7fcebaae2dbad7c797f33db69c70ca90c4038d20a59c0
C919 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/runtime/producer29i.py | ae6ea17f37f6341559a1850064d3c526bec769790de6d64ed71351eab9c77bd4
C921 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/critical/critical29i.py | d7c987a67c7f9495278c2035203a89104528634a4671b0f8eba6dc71cc7e8665
C924 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/claim29i.py | 332b76f5f3024964ef14f55fcadfec84a260549e8d67f16832e013d169948d3a
C925 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/supply29i.py | ffd2d810b250f9d543de76752061b1cd07ca6f4ce9d011b41a485330c306306f
C927 | sha | cl_mainline_coord_resume_20261226/takeover/reg29i/registry29i.py | 6817457af0714ab7a617b98e3224180884636d5e00b4170f321c5d30a810a722
C928 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/reader_edge29h.py | bf631bfed39ee001b532b4ad44a4dc50545807bc01cf1dbc7990d9a95bf408b5
C929 | sha | cl1331_wf_nuplan_142/primary_29a/file29.py | a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205
C930 | sha | cl1331_wf_nuplan_142/evidence_link_pc_1228/service_link.py | 054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b
C931 | sha | cl1331_wf_nuplan_142/pc_parent_1228/parent.py | 0b368a6210c57a495f39d008d0371b388ddfc8a05cebaddaa98c13cadb61bbdd
C932 | sha | cl_mainline_coord_resume_20261226/takeover/pair29i/records/pair.py | 86967342347bd0558c7b3080ffe07bb222f7de2f7ac03ca1e8c5f45e253c0b9c
C933 | sha | cl_mainline_coord_resume_20261226/takeover/pair29i/PLAN.md | 09811c7689612ca0eec87f73dc23c6ad9605edad2bc1290acfb2ad30b639facc
C935 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/check_combo.py | e02a0522ff0feb3912b597b45b065a74e20d20aa5a663a9328c0ca02e3e4ee22
C936 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/PLAN_COMBO.txt | 67576d5975bf578a82958ba863925a7c47ab0e9febdace5f7e733193621e2d05
C937 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/records/before.txt | 6fc85dd4f20404dd3c0d39908aa86e25539080c0a4193b11988dcdc2fd8ee973
C938 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/records/first.txt | e8b925663bd5ddb84852b849e4aad981ff0093247edaa8d0d9116f4494c616d9
C939 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/records/stderr.txt | 77df7a1069bc60c2cb698a668ce33142259b3316d68dbc7a4c804be27a67c0ef
C940 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/records/after.txt | 6fc85dd4f20404dd3c0d39908aa86e25539080c0a4193b11988dcdc2fd8ee973
C941 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/diagnose_open.py | 7c38d74d4bbaf52fdb507e931bc7a498fa4550b65112eede8cdbe670503e5fef
C942 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/records/diagnostic.txt | bc755137fa1ed2d420a078b0f7fa40831d8646b95d26e661f942ac42c8581eae
C943 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/records/audit_probe | f16d05ec6b29248d2c61adb1e9263f78e4f7bace1b955014a2d17872cfe4064d
C944 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/records/audit_reason.txt | 99596702ac3ad2bb74fc0142abc7c0a57a71bb92bac68e20070f53f9d54018a4
C945 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/check_layers.py | cae648e2e2d01fdb095b9746fed73f13e4b9a4f3bfcb6b8c8d69e5ebe1dbff14
C946 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/records/audit.diff | f9c7c104bac3ba535abc315389ac891b691a9421fd0b766f2b6ecf1717fc7073
C947 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/PLAN_LAYERS.txt | 171e087da656b98afab835183ceade291f973af8c0305eb878e7f77150456bed
C948 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/records/layers/before.txt | cec0eb9e6d2d1bbd8ab55fd7977d1c784f96c9b04ac080990d347c9f150e4f23
C949 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/records/layers/first.txt | 1e064dd6abec8450e661f9e6b0ec161e7a31c51d8088a0155980a2e07785e13a
C950 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/records/layers/stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C951 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/records/layers/after.txt | cec0eb9e6d2d1bbd8ab55fd7977d1c784f96c9b04ac080990d347c9f150e4f23
C952 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/records/commands.txt | b5feb990c3a1437ab451edfbc503fb553e47e6db37ff561b482c0a1dd6dc189d
C953 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/scan_combo.py | 1ff9d3a22387f6cd5a0a1705d00275e794bca4add8d22bbe20e41f6cd01a8f8a
C954 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/records/scan.txt | 251277a051a66fdb874434459850deee4a0d4df28d1eeeb895454248a131dc75
C955 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/records/addition.diff | 4829794e56b9de20459106488a0c9b213dc260bbc628c5b95acdda6d9adf8de4
N01 | nocode | 人工路径不能证明实际部署、授权、跨方认证、锁与存储语义。
```
