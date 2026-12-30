# P06　主机解释器同版锁投影验收计划 [C4400][C4401]
Tier 1 - 仅本机工程，环境原岗交版本岗和统筹独核 [C4500][C4501][C4505]。
Action: none
台北 2026-12-30 11:58。按原第七版两技能和 v4，仅本单第一项，原采集、安装和业务均不执行 [C4502][C7012][C7013][C7014][C7015]。

## 第 0 步 [C4402][C4403]
正式单和相邻回执实有，末行 PASS，填时正文、回执及收件摘要一致。既有原单允许独立同版锁。原安装锁固定别名、文件摘要和整串版本摘要。三号实退和先后与统筹说明一致。本次可核主机前缀身份，原 conda 推算差异保留，两种主张没有冲突。旧头文件仅供核对版本名称，无单独证明力。未见与本岗理由矛盾的原证 [C4503][C4504][C4404][C4405][C4406][C4407][C4408][C4409][C4411][C4412][C8310][C8311][C4505][C4506][C4507][C4508][C4545][C4546][C4547][C8474][C8475][C4524][C4516][C4517]。

## 1　验收计划 [C4410][C4525][C4526]
各行均用同目录 project_g.py，SHA-256 为 dccca489cd801ed82fb0a8646789668126bb68ccc40145bff07bb1fd51b7e0a2。先验手例，再静读原件。原程序只调用本机三个接口，原锁与站端请求仅按源码取固定声明。变体仅用于内存，首个实质不符保留即停。原始记录写在 records/project_g.txt [C4410][C4525][C4526][C4811][C4810][C9813][C4534][C4535]。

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

## 2　前提文件和扫描 [C7012][C4410]
第零步前提为正式单及回执、原分工、旧拒件。第一节各行所引原件均为该行前提，具体路径在文末。第七版和纪律为背景，本机检查、原接收器与文证程序为工具。仅取三个旧号具名本机行政证据，未发站。交接附本轮 Codex 原始扫描及人工补列，非本岗材料不追取 [C4400][C4401][C8310][C8474][C7013][C4405][C4410][C4501]。

SUPERSEDED-OK P06_P09_SOFTWARE_30G.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C4400]。
SUPERSEDED-OK CLAIMS_P06_P09_SOFTWARE_30G.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4401]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7014]。
SUPERSEDED-OK owner_primary29h.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C7015]。
SUPERSEDED-OK zero_py30g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4402]。
SUPERSEDED-OK zero_py30g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4403]。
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
SUPERSEDED-OK project_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4410]。
SUPERSEDED-OK build_contact7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4811]。
SUPERSEDED-OK receive_id7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4810]。
SUPERSEDED-OK release_q4.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C9813]。
SUPERSEDED-OK request_r2.sh 只引用本单指定原版及其对应角色，旧许可不沿用 [C4416]。
SUPERSEDED-OK CURRENT_O_NUMPY.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C8928]。
SUPERSEDED-OK deps241.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C610]。
SUPERSEDED-OK host_q2.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C8476]。
SUPERSEDED-OK P09_CG_HOST_INSTALL_29Q_r3.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C8477]。
SUPERSEDED-OK CLAIMS_P09_CG_HOST_INSTALL_29Q_r3.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8478]。
SUPERSEDED-OK stdout.txt 原安装、身份回读与后次复核各据原号并列，不可互代 [C8450][C8223][C8470]。
SUPERSEDED-OK meta.json 分别绑定原安装、身份回读与后次复核的原号和时间 [C8451][C8224][C8471]。
SUPERSEDED-OK stderr.txt 原安装与后次复核两份各自绑定 [C8452][C8472]。
SUPERSEDED-OK host06.sh 只引用本单指定原版及其对应角色，旧许可不沿用 [C8442]。
SUPERSEDED-OK REQUEST_30F.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8443]。
SUPERSEDED-OK HANDOFF_P06_SOFT_N.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6328]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_SOFT_N.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6329]。
SUPERSEDED-OK HANDOFF_P06_LINK_29Q6.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7930]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_LINK_29Q6.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7931]。
SUPERSEDED-OK P06_ID_29Q7.sh 只引用本单指定原版及其对应角色，旧许可不沿用 [C4809]。
SUPERSEDED-OK HANDOFF_ID7.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C8300]。
SUPERSEDED-OK CLAIMS_HANDOFF_ID7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8301]。

```claims
C4400 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_SOFTWARE_30G.md | d6cd1cd4cd10039b32c92e86746c0728280ef9183c5a45af555eb582f398ca16
C4401 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_P09_SOFTWARE_30G.txt | dba921a302bcca24c3f8da2cbb1d982d3ea7f5a3b8e970664085bc59acc5bb5e
C4500 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_SOFTWARE_30G.md | 5 | contains "独立原主机安装锁"
C4501 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_SOFTWARE_30G.md | 8 | contains "只做本机接续"
C4505 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CLOSURE_29Q7.md | 5 | contains "已批准同版软件锁"
C4502 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_SOFTWARE_30G.md | 4 | contains "先核既有授权"
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4402 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\zero_py30g.py | 4bb63e3cd6ebe4bbf223bd853d4c36b90f6a0aa761c40a43f98189e7db9a4ab4
C4403 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_py30g.txt | 6eb967898aa38d6b93aa6316ee5346c85023682214872c25d3bbf5b39a72ac4c
C4503 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_py30g.txt | 4 | contains "RESULT: PASS"
C4504 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_py30g.txt | 6 | contains "recorded SHA"
C4404 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\basis_py30g.py | 0957ce041e12c51b5457fbda59269425942fb15b6c2e8b18d2d84b77375c1fb1
C4405 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\basis_py30g.txt | d22a9bcb615bce64058954fb643d48db289bc48b698a32620fe1c6582af10475
C4406 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\raw_30g.py | 208e53bb75f833aa72df3d2b8a91eab21907f7d7bd24e9402ca2d063fef0a719
C4407 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\raw_30g.txt | a793a2b42caca96b9c2c303bdcea4c02e7f35f9eab67b55f45012ec626f88784
C4408 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\history_g.py | bd4658c299a4b20ac8f3ac81d6b91cf8229804216f36fd53180ee48dd5c49909
C4409 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\history_g.txt | 4853bee661bf23429611f430e7e491c84bc3fe4dbecb5d14cbb9cd525b2106f6
C4411 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\iface_g.py | 48086e6860f5bc2d92b5451842a40a6b50f3c464992931aa3e93d3b4d3e10acd
C4412 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\iface_g.txt | 2c747e1355a6b8e02ec9d712e668711a8a733cfd7c2e5107109eb3e5929b6958
C8310 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CLOSURE_29Q7.md | 889e2c960834cd95bb0f383e08ab9b23cc0d1e27f14bc1367b07a571e8fa8abf
C8311 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CLOSURE_29Q7.txt | 3051fcae3fe53e1f4c8bb995310487a88debe97505f87c093aef0f2be7b3df9d
C4506 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\host_q2.py | 28 | contains "unitraj_cu128/bin/python"
C4507 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\host_q2.py | 105 | contains "sha(EXE.resolve().read_bytes())==PYTHON"
C4508 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\host_q2.py | 106 | contains "sys.version.encode"
C4545 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\basis_py30g.txt | 400 | contains "RAW META C8451"
C4546 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\basis_py30g.txt | 409 | contains "RAW META C8224"
C4547 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\basis_py30g.txt | 416 | contains "RAW META C8471"
C8474 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\STOP_PYTHON_30E.md | 504e6d651c3152daf41e22a34c95dd7a1a8f8953cd8ae644b4e180a7a08615f7
C8475 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\CLAIMS_STOP_PYTHON_30E.txt | aff06d4262c1681f3702e5437fdd8e4b54302b05554f61109c823ae2a836cad1
C4524 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\STOP_PYTHON_30E.md | 14 | contains "推算摘要"
C4516 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\HANDOFF_P06_SOFT_N.md | 11 | contains "见 Python 3.10.22 头"
C4517 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q6\HANDOFF_P06_LINK_29Q6.md | 16 | contains "旧头文件 3.10.22"
C4410 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\project_g.py | dccca489cd801ed82fb0a8646789668126bb68ccc40145bff07bb1fd51b7e0a2
C4525 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\project_g.py | 83 | contains "10 single-field invalid"
C4526 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\project_g.py | 125 | contains "cannot supply any projection value"
C4811 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 185f6f4e2927cd287fbc87d30f406e602e3dc3250aa5ce9bf6632d84a30610b3
C4810 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\receive_id7.py | 55ab4c60251d022b31980b96de473054c8e594be6064c0ac90f892ee494bdca1
C9813 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\release_q4.py | ff43bf2180f1e689eb9a9492c06eae867554f38f6da75c49998e8ee948c0124c
C4534 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 2 | contains "caller must authenticate"
C4535 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 56 | contains "Never populate"
C4915 | line | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | 18 | contains "unitraj_cu128/bin/python"
C4416 | sha | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5
C8928 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\CURRENT_O_NUMPY.in.json | a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf
C610 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\review5\code\deps241.py | 9ea67514df1de7e1a78cb1fb770ecc7be6912567f5163dbae5ad2d474a4e3e60
C4913 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\review5\code\deps241.py | 13 | contains "bin/python3.10"
C4521 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\release_q4.py | 99 | contains "alias"
C8476 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\host_q2.py | 490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7
C4914 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\review5\code\deps241.py | 15 | contains "BINARY"
C4916 | line | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | 19 | contains "EXE="
C8477 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_CG_HOST_INSTALL_29Q_r3.md | 82dfbbe1b1069854883d3915cbc31174bf35b2446203c3470ceac0a17f62c7d8
C8478 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P09_CG_HOST_INSTALL_29Q_r3.txt | 074234119aa11995d220aaf06d162430c565545962967b3083eae181b97ea085
C4510 | line | T5\cl_mainline_coord_resume_20261226\takeover\P09_CG_HOST_INSTALL_29Q_r3.md | 57 | contains "host_q2.py"
C4511 | line | T5\cl_mainline_coord_resume_20261226\takeover\P09_CG_HOST_INSTALL_29Q_r3.md | 56 | contains "install_only_q2.sh"
C4509 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\host_q2.py | 232 | contains "_environment()"
C4539 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\host_q2.py | 225 | contains "version=VERSION"
C8450 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12863_10.4.42.241\stdout.txt | 077ce03045789ee410caed0ce90b1de54cb0240061635dc0822acdb314573a38
C8451 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12863_10.4.42.241\meta.json | 48ed97e81f6f5aacc22dd668ec5fcb5c44b0d8313de4144c6c8d2a0acd8a839e
C8452 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12863_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C8442 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\host06.sh | 5074e5db5c37f6b5f37d7bc3a13bdef34fae69796692fc15212774717fb97a14
C8443 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\REQUEST_30F.txt | fcd86b66c8bb67fbd16e824602364059cd1ef7843295a2463cd94abbffc1d903
C4512 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\host06.sh | 65 | contains "sha(data)==BOOT"
C4513 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\host06.sh | 90 | contains "sha(sys.version.encode())==h.VERSION"
C4514 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\host06.sh | 88 | contains "h = load_boot(base)"
C4531 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\REQUEST_30F.txt | 6 | contains "Request host06.sh SHA256"
C8470 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12885_10.4.42.241\stdout.txt | 42ab40ad5a00d88eac49f682297251324b98e747d2dfb8b60c4160af82879e66
C8471 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12885_10.4.42.241\meta.json | 3befcfcbf0002ff361a7458787e57a6e0c1bfa9b038c6d70582b0fbf9bee3bc0
C8472 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12885_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C4515 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\host06.sh | 92 | contains "sha(index)==INDEX"
C4540 | line | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\host06.sh | 120 | contains "P09_HOST06_SOFTWARE_ONLY"
C6328 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\HANDOFF_P06_SOFT_N.md | ae59dc5afc3c4878f59e8a9e9380883c8e6c628cdee64e0d7ec38a8f3d9e9920
C6329 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\CLAIMS_HANDOFF_P06_SOFT_N.txt | 239b84ddcbd5ce6d6bdf52154c9598f71f6d830e17e3a329ecf6f95a1a6ff088
C7930 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q6\HANDOFF_P06_LINK_29Q6.md | 920703196b31b3fdbca270af817f06e065453ee87974dcef4f267a735229337a
C7931 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q6\CLAIMS_HANDOFF_P06_LINK_29Q6.txt | fd63ffe742c598e047cc37697428953eee27dc0d4510c14cd3285927423a5b2a
C4809 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\P06_ID_29Q7.sh | 3eca62f4b0db5d32159cad97ba5c29ee0c331b8f51faa9914f2e4038ee3640d9
C4518 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\P06_ID_29Q7.sh | 42 | contains "sys.version_info[:3]"
C8223 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12875_10.4.42.241\stdout.txt | f31eed2f374de2b444ee1cb38eebba91124f2827a05862fbfc83031d412fd65e
C8224 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12875_10.4.42.241\meta.json | 0d110cf698b69dade61cc1084e63124988b8a01ac09c333aabf4a12467fb3fe0
C4520 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 65 | contains "reported"
C4542 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q6\HANDOFF_P06_LINK_29Q6.md | 4 | contains "2026-12-29 23:44"
C4543 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\HANDOFF_P06_SOFT_N.md | 4 | contains "2026-12-29 14:04"
C8300 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\HANDOFF_ID7.md | ddb43e1388aec08082a1bf4af3e59b2a6ea5b9ed4e22d030ec8475219cb42c65
C8301 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\CLAIMS_HANDOFF_ID7.txt | 989a87b4623fccab58cda961b991425864336170a7cb5295c9f44f7b084f2d8d
C4523 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\HANDOFF_ID7.md | 20 | contains "统筹独核来源和投影摘要"
C4120 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\release_q4.py | 2 | contains "independently authorized"
C4519 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 22 | contains "APPROVED_SAME_BUILD_LOCK"
C4522 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\release_q4.py | 46 | contains "sha(raw) == pin"
C4527 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\project_g.py | 141 | contains "wrong local test pin"
C4528 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\project_g.py | 181 | contains "offline comparison"
C4536 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 78 | contains "loaded=False"
```
