# 29Q 第三项　五件静态检查的本机增量验收计划 [C650][C651]
Tier 1 - 误认失败位置会引错部署依据。保留原失败与检查字节，本机另稿可撤回 [C650][C7533][C7556]。
Action: none

## 0　第零步 [C650][C651]
派发原件及回执均与来文摘要相同，回执末行为通过，填后摘要与派发原件一致。共用条款及第三项所引十四件均已核，未见与本项理由相反的证据。旧号 12861 的元记录实退 73，双流为空。原脚本必须完成全部检查才输出成功帧，四个共用分支都可能留下这一记录。保留原判，原令已用，没有第二次现场授权 [C652][C653][C654][C655][C656][C7533][C7539][C7540][C7556][C7557][C7558][C7559]。
使用第 07 版两技能，版本依据为 T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv [C7013]。沿第四版核对纪律，仅后续另令可用新稿。原五件口径、原三件和原 06 模块表不改，08 数据入口不动 [C650][C7012][C7175][C7176][C7534][C7535]。

## 1　验收计划 [C650][C658][C659]
新增 LOCATE_CL131_29Q3.sh 6e6fc98aa6c2df14aafb92b50e547db6fdcc6fc2a4bf2f757d0e9feca140916f [C658]。只在本机内存替身执行隔离正文，外壳只比字节。每行用同一组原五件静态字节作正例，五个位置各作相应单改反例。下列失败均为预定反例。旧单据只核原证，不再执行旧请求 [C650][C622][C7533][C7539][C659]。

|性质及脚本 [C659]|判据和来源 [C650][C7533]|必须通过 [C658]|单改必须失败 [C659]|
|---|---|---|---|
|原范围及输出 check_q3.py f43fceb582bb19a9eed13de010f2cf14a625b853b7914e735506c04a5a9d49e0 [C659]|仅扩充原第 19 行函数签名、失败分支与四个调用的标识，其余字节相同，原 A 五件顺序、长度、摘要不动 [C5820][C7533][C7539][C658]|原件读满，退零且逐字为原完整帧 [C7533]|只将长度等于改成小于等于，差异检查必须拒绝 [C659]|
|长度 check_q3.py f43fceb582bb19a9eed13de010f2cf14a625b853b7914e735506c04a5a9d49e0 [C659]|原第 41 行不等即退 73，仅回当件名和 LENGTH [C7533][C658]|文件长度正确，正常出帧 [C7533]|仅增报告长度一字节，拒于打开该件前 [C659]|
|提前到尾 check_q3.py f43fceb582bb19a9eed13de010f2cf14a625b853b7914e735506c04a5a9d49e0 [C659]|原第 48 行余量未尽即读空，退 73 和 EARLY_EOF [C7533][C658]|分次读完正常出帧 [C7533]|仅改变指定件首次分段后的读取返回为空 [C659]|
|读满后余字节 check_q3.py f43fceb582bb19a9eed13de010f2cf14a625b853b7914e735506c04a5a9d49e0 [C659]|原第 51 行多读一字节非空，退 73 和 TRAILING [C7533][C658]|读满后再读为空，正常出帧 [C7533]|仅改变末次探尾返回为一个字节 [C659]|
|字节身份 check_q3.py f43fceb582bb19a9eed13de010f2cf14a625b853b7914e735506c04a5a9d49e0 [C659]|原第 53 行摘要不等，退 73 和 SHA256 [C7533][C658]|五个摘要均符，正常出帧 [C5820][C7533]|仅翻转当件第一字节最低位，长度和尾部不变 [C659]|

每例核单行格式或完整帧、已查和已开文件序列及句柄释放。失败时不带实测数、不查后一件。旧请求登记按元记录核原发送版并另比存档文本行尾，不能将存档行尾推给主机文件 [C658][C659][C7533][C7556][C7559]。
## 2　前提与原始记录 [C650][C7012]
本目录的 records/limit.txt、上级 records/intake_assembly_q.txt 和本目录 records/prior_q3.txt 是范围、原单和前提核对原件。原 A 源码仅按清单比对。cache_build 只取统筹指定的发行单件，旧拒保持。原门另名同版。计划回执完成且摘要固定后才做新增验收一次，原输出及逐行差异另存 records，随交班附本会话底单。没有现场操作或耗卡 [C05][C411][C412][C413][C414][C618][C653][C655][C656][C657][C658][C659][C5820][C7165][C7175]。

SUPERSEDED-OK gate_all.py 核对工具按原安装接点已绑版本 [C05]。
SUPERSEDED-OK native_rows.py 原清单对应的普通源码 [C411]。
SUPERSEDED-OK ledger.py 原清单对应的普通源码 [C412]。
SUPERSEDED-OK semantics.py 原清单对应的普通源码 [C413]。
SUPERSEDED-OK model_adapter.py 原清单对应的普通源码 [C414]。
SUPERSEDED-OK ticket_q.py 前单已核的文证门入口，本单另名同字节 [C618]。
SUPERSEDED-OK map_q.py 只作原静态部署对照来源 [C620]。
SUPERSEDED-OK origins_q.py 原勘验流的接点及独立版本投影，不能接收新请求 [C621]。
SUPERSEDED-OK check_q.py 前单内存替身的结构来源，不执行旧项 [C622]。
SUPERSEDED-OK DEPLOYMENT_29Q.json 已收旧部署对照，不取实物 [C627]。
SUPERSEDED-OK PRIMARY_ASSEMBLY_29Q.md 本次仅第三项与共用条款 [C650]。
SUPERSEDED-OK CLAIMS_PRIMARY_ASSEMBLY_29Q.txt 第三项派发原回执 [C651]。
SUPERSEDED-OK intake_assembly_q.py 本轮接收脚本在上一级交接处 [C652]。
SUPERSEDED-OK intake_assembly_q.txt 本轮接单首证 [C653]。
SUPERSEDED-OK SHA256SUMS_CL131_A.txt 原 CL131 A 发布表，限定核本次导入关系 [C5820]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 原第四版核对纪律 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 第七版发行依据 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 沿本单指定的工程协调分工 [C7014]。
SUPERSEDED-OK cache_build.py 只用原 A 表对应的指定单件，先前异版仍拒 [C7165]。
SUPERSEDED-OK HANDOFF_29P.md 沿本岗已验版接 29Q，不替换旧拒或重作验收 [C7175]。
SUPERSEDED-OK CLAIMS_HANDOFF_29P.txt 本岗已验相邻回执 [C7176]。
SUPERSEDED-OK INSPECT_CL131_29Q.sh 原失败请求只作逐字比较，不再发送 [C7533]。
SUPERSEDED-OK HANDOFF_29Q.md 上一项版本出处和原权限边界 [C7534]。
SUPERSEDED-OK CLAIMS_HANDOFF_29Q.txt 原版本交接的回执 [C7535]。
SUPERSEDED-OK P06_CL131_FIVE_29Q.md 原单仅用于还原旧核验范围，旧令已用 [C7539]。
SUPERSEDED-OK CLAIMS_P06_CL131_FIVE_29Q.txt 原五件单的已用回执 [C7540]。
SUPERSEDED-OK meta.json 仅本单点名的旧号元记录，原退保留 [C7556]。
SUPERSEDED-OK stdout.txt 仅本单点名的旧号空输出 [C7557]。
SUPERSEDED-OK stderr.txt 仅本单点名的旧号空错流 [C7558]。
SUPERSEDED-OK request.txt 仅本单点名的旧号留存请求文本 [C7559]。

```claims
C05 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C411 | sha | T5\cl131_post_seed2_tools\tools\cl131\native_rows.py | a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa
C412 | sha | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C413 | sha | T5\cl131_post_seed2_tools\tools\cl131\semantics.py | ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289
C414 | sha | T5\cl131_post_seed2_tools\tools\cl131\model_adapter.py | 24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb
C618 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\ticket_q.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C620 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\map_q.py | 5aef4f45d491dde40ec56c3043fadf83a81a0ff042d234d829cb52eead710dcb
C621 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\origins_q.py | 2af256b92649b334a729ea2b30f5ac215c32d18b5b6d8a159975f61cc9b95efc
C622 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\check_q.py | ff29a61b5d8bd6db033443cdd68f7713b27b608bc5bc90ec4dae47163f2829c9
C627 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\DEPLOYMENT_29Q.json | 099eab9c1521c9b70d224043383e590af1b6e1273d6cbabe9cc3005548d8f199
C650 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_ASSEMBLY_29Q.md | dc1a3ca99df1510bb4f46e10c0ae3f44efb33641c4209ec1e770deaec375e2ee
C651 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_ASSEMBLY_29Q.txt | e99287d880c67f0daf88fd670ed5f37889dd53e40a9150ad737822e189188af9
C652 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\intake_assembly_q.py | 530e6132e385a4a64bde5fed295a2158419949d38d91e95cf64fbd8e5718e777
C653 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\records\intake_assembly_q.txt | 420aacedef32b38dd4f09b07584977426eb3d9ac23b6c10d1bcbee617097ec09
C654 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\prior_q3.py | c29b1e21b89652e6f592339650b4b40af84af179f7507804cbff62a8ebcbc171
C655 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\records\limit.txt | 766e170cdd94ee831ee9d5832178deee9c3b4bc3b44cbc54851e91f0d9db87f4
C656 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\records\prior_q3.txt | d154d79efed61312410d4568941b01a3e55fce50208dd4f53eeb248d0b8f721e
C657 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\ticket_q3.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C658 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\LOCATE_CL131_29Q3.sh | 6e6fc98aa6c2df14aafb92b50e547db6fdcc6fc2a4bf2f757d0e9feca140916f
C659 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\check_q3.py | f43fceb582bb19a9eed13de010f2cf14a625b853b7914e735506c04a5a9d49e0
C5820 | sha | T5\cl131_post_seed2_tools\SHA256SUMS_CL131_A.txt | ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7165 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\release131_29p_source\cache_build.py | fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2
C7175 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\HANDOFF_29P.md | b51dd88cf13b8db93a1cebd876cdbb9b06ac7fff028ffbb8c5a73acf375f584f
C7176 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\CLAIMS_HANDOFF_29P.txt | a7f598247c876870d5589dcf3bd2065377c3a8920caa5c63d36bfc0b502724b3
C7533 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\INSPECT_CL131_29Q.sh | fc8c025f01d572e747f1f67244549d82ecb3d0ad2d85c2a600a8d83e9a3df373
C7534 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\HANDOFF_29Q.md | 4e8e474855bcb553be55e26b0d13fedbc2b1c9cd53502cee26e1fa4e58642bb4
C7535 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\CLAIMS_HANDOFF_29Q.txt | 3775250d0c5f2e3654967f713c78b3b7d54b8756c597d9c78b1f7b84d15701b7
C7539 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CL131_FIVE_29Q.md | 148b51f4bd0eb383ed001efb0b350171173c2e49cf533aea53fb255eb915b70e
C7540 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CL131_FIVE_29Q.txt | c031869ac03e1a8d6bc09a5fed3e16c444857f788b2029febf7f79391e067049
C7556 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12861_10.4.42.241\meta.json | 36f480183eb258f355ef54d3b46426b7690af6070d121e0055f347a573ff3b23
C7557 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12861_10.4.42.241\stdout.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C7558 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12861_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C7559 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12861_10.4.42.241\request.txt | 37b14849dfb11322c35f6650de48598df0fd9da5c65508f778e1f0b63e416de7
```
