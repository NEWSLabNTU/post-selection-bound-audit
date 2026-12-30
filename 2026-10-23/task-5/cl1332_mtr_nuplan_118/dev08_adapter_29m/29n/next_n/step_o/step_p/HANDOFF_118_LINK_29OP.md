# 118　开发首笔启动衔接、软件出处与登记文件身份交接 [C8700][C8400][C9000]
Tier 1 - 本机工程可供审查，误将合成或登记引用当许可可能引起未授权读取。未签发、未接站、未启业务 [C1800][C9015]。
Action: none
台北 2026-12-29 21:44。沿第七版 research-core 与 research-analysis、核对纪律 v4 原文 [C13][C27][C1800]。

## 0　第零步与适用范围 [C8909][C8910][C9002][C9003]
启动衔接和软件来源的两单、相邻回执、原验收计划均核过存在、末行 PASS 和填时后字节。原探针与同一判定进程装载承担不同核验，单次启动仍需后者。原独核版本可在首次安装档案欠缺时准备，首次历史仍留 UNVERIFIED。未见与两项审查理由抵触的依据 [C8700][C8701][C8723][C8400][C8401][C6513][C6514][C8910]。
登记补单及相邻回执同样核过。原范围内只查到候选的记录和后来从口径页定位独立另存件可以同时成立。新依据补足既有签署身份，撤去重复索签项。原候选及旧签件均不动，其他要求未撤。未发现与这次订正抵触的证据 [C9000][C9001][C9003][C9004][C9005][C7074][C7075][C7005][C7030][C9020][C9021]。
原资源单独交还。此处不引用旧容量推断本次准入，不复测旧件 [C8785][C8786][C8899]。

## 1　首笔可审入口与跨颗边界 [C8700][C8723]
- 本机候选 link06.py [C8820]、WORKER_LINK_06.in.json [C8821] 及逐行差异 [C8923]。原模板第七行按原规格、号、步、请求版和父号独立探针，读回并校验 START。只改第十二行。先核 link06.py 的固定摘要，保持原目录、解释器、低优先级、绑核、两流及退出口径。解释器后参数精确为 `-B ./link06.py "$seen" "$$" '@KEEPER_SHA@'`。最终命令字节取 worker_template，保管程序批准之前 keeper_pin 与 worker_sha256 均留空 [C3206][C8830][C8831][C8832][C8821][C8923]。
- 核身前仅保留 argv=[ENTRY]、路径首项 BUNDLE。keeper06.py 按独立摘要装入。checkout(dict(t)) 接 start、parent、pid、keeper_pin、step，取 issued、issue、spec、keeper_pin、inputs、payload、documents。issued 要给 reference、scope、parent、request_path、request、worker、start、issue_pin。fixed 的 inner、three、historic、admin 依次用四份原字节。review 取 payload、issued.reference、documents、anchor、admin 后，bind 核本号、worker、规格、START 原编码、探针和二十四成员 [C8820][C8833][C8838][C8514][C4063][C5832][C4416][C5046]。
- 同一解释器建干净主模块，arm 返回原入口代码，交 exec(code, vars(main))。沿原第 149 行解析前事件分实载与仅定位，独占写回 attempt/ENTRY.json 并逐字读回。confirm(dict(t), issued.issue_pin, 记录摘要) 需回同一对版本，并复核进程与原交接未换，再交 argv=[ENTRY, 'f3', REQUEST, issued.request]。任何占用或失败按原机制停止，不另开主调用 [C8820][C8834][C8835][C8836][C8837][C8849][C8850][C8851][C8852][C6515][C3201][C9033][C9034]。
- 仍缺真实保管与独立回签接口、独立认可的软件根和无数据副作用核查。保管程序版本先定，再核实参替换后的最终 worker、请求与规格，外部独立锁定引用。须保留授权、日志保管与排期、临发双卷及入口实际身份核回。合成只模拟保管、文件、装载回调与入口标记，不证明操作系统隔离或完整原生映射 [C8919][C8916][C6513][C8400][C8821]。
- 06 和 07 每颗两步的静态十五件同版。跨颗位置全异，十四件内容相同，mtr_binding.py、清单声明和部署身份按本颗核。07 独有前序为 06 评分已收。原序 01_s06_f3、02_s06_score、03_s07_f3、04_s07_score。两笔评分均须本颗已核 F3 和 SETTLED，四笔各用原专属许可，仍归负责人。此入口只接第一笔 [C8804][C9045][C9046][C9047][C8821][C8400]。

## 2　当前软件基准的最短补法 [C8400][C9026]
- 保留原信封 [C8523]。新件 records/CURRENT_O_NUMPY.in.json [C8928] 仅补 documents.numpy 的拟用独立锁文件版本。原锁给主机、解释器文件、别名、NumPy 版本、入口及扩展，入口摘要不替代锁文件摘要。原包与 CL131 已有三件沿用。首次安装历史、当前实装、当前加载均未据此确认 [C4416][C9027][C9028][C9029][C8926][C8927][C6513]。
- 两库中尚缺独立锁的为 h5py。最短可由可信构建或发行方给一份原有可归属的发行清单，兼列 CPython 补丁版本和别名至实址、h5py 版本、入口、必需扩展模块名、路径、实址、文件摘要及对应环境。能独立定位该主机部署时再兼作对应证据。目录选择器、头文件、RECORD、已见测量值只留旁证，不自证预期 [C9026][C8927][C9038][C5934][C6513]。
- 其余角色独立并取。包外 cl149_gate 需发布或部署方给源字节、发布与安装对应，可沿原 origin_release 投影比对。原 CL131 测试不替模块。Wayformer 需评分环境出处给主机与三版本，旧仅导入锁不能推断评分现场。部署与导入审查按 scope、runtime、alias、native 规范整体绑定，另核导入前安全。七个原件角色可共用同一可信文件。补齐后由统筹核定排序紧凑 UTF-8 及末尾 LF 的 payload 与独立摘要。本机仍留六个未填角色 [C7005][C5820][C8927][C9038][C8514][C6513][C8400]。

## 3　08 同批映射及既有签署 [C8724][C9000]
- 原 MAP_08_ADMIN.json 保留。C1 沿原发布、两份用途作业和同一检查点定位，正式索引仅取 I01 的 indices.formal，证书另列。C2 沿同号正式账头、账、缓存和输入回执。原行政摘录第 57、58、76、77、88、89、91、107、130、135、136、142 行保留相应出处，未打开所指账、索引或缓存。已核软件落盘只作安装版本依据，仍缺本颗独立发布认可及当次实载比对 [C8822][C8804][C8853][C9048][C9049][C7005][C9022]。
- 接回文件身份的原件为 identity08.py [C9006] 和 records/IDENTITY_08_LINK.json [C9012]。attach 在原映射副本核正文、签署件、第二回执及其件名。C1.PLAN_SHA、registration_sha256、registration.text、source.C1.registration 和 signature.text 均沿 v2 正文 [C7061][C9022][C9023]。signature.record 单独取既有签署文件 [C7072]，生效依据只取 CLAIMS_SIGNATURE_A_NUPLAN_2.txt [C7073]。交原接口的是 source_bytes 片段，保留原域独核其他字段。本岗只接身份，未接收或转述声明内容，不代签，不生成授权 [C9000][C9020][C9021][C9024][C9025][C9012]。
- C2 仍需独立规范窗序参照和同批缓存绑定，原窗文件摘要不可替代。C5 仍缺本颗独立登记匹配数、实际 A1 及同序身份、输入和分组原表与逐键复原绑定。总窗数、旧颗和当次装配均不替登记匹配数。其他原门与原停点均保留 [C8845][C7005][C9000][C8822]。

## 4　事前验收计划及结果 [C1800]
- 原四行计划的逐项路径、摘要、预期来源和正反例见 [C8919][C8920][C8924]。修订替身的一次完整合成见 [C8916][C8921][C8922][C8923]，退出零。模板八、交参三、守卫三十七、装入与来源七，共 55 项符合。含拒绝后不交参、模拟退出 17 仅调用一次。脚本和原件末核不变 [C9031][C9032][C9033][C9034][C9035]。
- 两行独立增量计划先核后跑 [C9008][C9009][C9010]。身份全字段一正、各换一项五反，六项相符 [C9007][C9011][C9040][C9041][C9042]。软件只变一位可复原与错用模块摘要应拒两项相符 [C8926][C8927][C9036][C9037][C9039]。两支原退出、摘要和命令留存 [C9013]。未比较真实授权、实际加载、研究数据或业务输出 [C9008][C9015]。

## 5　原拒与工程差异 [C1800][C8911]
- 原计划同源提示与生成器、诊断副本首错的原值、原因和差异沿已过门的停报及原计划前段，未将错误退出算成功 [C8870][C8917][C8918][C8919][C8925]。
- 原合成首轮只过前八项，余四十七项未比，原退 1。原始输出、原版本、原值诊断和初始文证拒件保留 [C8824][C8825][C8879][C8826][C8880][C8881][C8882][C8892][C8893][C8897][C8900][C8901][C8902]。按本会话统筹处置，只给手造模块补 link.__file__ = argv[0]，停报第十行标题只补原引注。先记原因和差异，原三件、全部输入、计数和判断不动。另版停报仅取代原停报文证，保留当时状态，完整结果见本交接第四节 [C8911][C8912][C8913][C8914][C8915][C8917][C8918][C8922]。
- 单列本轮编辑器首错。生成第零步脚本时模板内反引号导致语法错误，未执行核对。会话第 29859 与 29861 行原输入输出、定位与只印原值诊断见 [C8903][C8904][C8905][C8906]。原因与差异 [C8907]。另稿等价拼出分隔符 [C8908]，原检查不变 [C8909][C8910]。

## 6　前提文件与破坏性命令扫描 [C1800]
Codex 本会话底单和扫描原文随件，前段 [C8883][C8884][C8898][C8899]，本段 [C9014][C9015]。本段原记录第 29800 至 30295 行，调用 55、编辑事件 22、命令事件 105，类别存在重叠。词项只命中第 30284 行扫描器自身规则，未命中实际破坏性命令或新站端操作。前段唯一独立观察的时点、命令与两流范围沿原底单，不在此重取 [C9043][C9044][C8785][C8786]。
底单逐件列前提与对应节、背景和工具。补列本段原命令清单第 103、107、113、117、130、139、142 至 144 行的 ORIGIN_REQUEST_N.json、走查、basis_current_o.txt、sources29j.py、accept_current_o.py、HANDOFF_08_N.md、preconditions.py、source_issuer_n.py 和 index_c125_n.py 均为背景。扫描不追系统调用。文证程序依绑定自动读引证及规则，截止后只补本段扫描读回、入口代码及验收末段对照、交接、文证门、填时副本和相邻回执摘要。未主张任何应有路径在目录内不存在，以上待证均为来源或权限未证 [C9015][C8820][C1800]。

SUPERSEDED-OK PRIMARY_PREP_LIVE_LINKS_29O.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8700]。
SUPERSEDED-OK P06_CURRENT_BASE_AND_P12_MEASURE_29O.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8400]。
SUPERSEDED-OK MTR_NUPLAN_EXISTING_A_29P.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9000]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C1800]。
SUPERSEDED-OK OWNER_1308_20261226.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C13]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C27]。
SUPERSEDED-OK CLAIMS_PRIMARY_PREP_LIVE_LINKS_29O.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8701]。
SUPERSEDED-OK HANDOFF_P06_CURRENT_O.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C6513]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_CURRENT_O.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C6514]。
SUPERSEDED-OK CLAIMS_MTR_NUPLAN_EXISTING_A_29P.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9001]。
SUPERSEDED-OK SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7074]。
SUPERSEDED-OK CLAIMS_SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7075]。
SUPERSEDED-OK HANDOFF_DEV08_LINKS_R2.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7005]。
SUPERSEDED-OK CLAIMS_HANDOFF_DEV08_LINKS_R2.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7030]。
SUPERSEDED-OK worker_link.diff 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8923]。
SUPERSEDED-OK 01_s06_f3.in 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C3206]。
SUPERSEDED-OK current_o.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8514]。
SUPERSEDED-OK P06_REFERENCE_29H.json 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C4063]。
SUPERSEDED-OK bind131_29n.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C5832]。
SUPERSEDED-OK request_r2.sh 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C4416]。
SUPERSEDED-OK admin_link.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C5046]。
SUPERSEDED-OK entry_current_o.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C6515]。
SUPERSEDED-OK witness.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C3201]。
SUPERSEDED-OK PLAN_LINK06.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8919]。
SUPERSEDED-OK accept_link06.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8916]。
SUPERSEDED-OK CURRENT_O.in.json 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8523]。
SUPERSEDED-OK HANDOFF_P06_ENVPATH_29N.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C5934]。
SUPERSEDED-OK SHA256SUMS_CL131_A.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C5820]。
SUPERSEDED-OK MAP_08_ADMIN.json 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8822]。
SUPERSEDED-OK MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7061]。
SUPERSEDED-OK SIGNATURE_A_NUPLAN.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7072]。
SUPERSEDED-OK CLAIMS_SIGNATURE_A_NUPLAN_2.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7073]。
SUPERSEDED-OK CLAIMS_PLAN_LINK06.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8920]。
SUPERSEDED-OK gate_PLAN_LINK06.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8924]。
SUPERSEDED-OK terminal_link.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8921]。
SUPERSEDED-OK accept_link06.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8922]。
SUPERSEDED-OK PLAN_LINK06_gate_first.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8870]。
SUPERSEDED-OK STOP_LINK06_R3.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8917]。
SUPERSEDED-OK CLAIMS_STOP_LINK06_R3.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8918]。
SUPERSEDED-OK STOP_LINK06_R2.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8900]。
SUPERSEDED-OK CLAIMS_STOP_LINK06_R2.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8901]。
SUPERSEDED-OK diag_editor_r3.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8904]。
SUPERSEDED-OK raw_editor_r3.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8906]。
SUPERSEDED-OK editor_fixed.js 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8908]。

```claims
C8700 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_PREP_LIVE_LINKS_29O.md | 71dab0e3cdd06edab71606e4262862c4d4160c4b21691e436d59461e08fde57d
C8400 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CURRENT_BASE_AND_P12_MEASURE_29O.md | 6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec
C9000 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_NUPLAN_EXISTING_A_29P.md | bc5d60dfa90d4457d85efb4e853c85ccad29d19dbdcb633bd6e454b348f0afb0
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C9015 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\records\scan_delivery.txt | a1dc7b928334c5a861b565431bc1f8f683e41596887ffc6c0e25fb1421f46206
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C8909 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\zero_link_r3.py | f8e8b9944f85b8b40fe5fd27874703bd9f5ff076841bcc19aa423c7df5c6facc
C8910 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\zero_link_r3.txt | 1c1262ff35124cab924cf36942cd3c9d70e53e7314e5c90e2136f820bfd6d7ed
C9002 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\zero_a29p.py | 03dd83126aeabda72d71ae75390282e0b005c7c89de128742c46cef175734f1f
C9003 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\zero_a29p.txt | c02f7cbc2786ed511b0b914253e2c05969c2d5875c89cfac55a2a04de838f7a8
C8701 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_PREP_LIVE_LINKS_29O.txt | 3f67eee2372fb98f68883a1a0f93dbfbdde4d4eb7a7a9d0591bcbea83defd637
C8723 | line | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_PREP_LIVE_LINKS_29O.md | 6 | contains "最后一行的实际启动调用"
C8401 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt | 0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318
C6513 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\HANDOFF_P06_CURRENT_O.md | 1dcb2c4179fa45a53b1272d05285b70f7b6f935891866165edf74023d1e86897
C6514 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\CLAIMS_HANDOFF_P06_CURRENT_O.txt | 75d3eddd7d0faced731c1554070e871651f74c90123bd023e45a043a655585f3
C9001 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_NUPLAN_EXISTING_A_29P.txt | f5924e2157363952b2d8d7532379c6e13bb9c0bba1fb47d76f360145de7b0e8d
C9004 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\source_a.py | be1c6cd50da1b8744f209ba7a4876c5b149c7537da56453a15b606d7d16f9958
C9005 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\records\source_a.txt | d2d911a8bfcc41cc39e47581a512a1f6cab70cbc676747abba5ec3c745db9d0b
C7074 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.md | 44057ae45b5a944d65c5ed7ac6639ac36386c955c5b235a22f9841b44cc0afc5
C7075 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\CLAIMS_SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.txt | 4e308f3dc508453b5b369f842a7b7c758f670fa5cf11038c16edf122a26def6d
C7005 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\HANDOFF_DEV08_LINKS_R2.md | bbada27ffb1669547167c12f5701066d3836c1765a66992cac3559c26d4bbef0
C7030 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\CLAIMS_HANDOFF_DEV08_LINKS_R2.txt | a66fcfaf96ec597e09063ad93dd743bdd0eb93a2658ebe916201184bb638e071
C9020 | line | T5\cl_mainline_coord_resume_20261226\takeover\MTR_NUPLAN_EXISTING_A_29P.md | 6 | contains "只接既有签署身份"
C9021 | line | T5\cl_mainline_coord_resume_20261226\takeover\MTR_NUPLAN_EXISTING_A_29P.md | 6 | contains "不得用签署件取代候选"
C8785 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\HANDOFF_P12Q_29O01.md | 3587955f138624d863b50fcbf27228cd284ec851f7019987a3f2f2d339cce50d
C8786 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\CLAIMS_HANDOFF_P12Q_29O01.txt | 64227012259d2f4ccec5764ec1c6913d80a4359b32fdb9512a0351bfca0c8ac2
C8899 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\scan_link_r2.txt | 677 | contains "12852 only"
C8820 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\link06.py | 49f77acc8e01a0c559e1da3690b85dbc311c5989fcb9e987b42fcfd938977431
C8821 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\WORKER_LINK_06.in.json | ba4550f1e8399abd12d54be19f78e06a620712e1cbd0fee11a44701adc7bdad2
C8923 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\worker_link.diff | e19a9b2a644b8b4b2e53e00f6abed53a326ad40e68388e1c16a6a0679b13422a
C3206 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\01_s06_f3.in | 1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd
C8830 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\records\basis_live.txt | 151 | contains "worker 7 ionice"
C8831 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\records\basis_live.txt | 156 | contains "worker 12 ionice"
C8832 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\records\basis_live.txt | 161 | contains "worker 17 exit"
C8833 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\link06.py | 148 | contains "grant = keeper.checkout(dict(t))"
C8838 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\link06.py | 101 | contains "encode(expected) == proof_raw"
C8514 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\current_o.py | 99506aad52cc17ac29665fff0325ecb4e918265c0df012918ae3740ef7e514dc
C4063 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_REFERENCE_29H.json | a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0
C5832 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\bind131_29n.txt | 6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c
C4416 | sha | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5
C5046 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649
C8834 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\link06.py | 119 | contains "echoed = witness.publish"
C8835 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\link06.py | 126 | contains "ack = keeper.confirm"
C8836 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\link06.py | 131 | contains "code = adapter.arm"
C8837 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\link06.py | 135 | contains "exec(code, vars(main))"
C8849 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\records\basis_live.txt | 122 | contains "C8462 149"
C8850 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\entry_current_o.py | 137 | contains "need(write_once(record)==record"
C8851 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\entry_current_o.py | 138 | contains "args=original_args()"
C8852 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\entry_current_o.py | 144 | contains "api.argv[:]=[path,*args]"
C6515 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\entry_current_o.py | f8c8973f9afe8faec12ff7d533d5be9a10896caf95890e1a42763a81dd75f9e3
C3201 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158
C9033 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\accept_link06.txt | 78 | contains "C.no_release observed [] expected []"
C9034 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\accept_link06.txt | 79 | contains "C.exit observed (17, 1)"
C8919 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\PLAN_LINK06.md | 487d891870af7149c46343aa938f3d28ebbceca7c4041606b4dff1922f268647
C8916 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\accept_link06.py | c6ff99492f97600feaf959b4c3883d090c9e40ccdb4288eb7cad4b8b6abfe44f
C8804 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\records\basis_live.txt | 06b0c635b8b632f0c588dc4ffd90dc689372df361e77f0155556e4c9c510a0bb
C9045 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\records\basis_live.txt | 114 | contains "14 件内容相同"
C9046 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\records\basis_live.txt | 119 | contains "先收 02"
C9047 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\records\basis_live.txt | 120 | contains "先收 03"
C9026 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CURRENT_BASE_AND_P12_MEASURE_29O.md | 6 | contains "两库核已验发行清单或独立锁件"
C8523 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\records\CURRENT_O.in.json | 931b3acecbae0efc70cf11ea3b5b58ef9be3c55fd3dcef7788d9163bda70b0ae
C8928 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\CURRENT_O_NUMPY.in.json | a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf
C9027 | line | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | 45 | contains "pin(p,"
C9028 | line | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | 68 | contains "need(numpy_version()"
C9029 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\current_o.py | 75 | contains "sha(buf)==ref"
C8926 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\project_current.py | bfb490311a8e535f419243d603a11d18629206c792b1134c83d401c5cc5d3ceb
C8927 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\project_current.txt | 66eb71105ad09c831be66fb98f65fe95f0cc65fef4deaea4a9f9514bb1845e8e
C9038 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\project_current.txt | 105 | contains "unfilled roles"
C5934 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p06_later_29n\envpath\HANDOFF_P06_ENVPATH_29N.md | bbc0111f9cd1f70fddc39396815ae9e37851908bc764ecc55b6e269e84904fcf
C5820 | sha | T5\cl131_post_seed2_tools\SHA256SUMS_CL131_A.txt | ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd
C8724 | line | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_PREP_LIVE_LINKS_29O.md | 6 | contains "同批映射和实缺"
C8822 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\MAP_08_ADMIN.json | a2de390f40bf2bbd91f56ad162087f01b284ce7af157233f5d553013be41a402
C8853 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\records\basis_live.txt | 130 | contains "I01 field names only 132"
C9048 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\records\basis_live.txt | 142 | contains "WEIGHTS_08_E40.json"
C9049 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\records\basis_live.txt | 107 | contains "两种索引"
C9022 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\HANDOFF_DEV08_LINKS_R2.md | 14 | contains "C1.registration 用 registration.text"
C9006 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\identity08.py | 7467e6165c1d9a61f74df638f07d9544c9cba6fb610d5806e5f90d1498d6d979
C9012 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\records\IDENTITY_08_LINK.json | 48040b538ee30ff67cd7403bdd0b6f9828f1742f95dc0e2daf76fc56b9c68d0d
C7061 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C9023 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\HANDOFF_DEV08_LINKS_R2.md | 17 | contains "PLAN_SHA 均为该稿的文字版本"
C7072 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_A_NUPLAN.md | 52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258
C7073 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\CLAIMS_SIGNATURE_A_NUPLAN_2.txt | bfd8acc3b4d236d53c9af7da1ea8e5d8dc493968e7c897537da11226d1f4500f
C9024 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\HANDOFF_DEV08_LINKS_R2.md | 35 | contains "signature 含 text、scope、record、declaration、complete"
C9025 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\HANDOFF_DEV08_LINKS_R2.md | 36 | contains "C1 另含 package、registration"
C8845 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\records\basis_live.txt | 111 | contains "原窗摘要不替规范序列"
C8920 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\CLAIMS_PLAN_LINK06.txt | e8eb54f80ccb421f1081d60d4bc8c1f218169f3516f2eacdd6d33154ab9b63cb
C8924 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\gate_PLAN_LINK06.txt | eeb8ed87d21d830029bf5dcc762542929c8faa003c223dc8d672e4dd84496af2
C8921 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\terminal_link.txt | 4167aeeece1f28a8e70f5909ea68bd7fc52ae8e4b3b6dbf55ce21931fbd670f3
C8922 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\accept_link06.txt | 39879ad05dd927ba9a78ffa72b0b12b210294a624420e8e7387fabad9d2f36ec
C9031 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\accept_link06.txt | 87 | contains "counts observed"
C9032 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\accept_link06.txt | 88 | contains "total observed 55 expected 55"
C9035 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\accept_link06.txt | 107 | contains "RESULT: PASS"
C9008 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\PLAN_INCREMENT_118.md | 14268980e3450f4a990e2eb547be46b9f62ccd9c99a1ffb789205f543d42aacd
C9009 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\CLAIMS_PLAN_INCREMENT_118.txt | cac20e851ca408a750c7090bc2935f929d308bdc8c45a18af09f2ec319796704
C9010 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\records\gate_PLAN_INCREMENT_118.txt | 86e5ca6baf9ef4cfd65c2677509cccd578700b0bd0eadd0b9bee54d3e713badf
C9007 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\accept_identity08.py | dde4271603aa9bad57a72388f7a9395d1abc3e1ec8ffc9731babbd1e26e74fbc
C9011 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\records\accept_identity08.txt | f9a42b5f314d5998ab2142d0efcedf9a250ddeb4907ead4c0b72b9af6abc14b1
C9040 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\records\accept_identity08.txt | 17 | contains "A.positive envelope exact"
C9041 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\records\accept_identity08.txt | 22 | contains "A.base observed= 118 map"
C9042 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\records\accept_identity08.txt | 27 | contains "RESULT: PASS"
C9036 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\project_current.txt | 101 | contains "positive projection observed= one role"
C9037 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\project_current.txt | 102 | contains "wrong document single field observed= source"
C9039 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\project_current.txt | 112 | contains "RESULT: PASS"
C9013 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\records\terminal_delta.txt | 5ffe59d9baea50639e17f39c6fe7ec188fbb5aa5ed993d60a6c059843e343735
C8911 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\REASON_LINK06_R3.txt | 1e711fb405628de99d3c26f13d93c51444ef05bcef39d137afb45d923e3dd412
C8870 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\records\PLAN_LINK06_gate_first.txt | 18b4140310b89274b1af3ce54b23bf1de942083548aabf023965683cdf1af9f5
C8917 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\STOP_LINK06_R3.md | f0d7065df940add418b1b18521294e6584752dd06851611948f96ba283ff8998
C8918 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\CLAIMS_STOP_LINK06_R3.txt | 077ddc6bedbfe51f82063ca9afddfc37973d486ca2c1ba9cdd55ab8a2f4a4b1d
C8925 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\gate_STOP_LINK06_R3.txt | dad62de45c5fe096d590b414d4342eb8ae584c19d584063ac391492458177c7c
C8824 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\PLAN_LINK06.md | ed2a945140adb327c181bf19e612c50206dde4277381484f95abf342cafa1e0f
C8825 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\CLAIMS_PLAN_LINK06.txt | b8d4d2e599771c1f95b8a99fe4dee6632befb4e56d07ac709e29b52de8b5090f
C8879 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\accept_link06.py | a944b3525b0fdd45bcad280dd6113d188af9a56dcac40f69f096720b7e7eb84c
C8826 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\accept_link06.txt | 73a390121844b3c3fc13f8cc35964f19039d681588378bc5e1ee35b695658f70
C8880 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\terminal_link.txt | 663b0470c7ea173f9747675fe0afd9ad2e2e38bcdd5bcdc97b3139284c791bea
C8881 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\raw_link_module.py | 94dd83aba4f6c83cf9ef96bb1ee7898ce2071d0f6e97171cbb73cf60294e509e
C8882 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\raw_link_module.txt | ac1e88a1d41552e57bcc0588750ea72f6f828862cab8ee1602cb7f91e7e04801
C8892 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\accept_link06.txt | 48 | contains "NameError: name '__file__' is not defined"
C8893 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\raw_link_module.txt | 23 | contains "raw terminal exit 1"
C8897 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\raw_link_module.txt | 82 | contains "unloaded plain ModuleType keys"
C8900 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\STOP_LINK06_R2.md | 712ab06ff2032434bd455faa91e6937e918caa890e24d8e16b665f8f3dc0501d
C8901 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\CLAIMS_STOP_LINK06_R2.txt | de4076516e74cdcf201cdeceafd5015c7b0246d7b6893a0db16d8d9faf780f30
C8902 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\stop_gate_initial.txt | ccdbce7f0a9dbb1ac3ad9d7876bdf501a8dd3ce869b45e7e2e81828a62c90bbd
C8912 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\revise_link_r3.py | 77a5427fb31c9534d76480837b0b9fbb1c2aae85197b5214f7d2bafd2d2c2085
C8913 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\revise_link_r3.txt | bb281603276c209a57810ebbfbe1a3a06fd68a307c5c17a90b30c4815e49bc2c
C8914 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\accept_link06.py.diff | c44043a9eba36c777d22fbca11de061c442c5d6ec39c1a26db1a71ca8dbba200
C8915 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\STOP_LINK06_R3.md.diff | 8565ab176e8d4526cc45acb74af6fc3232597a3a110ca14faf24e58f72335875
C8903 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\diag_editor_r3.py | 751bcba65acbb219a3583b9aa86d30ee9eb766f45bc13ad15ebf2dcfcb1aaa4c
C8904 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\diag_editor_r3.txt | f507139d8d69856551c75d984eb7e39827cb9d044d1f7f2ddf76e64c051d3b10
C8905 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\raw_editor_r3.py | 0c01cda30df98deab5969e1e835e934f36233bb5c19db350b1f6e7046fb327e5
C8906 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\raw_editor_r3.txt | 62b1663e1edb25efd3d78521c2ae61bb1dcad4b8dda7df5ccd5439ba85f97eda
C8907 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\editor_reason.txt | 15e05ce3607d72957d35d466097c3d0f66e3ca2754db503ddcfa25f450415c2d
C8908 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\editor_fixed.js | 4f0ed5513f21d38ddeb054bc0744673de71e36f6718f1a573165c2ae06fe8e5e
C8883 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\scan_link_r2.py | 3b87ebb164c970e830ead485917c5be7d97cc6db7203007bb34540a15c567670
C8884 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\scan_link_r2.txt | 0be57fe3511c1f25efe632cb81a1c5e5d04f0c3a520be8b655cb05f935e80fdf
C8898 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\scan_link_r2.txt | 99 | contains "call count 90 lexical flags"
C9014 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\scan_delivery.py | 327b58efaadae37fe6aa33ab60e906ded77ebca9ffd48b3a589000a31c7c9b5e
C9043 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\records\scan_delivery.txt | 186 | contains "SUMMARY 29800 30295"
C9044 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\records\scan_delivery.txt | 187 | contains "FLAG lexical occurrences only"
```
