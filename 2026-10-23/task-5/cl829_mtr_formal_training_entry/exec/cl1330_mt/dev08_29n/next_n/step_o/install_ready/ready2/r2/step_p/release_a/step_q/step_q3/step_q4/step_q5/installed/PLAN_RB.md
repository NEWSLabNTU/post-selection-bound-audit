# P06 版本岗交还后独核计划 [C730][C731]
Tier 1 - 错收会影响版本归属，可退回原证，保留原号 [C730]。
Action: none

## 0　第零步 [C730][C731]
按第七版两技能，版本依据为 T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv [C7013]。核对纪律 v4 [C7012]。回执末行和填时后摘要均符，原交还与本岗分工未见相反证据。只核统筹已交原号 #12867，外退用同一会话实名交还原话，本岗无现场权限，也不对其他岗当值作推断。第二阶段修订另办 [C732][C733][C781][C782][C784][C7708][C7709]。

## 1　验收计划 [C730][C692][C693]
单次调用同版 readback_4.py 330b18bb6b04c733c98780fdb966636c4bb17cdb7f80a5979690a9df3577065b [C7721]。沿原计划、原演练正反例，不再造例或接站。原三摘要仅取填时后原单，原流从实号取。输入限行政记录、原发布及普通代码，输出只落本机 records，不能作开跑依据 [C691][C692][C702][C7695][C7696][C7720][C7722][C7719][C782]。

|核对程序 [C785]|来源和预期 [C730]|正例 [C7721]|单改拒例，复用原验收 [C702]|
|---|---|---|---|
|verify_rb.py a367404d29f10a537f0ce25f17656e1a6cfbacaf119e6808aa869831b72e65b9 [C785]|本号、主机、台北起止、交还外退和元信息内退均符，原口仅静核 [C7189][C782][C730]|两退均为零且只收原号 [C7721]|仅改票号或任一退，各拒 [C691][C702]|
|verify_rb.py a367404d29f10a537f0ce25f17656e1a6cfbacaf119e6808aa869831b72e65b9 [C785]|原请求 LF 及独立发布、包、八源码保持，存档文本仅依原口认 LF 或对应 CRLF [C7189][C7695][C7696][C7720]|独立三摘要与八件齐 [C7719][C7721]|仅改请求、表、包或成员之一各拒 [C691][C702]|
|verify_rb.py a367404d29f10a537f0ce25f17656e1a6cfbacaf119e6808aa869831b72e65b9 [C785]|两流元信息相符，实帧逐字等于八源码重建及事前预期，错流为空 [C7719][C7721][C7722]|仅静态八件，授权为假 [C7721]|仅截断输出或加一错字节，各拒 [C691][C702]|

## 2　前提与扫描 [C7012][C730]
只核指定的四个原号文件，实际调用与前提底单、原输出和命令扫描随交接，原门及工具同版 [C05][C783][C785][C782]。

SUPERSEDED-OK gate_all.py 核对工具按原安装接点已绑版本 [C05]。
SUPERSEDED-OK native_rows.py 原清单对应的普通源码 [C411]。
SUPERSEDED-OK ledger.py 原清单对应的普通源码 [C412]。
SUPERSEDED-OK semantics.py 原清单对应的普通源码 [C413]。
SUPERSEDED-OK model_adapter.py 原清单对应的普通源码 [C414]。
SUPERSEDED-OK ticket_4.py 原发布与已验流程只作接收前提，未重做 [C687]。
SUPERSEDED-OK verify_4.py 原发布与已验流程只作接收前提，未重做 [C691]。
SUPERSEDED-OK PLAN_PACK4.md 原发布与已验流程只作接收前提，未重做 [C692]。
SUPERSEDED-OK CLAIMS_PLAN_PACK4.txt 原发布与已验流程只作接收前提，未重做 [C693]。
SUPERSEDED-OK verify4.txt 原发布与已验流程只作接收前提，未重做 [C702]。
SUPERSEDED-OK P06_8_INSTALL_29Q5_r3.md 原令及第零步，以交还后版本岗独核范围为限 [C730]。
SUPERSEDED-OK CLAIMS_P06_8_INSTALL_29Q5_r3.txt 原令及第零步，以交还后版本岗独核范围为限 [C731]。
SUPERSEDED-OK intake_29q5.py 原令及第零步，以交还后版本岗独核范围为限 [C732]。
SUPERSEDED-OK intake_29q5.txt 原令及第零步，以交还后版本岗独核范围为限 [C733]。
SUPERSEDED-OK __init__.py 同一 A 表的原包入口 [C5821]。
SUPERSEDED-OK common.py 同一 A 表的 common [C5822]。
SUPERSEDED-OK scoring.py 同一 A 表的 scoring [C5823]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 原第四版核对纪律 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 第七版发行依据 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 原令及第零步，以交还后版本岗独核范围为限 [C7014]。
SUPERSEDED-OK owner_primary29h.json 原令及第零步，以交还后版本岗独核范围为限 [C7015]。
SUPERSEDED-OK cache_build.py 只用原 A 表对应的指定单件，先前异版仍拒 [C7165]。
SUPERSEDED-OK ssh_log.py 原口程序静核存档格式，未调用 [C7189]。
SUPERSEDED-OK P06_RELEASE_ISOLATED_29Q4.md 原令及第零步，以交还后版本岗独核范围为限 [C7668]。
SUPERSEDED-OK CLAIMS_P06_RELEASE_ISOLATED_29Q4.txt 原令及第零步，以交还后版本岗独核范围为限 [C7669]。
SUPERSEDED-OK INSTALL_CL131_29Q4.sh 原发布与已验流程只作接收前提，未重做 [C7695]。
SUPERSEDED-OK RELEASE_4.json 原发布与已验流程只作接收前提，未重做 [C7696]。
SUPERSEDED-OK THREE_4.txt 原发布与已验流程只作接收前提，未重做 [C7697]。
SUPERSEDED-OK PACK_READY_4.md 原发布与已验流程只作接收前提，未重做 [C7708]。
SUPERSEDED-OK CLAIMS_PACK_READY_4.txt 原发布与已验流程只作接收前提，未重做 [C7709]。
SUPERSEDED-OK CONTACT_4.json 原发布与已验流程只作接收前提，未重做 [C7719]。
SUPERSEDED-OK CL131_A_8.zip 原发布与已验流程只作接收前提，未重做 [C7720]。
SUPERSEDED-OK readback_4.py 原发布与已验流程只作接收前提，未重做 [C7721]。
SUPERSEDED-OK EXPECTED_4.txt 原发布与已验流程只作接收前提，未重做 [C7722]。

```claims
C05 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C411 | sha | T5\cl131_post_seed2_tools\tools\cl131\native_rows.py | a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa
C412 | sha | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C413 | sha | T5\cl131_post_seed2_tools\tools\cl131\semantics.py | ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289
C414 | sha | T5\cl131_post_seed2_tools\tools\cl131\model_adapter.py | 24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb
C687 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\ticket_4.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C691 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\verify_4.py | 191e252838cae795e3c7b9a1611d727278d619f1a947d1f744d1f7e1570f2c2c
C692 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\PLAN_PACK4.md | c8e9202bf980a63b6d19f4c4b22b78c656eb08377276c22c243869e2032e607c
C693 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\CLAIMS_PLAN_PACK4.txt | 147c5060a0d28950f3a6f100fe6fd8f8748b327f7fa68d58b04236e76f764ffd
C702 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\records\verify4.txt | b04a4627b5247d2b9491379e9cb824c0a3bd0d6cae2dc84393ad090b069fc6ba
C730 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_8_INSTALL_29Q5_r3.md | 8dce800aa7736a1e5def2943051682ec0af73aa8317fe24c7777cb366bea4329
C731 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_8_INSTALL_29Q5_r3.txt | c9cb2eb9f0fd4c1cb31f9ce9bfd757a1382b5f302b6db58c12528571abf51d2e
C732 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\intake_29q5.py | 8945feead0bf68c9cf896e495505b84f06c5247142040cd08aa7b0f2431f8f9e
C733 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\records\intake_29q5.txt | d42fd872bb9e9e6e2a9f939cec9a7139c3912f39d53d7be662a06c2c24c18655
C781 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\installed\prep_rb.py | 0803748addebb829ee297dfca961ce4d6ba73478cc4791eba623202079744783
C782 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\installed\records\return.txt | 62f4cbc64de4298a2cf173ba792c8157da284717370e405d2f6c305ea49bae87
C783 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\installed\ticket_rb.py | a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b
C784 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\installed\records\prep_rb.txt | 2bca6459fdc75c64e7ceb1c4a2786cefff131963148a165d2d52de3cb854037d
C785 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\installed\verify_rb.py | a367404d29f10a537f0ce25f17656e1a6cfbacaf119e6808aa869831b72e65b9
C5821 | sha | T5\cl131_post_seed2_tools\tools\cl131\__init__.py | 989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126
C5822 | sha | T5\cl131_post_seed2_tools\tools\cl131\common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C5823 | sha | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C7165 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\release131_29p_source\cache_build.py | fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2
C7189 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C7668 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_RELEASE_ISOLATED_29Q4.md | b32a1c18171232d85de1908313a1e15434505debc62b0e7a8a8d749476bd9b38
C7669 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_RELEASE_ISOLATED_29Q4.txt | 2c72a77cc789c52c1d2ca6c175279ba2ec45ad92bb64eb949e24a8b86c93d9d2
C7695 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\INSTALL_CL131_29Q4.sh | e71a41d0580a722937fe457a60af5e02c5af38e156e304f9a84dff211eae38a1
C7696 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\RELEASE_4.json | 06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8
C7697 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\THREE_4.txt | 1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0
C7708 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\PACK_READY_4.md | 1fef9fa2a2d1796c5fea841215cd4d1208aeb04ea87e4cf172b77ba817132408
C7709 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\CLAIMS_PACK_READY_4.txt | b032d85af2db12743f248c8e837e5ff893d998e28717a5d90f4015ff2ede6e2e
C7719 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\CONTACT_4.json | 9b13e68288e729edefabbbacd76b2f367dc9c7f3677ee81c1fb1f545ed02af14
C7720 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\CL131_A_8.zip | 84e84f090e53b91a885dff522db28a31123905d7545a926fdd3af7cb0945f3e7
C7721 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\readback_4.py | 330b18bb6b04c733c98780fdb966636c4bb17cdb7f80a5979690a9df3577065b
C7722 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\EXPECTED_4.txt | 5c9bfd09404a6da340b1f3215acdd96b5c85060592c9e819dea5d4e65d206940
```
