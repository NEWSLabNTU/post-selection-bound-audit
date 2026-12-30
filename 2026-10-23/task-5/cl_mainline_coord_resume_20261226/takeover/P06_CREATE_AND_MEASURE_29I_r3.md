# 241　P06 环境工程，空目录和独立实测 [C4038][C4200][C13]
Tier 1 - 两次前台操作各用独立新号，严禁使用正式评分入口 [C4402][C4401]。
Action: run
台北 2026-12-29 10:21。本单由统筹按工程、排期和验收权限核发。接受至台北 2026-12-29 11:00。原 118 岗按核对纪律 v4 全文、两技能第 07 版及第零步。第 12772 号已归还。统筹另点名本版并交时段后生效。只限 T5 原 C3895 和 10.4.42.241 原账户，两件均 --script 指定原件 --timeout 90。每件前独核原始摘要，原口和测量授权仍有效，动作未办、无撤回冲突、并发与未明前件。保留首次原证及原日志权限。真实建连超时且远端未起不扣次。遇任何错误、冲突或未知不重发，结束或异常即报号和交还。共用日志归统筹，不开日志正文 [C13][C27][C1800][C4038][C4200][C3895][C4201][C4364][C4366][C4411]。
1. 先用 C4430 独占一次。前件实核 25 件清单与三个缺口。仅限下面五处 WRITE 对应空目录本身 [C4951]。包括 evo 的 cl829_mtr_scoring。按第 12771 号核祖先，拒链接、已存在、异主、卷或权限变化，逐级排他 0700 建并核回。失败保全已成部分，不清理、不改已有件、不进祖先的其他内容、不列目录、不建其他项。控制侧的步骤名仅为空控制根，两父下步骤输出目录及控制根内 attempt 均禁止预建 [C4951]。已核三祖先、权限逻辑、准确路径、原模板及新验收 [C4360][C4362][C4400][C4401][C4402][C4403][C4430][C4437][C4438]。原调用器多余右括号在执行前解析失败，诊断后只修调用器；核对程序和候选前后相同，内存 18 例均按原预期 [C4952] [C4441][C4442][C4443][C4444][C4445][C4446]。
2. 仅在第一笔实退 0、空错、原请求、元记录、双流、原帧 CREATED、final、五建五验、角色及卷身份相符且独立核对齐全时才允许第二笔 [C4952]。否则停。本件重新批准原两卷实测 C4230 一次，留第 12766 号前件，不改旧号或重用本机收件。按 C4245 第 1 项原双轮间隔一秒，原父与控制根、仅相应系统设备所需只读元数据、实余及写扇区 [C4953]。硬件原值仅在进程内，缺项按原码 [C4953]。不得用本次快照当临发额度。另留全新接收和校验记录，按原采集端接收，分报真退和数据完整性 [C4230][C4231][C4245][C4246][C4431][C4432][C4606][C4807][C4810]。
两件均首句帮助丢弃、禁卡和缓存，禁止读取业务、研究输入、日志内容、封存或真值，禁止启动驻留、部署、写文件、预约或出票。交两号、时刻、请求、元记录及两流、真实退出、前提、扫描和相邻回执。P06 四笔另报负责人 [C4038][C4430][C4230][C1800]。

```access
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/  # [C3895] ssh_log.py:12,36-58 literals only [C4954]
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/  # [C3895] ssh_log.py:12,36-58 literals only [C4954]
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10
READ | 241 | /home/thsxw/cl829_mtr_scoring
READ | 241 | /mnt/evo/thsxw
READ | 241 | /home/thsxw/cl829_mtr_scoring/site_20261225
READ | 241 | /home/thsxw/cl829_mtr_scoring/dev0607_26
READ | 241 | /mnt/evo/thsxw/cl829_mtr_scoring
READ | 241 | /mnt/evo/thsxw/cl829_mtr_scoring/dev0607_26
READ | 241 | /home/thsxw/cl829_mtr_scoring/site_20261225/dev0607_control
READ | 241 | /home/thsxw/cl829_mtr_scoring/site_20261225/dev0607_control/01_s06_f3
READ | 241 | /sys/dev/block
READ | 241 | /sys/devices
RUN | 241 | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DISKS_29I.sh
RUN | 241 | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DIRS_29I.sh
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
WRITE | pc | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\
WRITE | 241 | /home/thsxw/cl829_mtr_scoring/dev0607_26
WRITE | 241 | /mnt/evo/thsxw/cl829_mtr_scoring
WRITE | 241 | /mnt/evo/thsxw/cl829_mtr_scoring/dev0607_26
WRITE | 241 | /home/thsxw/cl829_mtr_scoring/site_20261225/dev0607_control
WRITE | 241 | /home/thsxw/cl829_mtr_scoring/site_20261225/dev0607_control/01_s06_f3
```
SUPERSEDED-OK ssh_log.py 原站既定渠道，第 12 行两处路径是命令检查字串，只可读本机原程序中的两个常量。两处实目录禁止访问。第 36–58 行写出仅在本机审计目录 [C4954]。其他专项版本不适用 [C3895][C4201]。

本稿补齐可执行件声明、验收句和说明的计划引用。前两稿均未下发，脚本、权限和验收要求不变 [C4448][C4455][C4951][C4952][C4953][C4954]。

```claims
C4455 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CREATE_AND_MEASURE_29I_r2.txt | de0d81643cff4842f2bbdc290609d6ac4406ce6aab403fb6a0642a0d08a62f2c
C4951 | plan | DIRS.P1-P4
C4952 | plan | DIRS.P1-P6
C4953 | plan | P06_DISKS_ORDER_29I_r6.P1
C4954 | plan | LOG.P1-local-only
C4448 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CREATE_AND_MEASURE_29I.txt | 05b9aa5beaab5559f89e8b09bd5404a2181bd2c38d9f75009166aaad4fa9b0b3
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3895 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4200 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_resume_29i.json | 1c4b42cccadab2712de105a5409ee88cdf4b39cef7305fd37670d5a1b1574e02
C4201 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12765_10.4.42.241\meta.json | cbebeea7bdfc069fbb0e933c7e287ae674ad63282a6d0ef9ee059bf00c38c474
C4230 | exec | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DISKS_29I.sh | 0c02438c2894dbba19d0899b9324e3fef245dbbfffff92f134457a01669d7d55
C4231 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33
C4245 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_DISKS_ORDER_29I_r6.md | ec92bbcb446291b408dd11f1dd1151cb5b95ba450e2f511f4f44ad0341679887
C4246 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_DISKS_ORDER_29I_r6.txt | a65c301a08e8df7706253ba90bb879826d5902dca980497942cc45e0ca0e33b1
C4360 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12771_10.4.42.241\meta.json | 206e781d753c1dd6d5d5fb1b60650e487cce88e1fd84bf8581e4e291b56badf5
C4362 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12771_10.4.42.241\stdout.txt | c8ad8bb3d3693ca796242f871c3e5095a48b0e8f6ef4e6dd1ef75c2e94ce7dae
C4364 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12772_10.4.42.241\meta.json | dba2c79e44ede39ce56afd1e98397985b7d3363fa603f3780b38280d85b29399
C4366 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12772_10.4.42.241\stdout.txt | 6fe8f3a55d6a4a97c10a77bedd7b5056c60dda90aeffb9604ad385ee4e01962a
C4400 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365
C4401 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\01_s06_f3.in | 1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd
C4402 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_DIR_PREP_29I.md | e8a973ce41ce1ba99e0dda205e28a2ca32889b346f477b8784185628959855e7
C4403 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_DIR_PREP_29I.txt | 5009e7336a96532cc17d827e875583c8f102ba1288e7ba5d55310038a094f9d5
C4411 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\verify71_72.txt | 40fcf4b2486c0d2a741adc15c04e0b9b67bb37d3fa905db71eb07590a9c75120
C4430 | exec | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DIRS_29I.sh | fe96a568145f42de62d375cc8821bb076d4662aaf401d63110372b98457e71f7
C4431 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\HANDOFF_P06_29I.md | 9ed1b802e8908984c839be4fedad75623c53d69356e0fede90880f1659bae080
C4432 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\CLAIMS_HANDOFF_P06_29I.txt | b3b065f00691050331bc0266c03cea59f003c678e22b2194fe5bd18d1059e7a1
C4437 | sha | T5\cl_mainline_coord_resume_20261226\takeover\bind_admin29i.py | 198900dddc8372a874fa39401ce412fc7a814904437997a73784365b34254d65
C4438 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\bind_admin29i.txt | ccfe6a630607f4dc2787e9b465bc03013f94d0485e60e867337276109845085d
C4441 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\PLAN_DIRS_29I.md | d61bb97eed275559b4a1887869048126388fac1ce2c9bb795b6b1be2dddca296
C4442 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\CLAIMS_PLAN_DIRS_29I.txt | 50d42c94b576838b486ed2c0655a1cc0a21f6c699450e562109042b192e57400
C4443 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\accept_dirs.py | 9acaed8fd3fa0714d452d93ece6faf84e1af4a1225964c726bc0c4965a7362d4
C4444 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\accept_dirs.txt | 29e718d1fefb22871d39a3a5dfbb09da311603bfc40690cc4741c8d30173fdc3
C4445 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\first_caller_dirs.txt | d54489d5b79f1d76192f48070439cb2aed88364bcf7c5c235f595013d68f67e3
C4446 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\diagnose_caller_dirs.txt | f64f7e821a592998fc1842195f4c3162154c5b5fff47e4416cc7de532690a7c7
C4606 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6
C4807 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\P06_ENV_29H.in.json | 0f3327aceb50aac03938b5b317dfecabb396f563c34b39c0a0e66a1fbbacc0fd
C4810 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\request_h_r2.py | 453800cfe5c692501a4ffe39ab4919d5d8cade1f6ba37f4d87bcc12cb6d019f1
```
