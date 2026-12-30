# 29H　P06 开发首笔环境采集与本机核回 [C4800][C4901][C4903]

Tier 1 - 本机工程。错收或把测量当预期会损害后续独立审核。两路分开交件，缺证只报状态，维持原停点 [C4902][C4904][C4913][C4945]。
Action: none
台北 2026-12-29 01:43。MTR nuPlan 118 原岗。沿第 07 版 research-core、research-analysis 及核对纪律 v4 全文。技能摘要见第零步第 13、15 行。只用普通程序、行政件与纯造响应，写入 T5/cl1332_mtr_nuplan_118/primary_29a/env_29h。无接站、实测、部署、预约、日志读取、研究访问、发布或外部花费 [C27][C1800][C4800][C4805][C4806][C4905][C4976][C4980]。

**两路可分开审，尚无现场观测。** 29F 的双卷、软件回调均已接原 29D 的 source_part 和单路 receive。本机只返回结构或故障状态。统筹独立核环境，保管日志权威本并负责初始对账和接收。118 原岗只承担环境测量工程，不接日志正文或独立预期。原接收字段保留 118 工程岗位，不转移保管权 [C4901][C4902][C4907][C4947][C4959][C4975][C4816]。

## 0　第零步、权限及停点 [C4800][C4801][C4802][C4805][C4806]

step0_h.py SHA-256 b3f1a497d279bbc44ef6ddff803d47cb0f944fc99af7880be8be181c1de2c840 [C4805]，records/step0_h.txt SHA-256 80ab7ba97e89a9732bea93ddfccb939943c721966551c21e67cbaede360bc1bb [C4806]。核本单、29F 交接、29F 派发及 29D 交接的正文和旁证摘要、填时后摘要、末行，核本人指定及原口版本。第 58–72 行逐核本单九条和 29F 六条绑定。新任命解前期职责空项，未把任命当成设备、部署或审批实证。未见与本单理由矛盾的原据。原合成只引原证 [C4803][C4804][C4600][C4601][C4602][C4603][C4907][C4908][C4909][C4910][C4917][C4918][C4946][C4994][C4995]。

原单第 4 行记 241 第 12764 号建连超时，本岗无更新观察。连接恢复、核定实发程序和时段另由统筹交接，未知不重发。禁卡要求保留在本候选内，原行政通道首条约定在外层另核，本稿不附任何卡命令。06 判定、06 评分、07 判定、07 评分仍逐笔单独报本人批 [C4900][C4948][C4949][C3323][C4984][C4980]。

## 1　静态请求和两路源码 [C4807][C4810][C4816]

- 规格 P06_ENV_29H.in.json SHA-256 0f3327aceb50aac03938b5b317dfecabb396f563c34b39c0a0e66a1fbbacc0fd [C4807]。仅绑定原 01_s06_f3。七个原件引用、首笔范围和两路目标均与手例相符。传输、审批、时段和正式请求为空。首笔模板只作为已备的程序缓冲，不跟随其中的文件引用 [C4406][C3323][C3206][C4926][C4960][C4961][C4816]。
- 唯一受验请求程序 request_h_r2.py SHA-256 453800cfe5c692501a4ffe39ab4919d5d8cade1f6ba37f4d87bcc12cb6d019f1 [C4810]。针对装入函数独立使用时的来源约束，验收前将初稿的已解析规格参数换为每次核原模板字节，逐件核摘要后只装入固定名称的原模块。保留未运行的 request_h.py 和 DRAFT_SCOPE_H.txt。原程序无更动 [C4808][C4809][C4942][C4943][C4986]。
- 双卷 collect_disks 只向原口交两父和控制根，原资源岗给区间。缺区间、控制根另报。仍须核真实目录、设备、采样条件和无隐藏多路径或共享。两轮不构成同时快照，真实卷余量和主备都未确定 [C4911][C4919][C4950][C4987][C4989][C4606][C4612]。
- 软件 collect_runtime 仅在部署已证且原 29F 的环境、目录、成员和预载检查满足后，才适用原短命进程的 witness.measure。真实候选延迟按同一原源码缓冲装入，验收仅用虚构对象。未证部署、已知未部署、目录未核过、成员未齐分别报 deployment_unconfirmed、bundle_not_deployed、bundle_missing、package_incomplete。前两项不碰目录，四项均无测量。15 件检查未覆盖模板全部 24 件。原部署、解释器和受托来源必须另核 [C4607][C3201][C3206][C4920][C4921][C4922][C4923][C4928][C4951][C4952][C4953][C4966][C4967][C4968][C4969][C4988][C4815]。

## 2　本机解析与独立核回 [C4811][C4816]

parse_h.py SHA-256 a59483fb93a49cd89baad4aea0825158c3101b0cd84cb755a8030d0f6af59343 [C4811]。接口和差异见 DELTA_AND_PORTS_P06_29H.txt SHA-256 0d47ca900911457a5d428d132737af6b94510e7996793d6a05ec145f45d9dbf9 [C4816]。每路分别交原响应字节、外层独立认证的同路证明和原 29D 路由。原通道 receipt 核原件，frame_sha256 核单路响应，projection 核 29D 包，三个字段各自保留。受托方先核真实来源、时段、同批关系和原请求身份。解析器只核绑定与结构，不能从这些字段自行认证 [C4412][C4913][C4914][C4925][C4954][C4956][C4957][C4982][C4983]。

缺回执或未知退出、混路、错摘要、异常夹包、重复键及截断均不能推进。OBSERVED 的单路包才交原 receive，另一路、独立期望、费用、日志与选卷均不传。故障不带部分包，另一笔可独立收。域外只给 kind、state、code。最高 STRUCTURE_ONLY，不生成凭据、回填预期、对外给出原始测值或作准入判断。避免按故障状态重发 [C4902][C4915][C4916][C4924][C4927][C4929][C4930][C4940][C4941][C4955][C4958][C4970][C4971][C4972][C4991][C4992][C4983]。

## 3　事前验收与首次输出 [C4812][C4813][C4814][C4815]

验收程序 accept_h.py SHA-256 a62441473f5856ef3e30d36707f61faf17bd5708489e96fc792667e50f891e3d [C4812]。PLAN_P06_29H.md 填时后 SHA-256 1c6a7c7e2d4c4ffa33c831174fdfbfe2a6294038cb4b34ecfac128e14b3f09ec [C4813]，CLAIMS_PLAN_P06_29H.txt SHA-256 04b78e0d3cf3c6d41d8cb9525d0a2c8e33a056d71296106975d4d383b799cbd9 [C4814]。首份 records/accept_h.txt SHA-256 c9f69e7ba7f37eeda058cc52e2493c886c2efd788152abf3a7d03954d5ed04ab [C4815]。按计划第 15–21 行一次验收。第 1–17 行核事前文证与程序，第 18–68 行为 H1 至 H5，第 69–82 行复核原件和脚本及末行。各项与预期相符 [C4906][C4932][C4977][C4993]。

- H1–H3。七项绑定与原路由相符，改步骤拒。双卷两轮共六次虚构目录响应，软件虚构目录与成员共 16 次、测量替身一次。两路正例仅收结构。单路源码不符、缺间隔、缺控制根或回调异常均未冒充成功。软件分层及不完整替身均未测量，故障互不覆盖 [C4933][C4934][C4935][C4961][C4962][C4963][C4964][C4965][C4966][C4967][C4968][C4969][C4989][C4990][C4815]。
- H4–H5。原回执、模式、退出及投影异常按计划隔离。手例单换内层类型且同步重编码仍拒，故障夹包、重复字段、截断及本机接收码替换均停在本路。原软件正例仍单独可收。使用虚构行政辅助函数和父引用、手写正确包与回执，未实测网络、原加载、系统或实际版本。没有重办既有试验 [C4936][C4937][C4938][C4939][C4970][C4971][C4972][C4973][C4974][C4975][C4976][C4985][C4815]。

## 4　前提文件和破坏性命令扫描 [C1800][C4817][C4818]

scan_h29.py SHA-256 416cea903149c9bb05a15478b1647bc6de27a7f1cc9b5423a1ecdc0574aaf9c1 [C4817]，原样附 records/scan_h29.txt SHA-256 1af7e66c0f15a78ff067444c0afbbfde293be6fb70b56b0f8f98c7c73f8cb961 [C4818]。仅取本岗 Codex 会话自 29H 本单到交付前快照。第 2–27 行列 23 次工具输入、字节位置和摘要，词面命中零。第 28–71 行列前提与支撑章节、工具、背景和人工补充。第 72–77 行列调用范围。无本次服务器命令、操作回执或观察时刻 [C4978][C4979][C4980][C4818]。

扫描不展开子程序和动态参数。旧接口格式、测例和扫描版式用本会话已持文本补充。已绑定文证工具按既定设计核所引材料。快照后只取本轮原文与摘要、写交接和核文证。现场缺证均指尚未交来可用的当笔依据，不断言站点文件不存在，未为此列目录 [C4981][C4818][C4905][C4816]。

SUPERSEDED-OK request_h.py 仅为验收前初稿的差异依据，唯一受验源码是 request_h_r2.py [C4808][C4809][C4810]。
SUPERSEDED-OK HANDOFF_P06_29F.md 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C4803]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_29F.txt 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C4804]。
SUPERSEDED-OK disks06.py 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C4606]。
SUPERSEDED-OK runtime06.py 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C4607]。
SUPERSEDED-OK accept_f.txt 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C4611]。
SUPERSEDED-OK P06_ADMIN_COLLECTION_PREP_29F.md 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C4600]。
SUPERSEDED-OK CLAIMS_P06_ADMIN_COLLECTION_PREP_29F.txt 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C4601]。
SUPERSEDED-OK HANDOFF_P06_29D.md 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C4602]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_29D.txt 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C4603]。
SUPERSEDED-OK DELTA_AND_INPUTS_P06_29D.txt 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C4412]。
SUPERSEDED-OK ADMIN06_29D.in.json 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C4406]。
SUPERSEDED-OK receive06.py 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C4407]。
SUPERSEDED-OK witness.py 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C3201]。
SUPERSEDED-OK PREFLIGHT_241.in.json 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C3323]。
SUPERSEDED-OK 01_s06_f3.in 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C3206]。
SUPERSEDED-OK DELTA_P06_29F.txt 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C4612]。
```claims
C4800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35
C4801 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P09_P06_APPOINTMENTS_29H.txt | 73ffed96d256d03e637eca93e0843f8da4b71ec3fd56de67e3f7a14508200f57
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C4802 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4803 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\HANDOFF_P06_29F.md | 0a813b2a1588ee386d187e2881dac161782369ee5ba844b8bc0eca807a1dcc96
C4804 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\CLAIMS_HANDOFF_P06_29F.txt | 941d6db83368a88168e88f346eb9e294596a55cea06cb43159f1516b51630620
C4606 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6
C4607 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996
C4611 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\accept_f.txt | 6a8977fd128901509e63d552fd099ace0c441ba0a08a7516ad6c284796025d65
C4600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_ADMIN_COLLECTION_PREP_29F.md | 61b5e189305284777a2b089acd07997b26b65addff2725dfb70e1f908de46e38
C4601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_ADMIN_COLLECTION_PREP_29F.txt | eecc091abdb6aeb0612fbd82bae1a872ad199d61dd260ed01a23923548849ecb
C4602 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\HANDOFF_P06_29D.md | 5620de81c765cc74caf3a6b9c0c3a959c4e35e73385ee9c5e478234064b7ab75
C4603 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\CLAIMS_HANDOFF_P06_29D.txt | 55a96cc90dccd92442526eff11742531458ba50a65be46534f7e4dc21c745668
C4412 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\DELTA_AND_INPUTS_P06_29D.txt | 594bde4960a9dd06c23ca9c9c099dcfb7038a357362da4de2149fce59ebcffd5
C4406 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\ADMIN06_29D.in.json | 0c41ca60f6986ca5ac20a2c48c64eb17913abc895096ce0a41030d09849f47a6
C4407 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33
C3201 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158
C3323 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f
C3206 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\01_s06_f3.in | 1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd
C4612 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\DELTA_P06_29F.txt | fc3b3bb5d995ab8acd02474704601dc049c9884d2f4062ea76b7f96ae8f6744c
C4805 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\step0_h.py | b3f1a497d279bbc44ef6ddff803d47cb0f944fc99af7880be8be181c1de2c840
C4806 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\step0_h.txt | 80ab7ba97e89a9732bea93ddfccb939943c721966551c21e67cbaede360bc1bb
C4807 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\P06_ENV_29H.in.json | 0f3327aceb50aac03938b5b317dfecabb396f563c34b39c0a0e66a1fbbacc0fd
C4808 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\request_h.py | 269483c3e5876633203578bb36415671d886908fb4e468706f0e64195cdd21ec
C4809 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\DRAFT_SCOPE_H.txt | 1a418f47516740d0849017aef8f13692849f7fb88a74a79c86b4d9be9b471722
C4810 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\request_h_r2.py | 453800cfe5c692501a4ffe39ab4919d5d8cade1f6ba37f4d87bcc12cb6d019f1
C4811 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\parse_h.py | a59483fb93a49cd89baad4aea0825158c3101b0cd84cb755a8030d0f6af59343
C4812 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\accept_h.py | a62441473f5856ef3e30d36707f61faf17bd5708489e96fc792667e50f891e3d
C4813 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\PLAN_P06_29H.md | 1c6a7c7e2d4c4ffa33c831174fdfbfe2a6294038cb4b34ecfac128e14b3f09ec
C4814 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\CLAIMS_PLAN_P06_29H.txt | 04b78e0d3cf3c6d41d8cb9525d0a2c8e33a056d71296106975d4d383b799cbd9
C4815 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\accept_h.txt | c9f69e7ba7f37eeda058cc52e2493c886c2efd788152abf3a7d03954d5ed04ab
C4816 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\DELTA_AND_PORTS_P06_29H.txt | 0d47ca900911457a5d428d132737af6b94510e7996793d6a05ec145f45d9dbf9
C4817 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\scan_h29.py | 416cea903149c9bb05a15478b1647bc6de27a7f1cc9b5423a1ecdc0574aaf9c1
C4818 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\scan_h29.txt | 1af7e66c0f15a78ff067444c0afbbfde293be6fb70b56b0f8f98c7c73f8cb961
C4900 | line | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 4 | contains "VPN 恢复前不发站"
C4901 | line | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 12 | contains "118 原岗量 241 环境，由统筹独立核"
C4902 | line | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 12 | contains "不得以观测值复制成预期"
C4903 | line | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 13 | contains "把 29F 两路和 29D 实接"
C4904 | line | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 13 | contains "缺专属包如实分层"
C4905 | line | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 13 | contains "仅准备、不预约、不实发"
C4906 | line | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 15 | contains "先固定增量验收计划和程序"
C4907 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\step0_h.txt | 18 | contains "241 环境由 118 原岗量、统筹核"
C4908 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\step0_h.txt | 19 | contains "P06 四笔"
C4909 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\step0_h.txt | 3 | contains "C4801 last observed RESULT: PASS"
C4910 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\step0_h.txt | 22 | contains "C4804 last observed RESULT: PASS"
C4911 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 66 | contains "read(dict(route['parents']),route['control'])"
C4912 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 69 | contains "read(route['bundle'])"
C4913 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 77 | contains "receipt is the source document digest"
C4914 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 86 | contains "admin.pin(packet) == reference['projection']"
C4915 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 167 | contains "def receive(admin, desk, entry, route, packets, independent"
C4916 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 177 | contains "result[key] = 'STRUCTURE_ONLY'"
C4917 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\accept_f.txt | 66 | contains "single changes observed (11, 9) expected (11, 9)"
C4918 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\accept_f.txt | 78 | contains "RESULT: PASS"
C4919 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 134 | contains "def disks(parents, control, *, interval_s, io=None)"
C4920 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 85 | contains "bundle_missing"
C4921 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 86 | contains "package_incomplete"
C4922 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 89 | contains "report = witness.measure(bundle)"
C4923 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 39 | contains "同一步 worker_template 的解释器"
C4924 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\ADMIN06_29D.in.json | 25 | contains "Must not originate from runtime_observed"
C4925 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\DELTA_AND_INPUTS_P06_29D.txt | 7 | contains "原件摘要与投影摘要分开"
C4926 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\P06_ENV_29H.in.json | 3 | contains "PC_REVIEW_ONLY"
C4927 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\request_h_r2.py | 91 | contains "packet = receiver.source_part(request, kind, origin, read)"
C4928 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\request_h_r2.py | 119 | contains "if deployed is not True"
C4929 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\parse_h.py | 77 | contains "result = receive.receive(admin, desk, None, route, {kind:packet}, {kind:ref})"
C4930 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\parse_h.py | 67 | contains "packet is None and ref['projection'] is None"
C4931 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\parse_h.py | 50 | contains "exit_unconfirmed"
C4932 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\accept_h.py | 94 | contains "Hand-constructed reference"
C4933 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\accept_h.py | 192 | contains "H1 changed step"
C4934 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\accept_h.py | 223 | contains "source_binding"
C4935 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\accept_h.py | 231 | contains "deployment_unconfirmed"
C4936 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\accept_h.py | 242 | contains "receipt_binding"
C4937 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\accept_h.py | 261 | contains "H5 duplicate"
C4938 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\accept_h.py | 264 | contains "H5 retained software"
C4939 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\accept_h.py | 252 | contains "H4 no expected input"
C4940 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\parse_h.py | 59 | contains "req.canonical(packet_frame)==frame"
C4941 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\parse_h.py | 71 | contains "admin.pin(packet)==ref['projection']"
C4942 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\request_h_r2.py | 60 | contains "spec = review(template)"
C4943 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\request_h_r2.py | 55 | contains "sha(buf) == spec['bindings'][name]"
C4944 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 168 | contains "Call with any one component"
C4945 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\DELTA_AND_INPUTS_P06_29D.txt | 6 | contains "错误仅阻当前提交"
C4946 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\step0_h.txt | 79 | contains "RESULT: PASS"
C4947 | line | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 12 | contains "按本人指定负责权威本、初始对账和接收"
C4948 | line | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 4 | contains "双方状态不明不得重发"
C4949 | line | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 12 | contains "仍逐笔单独交本人批"
C4950 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\request_h_r2.py | 105 | contains "def collect_disks("
C4951 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\request_h_r2.py | 114 | contains "def collect_runtime("
C4952 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\request_h_r2.py | 76 | contains "'witness.py').measure(bundle)"
C4953 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\request_h_r2.py | 124 | contains "stub if synthetic else _LazyWitness"
C4954 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\parse_h.py | 30 | contains "def parse_one("
C4955 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\parse_h.py | 44 | contains "'no_receipt'"
C4956 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\parse_h.py | 49 | contains "proof['synthetic'] is synthetic"
C4957 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\parse_h.py | 52 | contains "frame_bytes"
C4958 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\parse_h.py | 82 | contains "return report('STRUCTURE_ONLY')"
C4959 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\accept_h.txt | 19 | contains "H1 fixed roles observed"
C4960 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\accept_h.txt | 20 | contains "'PC_REVIEW_ONLY', None, None, None, None"
C4961 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\accept_h.txt | 22 | contains "H1 original route observed True expected True"
C4962 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\accept_h.txt | 24 | contains "H2 disk frame and target count observed (True, 6)"
C4963 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\accept_h.txt | 26 | contains "H3 software frame and stub counts observed (True, (16, 1))"
C4964 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\accept_h.txt | 36 | contains "H2 independent software after disk fault"
C4965 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\accept_h.txt | 50 | contains "H3 independent disks after software fault"
C4966 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\accept_h.txt | 38 | contains "deployment_unconfirmed"
C4967 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\accept_h.txt | 41 | contains "bundle_not_deployed"
C4968 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\accept_h.txt | 44 | contains "bundle_missing"
C4969 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\accept_h.txt | 46 | contains "package_incomplete"
C4970 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\accept_h.txt | 51 | contains "exit_unconfirmed"
C4971 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\accept_h.txt | 57 | contains "no_receipt"
C4972 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\accept_h.txt | 60 | contains "H4 no expected input"
C4973 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\accept_h.txt | 61 | contains "H5 altered 29D kind"
C4974 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\accept_h.txt | 66 | contains "H5 retained software"
C4975 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\accept_h.txt | 67 | contains "Original source_part, both original callbacks and single-source receive"
C4976 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\accept_h.txt | 68 | contains "No real witness import"
C4977 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\accept_h.txt | 82 | contains "RESULT: PASS"
C4978 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\scan_h29.txt | 27 | contains "call count 23 lexical flags by byte offset []"
C4979 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\scan_h29.txt | 28 | contains "Manual role map supplements generated references"
C4980 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\scan_h29.txt | 72 | contains "No remote command"
C4981 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\scan_h29.txt | 76 | contains "Limit: no dynamic expansion or child tracing"
C4982 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\DELTA_AND_PORTS_P06_29H.txt | 8 | contains "单路 UTF-8 紧凑排序 JSON 加换行"
C4983 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\DELTA_AND_PORTS_P06_29H.txt | 10 | contains "三种摘要各有所指"
C4984 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\DELTA_AND_PORTS_P06_29H.txt | 11 | contains "本件不执行或夹带任何卡命令"
C4985 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\DELTA_AND_PORTS_P06_29H.txt | 12 | contains "未实测绑定加载"
C4986 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\DRAFT_SCOPE_H.txt | 2 | contains "首次验收只用 r2"
C4987 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\DELTA_P06_29F.txt | 7 | contains "目标视图不能排除被硬件或外层隐藏的共享"
C4988 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\DELTA_P06_29F.txt | 10 | contains "不代验模板全部 24 件"
C4989 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\accept_h.txt | 33 | contains "control_missing"
C4990 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\accept_h.txt | 35 | contains "callback_fault"
C4991 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\accept_h.txt | 63 | contains "H5 duplicate"
C4992 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\accept_h.txt | 64 | contains "H5 truncated"
C4993 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\PLAN_P06_29H.md | 15 | contains "两路正例的返回各取一次供解析组复用"
C4994 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\step0_h.txt | 34 | contains "C4601 last observed RESULT: PASS"
C4995 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\step0_h.txt | 40 | contains "C4603 last observed RESULT: PASS"
```
