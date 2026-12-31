# P12 31H DenseTNT 并行起跑即期核实一次 [C7014]
Tier 1 - 241 当班资源读数，仅授权环境原岗，不读研究输入 [C7300]。[C7012]
Action: run
台北 2026-12-31 15:18:51。[C7014][C7300]
本人指定 118 原岗量、我独核。现批准 118 环境原岗在我实名交口后一小时内单独执行下述一次，按第七版双技能及纪律 v4 核零步、填时字节与相邻回执、原口未占用、无同单在途或撤回。本次只为DenseTNT 31B03 计本次资源实额，NDPNet 十三号按原额度继续，旧量不重用 [C7300][C9089][C9090][C8949]。各在跑照常。先交实际测量，不等预算适配收尾。[C7015][C7012][C7013][C7190][C7191][C7193][C7194]
由 T5 执行 python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script T5下原件的绝对路径 --timeout 90。唯一脚本是 combined_29p.sh [C7106][C7300]。原包装器共用日志由我保管，以原 SSH 实退和双流为准。[C7106][C7189][C7107][C7108]
仅原脚本限定的帮助首句和本账户原目录盘面、计费适用性、当前登录自身的资源限制及所属控制组、内存与调度可用量 [C7106][C7300]。禁卡、禁写站、禁取研究输入、禁看其他账户或作业。不传成员和目录列表。不明计费保留未知。不改命令。[C7106][C7190][C7191][C7179][C7180]
核请求原摘要、元记录、空错、实退和行政量，异常保留原号报告。成功只回实量与原证，复用既有交接和命令依据。这一口不含运行许可，原决定按时点适用，资源额在当次受理时复核。[C7106][C7189][C7179][C7180][C7096][C7097]
```access
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/  # [C7189] ssh_log.py:12,36-58 literals only [C7189][C7301]
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/  # [C7189] ssh_log.py:12,36-58 literals only [C7189][C7301]
READ | 241 | /proc/meminfo
NOWRITE | 241 | /proc/meminfo  # delegated scope only [C7106][C7300]
READ | 241 | /proc/self/mountinfo
NOWRITE | 241 | /proc/self/mountinfo  # delegated scope only [C7106][C7300]
READ | 241 | /proc/self/cgroup
NOWRITE | 241 | /proc/self/cgroup  # delegated scope only [C7106][C7300]
READ | 241 | /sys/fs/cgroup
NOWRITE | 241 | /sys/fs/cgroup  # delegated scope only [C7106][C7300]
READ | 241 | /sys/fs/cgroup/
NOWRITE | 241 | /sys/fs/cgroup/  # delegated scope only [C7106][C7300]
READ | 241 | /home/thsxw
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10
READ | 241 | /dev/null
RUN | 241 | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
WRITE | pc | T5\cl_mainline_coord_resume_20261226\takeover\records

NOWRITE | 241 | /home/thsxw  # account metadata only or discard [C7106][C7179][C7180][C7300]
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python  # account metadata only or discard [C7106][C7179][C7180][C7300]
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10  # account metadata only or discard [C7106][C7179][C7180][C7300]
NOWRITE | 241 | /dev/null  # account metadata only or discard [C7106][C7179][C7180][C7300]
```
SUPERSEDED-OK ssh_log.py 原站既定渠道，第 12 行两处路径是命令检查字串，只可读本机原程序中的两个常量。两处实目录禁止访问。第 36–58 行写出仅在本机审计目录 [C7189][C7301]。其他专项版本不适用 [C7189][C7189]。



这是新作业开始后的即时独立更新，同一口径，预留承诺仍按实际交还登记。第一个时段的原证保留。新帧不改变任务时限 [C7300][C7301]。
```claims
C9089 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_DT_cond_31G.json | 2aeb14d52d209fb69a53a82778a75b5748b2484d1eb80b5cbb9f678dca92f1ba
C9090 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\P12_ND_29Q13_31F_register.json | b709c5c5ef54beeeaf8a1e6279408b1550464041df09bef4439249fd15c32336
C8949 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\13020_10.4.42.241\meta.json | 1d67df6ff36b1f02fc3981adcabd1d81baf6073790ff7547d71fad6599f317b4
C7300 | plan | P12Q-31H.P1-P3
C7301 | plan | LOG.P1-local-only
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7106 | exec | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh | 8eb58dcaf910e6542f8619d8f5ef366b7441be9d5b88f9babc9edec84ee9d104
C7189 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C7107 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 339fb3b511efa7a39dfdac96ae2519d95512e3c3ebdc201b853df7512317c14c
C7108 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\records\first.txt | 1b265ab78f7e3b4a04aa79bac8a00155b6e5c7008d19de9069e9b75fab69621b
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C7190 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_HOME_OBSERVE_29O_r2.md | d42b53513caa7602a91826dd30401ead197223c3eade8a2f8c42d443c9d22c40
C7191 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_HOME_OBSERVE_29O_r2.txt | fde05f2708b21c52ae44c80dfa331c7c7ffcb95fa3ab5d6308d3548279eec723
C7179 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\HANDOFF_PORT_118.md | 29c841fa97505df540a4ea5bdd876c7dc7d56fb9794a9f89ceb813127a99fe68
C7180 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\CLAIMS_HANDOFF_PORT_118.txt | 24588058e14a8e8b4508167faaee852f030dcb0bc466959c9c40a18f12d85cfd
C7193 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_RUNWAY_29Q.md | 7e0f470dab5cf8f650baf1829bf4bd6364895674c373cc97d9c4704a24ce6d9e
C7194 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_RUNWAY_29Q.txt | 96e711b694768cd025d1895420c877f20d60fa5aec6fdb26a7c39988247b0f84
C7096 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945
C7097 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_BUDGET_29N.txt | f0edb78049d8f814f3232a89759ac1cbbef25aff7ce50bf19d85ddb6622bd3c7
```
