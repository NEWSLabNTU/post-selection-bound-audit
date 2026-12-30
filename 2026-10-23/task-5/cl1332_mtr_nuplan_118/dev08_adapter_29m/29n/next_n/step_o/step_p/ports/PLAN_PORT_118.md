# P12　合并收件与同代调用的事前验收计划 [C9100][C9120]
Tier 1 - 回执错代会影响分配。普通本机工程候选，不取样、不占号、不签发、不调用真实调度 [C9100][C9121]。
Action: none
台北 2026-12-29 21:49。118 原环境岗，沿第七版 research-core 和 research-analysis、纪律 v4。先交在办主线，接第二项，目录 step_p/ports [C7012][C7013][C7014][C9148][C9050][C9051]。

## 0　第零步 [C9101][C9102][C9103]
相邻回执存在、末行 PASS、填时摘要与派单相符，含本岗及共用直接依据二十件，普通接点与原行政凭据十四项。记录见 [C9104][C9105][C9111][C9112]。当前受理与单格先齐、双齐并行原原则相符。原回传的两正十反和原观察时点不重做，不接其他岗私件。未见抵触审阅理由的原证 [C7112][C7113][C7057][C7058][C7020][C7038][C7025][C7043][C7096][C7097][C7108][C9126][C8785][C8786]。
统筹新收件器返回整帧与内层两个摘要。旧资源收件器锁旧请求，调度入口直接比较内层。两者间跨代或错用字段只靠外部调用者把关，所以仅补新增本机函数 join_29p.py d3cd4025512e57a643bc8b80f5df310d0d505dc7df9fca28bf9bec354dbe943d [C9113]。原请求、接收器与消费端不改。无新许可、站点、分配或控制来源 [C7105][C7106][C7107][C9122][C9123][C9125][C9146][C9107][C9127][C9108][C9128][C6443][C9129]。

## 1　验收计划 [C9100][C9120][C7105]
A　T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/accept_port.py 3f1f28d219a45594861a7b08e737489ba54a5a1c41eb637fa0b06c41bac71bf5 [C9114]。只做静态差异，两项。原两支的同一前缀、原环境函数、账户与项目范围、同卷目录的读取方法相符，新增调用不得越出两支。正例用合并原件。仅换一处 HOME 的手造文本应拒于 home，保留两份请求差异及新增接点原文差异，不运行任何测量脚本 [C6366][C9106][C9109][C9110][C9144][C7106][C9134][C9138][C9139][C7109][C7110]。
B　T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/accept_port.py 3f1f28d219a45594861a7b08e737489ba54a5a1c41eb637fa0b06c41bac71bf5 [C9114]。原合并收件器接控制记录，九项。正例同一代、同号、同原请求、两种摘要各归其位且分配单位吻合，向原接口传一份原投影及未改入参。反例各单改请求版本、号、内层作外层、外层作内层、同投影异整帧、原控制的 raw_sha256、分配单位或代，均在选格前拒绝 [C7105][C9122][C7107][C9124][C9125][C6443][C9129][C9107][C9108][C9145][C9113]。
C　T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/accept_port.py 3f1f28d219a45594861a7b08e737489ba54a5a1c41eb637fa0b06c41bac71bf5 [C9114]。同代消费九项。沿 B 正例，原 project 接独立两维保证，未明项目不靠样本补值。手造扣前可用 307200 字节和 52 节点，扣同代未体现的 12288 字节和 5 节点后应为 294912 与 47。内存原承诺与实占分列，CPU 和任务槽按原净额。单改独立额度为空、时钟到期、样本末时、额度代、额度未知、承诺缺失、重复承诺或放置均拒。另核无可选项时原样返回空且不二次调用 [C9114][C9121][C6443][C9130][C9131][C9132][C9133][C9142][C8606][C9107][C9108]。
只在内存中使用手算输入、确切合并接收器与原资源投影。调用点由替身记录，调度器只看具名接口和源码，不导入、不运行。逐条记录观察与预期，三组共二十项。文证过门前不执行，原合成与原站端读数不复用作新测 [C9114][C7108][C7111][C9140][C9141][C9100]。

## 2　前提与扫描 [C7012]
派单和回执、合并候选、原资源和调度映射为前提。原安装、旧测量仅属背景。第零步、原据整理、合成与文证程序属工具。本次交班附本会话的原始命令扫描与逐件底单，新增输出均留本机 records 目录 [C9100][C9103][C9105][C9112][C9114]。

SUPERSEDED-OK P12_OWNER_BRIDGES_29P.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9100]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7014]。
SUPERSEDED-OK HANDOFF_118_LINK_29OP.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9050]。
SUPERSEDED-OK CLAIMS_HANDOFF_118_LINK_29OP.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9051]。
SUPERSEDED-OK CLAIMS_P12_OWNER_BRIDGES_29P.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9101]。
SUPERSEDED-OK basis_port.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9105]。
SUPERSEDED-OK basis_consume.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9112]。
SUPERSEDED-OK ports_29p01.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7112]。
SUPERSEDED-OK ports_29p01.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7113]。
SUPERSEDED-OK PRIMARY_CONTACT_29P.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7057]。
SUPERSEDED-OK CLAIMS_PRIMARY_CONTACT_29P.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7058]。
SUPERSEDED-OK P06_CURRENT_BASE_AND_P12_MEASURE_29O.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7020]。
SUPERSEDED-OK CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7038]。
SUPERSEDED-OK PRIMARY_HANDOFF_BOUNDARIES_29O.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7025]。
SUPERSEDED-OK CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7043]。
SUPERSEDED-OK P12_BUDGET_29N.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7096]。
SUPERSEDED-OK CLAIMS_P12_BUDGET_29N.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7097]。
SUPERSEDED-OK first.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7108]。
SUPERSEDED-OK HANDOFF_P12Q_29O01.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8785]。
SUPERSEDED-OK CLAIMS_HANDOFF_P12Q_29O01.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8786]。
SUPERSEDED-OK PLAN.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7105]。
SUPERSEDED-OK combined_29p.sh 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7106]。
SUPERSEDED-OK receive.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7107]。
SUPERSEDED-OK SHIFT_O.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9107]。
SUPERSEDED-OK desk_o.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9108]。
SUPERSEDED-OK resource_o.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C6443]。
SUPERSEDED-OK capacity_29o.sh 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C6366]。
SUPERSEDED-OK P12_HOME_EFFECTIVE_29O.sh 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9106]。
SUPERSEDED-OK P12_HOME_OBSERVE_29O_r2.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9109]。
SUPERSEDED-OK CLAIMS_P12_HOME_OBSERVE_29O_r2.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9110]。
SUPERSEDED-OK build.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7109]。
SUPERSEDED-OK build.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7110]。
SUPERSEDED-OK fd_effective.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C8606]。
SUPERSEDED-OK test.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7111]。

```claims
C9100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_OWNER_BRIDGES_29P.md | 15d6a2cce79f856bc4a62ce01a7e1d46edc5a45141c2f851db9a09cce0cd4fa6
C9120 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_OWNER_BRIDGES_29P.md | 8 | contains "合并取样候选"
C9121 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_OWNER_BRIDGES_29P.md | 8 | contains "未知不填无限"
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C9148 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_OWNER_BRIDGES_29P.md | 5 | contains "ports 子目录"
C9050 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\HANDOFF_118_LINK_29OP.md | 73c10b5936ffacda3fa165a84355b9d677352d37a3f6c744f715b9f7bb043608
C9051 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\CLAIMS_HANDOFF_118_LINK_29OP.txt | cc63cf8262ea5ffb9b7000aebb5b15d347ba01f69df7e1981c9237950c643614
C9101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_OWNER_BRIDGES_29P.txt | b6692fb2bcdb4d82bfa92328d0d2fe6741cac17a51800018a7cb9af2f9d18d38
C9102 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\zero_bridge.py | 8b12dcf9fc2dac6a8ef85e7a87c246b2b01942b84f92dff061b46a8daf059715
C9103 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\records\zero_bridge.txt | dbaf9084090e7f4089b0bf22db52352039dda73ba49d287cf0729adfea72465a
C9104 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\basis_port.py | e7fa06e4dd17a81c2b1ebb0aae4d2d0d6c0d29e63cc240c65d4d292aa2bb5fa8
C9105 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\records\basis_port.txt | 5f886ea431fc529fbad958b67652f2dd0f95c2bc5add7954b03696cea6f9b01c
C9111 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\basis_consume.py | 9592ea593155941d88447ab0a7b9a51cd4fe1a1edc5dfd2f6408fb0dc477ada4
C9112 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\records\basis_consume.txt | e8c72a9fafa6dcf77b598832ec618bb6249c06f0a44efc9ffb0059783937550f
C7112 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\ports_29p01.py | a6b7cc340a115a0b5ed8b4fe85a31b00bf83c124fe8c5f2a3ecdd90248430ae0
C7113 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\ports_29p01.txt | 17dd95b0f34a1d614580e2c0d18ff52b55210274e2d91226bf3748793cae352d
C7057 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_CONTACT_29P.md | dda09333b57c1af86d934317f0d4e930d5737d432f5acce12ef778d0e31c4cd7
C7058 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_CONTACT_29P.txt | 1820c8d0fe00e5294b06ea175ffa328175cd789737fb441bf3e768315898789a
C7020 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CURRENT_BASE_AND_P12_MEASURE_29O.md | 6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec
C7038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt | 0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318
C7025 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_HANDOFF_BOUNDARIES_29O.md | 5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23
C7043 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt | 8877e07076a1b2d4009fcf7bc14c0d3e196d7bb5b2266caca12269437f260054
C7096 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945
C7097 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_BUDGET_29N.txt | f0edb78049d8f814f3232a89759ac1cbbef25aff7ce50bf19d85ddb6622bd3c7
C7108 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 1b265ab78f7e3b4a04aa79bac8a00155b6e5c7008d19de9069e9b75fab69621b
C9126 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 18 | contains "2 accepted, 10 rejected"
C8785 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\HANDOFF_P12Q_29O01.md | 3587955f138624d863b50fcbf27228cd284ec851f7019987a3f2f2d339cce50d
C8786 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\CLAIMS_HANDOFF_P12Q_29O01.txt | 64227012259d2f4ccec5764ec1c6913d80a4359b32fdb9512a0351bfca0c8ac2
C9113 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\join_29p.py | d3cd4025512e57a643bc8b80f5df310d0d505dc7df9fca28bf9bec354dbe943d
C7105 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\PLAN.txt | 9d7b5ea54164b28f795522b803eed8da589190e61a06b3ab55a3863f23c49312
C7106 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 8eb58dcaf910e6542f8619d8f5ef366b7441be9d5b88f9babc9edec84ee9d104
C7107 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 339fb3b511efa7a39dfdac96ae2519d95512e3c3ebdc201b853df7512317c14c
C9122 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\PLAN.txt | 9 | contains "Authenticate the stdout and the inner canonical projection separately"
C9123 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\PLAN.txt | 9 | contains "desk_o.choose"
C9125 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 45 | contains "projection_sha256=sha(raw)"
C9146 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 14 | contains "Do not call resource.receive"
C9107 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\SHIFT_O.txt | 5a663f6a12f884791dcd396e129b98a15e943145af2d83b00070f55098280953
C9127 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\SHIFT_O.txt | 12 | contains "needs its own reviewed mapping"
C9108 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\desk_o.py | 89097db33764166efb9648ac8e0fbd0890200ff98859b2247aaea7a6bc4dd926
C9128 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\desk_o.py | 34 | contains "resource.project(U.b,frame,control,now_ns)"
C6443 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\resource_o.py | 14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40
C9129 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\resource_o.py | 76 | contains "==sha(raw)"
C9114 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\accept_port.py | 3f1f28d219a45594861a7b08e737489ba54a5a1c41eb637fa0b06c41bac71bf5
C6366 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\capacity_29o.sh | fca4b4cbc9bbb9cfe54214fb7a9622b45c7c819ae0666e5a83c18c38220782a8
C9106 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\P12_HOME_EFFECTIVE_29O.sh | 064507542809db0db5c9b89d55912ac5a472ba89db2737b21d1b3e6adf6e5ec8
C9109 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_HOME_OBSERVE_29O_r2.md | d42b53513caa7602a91826dd30401ead197223c3eade8a2f8c42d443c9d22c40
C9110 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_HOME_OBSERVE_29O_r2.txt | fde05f2708b21c52ae44c80dfa331c7c7ffcb95fa3ab5d6308d3548279eec723
C9144 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_HOME_OBSERVE_29O_r2.md | 5 | contains "项目只取启用状态"
C9134 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 167 | contains "fd=io.open(HOME"
C9138 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 195 | contains "kind==2:return"
C9139 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 196 | contains "st.st_gid!=io.getegid()"
C7109 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\build.py | 15d6800e78fbeafe3c4b032ee777310f5de84deeff8a619415e294bd715eb6b4
C7110 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\build.txt | 90917726692aeaddef07fcf40d9b2facc6a8cfa0660127e196940f89f657eb67
C9124 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 25 | contains "raw=wire(d["
C9145 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\desk_o.py | 52 | contains "offer.generation,offer.placement"
C9130 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\resource_o.py | 81 | contains "<=now_ns<c["
C9131 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\resource_o.py | 109 | contains "scratch-=disk_delta"
C9132 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\desk_o.py | 64 | contains "min(s.quota,s.free_bytes)==env.scratch"
C9133 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\SHIFT_O.txt | 52 | contains "Never list the same peer"
C9142 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 6 | contains "不拿工作进程高水位"
C8606 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\fd_effective.py | e5567608c119ead13c3cf6eee6cd12f108ab92d9271264b3f92e2493299845d7
C7111 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\test.py | 5f0fba71a87241dd44b96b04b8b3d3026ee3b93abdc222ec8e87616ef3fb6274
C9140 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\build.py | 84 | contains "desk_o.py"
C9141 | line | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\build.txt | 31 | contains "DERIVED"
```
