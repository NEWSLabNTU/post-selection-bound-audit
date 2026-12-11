# CL776 交付把关，与 118 的用途建议

级别 1 - 写错的代价是负责人按错的容量、网速或时长决定 118 的用途；恢复途径是重读本记录引用的原始输出或重测，本文件不放行任何运行。
Action: none
写于 2026-11-30 22:13，CL776 审查会话（118 与 lab drive 线），skills 发布 `T5\cl635_skills_release_active`，提交检查用 v5（`T5\cl801_reviewer_tools_v5`）。输入：执行方交付 [C01] 及其 records。写入目标：本文件。下游：负责人决定 118 的用途；是否转给管 MTR 日程的审查会话由他定。可能的花费：无。

## 1 结论

接受交付。普查回答了派发要的三样东西：118 本地可写的空间约 224 GB，分在两块别人也在写的盘上 [C03]；118 只有一张千兆网卡，到 142 实测约 113 MB/s，到 243、241 连不上 [C04][C05]；lab drive 是 aeon 个人的 sshfs 挂载，本账号读、写、进入都没有权限 [C06]。所以 lab drive 这条路不通；118 能不能用，卡在本地空间上，不在网速上。

## 2 核对表

| 项 | 来源 | 结果 |
| --- | --- | --- |
| 交付与 28 条主张 | 我在 PC 上重跑提交检查，28 条 MATCH，RESULT PASS（回执 `_4` 是我这次重跑写的）[C01] | 相符 |
| 登录 118 的前提 | 主机公钥由负责人在 118 终端上取得指纹、执行方比对相同 [C07]；专用登录密钥经负责人批准生成，由负责人加进 authorized_keys [C08]；之后严格校验登录返回 `newslab-118-server` [C09] | 相符；两次停下都由负责人在执行会话里答复 |
| 两张卡 | `nvidia-smi` 原始输出：RTX 4090 各 24,564 MiB，0% 利用率，只有 Xorg 与 gnome-shell [C09] | 相符（单一时刻的读数） |
| 盘 | `df -B1`：`/` 可用 132,099,063,808 B，`/mnt/renegade` 可用 91,650,879,488 B；两块都是 NVMe [C03] | 相符；比负责人 11-29 截图多出约 95 GiB 与 58 GiB [C10]，说明别人的占用一天内变化很大 |
| 谁占了盘 | 第一层目录：`/home` 2.21 TB；`/mnt/renegade/aeon` 1.19 TB、`/mnt/renegade/waynecheng191` 0.67 TB [C11] | 相符；`/` 上 1.23 TB 因 71,837 个无权限目录未计入（交付表格） |
| 网卡 | `eno1` up 1000 Mb/s，地址 10.2.15.118；`eno2` down [C04] | 相符 |
| 他人使用 | 登录记录按小时汇总：aeon 在 17 个小时段都有登录，其他账号零星（交付表格，原始在 inventory r2） | 只是登录次数，不是占卡时间 |
| lab drive | `nas:/` 挂在 `/home/aeon/nas`，`fuse.sshfs`，本账号 r/w/x 都是 no，名字 `nas` 解析失败 [C06]；142、243、241 上是同一个挂载（交付第 2 节，三份记录摘要已核） | 相符 |
| 到 142 的网速 | 原始日志：118→142 单流 101.44、四流 113.58 MB/s；142→118 单流 104.01、四流 112.75 MB/s；十条流两端字节数与摘要全相等 [C05] | 相符；四流已接近千兆线速 |
| 到 243、241 | 各两次 `Connection timed out`，连接超时设 8 秒 [C05][C12] | 相符；与 11-29 补充 04 里 243/241 直连 142 超时一致（推断：两个网段之间不通 22 端口） |
| 代理转发 | 只加载已有身份，限定 118 与三台目的主机，寿命 1800 秒；结束时代理进程 0 个 [C12][C13] | 符合转发裁定的条件 |
| 第 4 项的前提 | 补充 04 交付文件在场 [C14] | 相符 |
| 142 的 MTR 环境 | venv 7.7G [C15] | 相符；Python 小版本没查到，不影响决定 |
| 验收计划 | 计划与检查脚本的摘要在 21:45:49 记下，早于第一次验收运行；五对正反例都按预期 [C16][C17] | 相符；P2 因第 3 项没做而不适用 |
| 写到哪里 | 118 上只写了 `/home/thsxw/cl776_survey`；本机多了一对专用密钥（负责人批准） | 相符；这对密钥和 118 上的 authorized_keys 条目会留下 |

**我派发里的错。** 我把挂载点写成 `/mnt/reneg`，那是负责人截图里面板截断后的标签 [C10]，真实路径是 `/mnt/renegade`。执行方按纪律停下，由负责人改正。原因：交接里的截图读数被我当作路径照抄，没有标成待执行方核实。

**执行方处理得对的一处。** lab drive 的权限检查第一次被自动审批拒绝（挂载属于 aeon），执行方没有绕开，等负责人确认 aeon 同意后才重试，而且只做了 `test -r/-w/-x`，没有打开任何文件 [C06]。

## 3 118 能做什么（建议，待负责人定）

**事实（已核）**
- MTR 方案乙按 lzf 存放，每个样本约 0.432 MB；每个训练读盘约 41 MB/s；按 A100 MIG 估算，每颗种子 nuPlan 约 83 h、WOMD 约 57 h，3 颗种子 × 2 个数据集合计 420 卡时 [C18][C19][C20]。
- WOMD 训练输入：每条 426,444 B [C21] × 486,484 条 [C22] ≈ 207.5 GB。nuPlan 约 305 GB [C23]。
- 方案乙在微批 64 时，A100 上的分配峰值是 19,492.91 MiB [C24]；4090 有 24,564 MiB [C09]。
- 补充 04 判断“盘放得下”用的口径是留 20% 余量 [C25]，也就是输入不超过可用空间的 80%：WOMD 要约 260 GB，nuPlan 要约 381 GB。

**决定与方法。** 118 现在不排 MTR 训练，也不做数据中转。它能大幅缩短日程的用法只有一种：把 WOMD 的三颗 MTR 种子整组放到 118 的两张 4090 上（同一模型、同一数据集的三颗种子用同一种卡 [C26]）。WOMD 三颗种子按估算约 171 卡时，相当于 142 上 MTR 串行总量 420 h 的四成（推断：4090 每步多快还没测）。前提是在一块盘上弄到不少于 260 GB 的专用空间。现在两块盘加起来只有约 224 GB，而且都是别人也在写的盘，放不下。

这一步要请负责人去和实验室商量：例如请 aeon 或 waynecheng191 在 `/mnt/renegade` 上腾出约 260 GB，或者给 118 加一块盘。空间落实之后，我再写一份短测派发，测三样东西：在 118 自己的目录装环境并编译两个算子（`nvcc` 目前不在 PATH 里）；用 1,000 条子集在 4090 上跑几十步，测每步时间与显存峰值；做 MTR 的确定性验收短段。然后按已经写好的“建好加训完哪边早”规则，把 118 和 241、142 放在一起比 [C27]。WOMD 的数据要从 241 经本机四路中转送到 118，按 15.08 MB/s 的实测约需 4 小时（推断：这个速率测的是 243/241 到 142 的路，241 到 118 这条没测）[C28]。

**理由。** 网速不是瓶颈：两个训练合计读盘约 82 MB/s，但数据放在 118 本地盘上读，根本不过网。lab drive 用不上：它是 aeon 个人的挂载，即使有了权限，sshfs 走千兆网也只有约 110 MB/s 的上限，还要和别人共用。

**主要风险，以及会改变决定的证据。** 别人一天之内就能把盘写满（这次两块盘的可用空间一天内各多了几十 GiB），所以腾出来的空间必须是约定好给我们的，不能靠当时剩下的余量 [C03][C10]。会改变决定的证据有两个：一是 4090 上的每步时间慢到 WOMD 在 118 上完成反而更晚（短测会给出）；二是 241 的卡先空出来（那样按原规则 WOMD 就在 241 训）。

**一个替代，不选。** 不在 118 本地存数据，而是让 118 通过 sshfs 从 142 的 `/tmp3` 读。带宽上够用（两个训练约 82 MB/s，低于 113 MB/s），但有三个问题：需要在 118 上放能登录 142 的钥匙（新的信任关系，要负责人批准）；多日不间断的 sshfs 一断线，训练就中断；`/tmp3` 是单块机械盘，八个读者时约 165 MB/s，142 自己的 MTR 训练和 Wayformer 评估也在读它。

NDPNet 与 DenseTNT 维持交接里的安排：等它们的输入构建与训练入口就绪、知道数据体积以后再看 [C26]。

## 4 读了哪些文件

全文读过：交付、两份停步报告、验收计划、`step1_*` 七份记录、`item1_survey_directory`、`item1_largest_first_level_directories`、`item1_mtr_environment_size_142`、`item2_118_lab_access`、`item4_118_peer_routes`、`item4_local_agent_exit`、`item4_route_pin_sources`、`acceptance_fixture_results`、`acceptance_plan_before_run`、以下几个脚本：`inspect_peer_mounts.sh`、`lab_drive_access_118.sh`、`disk_use_118_r2.sh`、`run_118_route_agent.sh`。部分读过：`item1_system_inventory_r2`（盘、挂载、网卡、软件几节），`survey_acceptance_results`（结果行），`survey_codex_scan`（非逐条的汇总行与四条 REVIEW 行）。没读：`item1_disk_use_r2.txt`（9.4 MB 的逐目录表，只用了它导出的第一层汇总）、`bench_118_routes.py` 与其余 PowerShell 脚本、三份同行挂载记录全文（只核了摘要）。这些没读的文件不改变第 3 节的决定：决定所依据的数字都出自上面全文读过的原始输出。

```claims
C01 | sha | cl776_server118_survey\exec\DELIVERY_CL776_SERVER118_SURVEY_20261130.md | be340c9e7ed8356b187f6fd5b510900726b6e833ab4d37424d156b04955a3a3e
C02 | sha | cl776_server118_survey\DISPATCH_CL776_SERVER118_LABDRIVE_READONLY_SURVEY.md | 0c56eace5ece12ed741b65680e4fb184c679bef66ee21dfff89e3ebec88d0fd0
C03 | output | cl776_server118_survey\exec\records\item1_system_inventory_r2.txt | regex /dev/nvme1n1p1 ext4 1967845998592 1856174366720  91650879488 | exactly 1
C04 | output | cl776_server118_survey\exec\records\item1_system_inventory_r2.txt | regex NIC eno1 status=up speed_Mbps=1000 | exactly 1
C05 | output | cl776_server118_survey\exec\records\item4_118_peer_routes.txt | regex Connection timed out | exactly 4
C06 | output | cl776_server118_survey\exec\records\item2_118_lab_access.txt | regex result=no | exactly 3
C07 | output | cl776_server118_survey\exec\records\step1_owner_public_key_20261130.txt | regex FINGERPRINT expected=SHA256:hI8 | exactly 1
C08 | output | cl776_server118_survey\exec\records\step1_dedicated_client_key_20261130.txt | regex KEYGEN_EXIT expected=0 observed=0 | exactly 1
C09 | output | cl776_server118_survey\exec\records\step1_dedicated_login_20261130.txt | regex 24564MiB | exactly 2
C10 | sha | cl774_server118_handoff\SCREENSHOT_118_20261129_2159.png | 0bd39b2f44a10ae6d1233699e60407527d7037dd05a8ebc1668137fdb8c7a354
C11 | output | cl776_server118_survey\exec\records\item1_largest_first_level_directories.txt | regex /mnt/renegade/aeon\s1185178279936 | exactly 1
C12 | output | cl776_server118_survey\exec\run_118_route_agent.sh | regex ConnectTimeout=8 | exactly 1
C13 | output | cl776_server118_survey\exec\records\item4_local_agent_exit.txt | regex expected=0 observed=0 | exactly 1
C14 | sha | cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_04_20261129.md | 99f151ab123b18f9300fb03de01f84eca42768ef9353b813933c2b2444fb7cc3
C15 | output | cl776_server118_survey\exec\records\item1_mtr_environment_size_142.txt | regex 7.7G | exactly 1
C16 | output | cl776_server118_survey\exec\records\acceptance_plan_before_run.txt | regex OBSERVED_AT=2026-11-30T21:45:49 | exactly 1
C17 | output | cl776_server118_survey\exec\records\acceptance_fixture_results.txt | regex single-field violation.*match=False expected_match=False | exactly 5
C18 | line | cl722_mtr_trial_dispatch\GATE_SUPP04_AND_DECISIONS_MAP_SCHEME_WOMD_HOST.md | 27 | contains "Measured: 0.432 MB with the manifest"
C19 | line | cl722_mtr_trial_dispatch\GATE_SUPP04_AND_DECISIONS_MAP_SCHEME_WOMD_HOST.md | 47 | contains "Each 乙 training needs about 41 MB/s"
C20 | line | cl722_mtr_trial_dispatch\GATE_SUPP04_AND_DECISIONS_MAP_SCHEME_WOMD_HOST.md | 35 | contains "per seed about 83 h on nuPlan and 57 h on WOMD"
C21 | line | cl722_mtr_trial_dispatch\RELEASE_CL722_SUPP06_WOMD_EVAL_BUILD_r2.md | 16 | contains "426,444 B per record stored"
C22 | line | cl706_servers_reference_and_design_fix\SERVERS_142_243_241_REFERENCE_20261128.md | 32 | contains "486,484 个样本"
C23 | line | cl722_mtr_trial_dispatch\GATE_SUPP04_AND_DECISIONS_MAP_SCHEME_WOMD_HOST.md | 34 | contains "nuPlan input about 305 GB"
C24 | line | cl722_mtr_trial_dispatch\DELIVERY_CL722_PHASE_C_20261129.md | 32 | contains "19,492.91"
C25 | line | cl722_mtr_trial_dispatch\DISPATCH_CL722_SUPPLEMENT_04_COMPRESSION_ROUTES_241_r2.md | 36 | contains "fits on that disk with 20% margin"
C26 | line | cl774_server118_handoff\HANDOFF_CL774_SERVER_118_AND_LAB_DRIVE.md | 31 | contains "同一个模型、同一个数据集的三颗种子放在同一种卡上"
C27 | ruling | cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2152_wayformer_cert_supp04_r2.md | 5 | contains "WOMD 放哪台机器，按“建好加训完的日期哪边早”来定"
C28 | line | cl722_mtr_trial_dispatch\GATE_SUPP04_AND_DECISIONS_MAP_SCHEME_WOMD_HOST.md | 13 | contains "PC relay with four streams: 15.08 MB/s"
```
