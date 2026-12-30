# P06　解释器同版安装锁交接 [C4400][C4401]
Tier 1 - 本机核对，交统筹独核及 MTR 版本岗 [C4500][C4501][C4505][C4523]。
Action: none
台北 2026-12-30 12:05。本次解释器投影与原接口及中间观测相符，范围限原主机原前缀。发行包转换差异原样保留，未据本次本机工作办理任何授权 [C4421][C4422][C4423][C4565][C4524][C4589]。

## 第 0 步　范围和分工 [C4400][C4401][C4402][C4403]
按第七版 research-core、research-analysis 和核对纪律 v4，核相邻回执、末行 PASS、填时正文及两件原摘要。核本岗与共同依据二十五件、其中五对原文和回执，另核六件原接口及旧锁，补核历史交接及补丁名出处。原令允许同版锁，主机安装早于身份读取，后次原装载器复核。旧头文件不能单独证明运行来源，原发行推算也未改判。上述依据与统筹分工、时序和限定前缀未见实质矛盾 [C7012][C7013][C7014][C7015][C4502][C4503][C4504][C4404][C4405][C4548][C4549][C4406][C4407][C4408][C4409][C4411][C4412][C8310][C8311][C4505][C4564][C4593][C8474][C8475][C4524]。

## 1　可接入原件和字段 [C4500][C4422][C4423]
- 版本岗取 records/PYTHON_30G.json 原字节，SHA-256 为 8d1183d28bce486c1398ca959016365772be522c8c1fb213c641f0696c0bda1c。records/CONTACT_30G.json 列明输入路径、原件摘要、旁证、投影及原接口，SHA-256 为 d5df7d19671b44f2ba5396dc3a14f39bf08a05023d57c99b7745569bc9a5b7f3。后一件只供索引 [C4422][C4423][C4556][C4566]。
- documents.python 取原锁 host_q2.py 原字节，SHA-256 为 490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7。原安装令第 56 和 57 行分别锚定原请求与本锁。主机 newslab-server-241，前缀 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128。value.alias 为前缀下 bin/python，value.file 的 path、real 同为前缀下 bin/python3.10，sha256 取原锁 PYTHON，与原模板和旧程序一致 [C8476][C8477][C8478][C4510][C4511][C4506][C4580][C8928][C610][C4416][C4913][C4914][C4915][C4916][C4553][C4555][C4556]。
- 原锁的 VERSION 是完整 sys.version 字节的摘要，独立保留在索引的 sys_version_sha256。value.version 的补丁名 3.10.22 来自原第 12803 号头文件交接，台北十二月二十九日 14:04 和 23:44 两份记录是同一旁证。它只给名称。与独立原锁、同文件和后续原记录合用。未从摘要倒求字符串，也未用第 12875 号填写投影 [C4508][C4581][C4554][C6328][C6329][C7930][C7931][C4516][C4517][C4542][C4543][C4552][C4556][C4557][C4591][C4592][C4423]。
- 第 12863 号台北十二月二十九日 23:03:48 至 23:03:53，原程序先验前缀、别名和解释器文件及整串版本摘要，实退零，回执两摘要均合。第 12875 号十二月三十日 10:50:28 至 10:50:30 实退零，原请求从解释器取三段版号，实址、字节和补丁名比回一致 [C8450][C8451][C8452][C4507][C4508][C4509][C4582][C4539][C4545][C4585][C4553][C4554][C4809][C4810][C4518][C4538][C8223][C8224][C4546][C4586][C4569][C4560][C4563]。
- 第 12885 号十二月三十日 11:47:36 至 11:47:38 实退零。根据实发程序与请求摘要，装载器受原字节约束，另核别名、原文件、整串版本和同一基础清单后才会返回。回执只给软件成功状态和基础清单等字段，未直接回显解释器两摘要。上述证据不足以证明新一次运行中的链接跳数、业务进程已装载或发行物转换成功 [C8442][C8443][C8470][C8471][C8472][C4547][C4587][C4531][C4583][C4584][C4541][C4512][C4513][C4514][C4515][C4540][C4561][C4562][C4589]。
- 接口字段 role 取 python，source 取 APPROVED_SAME_BUILD_LOCK。原格式的 origin 字段固定为 INDEPENDENT_RELEASE，仅表示接口类型。原模板 prior 取 CURRENT_O_NUMPY.in.json。统筹独核来源及上述投影字节后，proof.python 承接投影原字节，proof.python_pin 由独立核方提供。原调用顺序为 build_contact7.independent 传 release_q4、角色、原锁字节、投影字节、外部摘要、原模板字节及具名 source，再以 compare 对照原 receive_id7 及第 12875 号输出。本地相容性用的测试摘要未签发 [C8928][C4811][C9813][C4810][C8300][C8301][C4523][C4519][C4532][C4533][C4534][C4594][C4595][C4596][C4120][C4597][C4598][C4558][C4565][C8223]。

## 2　验收计划和原始输出 [C4413][C4414][C4415]
原计划 PLAN_LOCK_G.md 填时后 SHA-256 为 bf56ddf85c4d131fd2c481ae41f27e9024813e7804541481952c497ac45d2f41。执行脚本 project_g.py 的 SHA-256 为 dccca489cd801ed82fb0a8646789668126bb68ccc40145bff07bb1fd51b7e0a2。原计划逐行列来源和单改例，结果见 records/project_g.txt。脚本前后相同，投影写定后再比旧输出。手例一正十反和原接口正例、单改投影摘要反例均符合预期，原接收器按设计解析已存整帧，只对解释器角色比回，未签发、未在此步骤调用站端 [C4413][C4414][C4410][C4421][C4588][C4550][C4551][C4556][C4559][C4565][C4566][C4567][C4568][C4535][C4536][C4810]。

|性质及脚本 [C4410]|预期及来源 [C4500]|正例 [C4525]|单字段反例应拒 [C4525]|
|---|---|---|---|
|别名 [C4410]|原前缀下 bin/python [C4506][C4915][C4416]|同名 [C4506]|改为 python3 [C4525]|
|实际路径 [C4410]|模板与旧程序指定 bin/python3.10 [C8928][C610][C4913]|同路径 [C4913]|只改路径 [C4525]|
|实址 [C4410]|与模板实址相同 [C8928][C4521]|同一文件 [C4521]|只改 real [C4525]|
|文件摘要 [C4410]|原部署锁与旧模板相合 [C8476][C4507][C4914][C4916]|同摘要 [C4507]|只改 file.sha256 [C4525]|
|原安装前置 [C4410]|执行请求、装载器预定摘要及安装回执对应 [C8477][C8478][C4510][C4511][C4509][C4539][C8450][C8451][C8452]|原安装同文件 [C4539]|只改安装回执文件摘要 [C4525]|
|整串版本 [C4410]|原锁规定 sys.version 摘要 [C4508][C4539]|同版本摘要 [C4508]|只改版本摘要 [C4525]|
|装载器 [C4410]|后次请求强核原文件和版本 [C8442][C8443][C4512][C4513][C4514][C4531]|装载器摘要一致 [C4512]|只改装载器摘要 [C4525]|
|原安装清单 [C4410]|后次按同主机及原清单返回 [C8470][C8471][C8472][C4515][C4540]|同清单 [C4515]|只改后次清单摘要 [C4525]|
|补丁名 [C4410]|旧交接中的名称与原锁合用，先定投影，再按原身份请求的版本字段比较 [C6328][C6329][C7930][C7931][C4516][C4517][C4809][C4518][C8223][C8224][C4520]|与旧名一致 [C4516]|只改回读补丁号 [C4525]|
|先后 [C4410]|安装及旧交接均先于身份观测，后次复核在其后 [C4542][C4543][C4545][C4546][C4547]|递增 [C4545]|只改中间时点为末时点 [C4525]|
|受托接口 [C4410]|原件与投影分列，按原接口做本机相容性核对，实用摘要由统筹独核 [C8300][C8301][C4523][C4120][C4519][C4522][C4527][C4528]|本机摘要与送验字节同值，原比对仅回相符且未授权 [C4536]|只换测试摘要拒收 [C4527]|

## 3　前提文件和破坏性命令扫描 [C4620][C4621]
本轮原样附 records/scan_g.txt，来自 scan_g.py 仅读本会话 Codex JSONL 第 35035 至 35443 行。命令 60 条、工具调用 53 条、编辑 17 项，各类事件有重叠，无未解析行。第 143 行词项命中，早一单交接尾部和扫描文本仅为文字。实际共用口命令只有会话第 35397 行，归属另行绑定的装载单。未见删除、停进程或追加站端命令 [C4620][C4621][C4570][C4571][C4572][C4573][C4574][C4575][C4576][C4578][C4579][C4600][C4601]。
前提逐行标在原扫描第 148 至 254 行，按交接和节号分列，动态文件按脚本补列。提及文件名不等于实际打开。截点后手补扫描脚本自身执行、存原输出和查摘要，编制解释器及装载两份交接、取摘要、原门按设计读取引证、填时并写各自回执和原输出。扫描不覆盖系统库内部、内存编辑及其他会话，不据此判断主机上其他工作 [C4620][C4621][C4573][C4575][C4578][C7012]。
三个旧号各取原元记录第 1 至 10 行和输出第 1 行。首、末号错误流空。中间号未另开错误流原件。仅作三号旧证对照，无此单新增现场记录应取。原 conda 推算差异原因仍未定位，不影响本次限定的同版运行锁。其他软件装载另单独立交接 [C4577][C4545][C4546][C4547][C8474][C8475][C4524][C4500][C4501][C4600]。

SUPERSEDED-OK P06_P09_SOFTWARE_30G.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C4400]。
SUPERSEDED-OK CLAIMS_P06_P09_SOFTWARE_30G.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4401]。
SUPERSEDED-OK project_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4421]。
SUPERSEDED-OK PYTHON_30G.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C4422]。
SUPERSEDED-OK CONTACT_30G.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C4423]。
SUPERSEDED-OK zero_py30g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4402]。
SUPERSEDED-OK zero_py30g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4403]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7014]。
SUPERSEDED-OK owner_primary29h.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C7015]。
SUPERSEDED-OK basis_py30g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4404]。
SUPERSEDED-OK basis_py30g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4405]。
SUPERSEDED-OK raw_30g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4406]。
SUPERSEDED-OK raw_30g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4407]。
SUPERSEDED-OK history_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4408]。
SUPERSEDED-OK history_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4409]。
SUPERSEDED-OK iface_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4411]。
SUPERSEDED-OK iface_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4412]。
SUPERSEDED-OK P06_CLOSURE_29Q7.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C8310]。
SUPERSEDED-OK CLAIMS_P06_CLOSURE_29Q7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8311]。
SUPERSEDED-OK STOP_PYTHON_30E.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C8474]。
SUPERSEDED-OK CLAIMS_STOP_PYTHON_30E.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8475]。
SUPERSEDED-OK host_q2.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C8476]。
SUPERSEDED-OK P09_CG_HOST_INSTALL_29Q_r3.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C8477]。
SUPERSEDED-OK CLAIMS_P09_CG_HOST_INSTALL_29Q_r3.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8478]。
SUPERSEDED-OK CURRENT_O_NUMPY.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C8928]。
SUPERSEDED-OK deps241.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C610]。
SUPERSEDED-OK request_r2.sh 只引用本单指定原版及其对应角色，旧许可不沿用 [C4416]。
SUPERSEDED-OK HANDOFF_P06_SOFT_N.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6328]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_SOFT_N.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6329]。
SUPERSEDED-OK HANDOFF_P06_LINK_29Q6.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7930]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_LINK_29Q6.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7931]。
SUPERSEDED-OK stdout.txt 原安装、身份回读与后次复核各据原号并列，不可互代 [C8450][C8223][C8470]。
SUPERSEDED-OK meta.json 分别绑定原安装、身份回读与后次复核的原号和时间 [C8451][C8224][C8471]。
SUPERSEDED-OK stderr.txt 原安装与后次复核两份各自绑定 [C8452][C8472]。
SUPERSEDED-OK P06_ID_29Q7.sh 只引用本单指定原版及其对应角色，旧许可不沿用 [C4809]。
SUPERSEDED-OK receive_id7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4810]。
SUPERSEDED-OK host06.sh 只引用本单指定原版及其对应角色，旧许可不沿用 [C8442]。
SUPERSEDED-OK REQUEST_30F.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8443]。
SUPERSEDED-OK build_contact7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4811]。
SUPERSEDED-OK release_q4.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C9813]。
SUPERSEDED-OK HANDOFF_ID7.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C8300]。
SUPERSEDED-OK CLAIMS_HANDOFF_ID7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8301]。
SUPERSEDED-OK PLAN_LOCK_G.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C4413]。
SUPERSEDED-OK CLAIMS_PLAN_LOCK_G.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4414]。
SUPERSEDED-OK gate_PLAN_LOCK_G.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4415]。
SUPERSEDED-OK project_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4410]。
SUPERSEDED-OK scan_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4620]。
SUPERSEDED-OK scan_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4621]。
SUPERSEDED-OK P06_LOAD_30G.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C4600]。
SUPERSEDED-OK CLAIMS_P06_LOAD_30G.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4601]。

```claims
C4400 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_SOFTWARE_30G.md | d6cd1cd4cd10039b32c92e86746c0728280ef9183c5a45af555eb582f398ca16
C4401 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_P09_SOFTWARE_30G.txt | dba921a302bcca24c3f8da2cbb1d982d3ea7f5a3b8e970664085bc59acc5bb5e
C4500 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_SOFTWARE_30G.md | 5 | contains "独立原主机安装锁"
C4501 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_SOFTWARE_30G.md | 8 | contains "只做本机接续"
C4505 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CLOSURE_29Q7.md | 5 | contains "已批准同版软件锁"
C4523 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\HANDOFF_ID7.md | 20 | contains "统筹独核来源和投影摘要"
C4421 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\project_g.txt | c1f2329abf4dc0b236df6037dc7da1b6a2d781269bcd499a58ad879dcc0227a2
C4422 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\PYTHON_30G.json | 8d1183d28bce486c1398ca959016365772be522c8c1fb213c641f0696c0bda1c
C4423 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\CONTACT_30G.json | d5df7d19671b44f2ba5396dc3a14f39bf08a05023d57c99b7745569bc9a5b7f3
C4565 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\project_g.txt | 183 | contains "offline comparison"
C4524 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\STOP_PYTHON_30E.md | 14 | contains "推算摘要"
C4589 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_SOFTWARE_30G.md | 5 | contains "保留 conda 推算不符原证"
C4402 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\zero_py30g.py | 4bb63e3cd6ebe4bbf223bd853d4c36b90f6a0aa761c40a43f98189e7db9a4ab4
C4403 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_py30g.txt | 6eb967898aa38d6b93aa6316ee5346c85023682214872c25d3bbf5b39a72ac4c
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4502 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_SOFTWARE_30G.md | 4 | contains "先核既有授权"
C4503 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_py30g.txt | 4 | contains "RESULT: PASS"
C4504 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_py30g.txt | 6 | contains "recorded SHA"
C4404 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\basis_py30g.py | 0957ce041e12c51b5457fbda59269425942fb15b6c2e8b18d2d84b77375c1fb1
C4405 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\basis_py30g.txt | d22a9bcb615bce64058954fb643d48db289bc48b698a32620fe1c6582af10475
C4548 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\basis_py30g.txt | 84 | contains "role and common observed= 25"
C4549 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\basis_py30g.txt | 132 | contains "original local interface observed= 6"
C4406 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\raw_30g.py | 208e53bb75f833aa72df3d2b8a91eab21907f7d7bd24e9402ca2d063fef0a719
C4407 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\raw_30g.txt | a793a2b42caca96b9c2c303bdcea4c02e7f35f9eab67b55f45012ec626f88784
C4408 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\history_g.py | bd4658c299a4b20ac8f3ac81d6b91cf8229804216f36fd53180ee48dd5c49909
C4409 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\history_g.txt | 4853bee661bf23429611f430e7e491c84bc3fe4dbecb5d14cbb9cd525b2106f6
C4411 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\iface_g.py | 48086e6860f5bc2d92b5451842a40a6b50f3c464992931aa3e93d3b4d3e10acd
C4412 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\iface_g.txt | 2c747e1355a6b8e02ec9d712e668711a8a733cfd7c2e5107109eb3e5929b6958
C8310 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CLOSURE_29Q7.md | 889e2c960834cd95bb0f383e08ab9b23cc0d1e27f14bc1367b07a571e8fa8abf
C8311 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CLOSURE_29Q7.txt | 3051fcae3fe53e1f4c8bb995310487a88debe97505f87c093aef0f2be7b3df9d
C4564 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\project_g.txt | 181 | contains "order observed= True"
C4593 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\project_g.txt | 182 | contains "middle exit precedes later check"
C8474 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\STOP_PYTHON_30E.md | 504e6d651c3152daf41e22a34c95dd7a1a8f8953cd8ae644b4e180a7a08615f7
C8475 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\CLAIMS_STOP_PYTHON_30E.txt | aff06d4262c1681f3702e5437fdd8e4b54302b05554f61109c823ae2a836cad1
C4556 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\project_g.txt | 118 | contains "FROZEN projection"
C4566 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\project_g.txt | 184 | contains "frozen projection unchanged"
C8476 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\host_q2.py | 490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7
C8477 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_CG_HOST_INSTALL_29Q_r3.md | 82dfbbe1b1069854883d3915cbc31174bf35b2446203c3470ceac0a17f62c7d8
C8478 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P09_CG_HOST_INSTALL_29Q_r3.txt | 074234119aa11995d220aaf06d162430c565545962967b3083eae181b97ea085
C4510 | line | T5\cl_mainline_coord_resume_20261226\takeover\P09_CG_HOST_INSTALL_29Q_r3.md | 57 | contains "host_q2.py"
C4511 | line | T5\cl_mainline_coord_resume_20261226\takeover\P09_CG_HOST_INSTALL_29Q_r3.md | 56 | contains "install_only_q2.sh"
C4506 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\host_q2.py | 28 | contains "unitraj_cu128/bin/python"
C4580 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\host_q2.py | 30 | contains "PYTHON ="
C8928 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\CURRENT_O_NUMPY.in.json | a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf
C610 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\review5\code\deps241.py | 9ea67514df1de7e1a78cb1fb770ecc7be6912567f5163dbae5ad2d474a4e3e60
C4416 | sha | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5
C4913 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\review5\code\deps241.py | 13 | contains "bin/python3.10"
C4914 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\review5\code\deps241.py | 15 | contains "BINARY"
C4915 | line | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | 18 | contains "unitraj_cu128/bin/python"
C4916 | line | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | 19 | contains "EXE="
C4553 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\project_g.txt | 114 | contains "installed binary"
C4555 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\project_g.txt | 116 | contains "fixed real path"
C4508 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\host_q2.py | 106 | contains "sys.version.encode"
C4581 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\host_q2.py | 31 | contains "VERSION ="
C4554 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\project_g.txt | 115 | contains "full version hash"
C6328 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\HANDOFF_P06_SOFT_N.md | ae59dc5afc3c4878f59e8a9e9380883c8e6c628cdee64e0d7ec38a8f3d9e9920
C6329 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\CLAIMS_HANDOFF_P06_SOFT_N.txt | 239b84ddcbd5ce6d6bdf52154c9598f71f6d830e17e3a329ecf6f95a1a6ff088
C7930 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q6\HANDOFF_P06_LINK_29Q6.md | 920703196b31b3fdbca270af817f06e065453ee87974dcef4f267a735229337a
C7931 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q6\CLAIMS_HANDOFF_P06_LINK_29Q6.txt | fd63ffe742c598e047cc37697428953eee27dc0d4510c14cd3285927423a5b2a
C4516 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\HANDOFF_P06_SOFT_N.md | 11 | contains "见 Python 3.10.22 头"
C4517 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q6\HANDOFF_P06_LINK_29Q6.md | 16 | contains "旧头文件 3.10.22"
C4542 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q6\HANDOFF_P06_LINK_29Q6.md | 4 | contains "2026-12-29 23:44"
C4543 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\HANDOFF_P06_SOFT_N.md | 4 | contains "2026-12-29 14:04"
C4552 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\project_g.txt | 100 | contains "3.10.22"
C4557 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\project_g.txt | 119 | contains "No authenticated pin"
C4591 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\project_g.txt | 170 | contains "older header"
C4592 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\project_g.txt | 171 | contains "older handoff"
C8450 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12863_10.4.42.241\stdout.txt | 077ce03045789ee410caed0ce90b1de54cb0240061635dc0822acdb314573a38
C8451 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12863_10.4.42.241\meta.json | 48ed97e81f6f5aacc22dd668ec5fcb5c44b0d8313de4144c6c8d2a0acd8a839e
C8452 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12863_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C4507 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\host_q2.py | 105 | contains "sha(EXE.resolve().read_bytes())==PYTHON"
C4509 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\host_q2.py | 232 | contains "_environment()"
C4582 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\host_q2.py | 104 | contains "EXE.resolve(strict=True)"
C4539 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\host_q2.py | 225 | contains "version=VERSION"
C4545 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\basis_py30g.txt | 400 | contains "RAW META C8451"
C4585 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\basis_py30g.txt | 408 | contains "SOFTWARE C8450"
C4809 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\P06_ID_29Q7.sh | 3eca62f4b0db5d32159cad97ba5c29ee0c331b8f51faa9914f2e4038ee3640d9
C4810 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\receive_id7.py | 55ab4c60251d022b31980b96de473054c8e594be6064c0ac90f892ee494bdca1
C4518 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\P06_ID_29Q7.sh | 42 | contains "sys.version_info[:3]"
C4538 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\P06_ID_29Q7.sh | 38 | contains "sys.executable==PY"
C8223 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12875_10.4.42.241\stdout.txt | f31eed2f374de2b444ee1cb38eebba91124f2827a05862fbfc83031d412fd65e
C8224 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12875_10.4.42.241\meta.json | 0d110cf698b69dade61cc1084e63124988b8a01ac09c333aabf4a12467fb3fe0
C4546 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\basis_py30g.txt | 409 | contains "RAW META C8224"
C4586 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\basis_py30g.txt | 415 | contains "python fields"
C4569 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\project_g.txt | 140 | contains "middle executable"
C4560 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\project_g.txt | 141 | contains "middle bytes"
C4563 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\project_g.txt | 180 | contains "patch observed= 3.10.22"
C8442 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\host06.sh | 5074e5db5c37f6b5f37d7bc3a13bdef34fae69796692fc15212774717fb97a14
C8443 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\REQUEST_30F.txt | fcd86b66c8bb67fbd16e824602364059cd1ef7843295a2463cd94abbffc1d903
C8470 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12885_10.4.42.241\stdout.txt | 42ab40ad5a00d88eac49f682297251324b98e747d2dfb8b60c4160af82879e66
C8471 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12885_10.4.42.241\meta.json | 3befcfcbf0002ff361a7458787e57a6e0c1bfa9b038c6d70582b0fbf9bee3bc0
C8472 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12885_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C4547 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\basis_py30g.txt | 416 | contains "RAW META C8471"
C4587 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\basis_py30g.txt | 424 | contains "SOFTWARE C8470"
C4531 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\REQUEST_30F.txt | 6 | contains "Request host06.sh SHA256"
C4583 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\host06.sh | 19 | contains "BOOT ="
C4584 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\host06.sh | 22 | contains "EXE ="
C4541 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\host06.sh | 75 | contains "sys.executable==EXE"
C4512 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\host06.sh | 65 | contains "sha(data)==BOOT"
C4513 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\host06.sh | 90 | contains "sha(sys.version.encode())==h.VERSION"
C4514 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\host06.sh | 88 | contains "h = load_boot(base)"
C4515 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\host06.sh | 92 | contains "sha(index)==INDEX"
C4540 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\host06.sh | 120 | contains "P09_HOST06_SOFTWARE_ONLY"
C4561 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\project_g.txt | 149 | contains "later checks the executable"
C4562 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\project_g.txt | 169 | contains "same manifest"
C4811 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 185f6f4e2927cd287fbc87d30f406e602e3dc3250aa5ce9bf6632d84a30610b3
C9813 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\release_q4.py | ff43bf2180f1e689eb9a9492c06eae867554f38f6da75c49998e8ee948c0124c
C8300 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\HANDOFF_ID7.md | ddb43e1388aec08082a1bf4af3e59b2a6ea5b9ed4e22d030ec8475219cb42c65
C8301 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\CLAIMS_HANDOFF_ID7.txt | 989a87b4623fccab58cda961b991425864336170a7cb5295c9f44f7b084f2d8d
C4519 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 22 | contains "APPROVED_SAME_BUILD_LOCK"
C4532 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\release_q4.py | 94 | contains "INDEPENDENT_RELEASE"
C4533 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 51 | contains "documents="
C4534 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 2 | contains "caller must authenticate"
C4594 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 17 | contains "def independent"
C4595 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 55 | contains "def compare"
C4596 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\release_q4.py | 86 | contains "def build"
C4120 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\release_q4.py | 2 | contains "independently authorized"
C4597 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\project_g.py | 131 | contains "test_pin=sha"
C4598 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\project_g.py | 125 | contains "No authenticated pin"
C4558 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\project_g.txt | 127 | contains "APPROVED_SAME_BUILD_LOCK"
C4413 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\PLAN_LOCK_G.md | bf56ddf85c4d131fd2c481ae41f27e9024813e7804541481952c497ac45d2f41
C4414 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_PLAN_LOCK_G.txt | e18d68d679f9da11be44de5d3e5a4dbd4ed2414c193a8a9b0e33d61d2f09ac87
C4415 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\gate_PLAN_LOCK_G.txt | b01090db0f51f6a00bfe0b38ecd74a59805380f7207d69c66f485095b0a38ffb
C4410 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\project_g.py | dccca489cd801ed82fb0a8646789668126bb68ccc40145bff07bb1fd51b7e0a2
C4588 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\PLAN_LOCK_G.md | 10 | contains "project_g.py"
C4550 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\project_g.txt | 1 | contains "script before"
C4551 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\project_g.txt | 78 | contains "10 single-field invalid"
C4559 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\project_g.txt | 129 | contains "python projection"
C4567 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\project_g.txt | 196 | contains "script after"
C4568 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\project_g.txt | 197 | contains "RESULT: PASS"
C4535 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 56 | contains "Never populate"
C4536 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 78 | contains "loaded=False"
C4525 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\project_g.py | 83 | contains "10 single-field invalid"
C4521 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\release_q4.py | 99 | contains "alias"
C4520 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 65 | contains "reported"
C4522 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\release_q4.py | 46 | contains "sha(raw) == pin"
C4527 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\project_g.py | 141 | contains "wrong local test pin"
C4528 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\project_g.py | 181 | contains "offline comparison"
C4620 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\scan_g.py | 58f81a10f6e2468f539cc22eb1ef0949a0e8d0f89cf9ce736b9e50136fb5fe4c
C4621 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_g.txt | fcd82434de34a1473d410a445ecab79d894dc6395a051c34b67ab6b31aec85d9
C4570 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_g.txt | 2 | contains "SCOPE own Codex JSONL"
C4571 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_g.txt | 121 | contains "P06_LOAD_F.sh"
C4572 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_g.txt | 122 | contains "RETURNED 35401"
C4573 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_g.txt | 142 | contains "SUMMARY 35035 35443"
C4574 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_g.txt | 143 | contains "FLAG lexical occurrences"
C4575 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_g.txt | 144 | contains "HEADER manual"
C4576 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_g.txt | 145 | contains "#12887"
C4578 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_g.txt | 255 | contains "SCOPE end"
C4579 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_g.txt | 257 | contains "RESULT: PASS"
C4600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_LOAD_30G.md | 21f52463aa31090648cdbca35117aef094c2037437c631aa9472d7d623c85126
C4601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_LOAD_30G.txt | a7c6bca541e2d315f7a237dc0a3fc675b8d07d2e63dbb8a481b3daac67f085a9
C4577 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_g.txt | 146 | contains "#12863"
```
