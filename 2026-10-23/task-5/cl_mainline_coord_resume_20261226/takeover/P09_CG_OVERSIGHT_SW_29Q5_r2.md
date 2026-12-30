# P09 监督软件独立实装 [C7014]
Tier 1 - 只装软件，错误则隔离保留 [C7820]。[C7012]
Action: run
台北 2026-12-29 23:18。原 142 程序岗办理，独立岗仅在交还后用本机对应新号的三件行政记录核实 [C7820]。首稿因本句缺计划标记留拒，权限不变 [C7820]。统筹批准在原根新增独立目录并保留共用项，限软件 [C7820]。正式监督仍取决于独立身份及服务，留出等待 CG(F0) 的决定不变 [C7820]。[C7012][C7013][C7234][C7235][C7693][C7694][C7757][C7758]
1. 统筹实名交 241 共用口给原程序岗后六十分钟内独占受理 P09_DEV_CG_29Q_SW02 一次，按两技能、v4 全文先核第零步、相邻回执、未占、主机身份、无冲突在途及撤回，保留四 MiB 六十四节点额外空间。允许普通软件和本次安装行政原文入本次共用审计，先核无研究或私人材料 [C7820]。[C7755][C7756][C7757][C7758][C7693][C7694][C7677][C7676][C7678][C7013][C7012][C7700][C7701]
2. 在 T5 由原岗执行 python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script install_oversight_once.sh原绝对路径 --timeout 600，严限原请求 40605 字节。原首句只取设备编号并丢弃，环境隔离解释器核主机、解释器、原账户及包元数据和 RECORD，目录身份与原二十一项软件。十六共用模块从原树取得，唯一新增为 oversight 及独有模块四件与清单共五件 31215 字节，逐件核回，不改旧件和权限 [C7820]。[C7759][C7757][C7758][C7760][C7755][C7756][C7693][C7694][C7631][C7189]
3. 严核原命令、编号、双流、元记录、真退，双零退、空错及唯一 CL812_SOFTWARE_ONLY，核身份、软件树、两清单及共用项 [C7820]。先报实退交还，再交前提、扫描和回执。异常保留停报。本单禁开数据、开发输入、留出、标签、拟合、评分或新监督服务，不含后续独立 verify [C7820]。[C7757][C7758][C7759][C7760][C7189][C7693][C7694]
SUPERSEDED-OK ssh_log.py 仅原共用审计，第十二行路径为检查常量，特殊实例不适用 [C7820]。其余同名程序一律按本次绑定版本，不动首装 [C7820]。[C7189][C7757][C7758]

```access
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/  # ssh_log.py:12,36-58 literal only [C7820]
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/  # ssh_log.py:12,36-58 literal only [C7820]
CHECK | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log  # number directory names and this invocation only [C7820]
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log  # fresh numbered directory and append index.jsonl [C7820]
READ | 241 | /home/thsxw  # host_q2.py:132-153 only parent identity and directory fd [C7820]
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python  # host_q2.py:97-113 [C7820]
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10  # host_q2.py:97-113 [C7820]
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages  # host_q2.py:97-113 [C7820]
WRITE | 241 | /dev/null  # install_oversight_once.sh:3 discard only nvidia-smi device indexes [C7820]
READ | pc | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\install_oversight_once.sh
RUN | 241 | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\install_oversight_once.sh
READ | 241 | /home/thsxw/wf_cg_dev_29o_a01
READ | 241 | /home/thsxw/wf_cg_dev_29o_a01/software
NOWRITE | 241 | /home/thsxw/wf_cg_dev_29o_a01/software # verified before installation [C7820]
WRITE | 241 | /home/thsxw/wf_cg_dev_29o_a01/oversight
READ | 241 | /home/thsxw/wf_cg_dev_29o_a01/oversight
```

```claims
C7820 | plan | CGP09-SW02.P1-P3
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7234 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ASK_P09_CG_DEV_ONLY_29O_r3.md | b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370
C7235 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt | ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92
C7693 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\HANDOFF_SW01.md | ba6aea5b50ad4e725fd14f463e5fbb363ccc0c19f06f5f700e5aab43a9a49d1b
C7694 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\CLAIMS_HANDOFF_SW01.txt | dcd75fbffbbab0ef17054be4aeff8cfb455f7e0511e9afc40674e644d13a2da7
C7757 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\HANDOFF_CL812_SW_Q5.md | 8a0cd7152325337dd9a57cecdd0dadba181ba25cc06647ae4b7bbe209e558e37
C7758 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\CLAIMS_HANDOFF_CL812_SW_Q5.txt | 98ec4c2ef66515c4cfe6855bf063071c7af9ee4a553d0c4dff76e8f3e4b793a4
C7755 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\HANDOFF_INSTALL_CL812_Q4_r2.md | fd9d51deca61f7d84fa96861e2b7bc792d9ee73dde37d761c3e8d19f7fd46fbe
C7756 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\CLAIMS_HANDOFF_INSTALL_CL812_Q4_r2.txt | b31d98884f4862b4e6c2adac0efdfa1fa81c3263000ba235743a1d5c837e0c41
C7677 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12863_10.4.42.241\meta.json | 48ed97e81f6f5aacc22dd668ec5fcb5c44b0d8313de4144c6c8d2a0acd8a839e
C7676 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12863_10.4.42.241\stdout.txt | 077ce03045789ee410caed0ce90b1de54cb0240061635dc0822acdb314573a38
C7678 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12863_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C7700 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12866_10.4.42.241\meta.json | 711cc31c1fa8b436c18d10f28eb623b0cdabfdb29de94145ce8b77947e9c822e
C7701 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12866_10.4.42.241\stdout.txt | be7c35174facfe6a54e97608905f3082b322e3460e0ba165bb55cfd84808710b
C7759 | exec | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\install_oversight_once.sh | 2e5e440cc215ab6c20de45c0e7efc36743a4fd6c9629d00ba093b567d0908f1e
C7760 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\records\build5.txt | b96f79603f2953735e65761a522039bf425fd3cdbaac0175c9167ffe3cee0e41
C7631 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\host_q2.py | 490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7
C7189 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
```
