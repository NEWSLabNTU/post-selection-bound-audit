# P06　30E 解释器原发行物和本机锁的静态核对计划 [C4000][C4001]
Tier 1 - 本机工程核对，不动安装和业务入口 [C4100][C4110]。
Action: none
台北 2026-12-30 11:27。仅环境岗。沿第七版双技能和核对纪律 v4，公开取件已另验 [C7012][C7013][C4101][C4011][C4012][C4013]。

## 第 0 步 [C4002][C4003]
正式单及回执实有，末行 PASS，填时摘要、派发和回执摘要均相符。共用与本岗十二件、普通原证十件核回。第 12875 号只报告版本与安装身份，原普通锁给出实址、字节和别名。版本与文件名相同尚不足以证明安装来源，没有发现与分工和独核要求矛盾的原证。N10 只复用旧稿 [C4102][C4103][C4104][C4105][C4106][C4107][C4108][C4111][C4112][C4113][C4004][C4005][C4007][C8300][C8301][C9660][C9661][C7014][C7015]。

## 1　增量验收计划 [C4100][C4109][C4023]
同目录检查脚本 cf_build.py 的 SHA-256 为 15b8549a0dd7da8f16d0b6033ac712b9444d52554759f387976fcd9a89d954b3 [C4023]。仅解码使用同目录 unz_cf.cjs，SHA-256 为 fd4da0e9b333134241749f851e4155afaa32afa6b01cda8a48b48d3532d9c578 [C4022]。完整位置在文末。先用内存手例，再静读已收公开原件，原目录及库只核已准本机代码和行政依据。只读归档中两份发行清单、解释器与其别名，解码不落软件文件。解码工具原样传递全字节手例。核对目录不作安装 [C4008][C4009][C4114][C4010][C4014][C4016][C4018][C4019][C4021][C4115][C4116][C4117][C4022][C4023]。

|性质及共用脚本 [C4023]|预期与来源 [C4100][C4109]|必须过 [C4023]|只改一处必须拒 [C4023]|
|---|---|---|---|
|发行构建 [C4121][C4023]|发行索引选唯一主构建，名、版、构建串、构建号和平台逐一合 [C4018][C4115][C4021]|同一构建 [C4121]|换构建串 [C4121]|
|成员原字节 [C4122][C4023]|原路径清单给出普通文件、长度、摘要，成员为指定架构 [C4100][C4115][C4021]|手造同摘要 [C4122]|只换摘要 [C4122]|
|别名到实址 [C4123][C4023]|只接同一 bin 下原终点，限直接或经 python3 一跳 [C4913][C4915][C4118][C8928][C4810]|双链接指向原终点 [C4123]|改第一跳使其越出 [C4123]|
|前缀条件 [C4124][C4023]|没有成员占位沿原字节。有二进制占位才按原锁前缀在内存等长替换并在零终结段尾补零，该支只列推算待核 [C4108][C4118][C4124]|原样及单段补零各通过 [C4124]|只换为文本模式 [C4124]|
|旧证交集 [C4125][C4023]|先定参照，严核所有旧锁和本号主机、版本、路径、字节 [C4108][C4119][C4914][C4916][C8223][C8224][C610][C4416][C8928]|四字段同值 [C4125]|只换已测字节摘要 [C4125]|

## 2　前提与扫描 [C7012][C4101]
只在以上逐一相合时落本机待审角色投影。原件使用发行方原始归档，主机与前缀取原接收器，实址及摘要核旧锁。先以发行材料定字段，再比回原记录。独立复核者另确认来源与投影，环境岗不自签、不调用真实授权，保留加载及发行停点。原手例、首次输出、原件和命令扫描统一附本次交接，旧项不复演 [C4810][C4811][C9813][C4120][C4929][C4930][C4931][C4126][C4127][C8310][C8311]。

SUPERSEDED-OK DIRECT_30E.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C4000]。
SUPERSEDED-OK CLAIMS_DIRECT_30E.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4001]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C7013]。
SUPERSEDED-OK PLAN_CF_FETCH.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C4011]。
SUPERSEDED-OK CLAIMS_PLAN_CF_FETCH.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4012]。
SUPERSEDED-OK gate_PLAN_CF_FETCH.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4013]。
SUPERSEDED-OK zero_py30e.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4002]。
SUPERSEDED-OK zero_py30e.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4003]。
SUPERSEDED-OK basis_py30e.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4004]。
SUPERSEDED-OK basis_py30e.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4005]。
SUPERSEDED-OK tools_py30e.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4007]。
SUPERSEDED-OK HANDOFF_ID7.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C8300]。
SUPERSEDED-OK CLAIMS_HANDOFF_ID7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8301]。
SUPERSEDED-OK HANDOFF_N10_LINKS_29Q.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C9660]。
SUPERSEDED-OK CLAIMS_HANDOFF_N10_LINKS_29Q.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9661]。
SUPERSEDED-OK OWNER_1308_20261226.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7014]。
SUPERSEDED-OK owner_primary29h.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C7015]。
SUPERSEDED-OK cf_build.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4023]。
SUPERSEDED-OK unz_cf.cjs 只引用本单指定原版及其对应角色，旧许可不沿用 [C4022]。
SUPERSEDED-OK decoder_py30e.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4008]。
SUPERSEDED-OK decoder_py30e.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4009]。
SUPERSEDED-OK get_cf30e.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4010]。
SUPERSEDED-OK get_fixture.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4014]。
SUPERSEDED-OK get_meta.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4016]。
SUPERSEDED-OK conda_forge_3_10_22.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C4018]。
SUPERSEDED-OK get_archive.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C4019]。
SUPERSEDED-OK python-3.10.22-h267e890_0_cpython.conda 只引用本单指定原版及其对应角色，旧许可不沿用 [C4021]。
SUPERSEDED-OK CURRENT_O_NUMPY.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C8928]。
SUPERSEDED-OK receive_id7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4810]。
SUPERSEDED-OK stdout.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8223]。
SUPERSEDED-OK meta.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C8224]。
SUPERSEDED-OK deps241.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C610]。
SUPERSEDED-OK request_r2.sh 只引用本单指定原版及其对应角色，旧许可不沿用 [C4416]。
SUPERSEDED-OK build_contact7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C4811]。
SUPERSEDED-OK release_q4.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C9813]。
SUPERSEDED-OK P06_CLOSURE_29Q7.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C8310]。
SUPERSEDED-OK CLAIMS_P06_CLOSURE_29Q7.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8311]。

```claims
C4000 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DIRECT_30E.md | a415a6b12185db8654400037a41f81ffb4ffa8f4156789db13d2a52539c837e7
C4001 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DIRECT_30E.txt | 40ed21ff83331029930239dc0fcc46350023296ca5c917cc0f22347200a2850d
C4100 | line | T5\cl_mainline_coord_resume_20261226\takeover\DIRECT_30E.md | 5 | contains "公开 conda-forge 原发行记录和构建身份"
C4110 | line | T5\cl_mainline_coord_resume_20261226\takeover\DIRECT_30E.md | 5 | contains "无新增接站"
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C4101 | line | T5\cl_mainline_coord_resume_20261226\takeover\DIRECT_30E.md | 4 | contains "新程序先定验收"
C4011 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\PLAN_CF_FETCH.md | 781ce11a4a5ba5195cf9f44a66cf71e62ca991ef17a5d9d3ddc03581c6650552
C4012 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\CLAIMS_PLAN_CF_FETCH.txt | f46dbb9a42d2bd34f40b205468bd84d3148503db01315663069327085fc67030
C4013 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\gate_PLAN_CF_FETCH.txt | 206bb29be82a97481942ef6bf77730e92e26608772a04c44182164a550a68d72
C4002 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\zero_py30e.py | 2f4d3d3c6823923d52e6b1bbc364e57e9734f50cf1279ad45780719076f64c07
C4003 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\zero_py30e.txt | 85229d7296a187ecf37b6c05e6ab29e8895ca65c616d1b4bd48d7ab2c77d715a
C4102 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\zero_py30e.txt | 4 | contains "last observed= RESULT: PASS"
C4103 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\basis_py30e.txt | 45 | contains "original documents observed= 12"
C4104 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\basis_py30e.txt | 87 | contains "local sources observed= 10"
C4105 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\basis_py30e.txt | 270 | contains "'reported': '3.10.22'"
C4106 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\HANDOFF_ID7.md | 14 | contains "安装现场报告 Python 3.10.22"
C4107 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\HANDOFF_ID7.md | 18 | contains "已批准的同版构建锁"
C4108 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\HANDOFF_ID7.md | 20 | contains "不从观测倒填预期"
C4111 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\basis_py30e.txt | 271 | contains "original issue observed= 12875"
C4112 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\basis_py30e.txt | 273 | contains "original status observed= 0"
C4113 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\tools_py30e.txt | 20 | contains "original python and alias"
C4004 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\basis_py30e.py | 3212fe8581aa018f1c8543953b22390a425d3bee62ad3a11ac0ebc28de06d8fb
C4005 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\basis_py30e.txt | 6a4b3ac4d5dc27d9eb10328a9cf61af9c6cba3460a7a920d241d9e9413b91b47
C4007 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\tools_py30e.txt | ba9698a228834930ef486f9dde8d0c622544b8bfd57928367af9c59ad1c3e8c2
C8300 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\HANDOFF_ID7.md | ddb43e1388aec08082a1bf4af3e59b2a6ea5b9ed4e22d030ec8475219cb42c65
C8301 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\CLAIMS_HANDOFF_ID7.txt | 989a87b4623fccab58cda961b991425864336170a7cb5295c9f44f7b084f2d8d
C9660 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\HANDOFF_N10_LINKS_29Q.md | 7c0654c01f1fa7a4887204369a0fc2159dacf86c2e00b862b0a9269a5cf5fa6d
C9661 | sha | T5\cl1332_mtr_nuplan_118\aux_nm_28k_format\step_q\CLAIMS_HANDOFF_N10_LINKS_29Q.txt | d51f80085e38b37dc8d3d96a429c99406ecf065f2f4be99f23493fc6d5d80fa3
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4109 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CLOSURE_29Q7.md | 5 | contains "仓库原发行物"
C4023 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\cf_build.py | 15b8549a0dd7da8f16d0b6033ac712b9444d52554759f387976fcd9a89d954b3
C4022 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\unz_cf.cjs | fd4da0e9b333134241749f851e4155afaa32afa6b01cda8a48b48d3532d9c578
C4008 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\decoder_py30e.py | ada6519c04a8d0ca1ebf7736864c1b750797179912afce9d65d0e9d340fef480
C4009 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\decoder_py30e.txt | 3d418076e942aab5dfc60fb72f4c13440549cf07b6efe3b019ee17be0a8f84f5
C4114 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\decoder_py30e.txt | 6 | contains "v24.24.0"
C4010 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\get_cf30e.py | 41f838640e7047efae1d7a2f9b62de92fb78b4952fd75e2b39370518d2318458
C4014 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\get_fixture.txt | 76e6c6e4fd7a053a8769251d1c20101b7ed1fea2cab42e723ec15056cc14c373
C4016 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\get_meta.txt | 5883706921c73b9748ef247ca17d74732dc6b4cd87ae5be84ea7895f6edb92c9
C4018 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\conda_forge_3_10_22.json | 699896580b60655309e18760fd48032cc0f8c049d8cee8f8adee7fdcf6eb154f
C4019 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\get_archive.txt | c4b8d42b4dfec46284c7926774eaa1dae4b78fda78f5107b7839ee96ca04c412
C4021 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\python-3.10.22-h267e890_0_cpython.conda | 819fa140a71ab005c448bf164eb182f91610b50f0bffca5b0b94cb6773c5e2f4
C4115 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\get_meta.txt | 34 | contains "h267e890_0_cpython"
C4116 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\get_archive.txt | 35 | contains "archive versus official release"
C4117 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\records\get_archive.txt | 26 | contains "bytes 25334749"
C4121 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\cf_build.py | 116 | contains "def package"
C4122 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\cf_build.py | 121 | contains "def binary"
C4123 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\cf_build.py | 129 | contains "def chain"
C4913 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\review5\code\deps241.py | 13 | contains "bin/python3.10"
C4915 | line | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | 18 | contains "unitraj_cu128/bin/python"
C4118 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\receive_id7.py | 15 | contains "unitraj_cu128"
C8928 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\CURRENT_O_NUMPY.in.json | a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf
C4810 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\receive_id7.py | 55ab4c60251d022b31980b96de473054c8e594be6064c0ac90f892ee494bdca1
C4124 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\cf_build.py | 140 | contains "def material"
C4125 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\cf_build.py | 161 | contains "def match"
C4119 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\receive_id7.py | 17 | contains "EXE="
C4914 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\review5\code\deps241.py | 15 | contains "BINARY"
C4916 | line | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | 19 | contains "EXE="
C8223 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12875_10.4.42.241\stdout.txt | f31eed2f374de2b444ee1cb38eebba91124f2827a05862fbfc83031d412fd65e
C8224 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12875_10.4.42.241\meta.json | 0d110cf698b69dade61cc1084e63124988b8a01ac09c333aabf4a12467fb3fe0
C610 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\review5\code\deps241.py | 9ea67514df1de7e1a78cb1fb770ecc7be6912567f5163dbae5ad2d474a4e3e60
C4416 | sha | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5
C4811 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 185f6f4e2927cd287fbc87d30f406e602e3dc3250aa5ce9bf6632d84a30610b3
C9813 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\release_q4.py | ff43bf2180f1e689eb9a9492c06eae867554f38f6da75c49998e8ee948c0124c
C4120 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\release_q4.py | 2 | contains "independently authorized"
C4929 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 17 | contains "def independent"
C4930 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\build_contact7.py | 55 | contains "def compare"
C4931 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\release_q4.py | 86 | contains "def build"
C4126 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\cf_build.py | 253 | contains "candidate before observation"
C4127 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30e\cf_build.py | 270 | contains "match(ref,host,frame)"
C8310 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CLOSURE_29Q7.md | 889e2c960834cd95bb0f383e08ab9b23cc0d1e27f14bc1367b07a571e8fa8abf
C8311 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CLOSURE_29Q7.txt | 3051fcae3fe53e1f4c8bb995310487a88debe97505f87c093aef0f2be7b3df9d
```
