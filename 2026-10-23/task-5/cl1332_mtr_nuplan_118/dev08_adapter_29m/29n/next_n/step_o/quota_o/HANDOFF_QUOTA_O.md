# P12　有效空间下界与增量接口交接 [C7600][C8600][C8601]
Tier 1 - 未核有效额度可能把盘面空闲误当成本账户可写量。限本机增量，不接站、不调用真实配额或取用实物 [C8620][C8621]。
Action: none
台北 2026-12-29 14:34。原 118 环境岗，按第 07 版两技能和纪律 v4，原机器许可不沿用 [C13][C27][C1800][C4038][C5800]。

## 0　第零步 [C8602][C8603][C8604][C8605][C8647]
本单相邻末行、记录摘要、填时后正文、24 项直接原件及其中三对相邻均已核符。派发理由与原件相符。旧包给取样方法，配额和承诺留空。NDPNet 工作者零暂存仍要加监督，DenseTNT 有独立盘底线，原联合准入分别计净字节和节点。未见与该补件抵触的原据。原 44 项已交不复验，首拒与修订原位保留 [C6330][C6331][C6383][C6384][C6438][C6439][C6440][C6446][C6447][C8626][C8632][C8635][C8630][C8631]。

## 1　统筹可接的最短路径 [C8621][C8622][C8623][C8624]
**同代有可靠的可写字节和节点保底即可覆盖，不要求另取完整配额明细。** 保底必须覆盖本账户、本批拟写的各目录、其承继的计费对象和原调度约束，并保证所需时段的可用性。若仅能证一格就按该格实际边界核。不能拼接两次单格保证。已核的 24 件行政原据和旧样本没有给出这样一对本次有效数字，也未指定本岗可直接读取的管理来源。仍缺有效下界、未体现的旧承诺及两岗各自本次有界写入。无当前开工结论 [C8604][C8605][C6196][C6250][C6301][C6304][C6425][C6429][C6438][C6447][C8644][C8648][C8649][C8689]。

### 1.1　原样本能给什么
原 capacity_29o.sh 的目录两端各自打开、读取后关闭，取两端较低的卷上可用字节和节点，同时带账户、目录身份、放置指纹和时点。旧程序留空有效配额与承诺。仅凭卷余量、写位、早期快照、软件包字节数或 DenseTNT 本格的 statvfs 检查，均不足以给本任务账户保底。既有 44 项与首拒按原交接不变，本站未新增请求 [C6366][C8625][C8626][C8684][C8685][C8686][C8687][C8639][C6438][C6439][C6440]。
- 调度有独立管理回执、既定可执行保留策略，或能证明同代文件系统两个字段已含所有本任务有效约束，优先直用原采集器。只有明确覆盖两个维度才可直接用盘面。不能从“不知道限额”推出“没有更低限额”。有明确小额保证时只用保证的数，不必索取全部额度 [C8622][C8627][C8656][C8657][C8689]。
- 没有合并证明时，取使用者、实际计费组、输出继承项目和适用资源政策四类。每类给本任务整体可用字节及节点的保守下界。先在原管理域核适用范围、软硬限、已用、宽限和政策保留。多个适用对象需由可信方证明共同覆盖。某一维明确无更紧限制才填 verified-no-tighter。任一维未知留缺。分项逐维取低值，均再受同次文件系统实余所限。只收本任务净可用的证明，不取其他账户明细 [C8600][C8658][C8662][C8664][C8665]。

### 1.2　只读增量与接线
fd_effective.py e5567608c119ead13c3cf6eee6cd12f108ab92d9271264b3f92e2493299845d7 [C8606]，未填字段说明 FIELDS_QUOTA_O.in.json b59271e99bd38018089e9bd9241cf55dd0febef4b06ce13f2750a49280789e1e [C8613]。原容量脚本及其收件器不改，原实发时点另排。没有管理接口、密钥、令牌或分配能力。本候选未调用真实系统接口 [C8620][C8621][C6443][C8675][C8676]。
- 若额度证据必须与目录实测共用描述符，另行审定同一解释器的一次组合入口。same_fd 传原 collect、get、亲和回调、soft、时钟、identity 和受信的 read_bound。只开原 HOME 一次，由原 collect 的两次 volume 回调在此同一柄上取 fstatvfs，前后核目录身份，最后关闭。read_bound(fd, phase) 仅由原域已准只读提供者返回本账户当前输出域的证明引用。缺该来源则两个引用留空，不能走此路。无外部命令、遍历、试写或换卷。这里只交函数，不把独立引用追加到已核单帧，不使用旧请求摘要冒充新入口 [C8650][C8651][C8652][C8653][C8660][C8661][C8684][C8685]。
- 原分配锁内，d 为核过的本次原帧，control 沿原调度字段，quota 留空。proof 取独立核准的凭据投影，包含主机、账户与目录四元组、放置、输出范围摘要、采样末时、失效时刻、来源、四类覆盖和扣承诺前口径。outputs 是外部核准的本次目录范围与计费映射摘要。同代同输出证明可直给 assured 的两个整数，或给 components 四对。使用同柄时 refs 分别绑定两端原引用，否则留空。原域先核来源、原帧、有效期和范围。字段与摘要本身不产生实权 [C8613][C8679][C8627][C8656][C8657][C8658][C8659]。
- 以 attach(d,control,proof,outputs,now_ns,refs=refs) 非原位生成接件，时效取较早者。交原 resource_o.project(U.b,d,接件,now_ns)。先取额度与卷余量下界，再只扣一次尚未反映的旧承诺。若已有凭据按已扣口径给出，不可再当扣前口径。原调度先统一口径，禁止自行加回。每个新格以 charge(cell,parts) 给 U.request 的 scratch 和 inodes，再按 U.options、U.reserve_rows 接原调度。旧承诺与本次新格不可重叠。原时限、内存和单层监督不变 [C6443][C8628][C8629][C8630][C8631][C8679][C8680][C8681][C8682][C8683]。

### 1.3　最小有界写入仍缺的原岗量
两维均须覆盖旧待增加所选新格需求之和。parts 分安装、工作者、监督、回收保管、临时五项，各填物理峰值上界、同口径已反映量及对应节点两值。含失败保留、目录与元数据、临时并存和块取整。同一份只列一次。已装并已占的份额不再扣。未知不能代零。沿原岗确认本次账面覆盖，未给新阈值 [C8623][C8624][C8654][C8613][C8666]。
- NDPNet 仅工作者新增暂存和节点两个零。仍要给监督尝试目录、内部日志、返回保管及原域原子快照等本卷增量上界。未落在输出卷上的占用不在此扣，不另摸其他卷。部署若未反映还要补差额 [C8632][C8633][C8634][C8638][C8643][C8688]。
- DenseTNT 的 1 MiB 和 8 节点是原入口底线。取它与本格实需逐维较大者，不叠加。静态有八个不同标记名与一个独占目录。把所有分支相加，八个标记的内容上界为 8,388,600 字节，九个名称仅用于保守盘点，不断言同现或必须至少九个节点。这不是实际占用或完整物理上界。仍须核共同监督与保管、目录、失败路径、临时量和实际分配粒度 [C8635][C8636][C8637][C8640][C8641][C8642][C8645][C8655][C8667]。
本机静核 scope_q.py be0386b044962386a34bc46ebc84801d4c594f28372006a094c2e0e3e85259d5 [C8607]，原始记录 records/scope_q.txt 9be923f5cd5c582d7522f8cb808720a78cc52e1a59222bddab6d6c7c24e937f3 [C8608]，仅取批准的行政字节和源文本，未据引用继续取实物 [C8646][C8605]。

## 2　验收计划和实际范围
PLAN_QUOTA_O.md 08178748f9d7558bfbca9e448a6114c41863b6b5292e2144cde4d2b38b33b171 [C8610] 和相邻回执 eb987c4295042bb3eceb81a26811178b2826c1585d41a89417b9bb5e3924d035 [C8611] 已在验收前锁定。accept_quota.py 7dea6b16536e35855677488cd8cd2692faec3d0e52cafdf7f1f6b6a8bf9f953f [C8609] 实退 0。records/accept_quota.txt 676c438a7927a3ae06beb65bc4b21a2430c17ebcfeb03069b25ca1924c65e018 [C8612]。四十七项全符，前后摘要固定，原采集器只核字节。A 七项虚构描述符与异常，B 二十四项有效证明，C 九项增量，D 七项原准入衔接。假数据中合并保证与逐项约束投影相同。双格恰足时合格，减一字节或一节点只阻双格，各单格仍可行。没有把合成使用量、虚构回调或引用视作现场可用证据 [C8660][C8661][C8662][C8663][C8668][C8669][C8670][C8671][C8672][C8673][C8674][C8675][C8676][C8677]。

## 3　前提与破坏性命令扫描
Codex 本会话自配额补单至快照共 39 次调用。scan_quota.py cea2d5e33610eeb01a5ad6cf0f3f75352368768a73f16dddbe94bab412cd43e4 [C8614]，原样附 records/scan_quota.txt f5e5c6d004f93bd8486fd7ad44ef5847b73196715634802e33b4025304289998 [C8615]。三处词面为 P06 假字典去字段、扫描检索式和历史站点说明，逐行角色、范围及动态未覆盖项见原输出和手补说明。同期 P06 独立交接与回执另列。后续仅本交接、门核、回执读回与摘要。无本站命令或新读数，无本单应在本机而未找到的文件。尚待签认的额度和开销见第 1 节 [C8678][C8580][C8581][C8605]。


SUPERSEDED-OK owner_primary29h.json 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C4038][C7600]。
SUPERSEDED-OK owner_primary_29n.json 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5800][C7600]。
SUPERSEDED-OK P12_BUDGET_29N.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6196][C7600]。
SUPERSEDED-OK joint_budget.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6294][C7600]。
SUPERSEDED-OK HANDOFF_DENSE_29N.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6301][C7600]。
SUPERSEDED-OK CALLS_29O.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6304][C7600]。
SUPERSEDED-OK launch_dense.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6305][C7600]。
SUPERSEDED-OK P06_CURRENT_BASE_AND_P12_MEASURE_29O.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6330][C7600]。
SUPERSEDED-OK CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6331][C7600]。
SUPERSEDED-OK capacity_29o.sh 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6366][C7600]。
SUPERSEDED-OK REQUEST_NDP_BATCH_29N.json 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6250][C7600]。
SUPERSEDED-OK P12_PREP_ENGINEERING_REPAIR_29O.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6383][C7600]。
SUPERSEDED-OK CLAIMS_P12_PREP_ENGINEERING_REPAIR_29O.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6384][C7600]。
SUPERSEDED-OK HANDOFF_NDP_PREFLIGHT_29O.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6425][C7600]。
SUPERSEDED-OK WIRE.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6429][C7600]。
SUPERSEDED-OK HANDOFF_P12_O.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6438][C7600]。
SUPERSEDED-OK CLAIMS_HANDOFF_P12_O.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6439][C7600]。
SUPERSEDED-OK accept_capacity_o.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6440][C7600]。
SUPERSEDED-OK resource_o.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6443][C7600]。
SUPERSEDED-OK check_stage_o_next.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6446][C7600]。
SUPERSEDED-OK check_stage_o_next.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6447][C7600]。

```claims
C7600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C5800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C6196 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945
C6294 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\runtime\joint_budget.py | 7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6
C6301 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\HANDOFF_DENSE_29N.md | 73714deff258d36a7833680250272305875fee3ec3b519ea023bc1b0a0c6b7ce
C6304 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\CALLS_29O.txt | 36431f8aba244718a8ada56c9699f48663f2a6617ff7088f9a8defecea793959
C6305 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\launch_dense.py | a287e5c5b417d07b9e758d0fc94e8e1e447aa9bd1d90e88de1aeedea50a4d440
C6330 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CURRENT_BASE_AND_P12_MEASURE_29O.md | 6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec
C6331 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt | 0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318
C6366 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\capacity_29o.sh | fca4b4cbc9bbb9cfe54214fb7a9622b45c7c819ae0666e5a83c18c38220782a8
C8600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_EFFECTIVE_SPACE_29O.md | 2fdfe9997728743e55a8d17cfa358adf5c252551effb40b9ddb9331c22216ee8
C8601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_EFFECTIVE_SPACE_29O.txt | 1e2ef38c1f808f47d06130a18de23dc527672c1d4a5c9616b36ab98b884047f2
C8602 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step0_effective_o.py | ae57aade02601df349c52fb516cb2943d2dcc35d482b850ab9411047d206c34d
C8603 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\records\step0_effective_o.txt | 96124b0605b03483c78e6a51f32885b2d39b45f53ba606a7722f42d31f0b2217
C6250 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\REQUEST_NDP_BATCH_29N.json | 3db4d3e369672f315718adff067c7be4e26fe4baeef24a0e9a051656d395b494
C6383 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_PREP_ENGINEERING_REPAIR_29O.md | 59cbb7ea4c65c32dbeb72277a67927c1eab0f8d1196f8322c00c008ff3438665
C6384 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_PREP_ENGINEERING_REPAIR_29O.txt | 35985075954287258c30e75e9d3aafb0d2feb3d8dd510ab2ec0f79d59130a6e0
C6425 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\HANDOFF_NDP_PREFLIGHT_29O.md | 7843a6dcd5cacbada595492b8ea180206c62ca3226816b88009df8c80e00cd71
C6429 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\WIRE.txt | c91c6b46e02d1958c8a5b73a25426dddbcf7e2c4f54b34bde9c54d886aaaf380
C6438 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\repair_o\HANDOFF_P12_O.md | aca54cdfcd05a8f5597c3fb4eac49e8707ec4835ad114ad6de20b4f419aaa679
C6439 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\repair_o\CLAIMS_HANDOFF_P12_O.txt | 5e90348fdfdb8132907a37187dddfc2aa5bb36a550cca8f6025d181f878bd5a0
C6440 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\repair_o\records\accept_capacity_o.txt | cfc6a1d375505d78e5496b93e1c8a5962e9be7aa15ce07140ae4f6323b024d6a
C6443 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\resource_o.py | 14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40
C6446 | sha | T5\cl_mainline_coord_resume_20261226\takeover\check_stage_o_next.py | ef4f03d3122f517bb35e7655c013c6a1cb84025f2be131f4422da65f85112309
C6447 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_stage_o_next.txt | 4e0ef368655657a9ff16b9e5129464042d6b679589ae70b55f593817f2bcb6b2
C8604 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\premises_q.py | 39af7f6926fd3ad5a979fe54d3ab4dbe3f08b0d87f5c93b8cb3d14f007d54e89
C8605 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\premises_q.txt | 1b05f798e2ba432b40280801b43dfaa89a7aa76c40a4904d4c2f79aa17797b5e
C8580 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\HANDOFF_P06_CURRENT_O.md | 1dcb2c4179fa45a53b1272d05285b70f7b6f935891866165edf74023d1e86897
C8581 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\CLAIMS_HANDOFF_P06_CURRENT_O.txt | 75d3eddd7d0faced731c1554070e871651f74c90123bd023e45a043a655585f3
C8606 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\fd_effective.py | e5567608c119ead13c3cf6eee6cd12f108ab92d9271264b3f92e2493299845d7
C8607 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\scope_q.py | be0386b044962386a34bc46ebc84801d4c594f28372006a094c2e0e3e85259d5
C8608 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\scope_q.txt | 9be923f5cd5c582d7522f8cb808720a78cc52e1a59222bddab6d6c7c24e937f3
C8609 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\accept_quota.py | 7dea6b16536e35855677488cd8cd2692faec3d0e52cafdf7f1f6b6a8bf9f953f
C8610 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\PLAN_QUOTA_O.md | 08178748f9d7558bfbca9e448a6114c41863b6b5292e2144cde4d2b38b33b171
C8611 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\CLAIMS_PLAN_QUOTA_O.txt | eb987c4295042bb3eceb81a26811178b2826c1585d41a89417b9bb5e3924d035
C8612 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\accept_quota.txt | 676c438a7927a3ae06beb65bc4b21a2430c17ebcfeb03069b25ca1924c65e018
C8613 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\FIELDS_QUOTA_O.in.json | b59271e99bd38018089e9bd9241cf55dd0febef4b06ce13f2750a49280789e1e
C8614 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\scan_quota.py | cea2d5e33610eeb01a5ad6cf0f3f75352368768a73f16dddbe94bab412cd43e4
C8615 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\scan_quota.txt | f5e5c6d004f93bd8486fd7ad44ef5847b73196715634802e33b4025304289998
C8620 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_EFFECTIVE_SPACE_29O.md | 4 | contains "本次在原 step_o 新建 quota_o"
C8621 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_EFFECTIVE_SPACE_29O.md | 5 | contains "同一代同一目录描述符"
C8622 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_EFFECTIVE_SPACE_29O.md | 5 | contains "经证实有把握的额度直接覆盖"
C8623 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_EFFECTIVE_SPACE_29O.md | 6 | contains "不再扣第二次"
C8624 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_EFFECTIVE_SPACE_29O.md | 6 | contains "也要算监督开支"
C8625 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\capacity_29o.sh | 126 | contains "disk=os.fstatvfs(fd)"
C8626 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\capacity_29o.sh | 159 | contains "effective_quota=None,commitments=None"
C8627 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\resource_o.py | 87 | contains "all-applicable"
C8628 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\resource_o.py | 109 | contains "scratch-=disk_delta"
C8629 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\resource_o.py | 110 | contains "nodes-=inode_delta"
C8630 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\runtime\joint_budget.py | 87 | contains "env.scratch-sum"
C8631 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\runtime\joint_budget.py | 88 | contains "env.inodes-sum"
C8632 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\REQUEST_NDP_BATCH_29N.json | 57 | contains "add actual supervisor log and private retention footprint"
C8633 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\CALLS_29O.txt | 84 | contains "fresh absolute administrative directory"
C8634 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\CALLS_29O.txt | 89 | contains "end.json alone is insufficient"
C8635 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\launch_dense.py | 84 | contains ">=1048576"
C8636 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\launch_dense.py | 141 | contains "0<len(b)<1048576"
C8637 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\launch_dense.py | 317 | contains "SLOT.mkdir"
C8638 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\HANDOFF_NDP_PREFLIGHT_29O.md | 16 | contains "原子更新文件"
C8639 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\HANDOFF_DENSE_29N.md | 30 | contains "不能把代码字节当盘配额"
C8640 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\scope_q.txt | 86 | contains "marker sites observed"
C8641 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\scope_q.txt | 87 | contains "planning only observed 9 expected 9"
C8642 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\scope_q.txt | 88 | contains "observed 8388600 expected 8388600"
C8643 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\scope_q.txt | 90 | contains "NDP worker only observed"
C8644 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\scope_q.txt | 93 | contains "sample leaves quota unknown observed True"
C8645 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\scope_q.txt | 96 | contains "Dense floor unchanged observed True"
C8646 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\scope_q.txt | 98 | contains "RESULT: PASS"
C8647 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\premises_q.txt | 43 | contains "RESULT: PASS"
C8648 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\CALLS_29O.txt | 38 | contains "Pick a feasible group"
C8649 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\CALLS_29O.txt | 39 | contains "alternative single grants"
C8650 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\fd_effective.py | 30 | contains "def same_fd("
C8651 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\fd_effective.py | 37 | contains "io.open(HOME,io.O_RDONLY"
C8652 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\fd_effective.py | 49 | contains "io.fstatvfs(fd)"
C8653 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\fd_effective.py | 60 | contains "io.close(fd)"
C8654 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\fd_effective.py | 63 | contains "def charge("
C8655 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\fd_effective.py | 82 | contains "max(size,1048576),max(nodes,8)"
C8656 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\fd_effective.py | 103 | contains "proof['basis']=='before-pending'"
C8657 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\fd_effective.py | 113 | contains "if proof['mode']=='assured'"
C8658 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\fd_effective.py | 127 | contains "effective[i]=min(effective[i],v)"
C8659 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\fd_effective.py | 139 | contains "expires_ns=min(control['expires_ns'],proof['expires_ns'])"
C8660 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\accept_quota.txt | 29 | contains "A.fd observed"
C8661 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\accept_quota.txt | 30 | contains "A.no-provider observed (None, None)"
C8662 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\accept_quota.txt | 36 | contains "B.by-class observed"
C8663 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\accept_quota.txt | 37 | contains "B.assured observed"
C8664 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\accept_quota.txt | 40 | contains "B.missing observed missing expected missing"
C8665 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\accept_quota.txt | 59 | contains "B.unknown-inodes observed floor expected floor"
C8666 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\accept_quota.txt | 62 | contains "C.installation observed"
C8667 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\accept_quota.txt | 63 | contains "C.dense-floor observed (1048576, 8)"
C8668 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\accept_quota.txt | 69 | contains "D.net observed"
C8669 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\accept_quota.txt | 70 | contains "D.same observed Envelope"
C8670 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\accept_quota.txt | 73 | contains "D.both observed"
C8671 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\accept_quota.txt | 74 | contains "D.byte-minus observed"
C8672 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\accept_quota.txt | 75 | contains "D.node-minus observed"
C8673 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\accept_quota.txt | 76 | contains "counts observed"
C8674 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\accept_quota.txt | 77 | contains "total observed 47 expected 47"
C8675 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\accept_quota.txt | 80 | contains "post C8606 observed"
C8676 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\accept_quota.txt | 83 | contains "post C6366 observed"
C8677 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\accept_quota.txt | 94 | contains "RESULT: PASS"
C8678 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\records\scan_quota.txt | 47 | contains "call count 39 lexical flags"
C8679 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\CALLS_29O.txt | 14 | contains "inside one allocation lock"
C8680 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\CALLS_29O.txt | 19 | contains "Only positive uncharged growth"
C8681 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\CALLS_29O.txt | 26 | contains "need = U.request"
C8682 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\CALLS_29O.txt | 29 | contains "U.options"
C8683 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\CALLS_29O.txt | 30 | contains "U.reserve_rows"
C8684 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\capacity_29o.sh | 149 | contains "d1=room(volume())"
C8685 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\capacity_29o.sh | 151 | contains "d2=room(volume())"
C8686 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\capacity_29o.sh | 132 | contains "os.close(fd)"
C8687 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\launch_dense.py | 172 | contains "os.statvfs(D)"
C8688 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\WIRE.txt | 12 | contains "original attempt observer"
C8689 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\CALLS_29O.txt | 22 | contains "No proxy value for missing evidence"
```
