# CL417 M_X v3 正式训练启动签认
Tier 2 - 生产身份仅用一次。放行回执不明先核实原件，保全当前身份。[C01][C03]
Action: launch CL417_241_FORMAL_MX_RELEASE_ONCE.sh

cl635 active / v4。负责人已委托统筹推进至 v3 正式启动。C04 完成安装，C02 核实同一 boot 下 watcher PID 3927280、出生时钟 591511026、优先级 0，M_X 等待授权，M_Y 等待前序。C05/C06 核实主机、生产位置和 v2 双字段成功终态。R6 现场验收及退出裁定见 C03。批准仅由 CL417 执行方经 C07 向 241 发送 C01 一次，发布 C02 原件记载的 mx 行。运行前重新核验绑定，持久化新鲜令牌。以真实作业和训练入口、目标设备及递增步数确认正式启动，保留原始回执与时间；首次窗口遵守既定监控，M_Y 后续另行决定。[C01][C02][C03][C04][C05][C06][C07]
```claims
C01 | exec | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/CL417_241_FORMAL_MX_RELEASE_ONCE.sh | 9bdbccfbf4dab614ce14aa6674d50dd62917417938e5b0a5f079b7076f2417ec
C02 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2927_10.4.42.241/stdout.txt | 98eeb52566d9bc84d813d32d3aad730c4a12e7949f74933b3811c5351f4961eb
C03 | sha | GATE_CL417_INSTALL_V5R3_AFTER_2922.md | f1e76e8cf9e5919ae9d432f15583004cd1f3fd48da4f0a9bb94b393035cca1fa
C04 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2926_10.4.42.241/stdout.txt | cc21369fc8afdf8b72ff109c481c59f13c320263e49355ce7b1e41b14c658e24
C05 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2923_10.4.42.241/stdout.txt | f8f8bdf8c443538e7617413b745afdb47c835cab352448d7a80bf3a62c4517aa
C06 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2924_10.4.42.241/stdout.txt | 5796943b756068efda5627bce318185d55cb0997de0e3bd37530e141b12e4c39
C07 | exec | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
```
