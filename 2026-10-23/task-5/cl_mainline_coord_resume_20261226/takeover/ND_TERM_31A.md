# P12 NDPNet 已核旧版模拟工作子定向停止令 [C7014][C9710]
Tier 1 - 错认会影响作业，原岗只限本号旧工作子 [C7012][C7600]。
Action: run
台北 2026-12-31 03:12 至 05:00 前受理 [C7600]。按本人原答及纪律 v4，核本令与相邻回执、原凭据、独占、未撤和本笔未用。只在原岗确认旧版无法按限时完成、已保留原记录及可复用部分、同号仍在且无冲突时受理，已退只作原终收 [C7600]。[C7012][C7013][C7014][C7015][C7186][C7187][C8432][C9198][C9199][C9710][C8564][C9167]
一、原保管岗沿 P12_ND_29Q11 原隔离口与核定保管调用，原独享实例 python -I -B -X utf8 $instanceQ 10.4.42.241 --script $exactF --timeout 90 --allow-term-own 单发，脚本仅限 term11.sh 第十六行单一占位用原受限 C37 绑定值替换 [C7600]。原审计、私页、命令与实际整件摘要原域独享，不交原值 [C7600]。[C8432][C9167][C9267][C7189][C9198][C9199][C9710]
二、仅按原脚本核父子、日志身份、代次、命令及状态，符合时只向工作子 TERM 一次 [C7600]。不动监督者、组或他人，不强杀，不开业务输入和真值，不重发，不含换版。报本次信号状态和原口真实退出，未确认真退则保留原口，歧义停报 [C7600]。[C9710][C9267][C9198][C9199]
SUPERSEDED-OK ssh_log.py 仅核原字节，原独享实例执行，不用共享日志 [C7189][C7600]。

```access
NOWRITE | pc | /home/thsxw/cl131/ # 原工具常量 [C7600]
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/ # 原工具常量 [C7600]
READ | 241 | /home
NOWRITE | 241 | /home # 原账户和原解释器及帮助丢弃 [C7600]
READ | 241 | /home/thsxw
NOWRITE | 241 | /home/thsxw # 原账户和原解释器及帮助丢弃 [C7600]
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python # 原账户和原解释器及帮助丢弃 [C7600]
READ | 241 | /home/thsxw/P12_ND_29O01
NOWRITE | 241 | /home/thsxw/P12_ND_29O01 # 核本号行政位置 [C7600]
READ | 241 | /home/thsxw/P12_ND_29O01/P12_ND_29Q11
NOWRITE | 241 | /home/thsxw/P12_ND_29O01/P12_ND_29Q11 # 仅本号行政标记和单份父端行政日志 [C7600]
READ | 241 | /proc
NOWRITE | 241 | /proc # 仅原定身份 [C7600]
READ | pc | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md
READ | pc | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\P12_WOMD_29A_EVIDENCE.md
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_WOMD_29A_EVIDENCE.txt
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\hold.ps1
RUN | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\hold.ps1
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\step_q6\step_q7\step_q8\bind8\c30\r2\issue\fix_f\q08\l\hold11.ps1
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\records\P12_ND_29Q11_30M_register.json
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\ND_RUN_30M_r2.md
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ND_RUN_30M_r2.txt
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_DT_ND_TERM_31A.json
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\step_q6\step_q7\step_q8\bind8\c30\r2\issue\fix_f\q08\l\term11.sh
RUN | 241 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\step_q6\step_q7\step_q8\bind8\c30\r2\issue\fix_f\q08\l\term11.sh
```

```claims
C7600 | plan | ND11_TERM.P1-P2
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C7189 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C7186 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_WOMD_29A_EVIDENCE.md | 7934849f84ef09d9559d1dd019a184446aac8ed7f40762765597c0f86d8ccf2e
C7187 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_WOMD_29A_EVIDENCE.txt | df9adb94178c96ca24080acb6abd5222da74cea67f4459ddbc0a5b560d37f791
C8432 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\hold.ps1 | 86af900254369e16782c251ab5a24c9e625129f81040656ff477fe22d5a717ce
C9167 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\step_q6\step_q7\step_q8\bind8\c30\r2\issue\fix_f\q08\l\hold11.ps1 | 7f64f035a8ca365d59ce2cd903e877b02265de9405f698e1d6e7422e13f77ad9
C8564 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\P12_ND_29Q11_30M_register.json | 2ac373141a056b1067638ba4fd0150a3562f5c78189535a49fd4c1a53f0027f0
C9198 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ND_RUN_30M_r2.md | 871ba35c1311176342cfd1e5fea80885b088371055c1a546f6ec8e8a82c04aad
C9199 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ND_RUN_30M_r2.txt | cc7789611b034220d648035e42693a1f8762b492fa9a1795954363e69c20b8e2
C9710 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_DT_ND_TERM_31A.json | 4a1e0aef702ae6c544e1fc2f94b646a938c82fff2e8480f087047da960eff849
C9267 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\step_q6\step_q7\step_q8\bind8\c30\r2\issue\fix_f\q08\l\term11.sh | 210524c3c451d591f96931bdf41b3bf673be9f53dfb1ab179c17e2f35edb9ca2
```
