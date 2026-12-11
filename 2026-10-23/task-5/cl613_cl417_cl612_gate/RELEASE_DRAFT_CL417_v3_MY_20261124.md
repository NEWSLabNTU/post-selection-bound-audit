# CL417｜安装器与 M_X v3 放行审阅稿（HOLD）

Tier 2 - 无人值守启动会占用目标主机的 GPU；错误身份或漏采的首次前向须以新身份补做。
Action: none

**当前决定：暂缓安装及写入授权。** 此文件是本地审阅稿。实际放行需先关闭以下演练缺口，再获得负责人对具体版本和动作的明确确认。M_Y 保留为后续独立决定。执行方收到本稿时的动作是保留现场。[C01][C02][C03]

## 本次绑定

| 用途 | 原件和 SHA-256 |
|---|---|
| 工作站唯一安装路径 | ssh_log_pinned_cl613.py — fcafe586af381a24ddb8488fafdf40580b01eb95a52dfc9f5b0e2e609a028b8b [C04] |
| 241 安装器 r2 | install_watch5_241.sh — ce2a93552f3dedf067f68e9b48a58aa2a01645d716d06ea2efcbef1f9dc3fa6d [C05] |
| 看守程序 | watch_241_v5r2.py — 8708529e0483717c9a7a682f39553545a9abc59c6be83a96208c6ac1c9910f69 [C06] |
| 四个启动身份的摘要表 | SCRIPT_SHA256.json — e7ffb57424a2f216ebf54f3b3e7b56edb5467740e3be5b9128fb88fa7018dde0 [C07] |
| 初始化判定器与读取器 | judge_init_records_cl612_r3.py — 3adcb225ee8bb42edb91ed86bbd490839ba83a60bcda86d5686480625421c638 [C08]；read_init_records_cl612_r3_241.sh — 9ea6ec72adddfdad8aaebd1d85b76a51b5e87ad60b5f8a98ea11b4e9631252e0 [C09] |
| 运行顺序审查 | WALK_CL417_v3_MY_20261124.md — 411471eaf101cc5f474808bb532034a4d4cb59decdddc6859fd0617c7a017ae3 [C01] |
| 证据清单 | EVIDENCE_CL417_v3_MY_20261124.md — 87be06be576d583f5cae72c79727973839b3db9ee93ec23110b51ce49a73bcbf [C02] |

## 决策次序与可验收条件

1. **复核原位证据。** 已有 watcher 排演 13 案、入口 CPU 排演 15 案、比较用例 16 案、初始化判定器 23 案。逐项对照 WALK W5、W6、W9：提供与实包绑定的原位证据，证明卡门→正式启动→真实首批记录和首个前向按生产顺序发生；对 M_Y 另需 smoke 真实 entry 优先停止、超峰值、超时的处置证据。可采用已有的同字节记录，或独立丢弃目录的无标签排演。运行正式身份来补做排演不在本稿范围。[C10][C11][C12][C13][C01][C14]
2. **负责人决策。** 安装 r2 和写 mx 授权是两个不同动作。核对收到的文件与相邻 CLAIMS 回执的摘要、RESULT，以及已确认的动作范围。若现场、原件或已知失败记录与本稿不一致，逐项列明并停止。摘要随修订改变时，旧稿不传递授权。[C03][C04][C01]
3. **安装的现场前提。** 授权后由执行方只读核实主机、账户、优先级、无冲突 watcher、目标目录未占用、源 inputs 与主目录实际可用空间；查 v2 启动回执与部署身份。安装允许与 v2 正常运行重叠，不向 v2 写入。若发现部分安装，先查明已创建路径与进程。安装经上述包装器传送绑定的 r2；验远端 rc、安装摘要、dry、PID、watch_start、state.json 及 release 目录，再考虑单独授权 mx。[C05][C04][C03][C06][C15]
4. **v3 的启动条件。** 只在获准写 mx 后才生成新鲜、本人属主的授权文件；内容按 watcher 的 expected_release(mx) 与已核验摘要表生成，单步替换到位。watcher 等 v2 的双重成功终态、原 job 及部署占用进程退出，再等卡。v2 提前结束、无终态、异常结束或状态未知不能通过推算处理。错误或超时保留原件、日志和进程，不覆写、不擅自重发。[C06][C07][C03]
5. **逐轮评价。** 执行方在每次 v3 发布后留存只读原输出与工作站判决，核对身份、epoch、两边 lineage SHA、登记的 volatile 字段以及额外允许的 binding_config_sha256。发现其他差异立即报告并暂停后续操作；INCOMPLETE 保留缺项供只读重查。该比较在 watcher 外部进行。v2 永不评分或进入分析。[C16][C17][C18][C19]
6. **独立的 M_Y 门槛。** 同时满足 v3 成功终态、完整的 1–100 轮检查点和步/暴露日志验收、无禁止差异、M_Y 的原位缺口关闭，才提交 M_Y 单独放行。当前稿不产生 my 授权。M_Y 的 b2 成功则直入正式运行；零行卡停才可用 b3。M_Y 正式运行到足够行数时，以 smoke r2 比对；两臂首批后以 init r3 比对 I1–I9 和 X1。失败按新身份处置，后续打分另行决定。[C18][C03][C20][C21][C09][C08][C06]

服务器待核事项留给获准的执行步骤。本稿没有托管、派发、写 token 或自动执行入口。

```claims
C01 | sha | cl613_cl417_cl612_gate/WALK_CL417_v3_MY_20261124.md | 411471eaf101cc5f474808bb532034a4d4cb59decdddc6859fd0617c7a017ae3
C02 | sha | cl613_cl417_cl612_gate/EVIDENCE_CL417_v3_MY_20261124.md | 87be06be576d583f5cae72c79727973839b3db9ee93ec23110b51ce49a73bcbf
C03 | sha | cl613_cl417_cl612_gate/ANSWERS_CL417_CL612_QUESTIONS.md | fc597048b839c16d1ccb8fdc8302ddede81317a59a4f5c2cf669e92436936a6d
C04 | sha | cl613_cl417_cl612_gate/ssh_log_pinned_cl613.py | fcafe586af381a24ddb8488fafdf40580b01eb95a52dfc9f5b0e2e609a028b8b
C05 | sha | cl417_exposure_retraining/checks/20261123_cl612/packages/installer_r2/install_watch5_241.sh | ce2a93552f3dedf067f68e9b48a58aa2a01645d716d06ea2efcbef1f9dc3fa6d
C06 | sha | cl417_exposure_retraining/checks/20261123_cl612/packages/watch_241_v5r2.py | 8708529e0483717c9a7a682f39553545a9abc59c6be83a96208c6ac1c9910f69
C07 | sha | cl417_exposure_retraining/checks/20261123_cl612/packages/installer_r2/SCRIPT_SHA256.json | e7ffb57424a2f216ebf54f3b3e7b56edb5467740e3be5b9128fb88fa7018dde0
C08 | sha | cl417_exposure_retraining/checks/20261123_cl613/compare/judge_init_records_cl612_r3.py | 3adcb225ee8bb42edb91ed86bbd490839ba83a60bcda86d5686480625421c638
C09 | sha | cl417_exposure_retraining/checks/20261123_cl612/script/read_init_records_cl612_r3_241.sh | 9ea6ec72adddfdad8aaebd1d85b76a51b5e87ad60b5f8a98ea11b4e9631252e0
C10 | sha | cl417_exposure_retraining/checks/20261123_cl612/records/watch5_local_03_check_output.txt | eb9d347c62bbe443d4e25d5a38c5e14d598daf0ccc74195e06a7d2af399a8260
C11 | sha | cl417_exposure_retraining/checks/20261123_cl612/records/revtest_02_output.txt | e12aa9297329d3ce3c5a8e566952f32d1176f24a4d1784543b307bf055cbd6cc
C12 | sha | cl417_exposure_retraining/checks/20261123_cl612/records/cmp_local_02_judge_output.txt | 1e8a0effd4a59160db959a0f09b2e3307a206aa1b31e88d371faeb5ef1b6e1ca
C13 | sha | cl417_exposure_retraining/checks/20261123_cl613/records/init_local_03_judge_output.txt | 2a777c48ed471ac211eae4f5506e27a18574a24c136824b92f97a14e20674a0b
C14 | sha | cl417_exposure_retraining/REPORT_CL417_CL612_MEASURED_INIT_REFIT.md | 1286c40b07e7ef804e6390aa605226512eff8ffe7e19cc55cc9604c5ceee989f
C15 | server | 241 identity, processes, source inputs, target directories and current free space | executor verifies in step 1
C16 | sha | cl417_exposure_retraining/checks/20261123_cl612/script/cmp_v3v2_cl612_241.sh | b90a447ee9423950f56d1559e846156ca139d208bafcb87b54e38ebd71667393
C17 | sha | cl417_exposure_retraining/checks/20261123_cl612/compare/judge_v3v2_cl612_r2.py | f7f0c372f88d63c74b432bfdaec25d38f17852ad1bdbc0c5e481318a7d747196
C18 | sha | cl612_cl417_measured_init_refit/SUPPLEMENT_01_TO_CL612.md | 52c5c14ce4a468ecde99224322569163cf8e8b0a6468c558916febfcfb440643
C19 | sha | cl612_cl417_measured_init_refit/RULING_CL417_INIT_MEASURED_REFIT.md | c94b227dda02c61209aba12fe7b33a6bfa0a1e6ac95a8cd33c3d7b5cc45bfdc0
C20 | sha | cl417_exposure_retraining/checks/20261123_cl612/script/cmp_smoke_cl612_241.sh | d7a272705519bc033d948c81a6153621e52d82a35e9d429b3e17794e66c39972
C21 | sha | cl417_exposure_retraining/checks/20261123_cl612/compare/judge_smoke_cl612_r2.py | 53f5e4d0c4d9a75bafb6d67dc9716bc473d195dd4d2c5bbd24201fc98a8d5775
```
