# P12　241 本账户可用量只读核实　P12Q-29O01 [C4038][C5800][C6196]
Tier 1 - 只回计费状态和可用量，禁止探测任何其他账户或作业 [C13][C6996]。
Action: run
台北 2026-12-29 14:48。我批准 118 环境原岗，接到实名交口起一小时内受理一次。第七版两技能、核对纪律 v4、先核第零步。核无相同采集、并发短口、撤回或冲突，原两长时演练继续。共用日志由统筹保管。仅 241 本账户原前台，不写站，不开输入，未涉及数据、标签或业务控制 [C13][C27][C1800][C4038][C5800][C6196][C6576][C6627][C6645][C6646][C6996]。
1. 从 T5 用 python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script C6643原件绝对路径 --timeout 90。仅 C6643 原请求 [C6643][C6996]。首句帮助丢弃，禁卡，原解释器禁写导入，首尾核同一本账户原家目录，只读本目录所在卷与适用限额，用户与组只限原身份，项目只取启用状态；不列名、不写入、不查其他账户或进程。仅原程序限定的内核、架构和命令编号，不增权 [C6643][C6996]。原候选新增二十四项只验证本机替身，现场须独立核实 [C3895][C6576][C6633][C6634][C6643][C6645][C6646][C6647][C6648][C6996]。
2. 核请求、两流、元记录、真退零、空错、scope、同一主机与目录、计时、两维盘面与三类计费状态；明示未知按未知，缺值不填。原帧只作本次行政观察，policy 仍须另核，不替临发实时容量和调度。任何异常或不明均原号保全停报，不改命令或重试。完成先回编号和实际退出、交还，再附本次正式交班、前提、扫描，不影响未完成的其他本机项 [C6576][C6577][C6634][C6643][C6645][C6648][C6996]。
首版仅因两处计划引用不在同句退回，本版就地补引，保留原件，未发站，原命令和核收要求不变 [C6651][C6996]。

```access
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/  # [C3895] ssh_log.py:12,36-58 literals only [C4954]
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/  # [C3895] ssh_log.py:12,36-58 literals only [C4954]
READ | 241 | /home/thsxw
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10
READ | 241 | /dev/null
RUN | 241 | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\P12_HOME_EFFECTIVE_29O.sh
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
WRITE | pc | T5\cl_mainline_coord_resume_20261226\takeover\records

NOWRITE | 241 | /home/thsxw  # account metadata only or discard [C6643][C6996]
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python  # account metadata only or discard [C6643][C6996]
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10  # account metadata only or discard [C6643][C6996]
NOWRITE | 241 | /dev/null  # account metadata only or discard [C6643][C6996]
```
SUPERSEDED-OK ssh_log.py 原站既定渠道，第 12 行两处路径是命令检查字串，只可读本机原程序中的两个常量。两处实目录禁止访问。第 36–58 行写出仅在本机审计目录 [C4954]。其他专项版本不适用 [C3895][C4201]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3895 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4201 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12765_10.4.42.241\meta.json | cbebeea7bdfc069fbb0e933c7e287ae674ad63282a6d0ef9ee059bf00c38c474
C5800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C6196 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945
C6576 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\HANDOFF_QUOTA_O.md | 4ab1c7ed5b9ef71bf105f1671d161e000d73976750daf3d46a449b436967730e
C6577 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\CLAIMS_HANDOFF_QUOTA_O.txt | ed240286f16c164022e9dc513fc933cf3b62e090f5d38d03e33cf2dce6cc73bc
C6627 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_PREP_LIVE_LINKS_29O.md | 71dab0e3cdd06edab71606e4262862c4d4160c4b21691e436d59461e08fde57d
C6633 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12849_10.4.42.241\meta.json | 08d68d4687a7712ff5f71562597bb9dcc247a746e7eeca7e424b16b61858936c
C6634 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12849_10.4.42.241\stdout.txt | a1523650499afa083c6efbe1e6f1d5690e45a09edcd65d3929441d3a468c8d47
C6643 | exec | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\P12_HOME_EFFECTIVE_29O.sh | 064507542809db0db5c9b89d55912ac5a472ba89db2737b21d1b3e6adf6e5ec8
C6645 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\PLAN_HOME2.md | 95663752bdf1f69d70f06f67f52fe57200c08a6527229e77e614d89b3fb0b64a
C6646 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\CLAIMS_PLAN_HOME2.txt | 4e1c1838740c9dec1fc7196f83394eb013771898fd081f7040c4684d66f10ddc
C6647 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\accept_home2.py | b3fe8fb1c0a17119ebba04121efd037b88d167c1f6d0717cb5cc9d06abd6d1ab
C6648 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\records\accept_home2.txt | 3679d352abe3a702403df3f43ded10e3154b2d11fdbfd08ef8618994ed40f7a1
C6651 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_HOME_OBSERVE_29O.txt | 4d583a032dd6f54717a84092bfd305e14142cfe9db213696d9113d335575dee3
C4954 | plan | LOG.P1-local-only
C6996 | plan | P12Q-29O01.P1-P2
```
