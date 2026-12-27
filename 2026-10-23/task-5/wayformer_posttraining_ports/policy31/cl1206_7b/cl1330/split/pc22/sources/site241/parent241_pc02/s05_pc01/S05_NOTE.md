# Wayformer nuPlan 241 · 同根软件验收及 S05 旁件

Tier 3 - 误用预算或进程回执可能导致提前访问。独立核准前只作本机候选。〔[C01][C02][C13][C17]〕
Action: none

SUPERSEDED-OK verify_s05_pc.py 原替身漏装 TRUST 属性，保留失败版。有效替身补此属性。〔[C10][C11][C12]〕

## 安装验收

同根外层先核定软件来源与绝对路径，再用原解释器隔离、禁字节码并隐藏 CUDA 调 s05_241.verify_software(accepted_bytes,expected)。accepted_bytes 为 [C14] 原字节。expected 只有 inventory_sha256、models_installed、meter_sha256 三键。总表未装填 null，已装填确切摘要。models_installed 为布尔。此处 meter_sha256 是 [C01] 自身摘要。未装项须由部署端另记，不计作已核。无阶段票、无阶段调用，保管目录只查身份和 STOP 状态。〔[C01][C03][C14]〕

原 64 件与外层三件、配方及成员表按 [C01] 至 [C09] 的关系核验。外层三件为 parent241、first_service241、trust241。核原解释器路径、版本、解析后摘要、主机内核、CPU、架构和账号。用原 trust241.packages 按发行元数据原路径排序，按名称、版本、RECORD 摘要或空值重算 166 件总摘要。796 项按已钉环境表逐文件核，含 UniTraj 五件、ScenarioNet 76、MetaDrive 708、E 七件。E 另核配方对应，未执行导入。软件结果只回状态、主机、受理与期望摘要、四项计数、解释器与包集摘要、实测时间。外层留实际安装件、失败与真退凭据。〔[C01][C03][C04][C05][C06][C07][C08][C09]〕

**静态范围。** 包内 writer/run_wf_dev_h5_v1.py 第 93–135 行只调原训练程序的辅助函数。本次不会进入训练主流程对 /tmp 工作区、gate_sample 和 start_tokens 的分支。场景路径按原映射验证，未发现额外点名研究来源。writer/base_dataset_provenance_cl133.py 第 17–18 行还导入 unitraj.datasets.types、unitraj.utils.visualization。对应两件及可选 unitraj/utils/__init__.py 均不在五件内，软件根许可和逐文件摘要应分列。先保持 796 不变，补核时另行点名。同包 cl133_guard 主要约束写入和进程，不能证明库运行时不会读其他文件。〔[C06][C08][C09][C15]〕

## 写入量和授权边界

- 原 S14 通过 wf_native.py 第 78–100 行只调 process_data_chunk(0)。native 中固定 0.h5、provenance.jsonl、writer_identity.json、native.log、file_list.pkl、build_receipt.json 六件，另有 s14work/tmp/0.pkl。native、s14work 和后者的 tmp、mpl、cache、numba 合计六目录。固定共 13 个 inode。H5 内部组不会逐窗新增文件系统 inode。〔[C06]〕
- 成功构建另有 converted 目录及五件、roster、access.lock、阶段 access 和 done、父层 submit、spent、pending、exit，共增 14 个。加上前项及采样两件，固定共 29 个。比较复用同根，另有 expected、actual、comparison，阶段两件和父层四件，加采样两件共 11 个。动态库缓存、外层日志、临时文件和失败证据另预算。固定数是按代码推得的基数，不能代替实占峰。〔[C02][C03][C06][C16]〕
- 受托外层单独核实两份旁件摘要。获准后只从 meter241.run_metered(stage, accepted_bytes=..., budget=..., authenticated_order=..., verified_sha256=...) 进入一次原 parent241.run_once。此时 order.meter_sha256 指 [C02]，s05_sha256 指 budget 的 ASCII 紧凑排序 JSON 无换行摘要。父入口 r2 与包内文件保持原字节。验收可以先办，不需要采样件。〔[C01][C02][C03][C13]〕
- budget 恰含 stage、dev、interval_ms、limit_bytes、added_bytes、added_inodes、unreflected_bytes、unreflected_inodes。设备为 2065。原写入额度 137438953472 字节。构建先按 118111600640 字节与新增估计较高者，另加同盘尚未显示在可用量内的承诺。比较只按新增。inode 按各段基数和预计新增较高者，再加同盘未体现承诺。已体现不重扣。容量和 inode 写入原阶段命令及阶段许可，启动前再核。原 writer 辅助限额 512 MiB。实际动态估计、时点和采样间隔须由本阶段确认。〔[C02][C03][C05][C06][C15]〕

## 实采证据

按授权仅在本号新建的 native、converted、s14work 内遍历元数据，其他只查点名阶段输出与父记录。拒绝跨盘、链接或异主。排除既有部署和保管树。逻辑量按普通文件长度，分配量含目录，按 st_blocks 乘 512。按初值、过程、末值给出观测极值、最大增量、采样间隔、消失项计数和盘可用量。并发变化用文件系统净增减去本号净增和已采跟踪文件变化，容许负值。该残差包含异步分配和其他活动，不能据此识别其他作业。采样之间短暂文件、已解链的打开文件等可能漏记。〔[C02]〕

私域 authority 下排他保留 first241.阶段.s05.jsonl 和 first241.阶段.s05_close.json，采样两件自身大小、分配量和 inode 另计。异常保全原证，未闭合一律停。采样不杀现场进程，监督进程故障可到阶段返回时才被发现。父层出口须与采样闭合及原外层真退出共同验收。只有获准的行政字段可回，禁止回传研究明细。〔[C02][C03][C13]〕

本机替身模拟 796 个软件项、字节和分配峰、并发残差及两段预算，14 项拒绝通过。没有验证真实部署、Linux 子进程、实际库导入、系统资源或生产路径。〔[C10][C11]〕

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\parent241_pc02\s05_pc01\s05_241.py | a830a9803654692fe452c592c7b65b411bf14ee8ca0e51c245fb4ff06d63d490
C02 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\parent241_pc02\s05_pc01\meter241.py | 37dc2f12b1f0b501e32a6efeb82cb0e9d94de8a2d49c48a4d744af871844cda5
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\parent241_pc02\r2\parent241.py | b4ddf7520d5e1427bcc016de0a8710e0d227b0f2a80dfef0fa2c4eedfbf9f6f5
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\admin241_pc01\first_service241.py | 0f531580f2317e49ae00c9c07f88fb69ab3afaf61b66cf2715c0d47286733d33
C05 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\trust241.py | 42a41923761c37c087e8a79e63b2dc8aa7fa3c93360c62409540f0d79decc300
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\COLD.zip | 14b81a33751d9ab158f248c998811f5e4b6fa9c89af2b08b265ab91c625e42aa
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\COLD.tsv | e1a8b04ed614d90db36fd7a383ac9d6b26063f495bbdff44ea31421bdf63ee4c
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\RECIPE.json | e96b75160abae3964b547f7fbfe809c8b57a672c3378c7f382827f24aa4517a0
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\environment.json | 4b9861a3094ad87cebe940c8b568619f31cac9816f8eb0950251a81c151c8160
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\parent241_pc02\s05_pc01\verify_s05_pc_r2.py | d221fcc344d8a9b583a539a86a3ba5c2310d61c2b4da4d354e3086369339be73
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\parent241_pc02\s05_pc01\CHECK.json | af9bcab4e43e14a1642fdee60d53d9dc07243643467650e33f05ab06acfbf438
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\parent241_pc02\s05_pc01\verify_s05_pc.py | d07f9e84abec7a32d9abb5aebde11b2349a2a7d8463707294e51f640d5841446
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\parent241_pc02\r2\ENTRY241.md | 05b89f958dbb9e43e74a5b1e7aeb899694f9650bb496766b14c8c1633f15f7cb
C14 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\issue_WF7B241_OWN33_A01\accepted.json | 06716ab05517c2c0d8643d43a3695386d62aafeb3d604c74d79f1584e679d697
C15 | sha | T5\cl1330_keyan10\wf\approval22\issue13_r3\SCOPE13.md | 88e509952bba3e27503b99f4d3c5f9fc42e341959842b1d62c3df86d42dac031
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\phase.py | 0e5b94b219a6e4971a8fdb0c57658ecc47931c892b3ea6160ca9daa7923263fa
C17 | sha | T5\cl_mainline_operations_20261222\WF7B_ITEM13_20261222_r2.md | f33e2d0294d7bbc51a72ed3da817332f634589ac7ea0f6e1f99c424976258ef6
```
