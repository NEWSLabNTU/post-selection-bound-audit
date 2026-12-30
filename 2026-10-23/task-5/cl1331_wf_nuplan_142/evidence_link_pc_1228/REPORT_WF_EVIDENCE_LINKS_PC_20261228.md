# Wayformer nuPlan 142 受托服务适配与开发 B4 接点 [C101][C102]

Tier 1 - 本机新接口和独立读进程已用自造对象验证。真实安装、原始授权和开发汇总均须由相应原保管端举证 [C103][C123][C127][C128]。
Action: none
台北 2026-12-28 01:30。**补充分析，非登记终点。** 服务接口可交原父程序维护人，开发接口只交字段身份。两项独立。新到第 5 项原答仅准查已有开发汇总，存量归约选择器保持关闭。未请求或消耗任何正式次数 [C101][C119][C124][C128][C139][C140][C141][N01]。

## 0　第 0 步和验收计划 [C101][C102][C114]

先核派发和相邻回执原字节，填时后摘要相同，末行通过。另从原单核本岗可预证性质的 16 件，含原父端、其回执、并行规则、软件清单及原计划。原单证据 3027 无法预证为纯行政，未打开也未取摘要。其他岗材料未用。可核范围内未见原件与第 4 节理由矛盾。没有凭现场安装、原件权限或作者身份作推定 [C101][C102][C103][C104][C115][C116][C134][C135][C136]。

先列 S 和 D 两个验收项，各以同目录计划固定脚本、摘要、预期出处及逐项变更的反例。先核来源，再分别验开发身份和主机接点。各脚本首跑退出 0，运行前后使用同一版本。旧父端与旧故障例只引用，未重跑旧九例。仅新增五件程序的差异见 interfaces.diff，映射及行政请求另列 [C103][C104][C114][C115][C116][C117][C119][C120][C121][C122][C123][C124][C125][C126][C127][C128][C131]。

## 1　原父端可接的位置与还缺的提供者 [C108][C119][C123]

1. **证据上限。** 原清单 29 件和补修三件及原父端共 33 件纯代码均核摘要和语法，符号见 symbols.json。实际选用原清单 19 件、补修三件和父端共 23 件，路径和摘要见 VERSIONS.json。roundtrip_r3.py 第 33–51 行给出 Host 构造、传入 p7_module 及 push 的形参，末段 commit 只返回编码摘要。integrate.py 也是演练。post.py 第 23、31、77、87 行和 after_host22.py 第 8–9 行定位原捕获、主件结束及提交边界。尚不能确认生产调用点、真实独占锁或独立核回服务在原端的实现和安装版本 [C103][C105][C108][C110][C111][C112][C113][C115][C116][C117][C118]。

2. **原端调用。** 由受信装载者给 consume 提供 lib、scope、packs、day、版本清单、实见身份、site 和唯一 emit。site.enter 返回独立授权及有效期检查和释放接口。identify 逐颗按 20261006、20261007、20261008 的原包核系统与原账身份、原序和对应窗口，再核域、批、代、包、键、同一日表字节、软件版本和各外部服务版本。原授权预期与装载者的实见身份须独立取得。真实原授权和历史身份只能留原域 [C108][C117][C119][C128]。

3. **先装后用。** 原构造前建 Capture 并作为 p7_module 注入。首窗前核空游标。唯一生产者在同一进程向 push 交原流，逐行保留原对象引用，每行三颗指标，同代移交再逐一核引用与只读标志。父端只取一次，服务调用前核有效性，退出无论成功失败均清本接点借用并调用释放。原保管者仍须保证无可写别名、真实租期与底层回收。不能事后重放补装 [C108][C110][C112][C119][C121][C123]。

4. **原提交只做一次。** 主件沿原提交回调进入 put_once，先占用本次尝试。独立 lookup 只接原授权绑定和用途，读端独立定位对象，回原身份、用途、引用、摘要及原字节。适配器复算摘要，父端再比原提交引用和逐字节相等，主件确认后才到其余用途。异常不得再提交。跨进程重启的原号持久排他、未知状态裁定和双端认证仍归原保管端 [C108][C113][C119][C123][C128]。

5. **实测边界。** 仅借用 sample.py 构造前段生成十个自造窗。新夹具使用原父端和原捕获，同一主件标识在两分支沿用。primary、prior、forced、bilateral 各排他写一次并由各自独立 Python 进程读一次。子进程只收到固定用途名，自读预置目录表，自算位置和体摘要，四次均实退 0 且错误流为空。错版本、错 07、迟装、交接失效和替换缓冲五例均在主件前拒绝。另以独立小件模拟写毕失去确认，再次调用在内存被拒，磁盘仍只写一次。未模拟独立系统账号、断电或真实存储 [C109][C119][C120][C121][C122][C123]。

## 2　开发 B4 定义与权限分离 [C106][C107][C124]

原计划第 43、45、55–57、70、104、308 行与 FOUR_ROLES 第 24 行给出判断范围。目标是在保留原首选身份的合法替换菜单内取最优，保留不操作选项、共同支持、结构零、指标和原权重。原赢家恰好不切换时的贡献份额不能替代这一量。检索上述 33 件的列词未找到可据以确认的专用实现，未据此推断原表缺列。未查原表及其表头 [C103][C106][C107][C115][C116][C118]。

b4_link.bind 分别接同一三颗各自的独立 Order、实见 Source 和已认证消费者，只交匹配的选择器。既有列要求上界、支持、权重及带状态。另一接点只描述获准存量归约所需的原语义，不能自动回退或由列许可代开。纯文本身份正例共六次，另十六个错版、错颗、错域、用途、许可、线路、消费者和字段反例均按计划止步。没有真实列名、值、生产者版本或授权可由这些替身给出。后到原答已把本次可做范围限定为已有汇总，另案仅报两项的既有证据和未证处 [C124][C125][C126][C127][C139][C140][C141]。

## 3　增量预算和下一步 [C103][C123][C128]

本机父进程从安装前起追踪的 Python 分配峰值为 8,475,867 字节。四次子进程单次记录的最高值为 27,006 字节。两者都不含完整进程常驻量。四份自造体分别 1076、1072、1074、1080 字节，目录表 2764 字节，合计 7066 字节。假设分配单位 4096 字节，逐件向上取整共 20480 字节，未测物理分配。失去确认反例另有 7 字节，不能外推为正式规模 [C120][C121][C123]。

原父端估计三颗数组 22,242,874,620 字节和额外汇集上限 3,582,349,200 字节，已共享部分不重复记。按每窗两份共享数组、每颗三份预测与一份指标，held、before、now 三套引用在 64 位环境约为每窗 336 字节指针载荷，另计容器和过渡分配。正式预算还须计同时存在的主编码与最大回读体、编解码临时量、服务和并发增量。逐件按本卷分配单位取整，再加原有管理件、临时文件和峰值 inode，原有主件与先前分支已计时仅加两个新分支及净新增管理件。按同一批接入前、编码和回读中、释放后分别测进程峰与文件分配，取得原上限和当时余量后才能判定。未现场量测或预约 [C103][C108][C119][C121][C123][N01]。

REQUESTS.json 是两个独立行政请求草稿。S 请原保管端按既有清单给出 Host、P7、编码、预测服务、原保留与均值服务、写端、独立读端、锁和前序凭据的历史绑定与权限。D 只供开发原持有人核身份，依新批复仅限现成汇总。旧草稿所列存量线路不适用。每项拟前台最多一次，单线程、零卡、120 秒、256 MiB 工作集、最多 16 MiB 行政材料及 4096 字节状态，目标新增文件为零。回原编号、始末、真实退出、状态与首个缺项，未确认不重试。实发次数为零，不为历史参照补造摘要 [C116][C128][C129][C130][C139][C141][N01]。

## 4　前提文件和命令扫描 [C129][C130][C136]

按目录原样附 records/source.txt、records/b4.txt、records/service.txt、records/scan.txt。前提、背景、工具和逐件用途见扫描后半段。工作根下脚本用本机 Python 的隔离、禁字节码和 UTF8 参数顺次运行 inspect_sources.py、check_b4.py、prove_service.py、finish.py 各一次。读进程由 prove_service.py 第 103 行指定解释器调用 toy_read.py。没有现场命令、SSH、传输或实件访问。外部待证件见第 1–3 节，未为此扩列任何目录 [C114][C115][C116][C120][C121][C123][C125][C127][C128][C129][C130]。

本会话记录第 18820–19091 行快照内 31 个工具调用，命令头和七件新脚本所列破坏性调用未命中。人工补核为助手定义和读取、新建本目录候选、等候前次本机只读命令退出。动态执行限已绑定源码、本机样本构造前段及接点。扫描未覆盖解释器与依赖内部。快照后本件只读点名说明、核摘要、组稿和调用原文档工具。新单另列。研究规范按第 07 版，文档工具按原设计核绑定和同源 [C129][C130][C132][C133][C136][C137][C138][N01]。

SUPERSEDED-OK after_host22.py 原清单指定的主件完成与提交边界 [C105][C113]。
SUPERSEDED-OK post.py 原清单绑定的 Capture 和 push 接口 [C105][C112]。
SUPERSEDED-OK roundtrip_r3.py 原清单指定的构造形参证据，仅用作接口原据 [C105][C110]。
SUPERSEDED-OK integrate.py 原清单中的另一份演练，仅核来源边界 [C105][C111]。

```claims
C101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\BUILD_EXISTING_EVIDENCE_LINKS_PC_20261228.md | 71a439fd4bed85a77d4841698cd7910e713f797a294a9c2c43ddb247041142b4
C102 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_BUILD_EXISTING_EVIDENCE_LINKS_PC_20261228.txt | 786e1c44490fe71e298521f1540691671c1c9fe8fcc484b1c661911e43ab2032
C103 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\REPORT_WF_PARENT_PC_20261228.md | 9ec598bc33369953dca7e44c250b29b06a5a0c4b3be149fd63d782e0a51a5544
C104 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\CLAIMS_REPORT_WF_PARENT_PC_20261228.txt | 277109fb9aaa86e30040bdf4ff69e3fa4ea89c8875ffae0dc6b2d51f190e8cea
C105 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\pins.tsv | 17790a126b6b19c1130f5c9a1063cf40268b504858b10f87f9b1d06829355019
C106 | sha | T5\cl_mainline_coord_resume_20261226\takeover\FOUR_ROLES_20261226_2030.md | 5b9ba0f91ea9ee891d52cb8e6b730a9d8fbcf0e9332acff142e4dc23bd15ce4b
C107 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C108 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\parent.py | 0b368a6210c57a495f39d008d0371b388ddfc8a05cebaddaa98c13cadb61bbdd
C109 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\sample.py | 988e1e4f21558b590ca29d49a65b7328121e42dc5a90a26d899e317cfcb01a41
C110 | sha | T5\cl1330_keyan10\wf\approval22\supplement_pc01\roundtrip_r3.py | 08a2719f05dd2ac7867adcd3517a78f3878faff71e1bec94c32ceb656f46d848
C111 | sha | T5\cl1330_keyan10\wf\approval22\calibration_pc01\integrate.py | 278ae6bf823dbf764504b292cdec2f14d543c7aebcaa96cae1781959f48d063c
C112 | sha | T5\cl1330_keyan10\wf\approval22\supplement_pc01\post.py | be57e17ac04a14159acb7268e653cbe0b0663753a2eb3ddb0bde07fcc717d9d7
C113 | sha | T5\cl1330_keyan10\wf\approval22\addenda\after_host22.py | 93a594dfb6490ac82a44be362474c541eaf8b3059a9287d4221636ed7d1f472d
C114 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\SCOPE.md | cd720db7f15e6d03876820608a7eeebcc479de4f2a6af53a0c631f335900f72b
C115 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\inspect_sources.py | d57120b165503d8d227aa418da48e3b1f9efe9a3f3bb9b0c73ae661be02211e2
C116 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\records\source.txt | 532d4458f127e8e250b2c45a0122bdce88f4b798a9da87763dd5348563e3a576
C117 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\VERSIONS.json | 4bd34c2bff0507e7db8269e95d2fd37143c29796345fc0769465a900887969b8
C118 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\symbols.json | fd0176a55f88b441ad6499c4d25ebb325f1ff87521c16be32922fd460b6a0a26
C119 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\service_link.py | 054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b
C120 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\toy_read.py | d88b33a1597c37c611050128cb2ba8b10c52b624ebb453e79ed12c7c0a5c6736
C121 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\prove_service.py | 422e5c2ca168cebd6a65f0984dad3300e37c05389dafe79126d17d90476d0246
C122 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\PLAN_SERVICE.md | ec7df5298ed7b04da61dcfd6e4085064a2d7db4efd9db4da6ac29e41b394b1ad
C123 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\records\service.txt | ce828e11af11548de07178f26dfe2c57b047fb6970171b6c50ec8145606a4be6
C124 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\b4_link.py | 6d19f7fa5f8cfe638cf7fd4f49b9eedb348991c70c97e07765378c0fd7d922a3
C125 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\check_b4.py | b430672ca7eb48384e2cd490271457eefe64c6c4841e2a65bd56619bfd6fcfa1
C126 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\PLAN_B4.md | bd0da4a243416ebb1372e9779e604d7a60aaf25f202bb0e1ab72b9353b6add5f
C127 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\records\b4.txt | 70138529361b2c0619ee2575e36d19973d33de705cf164fd3fad1806f681e89d
C128 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\REQUESTS.json | 4ae4701eb877e493c89fd344908e1849752d4248bb20abbbacf742ca2b7a14b7
C129 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\finish.py | dae33f39a3e949674ee73e1d0c74c9199c3021097eb8821f2ea78afccbbd4f0f
C130 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\records\scan.txt | 3dca4d47b2c7bc7d663a63c4a47e97d15427decf2d2dc21192d2615774f16fc7
C131 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\interfaces.diff | d87605c5c14c14d4854fb7476fc627601c33b78d0ae11fedfa0f8cba242400a9
C132 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C133 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C134 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_PARALLEL_20261228.md | ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d
C135 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt | 643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3
C136 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C137 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C138 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
C139 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OLD_FOUR_ONCE_AND_WAYFORMER_SUMMARY_20261228.md | 31ebce6867bc4f73ef89571a3591c3727e8ed34294de83bbb947fb6f3b436dfd
C140 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_OLD_FOUR_ONCE_AND_WAYFORMER_SUMMARY_20261228.txt | 1fc6862dd1b6852c0cb9561023542144d5ceb00f218df8aa804e5e5f9c9cb5c4
C141 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_devhq28.json | 27720475f9cb23b59ac567240a274667db236a368c236dcfed8c95be8b09215e
N01 | nocode | 本机接入候选和预算建议，实际服务权限与版本未证，交统筹和对应原保管端。
```
