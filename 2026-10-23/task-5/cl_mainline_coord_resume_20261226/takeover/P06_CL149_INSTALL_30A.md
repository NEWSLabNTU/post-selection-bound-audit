# P06 开发 06、07 共用 CL149 单件软件部署 30A [C7014][C7810]
Tier 1 - 限普通软件一次独立落位，失败原地留证 [C7810][C7012]。
Action: run
台北 2026-12-30 10:38。统筹批准原环境岗一笔新建软件和原版本岗本机核回 [C7810]。本单保留 12867 原八件，现场只做 CL149 静态候选部署，并行补生产端定义，未核齐前不得启用读取 [C7810]。[C7814][C7815][C7934][C7935][C7936][C7937][C8150][C8151][C8152][C8153][C8121][C8122]
1. 沿第七版双技能和 v4 第零步核填时全文、相邻回执和原证，实名交口后一小时内核原请求未占、未撤回、没有同号在途后独占执行一次 [C7810]。当班软件余量内含四 MiB 三十二节点，不重复扣，复用原共用审计，由统筹保管 [C7810]。从 T5 执行 python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script INSTALL_CL149_7.sh原绝对路径 --timeout 90 [C7810]。[C7012][C7013][C7015][C7189][C877][C897][C8150][C8151][C8152][C8153][C8121][C8122]
2. 原 LF 不改。首句帮助丢弃，禁卡禁转储，系统隔离解释器仅用标准库，核主机、账号、父目录、字节和空间，新建一个专目录及一个文件，同一原字节读回，枚举仅新目录 [C7810]。源程序 8172 字节，未授予执行该门、读取业务或输入、标签、评分、改权、重装或覆盖许可 [C7810]。[C877][C878][C7936][C7937][C876][C897]
3. 环境岗核原命令、真实元记录、双流、内外退零且错误流空、输出与原定全文一致，即报原号归还 [C7810]。版本岗据同一原证和独立请求、源码与发行三摘要，在本机调用 route_7.readback，静态核收只认 STATIC1_ONLY [C7810]。异常保留原实证，停报不重发。各岗交原命令和前提、交接及有效回执 [C7810]。[C870][C877][C878][C7936][C7937][C897][C873][C876][C8150][C8151][C8152][C8153][C8121][C8122]
SUPERSEDED-OK ssh_log.py 仅用原口，两个常量仅是本地保护字串，不访问所指目录 [C7189][C7811]。
```access
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/ # local guard only [C7811]
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/ # local guard only [C7811]
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\INSTALL_CL149_7.sh
RUN | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py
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
READ | 241 | /home/thsxw/cl829_mtr_scoring/p06_cl149_29q7_01
WRITE | 241 | /home/thsxw/cl829_mtr_scoring/p06_cl149_29q7_01
READ | 241 | /home/thsxw/cl829_mtr_scoring/p06_cl149_29q7_01/cl149_gate.py
WRITE | 241 | /home/thsxw/cl829_mtr_scoring/p06_cl149_29q7_01/cl149_gate.py
```
```claims
C7810 | plan | P06-30A.P1-P3
C7811 | plan | LOG.P1-local-only
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C7189 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C870 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4
C873 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\PLAN_LINK7.md | 561eaa564061a12897f5dc1aa188ff85e4b4fe140d1e790d663f0f7de96d9f4d
C876 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\records\verify_7.txt | bfb640a7ad0ab634b64a2fccd582ab54cc32e08a994f48ee51e2678c5cd269b1
C877 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\INSTALL_CL149_7.sh | 6ca67fdfbe35ec9df901677704e89c5823699c6914c32301e565b98e6ee5694e
C878 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\EXPECTED_7.txt | e3532836723c10b8a12bbf12bc1a10085af7627e544da496c8981037fb52c836
C897 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\CONTACT_7.json | 0b34af9cdd2d173a3459413991bbcf964082907416358dce3fb4efc2f01fbb44
C7814 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\installed\HANDOFF_RB_12867.md | 6fe00dddcd8441ddcbeba5b319071905194544179f44bd6f0c06db9461dcea39
C7815 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\installed\CLAIMS_HANDOFF_RB_12867.txt | c55f224bcde6a590df1bd7aaf56baf62781e03ce1bb91ab3c52de85d531452de
C7934 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\HANDOFF_CL149_6.md | 5c282dd766831a18eadb04d3ce5667003ffd4b9d54040dc7a28610744af49906
C7935 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\CLAIMS_HANDOFF_CL149_6.txt | edbd77abb39aa09c110e8d9c193e219f7ba24eed1bafeb10c69923bb29861709
C7936 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\cl149_gate.py | 04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14
C7937 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\PUBLICATION_6.json | 87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a
C8150 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\HANDOFF_CL149_7.md | b1be97780f61093f01aa143674f36f30e798aa74d15df19dc7efbe902fbf556d
C8151 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\CLAIMS_HANDOFF_CL149_7.txt | 9da8e507b5d831d4aefa5ede68fbc71395b6e9dd3a43f1e8e13385845e1a5ac5
C8152 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CLOSURE_29Q7.md | 889e2c960834cd95bb0f383e08ab9b23cc0d1e27f14bc1367b07a571e8fa8abf
C8153 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CLOSURE_29Q7.txt | 3051fcae3fe53e1f4c8bb995310487a88debe97505f87c093aef0f2be7b3df9d
C8121 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12873_10.4.42.241\meta.json | be56e31ab72217de3f774bb56e64ce7416c9833fd8553da9540e1ed178f6134f
C8122 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12873_10.4.42.241\stdout.txt | 7be1fcc96666ae9bce58a4b9e54d1eb1951afff23111a887cfd2971b35143fbd
```
