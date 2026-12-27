# Wayformer nuPlan 上游校准出错时的抽号交接

Tier 2 - 校准失败后若遗留抽号，下一有池窗会误报错位，独立结果也可能丢失。修订仅在本机新目录生效，原件保留 [C03][C16][C110][C117]。
Action: none
台北 2026-12-26 20:55。**补充分析，非登记终点。** 两项专项合成首跑退出 0。故障颗的校准及其依赖保留缺失，其他两颗和独立分支保留结果。仅交本机候选 [C16][C41][C110][C118][C119][C120][N01]。

## 0　第 0 步与验收计划 [C110][C111][C118]

派发、旁证、填时后的正文摘要及末行 PASS 相符。派发的 35 条文件摘要与原清单的 29 项分开核对，含交叠项。旧验收和原派发两对回执也相符。统筹复核与旧手例一致。旧版先记抽号，在校准错误后跳过回调，整批返回后才处理依赖，确有下一窗受阻的路径。旧例只对新增项注错。这是原代码风险，未见与本次派发理由相反的原证，未据此认定现场发生故障 [C03][C04][C05][C06][C80][C81][C84][C85][C86][C90][C91][C92][C93][C110][C111][C112][C113]。

先定 ACCEPTANCE_FAULT.md 两行性质，每行含脚本摘要、原据、正例与单字段反例。先报计划和脚本摘要，再运行一次 fault_case.py。首轮原输出在 records/fault_first.txt，共 89 行。正常和故障两个独立自造批次各用三颗、每颗 62 窗。原手例仅取构造、装载等定义，未调旧验收或旧命令入口。原清单中其余纯计算依赖按摘要载入。两批主件结束、私存确认、外部认证、预判和留存服务均为内存替身 [C84][C91][C92][C93][C110][C118][C119][C120][C122]。

## 1　当窗释放和依赖范围 [C16][C17][C110]

三份修订副本只在本目录成组使用。three_join.py 在旧校准算术失败时保留原错误类名与位置，通知 join_pc.py 核同颗、同行、同一抽号数组及顺序，释放挂起引用，清掉该颗不完整的强制贡献。该颗后续原始抽号照常产生，失效校准停止登记。每颗的失效标记与旧返回核对。final_join.py 仅给受影响的强制项及三颗合并标缺。修订差异见 repair.diff，对照旧三件。抽号生成、金额算式、支持和容差不变 [C16][C17][C35][C36][C86][C89][C90][C114][C115][C116][C117]。

原输出第 24–45 行。正常首窗强制量为负 125 毫米，含不动为 0。逐颗和三颗合并的强制金额均核回原手例。两批各 180 组、每组 20 抽，原抽号字节摘要均与旧记录相同。正常交接逐组闭合 [C91][C92][C93][C114][C116][C118][C119][C120]。

第 46–71 行。06 首个有池窗已挂入原抽号，校准尚未交出时注入 SyntheticCalibrationError。当窗即释放，随后同颗还有 59 个有池窗，均未见旧引用。三颗登记组数依次为 1、60、60，核销含故障当窗，未补抽。06 原错误元组位置为 _calibrated，62 个校准值均缺，原因码 6，有效数 0，原标量保管替身收到 62 个失败原因。06 原比值与三颗比值分别保留运算失败和缺颗原因，强制项对应两处记 unavailable，未补零 [C35][C84][C114][C115][C116][C119][C120]。

第 72–80 行。正常和故障两批的主件、原生单换和六路菜单、两菜单保管输入、另两颗校准和强制项、原照搬、双向拆分的摘要分别相同。双向拆分覆盖三个原配对与合并两项。故意留下旧引用以及单独抹去双向拆分均被检测器发现。旧返回只核本批进入末两项汇总前后，故障批本身保留校准错误 [C16][C35][C87][C88][C119][C120]。

## 2　身份、权限及一次性 [C17][C110]

第 26–29、51–56、81–89 行。两批均先确认再交接，失败批结束只留已用标志，二次进入拒绝。故障当窗和下一颗仍有义务的交接分别只换一个抽号，均拒绝。单改故障后仍需交付的独立赢家行键也被拒。观察器与异常锁的局部反例中，权限、身份异常分别上抛并保留原类型，确认失败拒绝。未将异常当作算术缺失放行 [C35][C90][C114][C116][C118][C119][C120]。

本次没有重跑原三项验收，没有重开任何研究输入。这里只验证指定首窗错和所列反例，未覆盖一切异常类型或故障时点。未检验真实权限、真实持久化、全规模或现场运行。本机候选不提供这些权限 [C16][C17][C41][C110][C118][C119][C120][N01]。

## 3　前提文件与命令扫描 [C112][C113][C121][C122]

本节附原样底单 records/scan_fault.txt，配合 records/sources.txt 与 pins.tsv。逐件标明前提对应节、背景及工具。第 0 节据派发、旁证和旧回执，第 1、2 节据原规则、原计算来源、三件差异、先定计划与本次原输出。research-core 和 research-analysis 沿版本表。未发现本单应交而缺的本机专项件 [C16][C17][C27][C84][C110][C111][C112][C113][C117][C118][C119][C120][C121][C122]。

扫描取本 Codex 会话第 17369–17604 行的 31 次工具调用，所列危险命令头命中 0。对新目录六份程序的语法树扫描未见所列危险调用。按原输出补充说明，命令头提取也会列出只读检索表达式中的词。动态加载限摘要绑定的本机纯计算模块和手例定义，新增输出均在本目录。无服务器命令或 SSH 回执。未递归审计解释器和依赖包内部。截点后仅为只读核阅、组稿、本机 v6 工具及回执、回交统筹 [C27][C84][C112][C119][C121][C122][N01]。

```claims
C03 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\REPORT_WF_NUPLAN_JOIN_PC_20261226.md | 5bd453e1b6c9724bb9f1d9e5469d5109b5460a857b7fa88dca7bfb87898709a0
C04 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\CLAIMS_REPORT_WF_NUPLAN_JOIN_PC_20261226.txt | b108732d822efec619f6af72f8372933714bcde1a9456e2c669eaf560c5206f8
C05 | sha | T5\cl_mainline_coord_resume_20261226\takeover\audit_wf_join_pc26.py | 6db87b2522f3ca06f7491baf99fda54424e9a09da904e6acb7a66b176a0c4b95
C06 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_wf_join_pc26.txt | e50824dfe8dac8e7603553e3282a101341a11b110f52a8b19e233d998f0ac6c9
C16 | sha | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_FINAL_ADDENDUM_v1.md | 873548c3064853986f7ad090ef6ecaa755053e2717e31693e1f36aff376e002a
C17 | sha | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_CALIBRATION_COSINE_v1.md | e4a3204dc89338b5938cb5f4253dca81e7bcecba11626a1486dcdaeec301cf10
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C35 | sha | T5\cl1330_keyan10\wf\approval22\calibration_pc01\flow.py | d7365fccccea4d741cf5b2819d4c31854a0ab9ca359eae989fc3ec3028e00cee
C36 | sha | T5\cl1328_wf_origin\nuplan_donor_pc22\calibration_v1\three.py | 5ad9d9af9ff384f097a257e21afab06aa9a6d317e5a19a1aef0fa5d749316dc2
C41 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C80 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_WF_NUPLAN_JOIN_PC_20261226.md | 583690c9b2fdc02d4b3b46cabec27392f5b57c155ae33a593d2c243cc6364b89
C81 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_WF_NUPLAN_JOIN_PC_20261226.txt | 703aaf10f514bd0d3409e56a2b6d10023b4fe25d09f5f5265019422915c09ae9
C84 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\pins.tsv | 17790a126b6b19c1130f5c9a1063cf40268b504858b10f87f9b1d06829355019
C85 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\changes.diff | 3eec38e4f3a185e34a7bb28229f89a4c24b924a376fbfbe3d5604b05ba6ec390
C86 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\three_join.py | 4b69b0cfbbcc6bb1247853e83fbe1ff589d9f7ecc30571c47cb06bc8817741f0
C87 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\transfer_join.py | de9f4c3278981875c0f1bbf4c9e9a6c180014198badce0d060a35732dd91860d
C88 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\cosine_join.py | bd8a1b67344e7ac1233dec681a98d821d783ffc0b36d46ad42ca5a8f7d0ff707
C89 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\final_join.py | e2f2310e9eda70d1fed791adba352b3d8a554ad7d7b7ff2ad62ea2454f6cc18f
C90 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\join_pc.py | a44187c54d678792514b9aa8e7c8dc1feba4e94e70b849764474b0e0c04d8554
C91 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\ACCEPTANCE.md | a814f9cb0d3b9070b36061eac867184e45aa11e545aa5b61edfb12e40aa9c057
C92 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\synthetic_join.py | 64ab709c68b3cb16c8658136149299813bfbe2008c8a006c9b6771f01bd1bd21
C93 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\records\synthetic.txt | ae9c672decbe376753c8dee54b6f743001add2a1378766493efc5ef0f95ee219
C110 | sha | T5\cl_mainline_coord_resume_20261226\takeover\WF_JOIN_PC_ACCEPT_AND_REPAIR_20261226_r2.md | 84fa08d62bbd5129d100ff14c627c67cf69ed7ae63c4df6287a1dcd91915538d
C111 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_WF_JOIN_PC_ACCEPT_AND_REPAIR_20261226_r2.txt | 01361794c4091fdc98049e99c3a4096ea48911ad608a8903a382f9bdcf1a93a8
C112 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\prepare_fault.py | 3193b957aba4b975ec0f5dc8b07913098991b9b001cdaba3d00af49977789b21
C113 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\records\sources.txt | ab21167f248d8598d1addd80dce562618a40ec3084af1c929f71803c541fb909
C114 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\three_join.py | 089b33085ed84eb9187c08123c4d50d6f55fb2b828b1b3539a3c1599d549dbea
C115 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\final_join.py | f31412bae9f29530de54e846519559d107ea9637afdbb7de1535f0edb012083e
C116 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\join_pc.py | 3b8c06247ea918a4b2a39b55e54b4b22c2739f0912bd53708180c83e2c805f38
C117 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\repair.diff | bac221e0fa5611b7fc3d5ab756ad73a6a062c0c10f5e8f32fddd1556f4f5df2d
C118 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\ACCEPTANCE_FAULT.md | a2fce9dcedfff5e45687f1a2de1bdd9d81ef51a09d71c62b122ceeec4f826302
C119 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\fault_case.py | d07331fbf5edfd9ec11cc32f09e4910e3c1892efefc76861f0ac42a3fcca3698
C120 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\records\fault_first.txt | dff7bf358281a8edca3340608722c0027f30ecc9e05e65b5e142244f42203848
C121 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\scan_fault.py | f207a2525d5738e7110bcc1b6efa16f3e0f09c62d17e444da7ff1486f0ebe258
C122 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\records\scan_fault.txt | 023d664b2bce2743aba2a54335412f00dc932d9b117da417224626df56f129b9
N01 | nocode | 本机执行范围和证据边界，送统筹复核。无实读或部署授权。
```
