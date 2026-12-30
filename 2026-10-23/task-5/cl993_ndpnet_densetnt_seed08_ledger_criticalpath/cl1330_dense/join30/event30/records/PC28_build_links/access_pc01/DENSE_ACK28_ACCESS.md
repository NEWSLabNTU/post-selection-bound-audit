# DenseTNT 历史接收确认的原岗条件清单 [C4501][C4502]
Tier 1 - 本地静态核对及交接条件 [C1800][C4501]
Action: none

本件留在原保管域，按既有第 07 版和核对纪律 v4 承接，不签放行，不触发请求，不核销 [C13][C27][C1800][C4501][C4502]。
原授权限未核部分一次，沿原事务和原确认承诺，不把早前交付或摘要当作当前记录，保留先前拒收与原差异 [C3079][C3088][C3089][C3191][C3279][C3280][C3284]。
原候选由既有构造规则生成，本件直接核已审 4982 字节，不再渲染，不重跑替身 [C3231][C3246][C3263][C3284][C4501]。

## 逐件执行界面
原请求首行帮助检查，固定解释器禁写字节码，禁卡禁核心转储，核主机、账户和 UID，固定分量逐级不随链接打开，核目录与文件身份及前后稳定，未获目录列名权限 [C3155][C3263]。
按 20261006、20261007、20261008 依序各核一件 ack-sent，原目录权限 0700，文件权限 0600，普通文件单链接且长度在 1 至 2048 字节，核原规范字节、种子、步骤、正文摘要及计划与回执和接收的既定组合承诺 [C3155][C3263]。
无账本、逐窗、评估、混存、封存、标签或重算权限，不旁读其他记录，不传回内容、指纹、路径或异常文本 [C3088][C3155][C4501]。
包装器在 PC 核固定参数和命令限制，按子目录计数取新号，保存本次请求及标准输出、标准错误、元数据，向索引追加一行，原日志域与新号须由原岗独享 [C1925][C3234][C4501]。
两条守卫常量只参与字符串比对，访问表标识源码字面值，不授权对对应位置作文件操作 [C1925]。
once28.py 在摘要核符和独立交接后才调用原口，前台等待真实返回并把本号三件交给验收器 [C3233][C3234][C3232]。
port28.py 核受控文件与目录，五个标记任一已在即停，独占落耗次标记后再核请求和包装器，保留本地返回、两路输出与可判定状态 [C3234]。
receipt28.py 在内存核本地返回、本号、原主机、三项摘要、时序、错误流、逐字转录及状态顺序，不向外部读取 [C3232]。
本地返回 0 不代站端成功，原站端 0 且全符合才接受，70 为未通过，首错停止，后项按未核保留，全局身份或关闭异常按原程序保守拒收，其他异常、超时或不明均停锁 [C3155][C3232][C3233][C3234][C4501]。

## 独立交接
通信恢复后统筹须独立交本次单号、范围、原承诺、精确请求及四件程序绑定、原保管人、指定站、排他短时段与本次实发指令及其可验回执，保持前台原口超时 160 秒 [C1925][C3088][C3233][C3234][C4501]。
原岗须从独立原件核实际签发、时窗有效、无撤回、未用、无同号或共享编号在途及原日志域独享，核五件原字节后才可装入，任何一项不明均停 [C1800][C1925][C3233][C3234][C4501]。
release_lookup(tag, scope, order, request_sha) 应独立核 DENSE241_ACK28_01、DenseTNT-CL1330-T1-a01、原单 C3088 全摘要与 C3263 全摘要，返回经独立验真的当次实发令全摘要，须与原岗事先核定并带入 Original 的 signature 全长吻合 [C3088][C3233][C3234][C3263][C4501]。
不得把参数原样回送，不以既有工程审定、候选或本清单充当本次实发令，程序内部比较无法替代外部真伪及有效性判断 [C3233][C3234][C4501]。
全部满足后使用原岗 Original、原 receipt28 和 once28.after_release 一次，禁止单调内层、重发或替换入口，外回分颗状态及未核项 [C1925][C3232][C3233][C3234][C4501]。
下表新号占位表示原包装器刚分配的本次单号，日志根写项限该新号及索引追加，原日志目录只计编号，其他旧件不在访问范围 [C1925][C3234]。
SUPERSEDED-OK ssh_log.py 原岗固有包装器按本单指定原摘要静核，其他同名前缀工具不接替这个原日志口 [C1925][C4501]。

```access
RUN | 241 | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\event30\records\PC28_build_links\ACK28_once.sh # bound program, conditional scope [C3263]
CHECK | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\event30\records\PC28_build_links\ACK28_once.sh # local full SHA [C3263]
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\event30\records\PC28_build_links\ACK28_once.sh # original bytes [C3263]
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py # bound program, conditional scope [C1925]
CHECK | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py # local full SHA [C1925]
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py # original bytes [C1925]
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\once28.py # bound program, conditional scope [C3233]
CHECK | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\once28.py # local full SHA [C3233]
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\once28.py # original bytes [C3233]
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\port28.py # bound program, conditional scope [C3234]
CHECK | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\port28.py # local full SHA [C3234]
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\port28.py # original bytes [C3234]
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\receipt28.py # bound program, conditional scope [C3232]
CHECK | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\receipt28.py # local full SHA [C3232]
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\receipt28.py # original bytes [C3232]
CHECK | pc | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt # local authority and history [C13]
CHECK | pc | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md # local authority and history [C1800]
CHECK | pc | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv # local authority and history [C27]
CHECK | pc | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_oldfour28.json # local authority and history [C3079]
CHECK | pc | T5\cl_mainline_coord_resume_20261226\takeover\OLD_FOUR_ONCE_AND_WAYFORMER_SUMMARY_20261228.md # local authority and history [C3088]
CHECK | pc | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_OLD_FOUR_ONCE_AND_WAYFORMER_SUMMARY_20261228.txt # local authority and history [C3089]
CHECK | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\ack28.py # local authority and history [C3155]
CHECK | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\layers_a5_01\records\outer_only.post # local authority and history [C3191]
CHECK | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\render28.py # local authority and history [C3231]
CHECK | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\audit_28_01\REQUEST_ADMIN28.txt # local authority and history [C3246]
CHECK | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\audit_28_01\DENSE_LINKS_1228_r4.md # local authority and history [C3279]
CHECK | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\audit_28_01\CLAIMS_DENSE_LINKS_1228_r4.txt # local authority and history [C3280]
CHECK | pc | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_ack28_admin_27.txt # local authority and history [C3284]
CHECK | pc | T5\cl_mainline_coord_resume_20261226\takeover\DENSE_ADMIN_EXACT_REQUEST_PC_20261228_r2.md # local authority and history [C4501]
CHECK | pc | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DENSE_ADMIN_EXACT_REQUEST_PC_20261228_r2.txt # local authority and history [C4502]
READ | pc | /home/thsxw/cl131/ # string in guard on PC, not a filesystem grant [C1925]
NOWRITE | pc | /home/thsxw/cl131/ # ssh_log.py L11-12 string comparison, L40-59 log writes elsewhere [C1925]
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/ # string in guard on PC, not a filesystem grant [C1925]
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/ # ssh_log.py L11-12 string comparison, L40-59 log writes elsewhere [C1925]
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log # L41 names for numbering and port28 L60-64 own new receipt only [C1925]
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log # L40-56 one new log directory and metadata index append [C1925]
CHECK | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\event30\records\PC28_build_links\records\ACK28.spent # L47 no prior marker, metadata only [C3234]
WRITE | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\event30\records\PC28_build_links\records\ACK28.spent # L18-22,48,59,66 exclusive creation once [C3234]
CHECK | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\event30\records\PC28_build_links\records\ACK28.local # L47 no prior marker, metadata only [C3234]
WRITE | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\event30\records\PC28_build_links\records\ACK28.local # L18-22,48,59,66 exclusive creation once [C3234]
CHECK | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\event30\records\PC28_build_links\records\ACK28.out # L47 no prior marker, metadata only [C3234]
WRITE | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\event30\records\PC28_build_links\records\ACK28.out # L18-22,48,59,66 exclusive creation once [C3234]
CHECK | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\event30\records\PC28_build_links\records\ACK28.err # L47 no prior marker, metadata only [C3234]
WRITE | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\event30\records\PC28_build_links\records\ACK28.err # L18-22,48,59,66 exclusive creation once [C3234]
CHECK | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\event30\records\PC28_build_links\records\ACK28.status # L47 no prior marker, metadata only [C3234]
WRITE | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\event30\records\PC28_build_links\records\ACK28.status # L18-22,48,59,66 exclusive creation once [C3234]
READ | 241 | /usr/bin/python3 # fixed interpreter [C3263]
NOWRITE | 241 | /usr/bin/python3 # ACK28_once.sh L6 no bytecode [C3263]
CHECK | 241 | / # L91-107 fixed traversal component identity, no enumeration or contents [C3155]
NOWRITE | 241 | / # ack28.py L91-107 directory metadata and no-follow only [C3155]
CHECK | 241 | /home # L91-107 fixed traversal component identity, no enumeration or contents [C3155]
NOWRITE | 241 | /home # ack28.py L91-107 directory metadata and no-follow only [C3155]
CHECK | 241 | /home/thsxw # L91-107 fixed traversal component identity, no enumeration or contents [C3155]
NOWRITE | 241 | /home/thsxw # ack28.py L91-107 directory metadata and no-follow only [C3155]
CHECK | 241 | /home/thsxw/womd_recv_v1 # L91-107 fixed traversal component identity, no enumeration or contents [C3155]
NOWRITE | 241 | /home/thsxw/womd_recv_v1 # ack28.py L91-107 directory metadata and no-follow only [C3155]
CHECK | 241 | /home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB # L91-107 fixed traversal component identity, no enumeration or contents [C3155]
NOWRITE | 241 | /home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB # ack28.py L91-107 directory metadata and no-follow only [C3155]
CHECK | 241 | /home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB/DenseTNT-CL1312-B3-intake # L91-107 fixed traversal component identity, no enumeration or contents [C3155]
NOWRITE | 241 | /home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB/DenseTNT-CL1312-B3-intake # ack28.py L91-107 directory metadata and no-follow only [C3155]
READ | 241 | /home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB/DenseTNT-CL1312-B3-intake/20261006-ack-sent # ack28.py L61-76 one administrative record [C3263]
CHECK | 241 | /home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB/DenseTNT-CL1312-B3-intake/20261006-ack-sent # L36-51 L61-76 original envelope and binding [C3155]
NOWRITE | 241 | /home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB/DenseTNT-CL1312-B3-intake/20261006-ack-sent # ack28.py L69-76 single read-only descriptor [C3155]
READ | 241 | /home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB/DenseTNT-CL1312-B3-intake/20261007-ack-sent # ack28.py L61-76 one administrative record [C3263]
CHECK | 241 | /home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB/DenseTNT-CL1312-B3-intake/20261007-ack-sent # L36-51 L61-76 original envelope and binding [C3155]
NOWRITE | 241 | /home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB/DenseTNT-CL1312-B3-intake/20261007-ack-sent # ack28.py L69-76 single read-only descriptor [C3155]
READ | 241 | /home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB/DenseTNT-CL1312-B3-intake/20261008-ack-sent # ack28.py L61-76 one administrative record [C3263]
CHECK | 241 | /home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB/DenseTNT-CL1312-B3-intake/20261008-ack-sent # L36-51 L61-76 original envelope and binding [C3155]
NOWRITE | 241 | /home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB/DenseTNT-CL1312-B3-intake/20261008-ack-sent # ack28.py L69-76 single read-only descriptor [C3155]
FORBID | 241 | /home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB/DenseTNT-CL1312-B3-intake/*-intake-verified # no other record [C3088]
FORBID | 241 | /home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB/DenseTNT-CL1312-B3-intake/*-independent-readback # no other record [C3088]
FORBID | 241 | /home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB/DenseTNT-CL1312-B3-intake/*-intake # no other record [C3088]
FORBID | 241 | /home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB/DenseTNT-CL1312-B3-intake/*-open # no other record [C3088]
FORBID | 241 | /home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB/DenseTNT-CL1312-B3-intake/begin # no other record [C3088]
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\{new_n}_{host}\request.txt # L42-54 new wrapper number in its own domain [C1925]
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\{new_n}_{host}\stdout.txt # L42-54 new wrapper number in its own domain [C1925]
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\{new_n}_{host}\stdout.txt # L60-64 same returned number, no other log [C3234]
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\{new_n}_{host}\stderr.txt # L42-54 new wrapper number in its own domain [C1925]
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\{new_n}_{host}\stderr.txt # L60-64 same returned number, no other log [C3234]
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\{new_n}_{host}\meta.json # L42-54 new wrapper number in its own domain [C1925]
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\{new_n}_{host}\meta.json # L60-64 same returned number, no other log [C3234]
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\index.jsonl # L55-56 append one metadata row [C1925]
```

```claims
C3263 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\event30\records\PC28_build_links\ACK28_once.sh | 72acf611b21181e43c17f640969d9d8654d98bb58e6a7581c6729bbcac52d628
C1925 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C3233 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\once28.py | e06829645ea370b09c607445b4fd3db6a40d15b9b6edaaa14d8ac8705a2b099e
C3234 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\port28.py | 4f29acbe4671ce3f2d2396447a43ca50af298c189be8a1692bbb659da47414b8
C3232 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\receipt28.py | 000ae3effb1fc6da2e4e8be04089b04cd176eae8fc2d8feabcddc9b9c7df2b04
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C3079 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_oldfour28.json | 9b64fad55d3b78f57c985f11c4c62bcf8244a422444e26fe84ea91c1ace876cb
C3088 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OLD_FOUR_ONCE_AND_WAYFORMER_SUMMARY_20261228.md | 31ebce6867bc4f73ef89571a3591c3727e8ed34294de83bbb947fb6f3b436dfd
C3089 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_OLD_FOUR_ONCE_AND_WAYFORMER_SUMMARY_20261228.txt | 1fc6862dd1b6852c0cb9561023542144d5ceb00f218df8aa804e5e5f9c9cb5c4
C3155 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\ack28.py | d6f934176c943c73ec7fe71483088f54bae3cf6905e655ed8c163916d26a97f0
C3191 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\layers_a5_01\records\outer_only.post | 80335465bfa54fe19a3eaa463895a379ae3eb7f10d6e1567baa3d1af92c539a8
C3231 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\render28.py | b3f1e515c9d9a5e383a147716abc0890b90604df9b0d8949b9d4379659d1e7f4
C3246 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\audit_28_01\REQUEST_ADMIN28.txt | 4eab36211ec56800d9e50b68ae46229caa836c50c6542a0aca3c61fc0b06846c
C3279 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\audit_28_01\DENSE_LINKS_1228_r4.md | fbfa520320f59e88619e3f4cabdc895c8203fc7951b22bca79e1bf4582e6f433
C3280 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\audit_28_01\CLAIMS_DENSE_LINKS_1228_r4.txt | 6f81dde80f4a3b66c8149e6d3a7062a2d7ed4f1d3a0631eb60ed74916d44eceb
C3284 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_ack28_admin_27.txt | 42170ff3fe35d6944f7eb5e1f49f837b8c7fce1f4d035c5d76abe91ebebde8fd
C4501 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DENSE_ADMIN_EXACT_REQUEST_PC_20261228_r2.md | 821cef9ccf7e18a8fcd12182007e765124a5a07a45deea2ee1358f322a18e990
C4502 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DENSE_ADMIN_EXACT_REQUEST_PC_20261228_r2.txt | ab5564edddad562f55525dd427c7b6568a94e6e9d6015fbb5ad4813d576e265e
```
