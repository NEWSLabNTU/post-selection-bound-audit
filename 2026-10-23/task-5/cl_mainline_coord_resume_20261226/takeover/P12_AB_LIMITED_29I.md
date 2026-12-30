# 241　P12 首批 AutoBot 位置与软件核验 [C4038][C4200][C4310]
Tier 1 - 只核软件和点名位置，不开数据 [C4038][C4356]。
Action: read-only
台北 2026-12-29 10:10。本令须统筹另点名本版并在前一个时段归还后方可生效，受理最晚台北 2026-12-29 10:50。限 AutoBot 原 CL436 岗。按第 07 版两技能、核对纪律 v4 全文和第零步。先核原件及增量验收、原口和留证权限满足、无并发撤回重复。按原 C3895 从 T5 对 10.4.42.241 前台 --script C4356 --timeout 90 独占发一次。真退及任何异常即报号交还。建连超时确认未启动不扣次，未另令不自重发。原共用日志由统筹保管 [C27][C1800][C3895][C4201][C4038][C4200][C4222][C4310][C4356]。
1. 首句仅帮助丢弃，禁设备、缓存和转储，隔离解释器。仅五个点名普通程序允许打开核摘要，不导入业务程序。其余十二件只逐级核路径状态和类型，禁止打开、哈希、列目录、部署、写入、取数或读标签。新封装只改启动条件。原验收与载荷不变，拒绝反例和清单均保留。首读同摘要要求留实际读取前核，不以位置推定身份或整件内容 [C4302][C4303][C4347][C4348][C4356][C4386][C4387][C4047][C4038]。
2. 按实分开位置和软件核符状态，未符只报类别，不补读。保留时点、原号、请求、双流、真退、扫描和相邻凭据。之后按本岗受托父端与原拟合接线继续，不等辅助、不擅自实发读入 [C4310][C4311][C4356][C4038][C1800]。

```access
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/  # [C3895] ssh_log.py:12,36-58 literals only
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/  # [C3895] ssh_log.py:12,36-58 literals only
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
READ | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35/womdr/seed_main.py
READ | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35/womdr/arms.py
READ | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35/womdr/inputs.py
READ | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35/cl298/features.py
READ | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35/cl298/adapters.py
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cl279_port/FOLDS_WOMD.csv
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cl279_port/FEATURES_WOMD_HISTORY.csv
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cl279_port/FEATURES_WOMD_S0_s20261006.csv
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cl279_port/FEATURES_WOMD_S0_s20261007.csv
READ | 241 | /home/thsxw/cl436_womd_reader/f0/FEATURES_WOMD_S0_s20261008.csv
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261006/HEADER.json
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261006/INDEX.json
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261007/HEADER.json
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261007/INDEX.json
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008/HEADER.json
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008/INDEX.json
RUN | 241 | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\next\ab_p12_prereq_29i_r2.sh
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
WRITE | pc | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\next\

```
SUPERSEDED-OK ssh_log.py 原站既定渠道，第 12 行两处路径是命令检查字串，只可读本机原程序中的两个常量。两处实目录禁止访问。第 36–58 行写出仅在本机审计目录。其他专项版本不适用 [C3895][C4201]。

```claims
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3895 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4047 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_FIRST_PAIR_29H.md | fa2f07285bed93a8f79b7abe57d12fbae792fe13637dd714ca44af7493f14067
C4200 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_resume_29i.json | 1c4b42cccadab2712de105a5409ee88cdf4b39cef7305fd37670d5a1b1574e02
C4201 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12765_10.4.42.241\meta.json | cbebeea7bdfc069fbb0e933c7e287ae674ad63282a6d0ef9ee059bf00c38c474
C4222 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESUME_PRIMARY_29I_r2.md | 28d154b6a7a86cbee459adc097e85544790422bf3e38aed36c1df5100f9e5180
C4302 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\HANDOFF_AB_ACTIONS_29I.md | 5e50deaf5285be75112327bbf8a9ee3fedc2cce8b91800efd5c5254f7970f2b8
C4303 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\CLAIMS_HANDOFF_AB_ACTIONS_29I.txt | aedab41bfd75663297f8f947d8a1c5444a381bdcfcd9fa411611787d725a6faf
C4310 | sha | T5\cl_mainline_coord_resume_20261226\takeover\NEXT_PRIMARY_29I.md | e4cdc053d492daef8f03737f259643afdd72de0c5ba9da80adb9bf5ce7eeff31
C4311 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_NEXT_PRIMARY_29I.txt | 80e85a22fadbc76571a408fe5179f2dde9a1a9a528ba1a9eaeebd7be66d1c2c3
C4347 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\next\PLAN_PREREQ_29I.md | 06fb2b61f869ebc481f35c47fb2adffb69cdef1d530e478146f1edb8a7ac3492
C4348 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\next\records\prereq_first.txt | ef3177884eb8d61947d5d1ed0209ba582d215d92b5ac7e1c4989eed8a974464d
C4356 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\next\ab_p12_prereq_29i_r2.sh | 5ebea2b86c0786bef03acc0ef6c1534c1301afcba2e7fd49fb598d65a0cc683d
C4386 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ab_reader29i.py | 2b6feeadd426dd34fbe415ef8194acd57224b1aa9154490d356bc14d441d7dd3
C4387 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\ab_reader29i.txt | 3b887aa0f74274ed8e1724fee425c7fb016a24ddd7674633b174f0638ed2e3bd
```
