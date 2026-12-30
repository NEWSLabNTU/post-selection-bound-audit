# P12　118 环境岗合并取样单口审阅 [C9100][C9101]
Tier 1 - 仅供本机定版。把观察误作额度或把整帧版本传给投影会影响资源分配。未接站、未占号、未取样、未核发现实资源 [C9120][C9181]。
Action: none
台北 2026-12-29 21:51。依第七版 research-core、research-analysis 和纪律 v4。本岗原开发适配已先交，现交第二项，保留原件及既有失败记录 [C7012][C7013][C7014][C9050][C9051][C9148]。

## 0　第零步 [C9102][C9103]
本次派发、相邻回执、末行通过与填时后正文版本相符。核本岗与共用依据二十项，原接点及行政范围十四项，清单与原观察、预期见两组底单。含同一份 PRIMARY_CONTACT_29P 及相邻回执。合并取样候选是已核两支的本机派生，先齐可先核、同时齐可并行。旧观察未给同代的管理额度。本次审阅与原分工无实证抵触 [C9100][C9101][C9104][C9105][C9111][C9112][C7057][C7058][C7020][C7038][C7025][C7043][C7112][C7113][C7096][C7097][C9143]。

## 1　可供统筹定版的最短单口 [C9120][C7105]
**沿用统筹的 combined_29p.sh 原 LF 字节，一次前台，原两支均不再单发。** 请求版本 8eb58dcaf910e6542f8619d8f5ef366b7441be9d5b88f9babc9edec84ee9d104 [C7106]，生成记录为 11176 字节 [C7109][C7110][C9141]。拟在原 241 观察单第 5 行所列包装器调用格式中，只把 --script 的实参改为 T5 下 cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/combined_29p.sh 的绝对路径，超时 90 秒供统筹定版。原第 12852 号、旧时段、旧回执和旧测量均不沿用。真实取样另令、另窗、另号，发前独立核原口与唯一性 [C9109][C9110][C9144][C8785][C8786][C7105][C9100]。
- 首句仍为 nvidia-smi 帮助且丢弃输出，禁卡、禁缓存，原解释器隔离。只读本进程亲和、软限制、可用内存、自己的挂载映射及控制组路径与适用祖先的 CPU、内存、任务槽约束。原 HOME 只开一个不可跟随的只读目录柄。限本账户与同一计费组，项目只核状态。组不符或项目启用未决不取他人用量。原 ABI 与只读查询不变，不列名、不试写、不访作业 [C6366][C9106][C7106][C9134][C9138][C9139][C9144][C9159][C9172]。
- 同柄四个卷观察取字节和节点各自最小，分配单位一致。首尾复核目录、放置、亲和和软限。内层环境区间在配额区间之前，同处外层时段，传原投影的是外层起止。policy、effective_quota、commitments 空。inactive_report 只说明接口当次报告，不能证明无限额。没有当班实测结论 [C7106][C9135][C9136][C9137][C9170][C9171][C9121][C9143]。
- 两份完整差异分别从 capacity_29o.sh 与 P12_HOME_EFFECTIVE_29O.sh 对到原合并请求 [C9150][C9151]。前者的重复开目录改用后者同一柄，后者嵌入原环境采样并核时间及四次下界。不改变站端候选、综合接收器、原投影及调度代码 [C7109][C7110][C9118]。

## 2　回收与投影分开 [C9122][C9123][C9127]
缺口在交接处。统筹 receive.py 能分开给两个版本，原 desk_o.choose 只从控制与内层投影进入。原资源 receive 锁另一请求，不能拿新包或拆出的帧拼旧回执。新增 join_29p.py d3cd4025512e57a643bc8b80f5df310d0d505dc7df9fca28bf9bec354dbe943d [C9113]，独立增量见 records/join_only.diff [C9152]。不另建接收或调度系统 [C7107][C6443][C9108][C9146][C9128]。
- 原分配锁内经受托方先验程序、时段、当次原件与外部控制。以 desk、receiver 分别表示已核的 desk_o 与本次 receive 模块。单一调用为 `choose_29p(desk, receiver, submitted=lf, stdout=out, stderr=err, meta=meta, wrapper_rc=rc, expected_number=n, binding=bound, control=control, now_ns=now, ready=ready)`。这里 n 取独立核准的新号，lf 取原实发字节，不能用换行已变的记录副本。原元记录、两流及实际退出须保全。核号、主机、请求、两流、空错和两端零退，不能新造退出或元记录 [C9153][C9154][C7107][C9178][C8785][C9107]。
- bound 是受托方已独核的同一记录中六个字段的投影。request_sha256、number 对本次原请求和号，stdout_sha256 对完整回收原字节，projection_sha256 对原接收器从 frame 按原键序、紧凑 JSON 加 LF 形成的字节，unit 对独核分配单位，generation 对同代控制。control.raw_sha256 只取投影摘要。不能从待验结果自填可信依据。原控制与这份对应关系由外部整体认证，函数不认证签发者 [C7105][C7107][C9124][C9125][C9129][C9155][C9156][C9157]。
- 仅把内层 frame、原控制、锁内当前纳秒和原就绪元组交 desk.choose 一次。任何异常停报。返回空表示无可行项，不重试。否则仍由原调度在同一锁内一次提交所选组，逐格独立回核。提交前若放置、承诺或准入窗已变，不消费旧结果，原号不得再用 [C9158][C9107][C9168][C9169][C9177][C9108][C9145]。

## 3　同代余量怎样用 [C7096][C7097][C9107]
- 临发采样、锁、时限、适用的有效额度和其他未体现的承诺归统筹及原受托方。外部须核同目录、同账户、同代输出的使用者、计费组、项目及管理政策。可用原有效空间接口的共同保底或各类保守下界。未明项目本身不提供额度。即使样本未明，独立覆盖全部限制的同代两维保底可供原接口核。缺额度或有未解决的冲突即留缺，不能把 account_candidate、盘面或内部预算自填为凭据。原函数也不自行判断外部政策和计费继承 [C6576][C6577][C8600][C8601][C8606][C9174][C6443][C9173][C9161]。
- 同一采样末时、控制有效期内，由原 resource.project 把扣旧承诺前的有效下界与盘面逐维取低，再扣尚未体现的盘与节点增量一次。调度的毛额和卷余各从本身原值扣同一增量，取低须等于投影净额。内存传整树上界与同口径已反映量，CPU 和任务槽用既扣旧承诺后的净额。已入 commitments 的同组任务只进 booked 索引，不能再当就绪或再扣一次。不能从工作者历史峰值推出整树当时实占 [C6443][C9130][C9131][C9132][C9133][C9108][C9175][C9176][C9142]。
- 先齐一格可核本格，双齐并行仍看同代和实际预算。原每格单核、无卡、每格整树含余量 32 GiB、独立墙钟 86400 秒、系统 8 GiB 净余及首档各 64 MiB、64 节点按原令，实际所需更大需按实核。仅计本任务新增写量，含监督、目录、临时、元数据与回收保留。预算不证明实余 [C7096][C7025][C9142][C9107][C6576]。

## 4　事前计划及验收 [C9115][C9116][C9117]
按计划三行逐项记路径、摘要、预期和来源、正反例 [C9115]。验收器 accept_port.py 3f1f28d219a45594861a7b08e737489ba54a5a1c41eb637fa0b06c41bac71bf5 [C9114]，只执行本轮增量一次。原始输出 records/accept_port.txt [C9118]，命令和退出零 [C9119]。新增二十项均符合，原两正十反仅引用 [C9163][C9164][C9165][C7108][C7111][C9126]。
- A 两项。原范围的语法结构和读取调用集合相符，手造文本只改一处 HOME 即被拒。另列原调度消费的静态调用点。比对是指定代码的静态审阅，不是操作系统运行证明 [C9118][C9159][C9150][C9151]。
- B 九项。手造同代整帧可交，八个单点不符均在选格前拒，含同投影异整帧 [C9118][C9160]。
- C 九项。独立额度空、过时、错代、未知、承诺缺失或重复及放置不同均拒，空选择只返回一次。手例净值为 294912 字节和 47 节点，与手算相同。用确切接收器和原 project，选格调用和预算容器是替身。没有导入实际调度或调用分配，未执行其他岗业务程序或原采样请求。十件前后及验收器摘要未变 [C9114][C9118][C9161][C9162][C9166][C9167]。

## 5　前提及命令底单 [C7012][C9180][C9181]
Codex 本会话原扫描及逐件角色附 records/scan_port.txt。衔接上一份扫描的第 30296 至 30586 行，含原交接收尾。工具调用 36、命令事件 40、编辑事件 11，分类有交叠。未解析行与破坏性命令词面均空。无站端命令，未用旧现场号。未主张有应到却不存在的本机文件。实际锁、额度、承诺与当班取样为外部未证项 [C9181][C9182][C9183][C9100]。
普通程序及文证门依本身设计读取绑定，逐件前提按节列。扫描器不能跟踪系统内部读写，截止后手补本次扫描读回、交接正文、文证门、自动填时副本、相邻回执及摘要。上述补项属本地工具。本会话后到的 P06 补问只复用已核 PRIMARY_CONTACT_29P 和上次交接。能出具与原 Python 同源的 h5py 可信发行清单或构建锁的具名持有人未定位。不重搜，不依赖另岗字节 [C9050][C9051][C7057][C7058][C9149][C9105][C9181]。

SUPERSEDED-OK P12_OWNER_BRIDGES_29P.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9100]。
SUPERSEDED-OK CLAIMS_P12_OWNER_BRIDGES_29P.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9101]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7014]。
SUPERSEDED-OK HANDOFF_118_LINK_29OP.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9050]。
SUPERSEDED-OK CLAIMS_HANDOFF_118_LINK_29OP.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9051]。
SUPERSEDED-OK basis_port.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9105]。
SUPERSEDED-OK basis_consume.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9112]。
SUPERSEDED-OK PRIMARY_CONTACT_29P.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7057]。
SUPERSEDED-OK CLAIMS_PRIMARY_CONTACT_29P.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7058]。
SUPERSEDED-OK P06_CURRENT_BASE_AND_P12_MEASURE_29O.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7020]。
SUPERSEDED-OK CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7038]。
SUPERSEDED-OK PRIMARY_HANDOFF_BOUNDARIES_29O.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7025]。
SUPERSEDED-OK CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7043]。
SUPERSEDED-OK ports_29p01.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7112]。
SUPERSEDED-OK ports_29p01.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7113]。
SUPERSEDED-OK P12_BUDGET_29N.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7096]。
SUPERSEDED-OK CLAIMS_P12_BUDGET_29N.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7097]。
SUPERSEDED-OK PLAN.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7105]。
SUPERSEDED-OK combined_29p.sh 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7106]。
SUPERSEDED-OK build.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7109]。
SUPERSEDED-OK build.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7110]。
SUPERSEDED-OK P12_HOME_OBSERVE_29O_r2.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9109]。
SUPERSEDED-OK CLAIMS_P12_HOME_OBSERVE_29O_r2.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9110]。
SUPERSEDED-OK HANDOFF_P12Q_29O01.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8785]。
SUPERSEDED-OK CLAIMS_HANDOFF_P12Q_29O01.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8786]。
SUPERSEDED-OK capacity_29o.sh 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C6366]。
SUPERSEDED-OK P12_HOME_EFFECTIVE_29O.sh 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9106]。
SUPERSEDED-OK receive.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7107]。
SUPERSEDED-OK resource_o.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C6443]。
SUPERSEDED-OK desk_o.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9108]。
SUPERSEDED-OK SHIFT_O.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9107]。
SUPERSEDED-OK HANDOFF_QUOTA_O.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C6576]。
SUPERSEDED-OK CLAIMS_HANDOFF_QUOTA_O.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C6577]。
SUPERSEDED-OK P12_EFFECTIVE_SPACE_29O.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8600]。
SUPERSEDED-OK CLAIMS_P12_EFFECTIVE_SPACE_29O.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8601]。
SUPERSEDED-OK fd_effective.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8606]。
SUPERSEDED-OK first.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7108]。
SUPERSEDED-OK test.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7111]。

```claims
C9100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_OWNER_BRIDGES_29P.md | 15d6a2cce79f856bc4a62ce01a7e1d46edc5a45141c2f851db9a09cce0cd4fa6
C9101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_OWNER_BRIDGES_29P.txt | b6692fb2bcdb4d82bfa92328d0d2fe6741cac17a51800018a7cb9af2f9d18d38
C9120 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_OWNER_BRIDGES_29P.md | 8 | contains "合并取样候选"
C9181 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\records\scan_port.txt | 8c9f68e58f0caab381343ab1663cd947b8dc7c066ad618aab76bce2f80e2bd70
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C9050 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\HANDOFF_118_LINK_29OP.md | 73c10b5936ffacda3fa165a84355b9d677352d37a3f6c744f715b9f7bb043608
C9051 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\CLAIMS_HANDOFF_118_LINK_29OP.txt | cc63cf8262ea5ffb9b7000aebb5b15d347ba01f69df7e1981c9237950c643614
C9148 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_OWNER_BRIDGES_29P.md | 5 | contains "ports 子目录"
C9102 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\zero_bridge.py | 8b12dcf9fc2dac6a8ef85e7a87c246b2b01942b84f92dff061b46a8daf059715
C9103 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\records\zero_bridge.txt | dbaf9084090e7f4089b0bf22db52352039dda73ba49d287cf0729adfea72465a
C9104 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\basis_port.py | e7fa06e4dd17a81c2b1ebb0aae4d2d0d6c0d29e63cc240c65d4d292aa2bb5fa8
C9105 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\records\basis_port.txt | 5f886ea431fc529fbad958b67652f2dd0f95c2bc5add7954b03696cea6f9b01c
C9111 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\basis_consume.py | 9592ea593155941d88447ab0a7b9a51cd4fe1a1edc5dfd2f6408fb0dc477ada4
C9112 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\records\basis_consume.txt | e8c72a9fafa6dcf77b598832ec618bb6249c06f0a44efc9ffb0059783937550f
C7057 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_CONTACT_29P.md | dda09333b57c1af86d934317f0d4e930d5737d432f5acce12ef778d0e31c4cd7
C7058 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_CONTACT_29P.txt | 1820c8d0fe00e5294b06ea175ffa328175cd789737fb441bf3e768315898789a
C7020 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CURRENT_BASE_AND_P12_MEASURE_29O.md | 6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec
C7038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt | 0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318
C7025 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_HANDOFF_BOUNDARIES_29O.md | 5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23
C7043 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt | 8877e07076a1b2d4009fcf7bc14c0d3e196d7bb5b2266caca12269437f260054
C7112 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\ports_29p01.py | a6b7cc340a115a0b5ed8b4fe85a31b00bf83c124fe8c5f2a3ecdd90248430ae0
C7113 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\ports_29p01.txt | 17dd95b0f34a1d614580e2c0d18ff52b55210274e2d91226bf3748793cae352d
C7096 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945
C7097 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_BUDGET_29N.txt | f0edb78049d8f814f3232a89759ac1cbbef25aff7ce50bf19d85ddb6622bd3c7
C9143 | line | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_HANDOFF_BOUNDARIES_29O.md | 9 | contains "policy 空"
C7105 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\PLAN.txt | 9d7b5ea54164b28f795522b803eed8da589190e61a06b3ab55a3863f23c49312
C7106 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 8eb58dcaf910e6542f8619d8f5ef366b7441be9d5b88f9babc9edec84ee9d104
C7109 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\build.py | 15d6800e78fbeafe3c4b032ee777310f5de84deeff8a619415e294bd715eb6b4
C7110 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\build.txt | 90917726692aeaddef07fcf40d9b2facc6a8cfa0660127e196940f89f657eb67
C9141 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\build.txt | 31 | contains "DERIVED"
C9109 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_HOME_OBSERVE_29O_r2.md | d42b53513caa7602a91826dd30401ead197223c3eade8a2f8c42d443c9d22c40
C9110 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_HOME_OBSERVE_29O_r2.txt | fde05f2708b21c52ae44c80dfa331c7c7ffcb95fa3ab5d6308d3548279eec723
C9144 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_HOME_OBSERVE_29O_r2.md | 5 | contains "项目只取启用状态"
C8785 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\HANDOFF_P12Q_29O01.md | 3587955f138624d863b50fcbf27228cd284ec851f7019987a3f2f2d339cce50d
C8786 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\CLAIMS_HANDOFF_P12Q_29O01.txt | 64227012259d2f4ccec5764ec1c6913d80a4359b32fdb9512a0351bfca0c8ac2
C6366 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\capacity_29o.sh | fca4b4cbc9bbb9cfe54214fb7a9622b45c7c819ae0666e5a83c18c38220782a8
C9106 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\P12_HOME_EFFECTIVE_29O.sh | 064507542809db0db5c9b89d55912ac5a472ba89db2737b21d1b3e6adf6e5ec8
C9134 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 167 | contains "fd=io.open(HOME"
C9138 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 195 | contains "kind==2:return"
C9139 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 196 | contains "st.st_gid!=io.getegid()"
C9159 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\records\accept_port.txt | 32 | contains "A.scope observed= original reads"
C9172 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 247 | contains "out=measure("
C9135 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 204 | contains "len(units)==4"
C9136 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 219 | contains "<=q_start<=q_end<=end"
C9137 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 223 | contains "policy=None"
C9170 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 206 | contains "free=[min(a[0]"
C9171 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 215 | contains "check(location(read,who())==place"
C9121 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_OWNER_BRIDGES_29P.md | 8 | contains "未知不填无限"
C9150 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\records\core_to_combined.diff | 3790311eac5420e32cc319cdb8b2876d65614c84ba90a0a942b818927f9360ba
C9151 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\records\home_to_combined.diff | ee993d25a5a1398facd8dd1552c837ecff9fd03b5960bfbafc7e94b13366223c
C9118 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\records\accept_port.txt | 22d8370edcb24c1d5669edf4f62fc83c1f253bdd1d3c018eaffe8a5fe1e8b17c
C9122 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\PLAN.txt | 9 | contains "Authenticate the stdout and the inner canonical projection separately"
C9123 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\PLAN.txt | 9 | contains "desk_o.choose"
C9127 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\SHIFT_O.txt | 12 | contains "needs its own reviewed mapping"
C9113 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\join_29p.py | d3cd4025512e57a643bc8b80f5df310d0d505dc7df9fca28bf9bec354dbe943d
C9152 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\records\join_only.diff | 7262bb714e104431d511c72620682626865add089ab2c6ccf6f1b43bbdc0187f
C7107 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 339fb3b511efa7a39dfdac96ae2519d95512e3c3ebdc201b853df7512317c14c
C6443 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\resource_o.py | 14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40
C9108 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\desk_o.py | 89097db33764166efb9648ac8e0fbd0890200ff98859b2247aaea7a6bc4dd926
C9146 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 14 | contains "Do not call resource.receive"
C9128 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\desk_o.py | 34 | contains "resource.project(U.b,frame,control,now_ns)"
C9153 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\join_29p.py | 15 | contains "def choose_29p("
C9154 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\join_29p.py | 23 | contains "receiver.receive(desk.resource"
C9178 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 20 | contains "==sha(stdout)"
C9107 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\SHIFT_O.txt | 5a663f6a12f884791dcd396e129b98a15e943145af2d83b00070f55098280953
C9124 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 25 | contains "raw=wire(d["
C9125 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 45 | contains "projection_sha256=sha(raw)"
C9129 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\resource_o.py | 76 | contains "==sha(raw)"
C9155 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\join_29p.py | 29 | contains "== outer"
C9156 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\join_29p.py | 30 | contains "== inner == control"
C9157 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\join_29p.py | 32 | contains "== control['generation']"
C9158 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\join_29p.py | 37 | contains "return desk.choose("
C9168 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\SHIFT_O.txt | 58 | contains "An exception is a stop"
C9169 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\SHIFT_O.txt | 68 | contains "If placement, commitments"
C9177 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\SHIFT_O.txt | 65 | contains "Keep the existing lock"
C9145 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\desk_o.py | 52 | contains "offer.generation,offer.placement"
C6576 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\HANDOFF_QUOTA_O.md | 4ab1c7ed5b9ef71bf105f1671d161e000d73976750daf3d46a449b436967730e
C6577 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\CLAIMS_HANDOFF_QUOTA_O.txt | ed240286f16c164022e9dc513fc933cf3b62e090f5d38d03e33cf2dce6cc73bc
C8600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_EFFECTIVE_SPACE_29O.md | 2fdfe9997728743e55a8d17cfa358adf5c252551effb40b9ddb9331c22216ee8
C8601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_EFFECTIVE_SPACE_29O.txt | 1e2ef38c1f808f47d06130a18de23dc527672c1d4a5c9616b36ab98b884047f2
C8606 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\fd_effective.py | e5567608c119ead13c3cf6eee6cd12f108ab92d9271264b3f92e2493299845d7
C9174 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\SHIFT_O.txt | 42 | contains "Cover user, group, project"
C9173 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\resource_o.py | 89 | contains "k,v=q[key]"
C9161 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\records\accept_port.txt | 49 | contains "C.noProof observed="
C9130 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\resource_o.py | 81 | contains "<=now_ns<c["
C9131 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\resource_o.py | 109 | contains "scratch-=disk_delta"
C9132 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\desk_o.py | 64 | contains "min(s.quota,s.free_bytes)==env.scratch"
C9133 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\SHIFT_O.txt | 52 | contains "Never list the same peer"
C9175 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\SHIFT_O.txt | 45 | contains "upper_bytes, reflected_bytes"
C9176 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\SHIFT_O.txt | 51 | contains "as ((cell,opaque_ref,cpu),...)"
C9142 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 6 | contains "不拿工作进程高水位"
C9115 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\PLAN_PORT_118.md | a99905d4c2f4c4dcc626098579670a3495a2cab6e7e61262c3fae4106b403ff6
C9116 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\CLAIMS_PLAN_PORT_118.txt | 43285572423fb251a11f76de6d1d03e286cf4450370985bec04c2c929136e68b
C9117 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\records\gate_PLAN_PORT_118.txt | 1d9561cec99fe0e3165b9e59ea0b7f73d479ac65ad86092f01728f0b6ab84cdd
C9114 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\accept_port.py | 3f1f28d219a45594861a7b08e737489ba54a5a1c41eb637fa0b06c41bac71bf5
C9119 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\records\terminal_port.txt | ad8621f0780d3a36098e7cd551d5ccc74b2d3a5a7516c38a86b8e02ee14ad152
C9163 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\records\accept_port.txt | 58 | contains "counts observed= [2, 9, 9]"
C9164 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\records\accept_port.txt | 59 | contains "total observed= 20 expected= 20"
C9165 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\records\accept_port.txt | 72 | contains "RESULT: PASS"
C7108 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 1b265ab78f7e3b4a04aa79bac8a00155b6e5c7008d19de9069e9b75fab69621b
C7111 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\test.py | 5f0fba71a87241dd44b96b04b8b3d3026ee3b93abdc222ec8e87616ef3fb6274
C9126 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 18 | contains "2 accepted, 10 rejected"
C9160 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\records\accept_port.txt | 45 | contains "B.changedOuterSameFrame observed="
C9162 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\records\accept_port.txt | 55 | contains "C.duplicateOld observed="
C9166 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\records\accept_port.txt | 40 | contains "294912, 47"
C9167 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\records\accept_port.txt | 57 | contains "C.nonePreserved observed= (None, 1)"
C9180 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\scan_port.py | 1a74cb698248e13973b2ca6ba2d9519cbdf6ed8fb61e9de70750329b039e4be4
C9182 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\records\scan_port.txt | 91 | contains "SUMMARY 30296 30586"
C9183 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\records\scan_port.txt | 92 | contains "FLAG lexical occurrences only []"
C9149 | line | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_CONTACT_29P.md | 8 | contains "118 岗原令修复照常"
```
