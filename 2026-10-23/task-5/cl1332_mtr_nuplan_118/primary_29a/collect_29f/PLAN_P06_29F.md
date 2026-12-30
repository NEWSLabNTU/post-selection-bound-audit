# 29F　P06 行政采集函数的本机验收计划 [C4600][C4700]

Tier 1 - 本机工程。若误认共享设备或软件包版本，可能把缺证件送入后续审核。保留原接收和独立核准条件，局部报缺 [C4600][C4701][C4702][C4718]。
Action: none
台北 2026-12-29 00:41。MTR nuPlan 118 原岗。本机 primary_29a/collect_29f 只存首笔 01_s06_f3 的新源码、验收和文证。第 07 版 research-core 与 research-analysis 摘要见第零步第 13、15 行，沿核对纪律 v4 全文。无实机、实测、日志、启动、预约、评分或对外花费 [C27][C1800][C4600][C4601][C4604][C4605][C4703]。

## 第零步与边界 [C4600][C4601][C4602][C4603][C4605]

新单与原交接分别核原摘要、旁证摘要、填时摘要及末行，原交接只给虚构回调，与新单相符。八件绑定只取已点名原口和首笔模板，原预检及原测量文件作为普通源码和引用读，不运行测量。前次合成只引交接，独立权威本与预期仍归统筹对接 [C4604][C4605][C4700][C4704][C4705][C4412][C4406][C4407][C3201][C3206][C3323][C4717][C4718]。

## 原接点与本次验收 [C4706][C4707][C4719][C4720]

两件候选 disks06.py SHA-256 69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6 [C4606]，runtime06.py SHA-256 82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996 [C4607]。共用检查程序 accept_f.py SHA-256 5cb8ff1605442921467e6a47bb1620060a78078150c3d6ad6d034215e0463470 [C4608]。本机 python -IB -X utf8 传检查脚本、自身摘要、填时计划摘要与旁证摘要。首次运行前固定后三项。首尾核本身和输入，独占写 records/accept_f.txt。只从原 source_part 传入两个新回调，系统调用、文件描述符、设备、墙钟、软件环境和 measure 返回均以虚构值代替。两个正常样例分别作为各组正例，双卷 11 个、软件 9 个单错反例。只验增量，不调用原测量或旧测试 [C4608][C4703][C4706][C4707][C4726][C4727]。

- F1　accept_f.py。原两父同轮首末顺序各一次并比较完整字典。虚构末可用块 41、77，块长 4096，预期可用 167936、315392 字节。虚构写扇区从 50 到 54 与 62 到 69，按每扇区 512 字节得增量 2048、3584。只改后者末值为 61 拒 counter_wrap。仅改次轮身份拒 device_change [C4710][C4712][C4708][C4709][C4721][C4729][C4608]。
- F2　accept_f.py。独立的虚构 ATA 分区和直连 NVMe 整卷给两个底层标识。只改一个标识使其同源拒 shared_device。分别只改一个值为全零标识、虚拟设备、远程传输，依次拒 physical_id、unsupported_stack、not_direct [C4711][C4701][C4606][C4722][C4608]。
- F3　accept_f.py。原两父可写可搜索、控制根同 home、全部句柄关闭。分别只缺 home、只缺 evo 权限、只换控制根引用、只换控制根设备、只缺控制根，依次拒 home_parent_missing、parent_permission、scope、control_device、control_missing。错引用时零打开，缺控制根后独立软件正例仍可交 [C4701][C4710][C4711][C4723][C4606][C4608]。
- F4　accept_f.py。原同版解释器与导出项、首笔目录及原测量所需包内 15 个源码具备，预期只查该目录和 15 个源码，测量替身一次，结果与手列返回逐字段相同。分别只换一个线程值、只给原源码多一空格、只缺包、只缺一个文件，依次拒 interpreter_environment、witness_source、bundle_missing、package_incomplete，测量替身均零次 [C4713][C4714][C4715][C4717][C3206][C4607][C4724][C4608]。
- F5　accept_f.py。虚构主机、解释器、版本和 21 个模块记录按原格式原样返回，无期望输出。仅预载一个业务模块拒 business_preloaded，替身零次。仅在测量中加入一个业务模块、仅有依赖异常、仅改一个包内实路径、仅换一个包内摘要，依次拒 business_imported、measure_incomplete、deployed_origin、deployed_origin，替身各一次。所有业务名仅为字符串 [C4714][C4716][C4718][C4725][C4728][C4607][C4608]。

SUPERSEDED-OK HANDOFF_P06_29D.md 仅用本单指定的原预检、首笔候选和前次交接所绑版本，原件不改 [C4602]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_29D.txt 仅用本单指定的原预检、首笔候选和前次交接所绑版本，原件不改 [C4603]。
SUPERSEDED-OK DELTA_AND_INPUTS_P06_29D.txt 仅用本单指定的原预检、首笔候选和前次交接所绑版本，原件不改 [C4412]。
SUPERSEDED-OK ADMIN06_29D.in.json 仅用本单指定的原预检、首笔候选和前次交接所绑版本，原件不改 [C4406]。
SUPERSEDED-OK receive06.py 仅用本单指定的原预检、首笔候选和前次交接所绑版本，原件不改 [C4407]。
SUPERSEDED-OK witness.py 仅用本单指定的原预检、首笔候选和前次交接所绑版本，原件不改 [C3201]。
SUPERSEDED-OK 01_s06_f3.in 仅用本单指定的原预检、首笔候选和前次交接所绑版本，原件不改 [C3206]。
SUPERSEDED-OK PREFLIGHT_241.in.json 仅用本单指定的原预检、首笔候选和前次交接所绑版本，原件不改 [C3323]。
```claims
C4600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_ADMIN_COLLECTION_PREP_29F.md | 61b5e189305284777a2b089acd07997b26b65addff2725dfb70e1f908de46e38
C4601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_ADMIN_COLLECTION_PREP_29F.txt | eecc091abdb6aeb0612fbd82bae1a872ad199d61dd260ed01a23923548849ecb
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4602 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\HANDOFF_P06_29D.md | 5620de81c765cc74caf3a6b9c0c3a959c4e35e73385ee9c5e478234064b7ab75
C4603 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\CLAIMS_HANDOFF_P06_29D.txt | 55a96cc90dccd92442526eff11742531458ba50a65be46534f7e4dc21c745668
C4412 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\DELTA_AND_INPUTS_P06_29D.txt | 594bde4960a9dd06c23ca9c9c099dcfb7038a357362da4de2149fce59ebcffd5
C4406 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\ADMIN06_29D.in.json | 0c41ca60f6986ca5ac20a2c48c64eb17913abc895096ce0a41030d09849f47a6
C4407 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33
C3201 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158
C3323 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C3206 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\01_s06_f3.in | 1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd
C4604 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\step0_f.py | 0bdd5e1b726e1e3c38e0e0ee8fae55e30270a5da6b3825beda71bdaa3a71bcca
C4605 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\step0_f.txt | 578ec9260499cf0b44c69642522eef1b3f3fe231bf91e7a937b077c553710d55
C4606 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6
C4607 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996
C4608 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\accept_f.py | 5cb8ff1605442921467e6a47bb1620060a78078150c3d6ad6d034215e0463470
C4700 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_ADMIN_COLLECTION_PREP_29F.md | 4 | contains "先交两个真正可审的采集函数源码和适用条件"
C4701 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_ADMIN_COLLECTION_PREP_29F.md | 6 | contains "若当前未部署控制根，只报该项缺"
C4702 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_ADMIN_COLLECTION_PREP_29F.md | 7 | contains "继续用 C3993 原 measure"
C4703 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_ADMIN_COLLECTION_PREP_29F.md | 8 | contains "纯内存虚构系统和程序响应"
C4704 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\HANDOFF_P06_29D.md | 18 | contains "本机只提供虚构回调"
C4705 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\HANDOFF_P06_29D.md | 35 | contains "11 项正向观察和 11 项单错预期相符"
C4706 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 66 | contains "read(dict(route['parents']),route['control'])"
C4707 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 69 | contains "read(route['bundle'])"
C4708 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 105 | contains "st_dev underlying f_bavail f_frsize write_sectors"
C4709 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 124 | contains "a['sectors'] <= b['sectors']"
C4710 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 47 | contains "statvfs.f_bavail × f_frsize"
C4711 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 51 | contains "按目标挂载设备的主次号追到其底层设备身份"
C4712 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 55 | contains "写扇区计数之差乘 512"
C4713 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 39 | contains "同一步 worker_template 的解释器"
C4714 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 63 | contains "原业务模块只按既有搜索路径定位并核源码摘要，不导入"
C4715 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 23 | contains "def measure(bundle)"
C4716 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 38 | contains "PathFinder.find_spec(name,search).origin"
C4717 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\ADMIN06_29D.in.json | 14 | contains "01_s06_f3.in"
C4718 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\ADMIN06_29D.in.json | 25 | contains "Must not originate from runtime_observed"
C4719 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 134 | contains "def disks(parents, control, *, interval_s, io=None)"
C4720 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 77 | contains "def runtime_observed(bundle, *, first_template, witness_bytes, witness, context=None)"
C4721 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\accept_f.py | 249 | contains "available and written bytes"
C4722 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\accept_f.py | 253 | contains "shared_device"
C4723 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\accept_f.py | 256 | contains "control_missing"
C4724 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\accept_f.py | 275 | contains "scoped files and only one fake measurement"
C4725 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\accept_f.py | 280 | contains "business_preloaded"
C4726 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\accept_f.py | 287 | contains "(11,9)"
C4727 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\accept_f.py | 288 | contains "synthetic OS and fake witness only"
C4728 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 89 | contains "report = witness.measure(bundle)"
C4729 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 111 | contains "write_sectors=int(fields[6])"
```
