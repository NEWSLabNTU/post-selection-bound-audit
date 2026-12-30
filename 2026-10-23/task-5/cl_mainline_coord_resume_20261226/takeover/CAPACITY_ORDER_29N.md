# 29N 开发与留出磁盘只读测量 [C5800][C5806]
Tier 1 - 只核容量现况和后续空间方案，不占额、不解除判定或评分限制 [C4038][C4622][C5800]。
Action: read-only
台北 2026-12-29 13:02。批准 118 原岗按 29N 第 1 项接 241 的一个短口。当日 14 时前按原通道受理，先依第 07 版两技能和纪律 v4 核第零步、原脚本、原权限和回执。本机预期与拒例先验，工具首错和原证保留，确认无范围矛盾、无撤回、同口无在途，待统筹点名交口后一次执行。原 12781、12787 两笔前台不动，单独取号 [C13][C27][C1800][C4038][C5800][C5806][C5807][C5819][C5835][C5836][C5837][C5838][C5839]。
1. T5 下唯一命令 python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/P06_CAPACITY_29N.sh --timeout 90 。原脚本 35daa79d3e2c82f64a0ca081423e09e2d796bc02ef62b87aee3800a3850a3d45 ，不换口或参数。首行只取设备帮助。限本机物理卷及本用户权限与可用性，指定目录只核元数据，读系统挂载元数据、设备身份与计数器，本用户配额只读，不列数据目录、不试写、不触其他业务或共用日志，不返回他人、路径或设备指纹，无标签或实验权限 [C3895][C4038][C4622][C5806][C5834][C5839]。
2. 实退、空错误流、请求、双流和身份核符后仅交行政原证及两次采样，立即交还短口。按起点间隔估写速，仅用于当前排期。未知配额保持未知，候选额外卷不认授权。运行失败或不明即保留原号、完整输出和错误、停报，不重发。连接未起跑不占实验次数。各步实际受理仍逐次按当时控制根、增量和净余核验，不挪文件 [C13][C1800][C4038][C4622][C5834][C5839]。
SUPERSEDED-OK ssh_log.py 仅用原 241 行政口，原包装器审计范围不变 [C3895][C4201][C4756]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3895 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4201 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12765_10.4.42.241\meta.json | cbebeea7bdfc069fbb0e933c7e287ae674ad63282a6d0ef9ee059bf00c38c474
C4622 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb
C4756 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_AB_WATCH_29K_r2.md | eafa14dd60fc3088e6b47ad51c51799fc346d4b1a31b2693ab31f1ab602e9801
C5800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C5806 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C5807 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PRIMARY_29N.txt | e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64
C5819 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\P12_scope_29K_11.txt | 18c1c8302de4161023d98402ccd63be5e4cd2f1d1a14dbb210621eb6899779c2
C5834 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\P06_CAPACITY_29N.sh | 35daa79d3e2c82f64a0ca081423e09e2d796bc02ef62b87aee3800a3850a3d45
C5835 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\basis29n.py | c7dda6e1c6fa1986282471feb0fc083c753aa5c5c2f388319d6c90937e1fcf36
C5836 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\basis29n.txt | e7c0932bc1ad0c8d22dc8a5016a6837aa0b90f450399e0662b2d9889838d233f
C5837 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\input_loc.txt | bd5c6384e7af2dbec2f1aa10112b7fdf86977fd087c845cb3e3df38a4b6ba4dd
C5838 | sha | T5\cl_mainline_coord_resume_20261226\takeover\capacity_offline_29n.py | dcd1cccfbff05620f94e3a7c91943129ef93cde1245744ee74ea812f4e7c2fab
C5839 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\capacity_offline_29n.txt | 49ac6adacd35f3e110233d5b00fd2155e539d1477c760d93b278b95296fb2647
```
