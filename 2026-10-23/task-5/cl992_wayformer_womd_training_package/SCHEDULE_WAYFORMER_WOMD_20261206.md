# Wayformer WOMD 一格：缓存、冻结、训练、训练后 10 步（统一格式）

Tier 1 - 负责人据此定 S2 与排卡；一个时间写错会让卡空等或两条线抢同一份设备，代价是卡时与日程，不动任何运行；恢复途径：按新读数重算本表。
Action: none

写于 2026-12-06 15:25，会话「Wayformer 装批修订审查（6）」，回应负责人 12-06 第二条消息的统一格式要求 [C01]，“只读，不改任何运行” [C02]。审查方不连服务器，服务器状态全是执行方读数，注明读数时刻。时间为 UTC+08。

标注：**实测** = 执行方读数或已存输出；**推断** = 由实测速率外推；**估计** = 本线没有同类实测，写依据；**估不了** = 写缺什么。

- 输入：签字包 r3 [C03]、S3 缓存构建派发 [C04]、本目录 `records\` 下的估算输出、142 的执行方记录、台账快照、NDPNet/DenseTNT 关键路径表 [C05]。写出：本文件、`code\schedule_times_01.py` 及其输出 `records\SCHEDULE_TIMES_01.txt` [C06][C07]。下游：负责人排卡与 S2。开销：无执行。

## 0 服务器状态（执行方读数）

| 主机 / 卡或盘 | 读数时刻 | 读数 | 出处 |
|---|---|---|---|
| 142 GPU0 的 MIG 7g.40gb | 12-06 11:11:27 | Wayformer nuPlan 08 证书 11:10:48 启动，八个批量为一的工作进程 [C10]；首进度 1/2,915 窗 [C11][C12]；八个进程各占 754 MiB [C13] | 142 记录 #2161 |
| 142 GPU1 整卡 | 12-06 11:11:27 | pid 632320 占 23,680 MiB [C14]；台账记 GPU1 归 MTR 的 nuPlan [C15] | #2161 |
| 142 GPU1 整卡 | 12-06 11:02:20 | 另有 pid 3043336 占 2,524 MiB，归属未知 [C16][C17][C18]；11:11:27 的列表里 GPU1 下列的是 pid 632320 [C14] | #2159 |
| 142 Wayformer nuPlan 08 训练 | 12-06 11:02:20 | 已完：150 轮，退出码 0 [C19][C18] | #2159 |
| 142 `/tmp3`（`/tmp3/thsxw_wf` 所在盘） | 12-06 11:02:20 | 可用 2,659,377,291,264 B [C20][C21][C18] | #2159 |
| 142 `/tmp3` | 12-05 20:32:48 | 可用 2,674,771,365,888 B，总 5,952,694,763,520 B，已用 55% [C22][C23][C24] | #2144 |
| 142 `/tmp3` | 11-30 20:49:48 | 可用 3,304,986,882,048 B，已用 44% [C25][C26][C27] | #0224 |
| 142 `/home` | 11-30 20:49:48 | 可用 90,847,379,456 B，已用 100%，总 19,919,927,513,088 B [C28][C29][C27] | #0224 |
| 142 根分区 `/` 与其他挂载 | — | 本线记录里找不到读数 [N01] | — |
| 241 GPU1 | 12-06 10:21:41 | MTR WOMD 06 的 a0009 在此接续 [C30] | 台账 12:05:41 条目转述 |
| 241 GPU0 | 读数时刻未写 | 留出线 7b 盲终拟合，代码把 GPU 固定为 0 [C31]；W1 期间剩余显存最低 19,809 MiB [C32] | 台账 01:14、09:58 条目 |
| 241 `/mnt/evo` | — | 本线没有读数 [N01] | — |

142 只读余量结论：`/tmp3` 最新为 2,659,377,291,264 B（12-06 11:02:20）[C20][C18]，`/home` 最新为 90,847,379,456 B（11-30 20:49:48）[C28][C27]，根分区找不到读数 [N01]。S3 派发第 1 步要求执行方重读 142 各挂载的 `df -B1` [C08]。

## 1 缓存（S3，派发待负责人转发）

| 步 | 在哪 | 前置 | 时长 | 最早开始 | 最早完成 |
|---|---|---|---|---|---|
| A0 第 0 步：核绑定摘要与理由 | 执行方，本机 | 负责人转发 S3 派发；派发 15:17 交付 [C09] | 估计 1 小时以内；依据：只核摘要与理由，本线无计时 | 转发即开始 | 转发后约 1 小时 |
| A1 第 1 步：只读读数、盘线与内存预留、验收计划与脚本、本机演练 | 142、241 只读；本机 | A0 | 估计 4–12 小时；依据：只读读数加脚本本机演练，本线无同类计时 | A0 后 | 转发后约 5–13 小时 |
| A2 审查方把关 phase A | 本机，审查方 | A1 交付 | 估计 2–4 小时；依据：审查方估计，无计时 | A1 交付后 | A1 交付后约 2–4 小时 |
| B2 241 核对与 00008 重转 | 241 CPU 与盘 | A2 书面接受 | 估不了：无先例计时 | A2 后 | 估不了 |
| B3 中转 100 个转换分片 | 241 → 本机 → 142 | B2 | 本机到 142 一段推断 0.41 [C40] 到 0.97 [C41] 小时：33,920,809,078 B [C42]，CL463 本机到 142 两次实测 9.3 与 21.9 MiB/s [C43][C49]；241 到本机一段无实测 | B2 后 | 估不了 |
| B4 导入与单场景预检 | 142 CPU | B3 | 估不了 | B3 后 | 估不了 |
| B5 00008 两份独立写出与比对 | 142 CPU | B4 | 估不了：未单独估 | B4 后 | 估不了 |
| B6 全量 100 根写出 | 142 CPU 与 `/tmp3` | B5 | 推断 2.01 [C44]（八路理想）到 16.09 [C45] 小时（单进程）：AutoBot 在 241 的写出秒数之和乘每记录字节比 2.209 [C46]；未计 aarch64 核速、争用与降速 | B5 后 | B5 后至少 2.01 小时 [C44] |
| B7 身份与计数核对 | 142、241 | B6 | 估不了：无先例计时 | B6 后 | 估不了 |
| B8 lzf 无损重新打包、逐元素比对、正式入口读取全部根 | 142 | B7 | 重新打包推断单进程 3.21 小时 [C47]（CL465 第 0001 批每秒 63,577,935 B 外推 [C48]）；比对与读取估不了 | B7 后 | 估不了 |
| B9 交付与审查方把关 | 本机 | B8 | 估计 2–4 小时；依据：审查方估计，无计时 | B8 后 | 估不了 |

缓存合计估不了：B2、B4、B5、B7 没有计时依据，能估的几项都没有计入争用、降速与交付。

## 2 冻结（S1）

| 步 | 在哪 | 前置 | 时长 | 最早开始 | 最早完成 |
|---|---|---|---|---|---|
| F1 S1 签字（签 r3） | 负责人 | r3 已交付并过 v6 闸 [C03][C50] | 负责人定 | 现在 | 负责人定 |
| F2 训练登记 v1.0 冻结件（r3 第 1.4 节签字文本）、WALK/EVIDENCE、推送取时间戳 | 本机，审查方 | F1 | 估计 3–6 小时；依据：审查方估计，无计时 | F1 后 | F1 后约 3–6 小时 |
| F3 开训前绑定表：UniTraj 树、训练入口、写出脚本、两份 YAML、有序 lzf 根清单及其 SHA，附于冻结件 [C51] | 本机，审查方 | F2；缓存 B9 获接受 | 估计 1–2 小时；依据：审查方估计 | F2 与 B9 都完成后 | 估不了 |

冻结件照签字文本写，不另送审：负责人原话“复核后不再送审，改完过 v6 闸直接交负责人签 S1。” [C52]

## 3 训练（S2 暂缓，下表按审查方建议的甲案）

| 步 | 在哪 | 前置 | 时长 | 最早开始 | 最早完成 |
|---|---|---|---|---|---|
| T0 S2 排卡签字 | 负责人 | 负责人原话“S2 暂缓，等关键路径表” [C53] | 负责人定 | 关键路径表之后 | 负责人定 |
| T1 训练派发与开训前闸的两份文件 | 本机，审查方 | F2、F3、T0 | 估计 3–6 小时；依据：审查方估计，无计时 | 三者都完成后 | 估不了 |
| T2 种子 20261006 | 142 GPU0 的 MIG 7g.40gb | T1；MIG 上 08 证书 [C10]、其后四窗串行审计、比对与 access_check [C54]、CL807 07/08 的 GPU 段 [C55] 都完成 | 推断 65.5 [C56] 到 78.7 [C57] 小时：nuPlan 在 142 实测每批 0.4137 [C58] 到 0.4967 s [C59]，每轮 3,801 批（AutoBot 的计数 [C60]，Wayformer 实数待 B7），150 轮 | 不早于 12-07 22:06 [C61]：只计证书，按 06 证书速度推断 [C62] | 不早于 12-10 15:36 到 12-11 04:48 [C63] |
| T3 种子 20261007 | 同上 | T2 | 推断 65.5 到 78.7 小时 [C56][C57] | 不早于 12-10 15:36 [C64] | 不早于 12-13 09:06 到 12-14 11:30 [C64] |
| T4 种子 20261008 | 同上 | T3 | 推断 65.5 到 78.7 小时 [C56][C57] | 不早于 12-13 09:06 [C65] | 不早于 12-16 02:36 到 12-17 18:12 [C65] |
| 乙案（替代 T2–T4） | 142 MIG 与 GPU1 | 负责人把 GPU1 改派给 WOMD；两份设备同时空出；T1 | 推断 144.2 小时 [C66]：两颗并行，第三颗接先空出的设备 | 不早于 12-08 09:49 [C67]：MTR nuPlan 06 按首轮速度推断结束 [C68] | 不早于 12-14 10:01 [C67] |

表中“不早于”是下界：计入了证书（乙案另计 MTR nuPlan 06），没有计入审计、CL807 07/08 GPU 段、缓存交付、冻结与 S2，这几项任一更晚，开始就更晚 [C61]。

## 4 训练后 10 步（r3 第 4 节 [C03]）

| 步 | 在哪 | 前置 | 时长 | 最早开始 | 最早完成 |
|---|---|---|---|---|---|
| P1 每颗训练回执、checkpoint 归档 | 142 | 该颗训完 | 估不了：归档方式由派发定 | 每颗训完即做 | 估不了 |
| P2 ① 训练侧 ego 原生误差与位移逐记录私封，只交计数、分布与 SHA | 142 | P1 | 估不了：本模型在 WOMD 上没有先例 | 该颗回执齐后 | 估不了 |
| P3 ② 科学冻结：模块其余 35 行的起草可与训练并行；逐项裁定、复审、批准字节与时间戳在 ① 之后；之后算 12b/C-train 表 | 本机 | 起草：无；定稿：P2 | 估不了：取决于裁定 | 起草现在可开始 | 估不了 |
| P4 分析代码移植到 Wayformer WOMD 与替身测试 | 本机与 241 | 无 | 估不了 | 现在 | 估不了 |
| P5 241 建 Wayformer 评估端输入（32 槽） | 241 CPU 与盘 | 派发与放行；训练期间可做 | 估不了：241 盘没有读数，AutoBot 评估缓存的耗时记录没有找到 | 派发放行后 | 估不了 |
| P6 交接：checkpoint、配置与代码 142 → 本机 → 241 | 142、本机、241 | P1 | 估不了 | P1 后 | 估不了 |
| P7 ③ 生产者与正幅封存，三颗共 30 套 | 241，要一张卡 | P6；241 有卡 | 估不了：本模型 WOMD 前向成本未测，241 的卡何时空没有读数 | P6 后 | 估不了 |
| P8 ④ 最终冻结、跨家族终审、推送 | 本机 | P3、P7 | 估不了 | P3、P7 后 | 估不了 |
| P9 ⑤ 每颗一次真值读取与联合计算 | 241 | P8；三颗全部完训、回执齐 | 估不了：读取的计算时长与等卡时间没有本模型的依据 | P8 后 | 估不了 |
| P10 发布并打开获准结果 | 241 | P9 | 只有“打开”一步可参照 AutoBot WOMD：打开读数的派发 12:42 发出 [C69]，12:58 读数已打开 [C70]；不含读取与联合计算 | P9 后 | 估不了 |

出登记读数的日期估不了：P2、P3、P5–P9 都没有本模型的耗时依据，P7 还要等 241 的卡。

## 5 本线占用或排队的卡

- 现在占用：无卡。S3 缓存构建不用 GPU，派发要求建缓存的进程都把 `CUDA_VISIBLE_DEVICES` 置空 [C71]。
- 排队：甲案排 142 GPU0 的 MIG，在 08 证书及其审计、CL807 07/08 GPU 段之后 [C54][C55]；乙案要 GPU1，须负责人改派。训练后 P7 要 241 一张卡，尚未排。
- 非卡资源：S3 期间占 142 的 CPU、内存与 `/tmp3`（长期三份估约 879,580,440,434 B [C72]），241 的 CPU 与盘（一个分片重转、100 个分片读出），本机中转带宽。

## 6 会与哪条线抢同一资源

1. 142 MIG：Wayformer nuPlan 08 证书及其后的审计 [C10][C54]；CL807 07、08 噪声生产的 GPU 段也绑 MIG [C55]。
2. 142 GPU1：MTR nuPlan，06 推断约 12-08 09:49 完 [C68]，07、08 若同卡接续约 12-19 01:25 [C73]；乙案会挤占。
3. 142 CPU、内存与 `/tmp3`：缓存构建与证书的八个工作进程 [C10]、MTR nuPlan 读盘争用；派发的降速线是 10% [C74]。
4. 241 CPU、盘与带宽：S3 的 B2、B3 与训练后 P5 和 MTR WOMD 训练争用 [C30]；P7 的卡与 MTR WOMD、GPU0 的 7b 盲终拟合排队 [C31]。
5. 本机中转：142 与 241 不通，数据经本机 [C75]；同时段别的中转会争带宽，本线没有读数。
6. NDPNet/DenseTNT：其关键路径表写“241、142：本线不占” [C76]，现在不争。
7. 审查方人手：S3 phase A 把关、冻结件、训练派发都在审查方，按到达先后做。

## 7 关键路径判断

- 训练开始取四者最晚：冻结件与绑定表（F3）、缓存获接受（B9）、S2 签字（T0）、MIG 空出。MIG 一项只计证书就不早于 12-07 22:06 [C61]（推断），审计与 CL807 07/08 GPU 段的时长估不了。
- 甲案三颗训完不早于 12-16 02:36 到 12-17 18:12 [C65]；乙案不早于 12-14 10:01 [C67]，须两份设备同时空出，并让 MTR nuPlan 07、08 换卡或推后。两者都是下界推断。
- 出登记读数的日期估不了（第 4 节）。
- 有新的证书进度或 MTR nuPlan 读数时，更新估算输出后重跑 `code\schedule_times_01.py` [C06]。

## 8 读了什么

- 全读：`records\ESTIMATE_MTR_142_01.txt`、`ESTIMATE_SUPPLEMENT_01.txt` 至 `_03.txt`、`SCHEDULE_TIMES_01.txt`；142 记录 #0224 的 stdout；NDPNet/DenseTNT 关键路径表 [C05]。
- 部分：r3 第 0–5 节 [C03]；`ESTIMATE_OUTPUT_02.txt` 第 10–25 条；142 记录 #2144 stdout 前 16 条与 meta、#2159 与 #2161 的 stdout（每条前 700 字）与 #2161 meta；台账快照中引用的各条及其所在条目标题。
- 没读：上列与 claims 所引以外的文件。

```claims
C01 | ruling | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06_2.txt | 4 | contains "统一格式：每一步一行"
C02 | ruling | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06_2.txt | 4 | contains "只读，不改任何运行"
C03 | sha | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 1ade79da6afde119f66dad306c8e112977e8009f6744ff08813df966c4714d69
C04 | sha | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | c89a2e5f99f6858fef1b943d6b0fedbfbcd649bade3f6df5689bcb6e96fe9751
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CRITICAL_PATH_NDPNET_DENSETNT_20261206.md | 1 | contains "NDPNet / DenseTNT 关键路径表"
C06 | sha | T5\cl992_wayformer_womd_training_package\code\schedule_times_01.py | e771fea1be395b6d9a6354f5a82912a3fa0bc1a28dd6ec824ba0d55d44f10fdf
C07 | sha | T5\cl992_wayformer_womd_training_package\records\SCHEDULE_TIMES_01.txt | 217f75e6ee9b938ab7279a00323798d97aee6b0c2e4324a6056471a259582fcb
C08 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 65 | contains "`df -B1` of every mount on 142 and on 241"
C09 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 6 | contains "Written 2026-12-06 15:17"
C10 | line | T5\cl788_wayformer_ledger_stage_b\REPORT_S07_DISPOSITION_AND_S08_CERTIFICATE_LAUNCH_20261206.md | 23 | contains "launched at 11:10:48.269, PID 102935, using eight batch-one workers"
C11 | line | T5\cl788_wayformer_ledger_stage_b\REPORT_S07_DISPOSITION_AND_S08_CERTIFICATE_LAUNCH_20261206.md | 25 | contains "1/2915 windows, 12/2,563,170 actions"
C12 | line | T5\cl471_wayformer_training\remote\ssh142_log\2161_10.2.15.142\stdout.txt | 10 | contains "2026-12-06T11:11:27.373+08:00"
C13 | line | T5\cl471_wayformer_training\remote\ssh142_log\2161_10.2.15.142\stdout.txt | 1 | contains "GPU-d675772b-2b14-5155-8855-14786b425f58, 104853, 754"
C14 | line | T5\cl471_wayformer_training\remote\ssh142_log\2161_10.2.15.142\stdout.txt | 9 | contains "GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe, 632320, 23680"
C15 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206.txt | 3873 | contains "GPU 1 归 MTR 的 nuPlan"
C16 | line | T5\cl471_wayformer_training\remote\ssh142_log\2159_10.2.15.142\stdout.txt | 4 | contains "3043336"
C17 | line | T5\cl471_wayformer_training\remote\ssh142_log\2159_10.2.15.142\stdout.txt | 4 | contains "2524 MiB"
C18 | line | T5\cl471_wayformer_training\remote\ssh142_log\2159_10.2.15.142\stdout.txt | 4 | contains "2026-12-06T11:02:20"
C19 | line | T5\cl471_wayformer_training\remote\ssh142_log\2159_10.2.15.142\stdout.txt | 5 | contains ""completed_epochs": 150, "exit_code": 0"
C20 | line | T5\cl471_wayformer_training\remote\ssh142_log\2159_10.2.15.142\stdout.txt | 4 | contains "2659377291264"
C21 | line | T5\cl471_wayformer_training\remote\ssh142_log\2159_10.2.15.142\stdout.txt | 4 | contains "/tmp3/thsxw_wf"
C22 | line | T5\cl471_wayformer_training\remote\ssh142_log\2144_10.2.15.142\stdout.txt | 15 | contains "2674771365888"
C23 | line | T5\cl471_wayformer_training\remote\ssh142_log\2144_10.2.15.142\stdout.txt | 15 | contains "5952694763520"
C24 | line | T5\cl471_wayformer_training\remote\ssh142_log\2144_10.2.15.142\meta.json | 4 | contains "2026-12-05T20:32:48+08:00"
C25 | line | T5\cl471_wayformer_training\remote\ssh142_log\0224_10.2.15.142\stdout.txt | 6 | contains "3304986882048"
C26 | line | T5\cl471_wayformer_training\remote\ssh142_log\0224_10.2.15.142\stdout.txt | 6 | contains "44% /tmp3"
C27 | line | T5\cl471_wayformer_training\remote\ssh142_log\0224_10.2.15.142\stdout.txt | 8 | contains "2026-11-30T20:49:48+08:00"
C28 | line | T5\cl471_wayformer_training\remote\ssh142_log\0224_10.2.15.142\stdout.txt | 7 | contains "90847379456 100% /home"
C29 | line | T5\cl471_wayformer_training\remote\ssh142_log\0224_10.2.15.142\stdout.txt | 7 | contains "19919927513088"
C30 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206.txt | 6964 | contains "a0009在241 GPU1接续"
C31 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206.txt | 5559 | contains "冻结 make_binding.py 把 GPU 固定为 0"
C32 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206.txt | 5582 | contains "W1 期间剩余显存最低 19,809 MiB"
C40 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_SUPPLEMENT_03.txt | regex at 21\.9 MiB/s 0\.41$ | exactly 1
C41 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_SUPPLEMENT_03.txt | regex at 9\.3 MiB/s 0\.97$ | exactly 1
C42 | line | T5\cl211_womd_train_repilot\REPORT_CL211.md | 12 | contains "converted_v2 共 33,920,809,078 B"
C43 | line | T5\cl463_a100_survey\REPORT_CL463.md | 57 | contains "9.3 MiB/s"
C49 | line | T5\cl463_a100_survey\REPORT_CL463.md | 57 | contains "21.9 MiB/s"
C44 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_OUTPUT_02.txt | regex ^ESTIMATE 8-way ideal native write hours 2\.01$ | exactly 1
C45 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_OUTPUT_02.txt | regex single-process native write hours \(CL211 sum x bytes ratio\) 16\.09$ | exactly 1
C46 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_OUTPUT_02.txt | regex bytes-per-record ratio 2\.209$ | exactly 1
C47 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_SUPPLEMENT_03.txt | regex raw bytes 3\.21$ | exactly 1
C48 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_SUPPLEMENT_03.txt | regex bytes/s 63577935$ | exactly 1
C50 | line | T5\cl992_wayformer_womd_training_package\CLAIMS_WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3_2.txt | 194 | contains "RESULT: PASS"
C51 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 93 | contains "开训前在冻结件附绑定表"
C52 | ruling | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06_2.txt | 3 | contains "复核后不再送审，改完过 v6 闸直接交负责人签 S1。"
C53 | ruling | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06_2.txt | 3 | contains "S2 暂缓，等关键路径表"
C54 | line | T5\cl788_wayformer_ledger_stage_b\REPORT_S07_DISPOSITION_AND_S08_CERTIFICATE_LAUNCH_20261206.md | 31 | contains "four-window serial audit, comparison and access_check"
C55 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206.txt | 3854 | contains "CL807 GPU 段只用 GPU 0 MIG"
C56 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_OUTPUT_02.txt | regex mostly_alone_08 batches/epoch 3801 epochs 150 65\.5$ | exactly 1
C57 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_OUTPUT_02.txt | regex concurrent_06_07_max batches/epoch 3801 epochs 150 78\.7$ | exactly 1
C58 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_OUTPUT_02.txt | regex ^NUPLAN 20261008 card gpu1 .* s_per_batch 0\.4137$ | exactly 1
C59 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_OUTPUT_02.txt | regex ^NUPLAN 20261007 card mig0 .* s_per_batch 0\.4967$ | exactly 1
C60 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md | 9 | contains "每个 epoch 3,801 步"
C61 | output | T5\cl992_wayformer_womd_training_package\records\SCHEDULE_TIMES_01.txt | regex ^PLAN_A start_lb 2026-12-07 22:06 \(MIG, certificate end only\)$ | exactly 1
C62 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_SUPPLEMENT_01.txt | regex ^INFERENCE seed-08 certificate hours at the seed-06 pace 34\.9 end about 2026-12-07 22:06$ | exactly 1
C63 | output | T5\cl992_wayformer_womd_training_package\records\SCHEDULE_TIMES_01.txt | regex ^PLAN_A seed 20261006 start_lb 2026-12-07 22:06 end_lb 2026-12-10 15:36 to 2026-12-11 04:48$ | exactly 1
C64 | output | T5\cl992_wayformer_womd_training_package\records\SCHEDULE_TIMES_01.txt | regex ^PLAN_A seed 20261007 start_lb 2026-12-10 15:36 end_lb 2026-12-13 09:06 to 2026-12-14 11:30$ | exactly 1
C65 | output | T5\cl992_wayformer_womd_training_package\records\SCHEDULE_TIMES_01.txt | regex ^PLAN_A seed 20261008 start_lb 2026-12-13 09:06 end_lb 2026-12-16 02:36 to 2026-12-17 18:12$ | exactly 1
C66 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_OUTPUT_02.txt | regex ^ESTIMATE two concurrent then one alone hours 144\.2 days | exactly 1
C67 | output | T5\cl992_wayformer_womd_training_package\records\SCHEDULE_TIMES_01.txt | regex ^PLAN_B start_lb 2026-12-08 09:49 end_lb 2026-12-14 10:01 | exactly 1
C68 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_MTR_142_01.txt | regex ^ESTIMATE seed06_end at epoch1 pace 2026-12-08 09:49$ | exactly 1
C69 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206.txt | 6989 | contains "2026-12-06 12:42 科研（3）：CL986 交付接受"
C70 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206.txt | 6999 | contains "2026-12-06 12:58 科研（3）：AutoBot WOMD 登记读数已打开"
C71 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 56 | contains "every cache-build process runs with `CUDA_VISIBLE_DEVICES` empty"
C72 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_SUPPLEMENT_04.txt | regex lzf 879580440434$ | exactly 1
C73 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_MTR_142_01.txt | regex ^ESTIMATE seed08_end_if_serial_no_gap at epoch1 pace 2026-12-19 01:25$ | exactly 1
C74 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206.txt | 3003 | contains "步时中位数升超 10% 就降速"
C75 | line | T5\cl463_a100_survey\REPORT_CL463.md | 11 | contains "142 连 243、241、139 的 22 端口都超时"
C76 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CRITICAL_PATH_NDPNET_DENSETNT_20261206.md | 99 | contains "241、142：本线不占"
N01 | nocode | 说明本线记录里有无读数，不是对代码的断言
```
