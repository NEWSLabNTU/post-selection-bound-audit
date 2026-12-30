# P06 第四版 A 八件独立落位 [C7014]
Tier 1 - 一次新建普通软件，异常隔离并留置 [C7810]。[C7012]
Action: run
台北 2026-12-29 23:11。我批准原环境岗仅做下述一笔独立安装，交还后由版本岗据原证本机独核 [C7810]。旧机件长度差异保留不动 [C7810]。[C7014][C7015][C7668][C7669][C7654][C7655][C7656]
1. 按两技能第七版和 v4 第零步，核全文、相邻回执、主机、原岗、未占、无撤回无在途和原授权，实名交还共用口给环境岗后一小时内受理一次。单独预留四 MiB 和三十二节点，计入当班同卷未兑现。只允许由 T5 执行 python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script INSTALL_CL131_29Q4.sh原绝对路径 --timeout 90，日志由统筹保管 [C7810]。[C7012][C7013][C7708][C7709][C7695][C7189][C7106][C7701][C7700]
2. 严格原 LF 请求，不加参数。首句只取帮助并丢弃，禁卡和转储，隔离系统解释器只用标准库，核账户、父链、原归档和空间后在新位置排他新建两目录与八件并逐字读回，只列本次新建两目录。禁开旧件、研究或模型、数据、账、标签或评分，禁导入新软件，禁改权限 [C7810]。[C7695][C7720][C7696][C7697][C7708][C7709]
3. 主机原号、前后时刻、命令、双流、空错与内外真退零均符，八件原文和预期全文核符后仅收静态软件，先回短口及实证 [C7810]。版本岗在交还后按 readback_4.py 及独立三摘要核实，禁止将预期代实证 [C7810]。失败保留原号、残件和首错位置，不再发送。各附命令和前提及有效回执 [C7810]。[C7708][C7709][C7721][C7719][C7722][C7695][C7720][C7696]
SUPERSEDED-OK ssh_log.py 沿原共用口，常量只属本机字串，其他受托实例不适用 [C7811]。旧版程序不混用，readback_4.py 只在本机版本岗核对 [C7810]。[C7189][C7708][C7709][C7721]

两次漏同行引用均留拒，仅补原计划引用 [C7810]。第二阶段的本机导入候选另修，不进入本次安装 [C7810]。
```access
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/ # local guard only [C7811]
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/ # local guard only [C7811]
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\INSTALL_CL131_29Q4.sh
RUN | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\readback_4.py
READ | 241 | /
NOWRITE | 241 | / # chain only [C7810]
READ | 241 | /home
NOWRITE | 241 | /home # chain only [C7810]
READ | 241 | /home/thsxw
NOWRITE | 241 | /home/thsxw # chain only [C7810]
READ | 241 | /home/thsxw/cl829_mtr_scoring
NOWRITE | 241 | /home/thsxw/cl829_mtr_scoring # chain only [C7810]
READ | 241 | /usr/bin/python3
NOWRITE | 241 | /usr/bin/python3 # chain only [C7810]
READ | 241 | /dev/null
NOWRITE | 241 | /dev/null # chain only [C7810]
READ | 241 | /home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01
WRITE | 241 | /home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01
READ | 241 | /home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01/cl131
WRITE | 241 | /home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01/cl131
READ | 241 | /home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01/cl131/__init__.py
WRITE | 241 | /home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01/cl131/__init__.py
READ | 241 | /home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01/cl131/common.py
WRITE | 241 | /home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01/cl131/common.py
READ | 241 | /home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01/cl131/scoring.py
WRITE | 241 | /home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01/cl131/scoring.py
READ | 241 | /home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01/cl131/cache_build.py
WRITE | 241 | /home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01/cl131/cache_build.py
READ | 241 | /home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01/cl131/native_rows.py
WRITE | 241 | /home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01/cl131/native_rows.py
READ | 241 | /home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01/cl131/ledger.py
WRITE | 241 | /home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01/cl131/ledger.py
READ | 241 | /home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01/cl131/semantics.py
WRITE | 241 | /home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01/cl131/semantics.py
READ | 241 | /home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01/cl131/model_adapter.py
WRITE | 241 | /home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01/cl131/model_adapter.py
```

```claims
C7810 | plan | P06Q5.P1-P3
C7811 | plan | LOG.P1-local-only
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C7668 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_RELEASE_ISOLATED_29Q4.md | b32a1c18171232d85de1908313a1e15434505debc62b0e7a8a8d749476bd9b38
C7669 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_RELEASE_ISOLATED_29Q4.txt | 2c72a77cc789c52c1d2ca6c175279ba2ec45ad92bb64eb949e24a8b86c93d9d2
C7654 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12862_10.4.42.241\stdout.txt | 0abc0c5e1e9b4b38024cc85b3de6fc2a02cd99dd35d24121a7fcd1ec801f98ce
C7655 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12862_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C7656 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12862_10.4.42.241\meta.json | 96d8a09f1f746290cafc6d7dc192dfea75b4cc86c4646ae131b4e1cdf0141ffc
C7708 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\PACK_READY_4.md | 1fef9fa2a2d1796c5fea841215cd4d1208aeb04ea87e4cf172b77ba817132408
C7709 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\CLAIMS_PACK_READY_4.txt | b032d85af2db12743f248c8e837e5ff893d998e28717a5d90f4015ff2ede6e2e
C7695 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\INSTALL_CL131_29Q4.sh | e71a41d0580a722937fe457a60af5e02c5af38e156e304f9a84dff211eae38a1
C7189 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C7106 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 8eb58dcaf910e6542f8619d8f5ef366b7441be9d5b88f9babc9edec84ee9d104
C7701 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12866_10.4.42.241\stdout.txt | be7c35174facfe6a54e97608905f3082b322e3460e0ba165bb55cfd84808710b
C7700 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12866_10.4.42.241\meta.json | 711cc31c1fa8b436c18d10f28eb623b0cdabfdb29de94145ce8b77947e9c822e
C7720 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\CL131_A_8.zip | 84e84f090e53b91a885dff522db28a31123905d7545a926fdd3af7cb0945f3e7
C7696 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\RELEASE_4.json | 06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8
C7697 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\THREE_4.txt | 1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0
C7721 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\readback_4.py | 330b18bb6b04c733c98780fdb966636c4bb17cdb7f80a5979690a9df3577065b
C7719 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\CONTACT_4.json | 9b13e68288e729edefabbbacd76b2f367dc9c7f3677ee81c1fb1f545ed02af14
C7722 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\EXPECTED_4.txt | 5c9bfd09404a6da340b1f3215acdd96b5c85060592c9e819dea5d4e65d206940
```
