# calib07 batch-extract attempt 1 工程验收报告

结论：`PASS`。父日志 `2021.06.12.11.48.53_veh-35` 已工程提取完成；这不是科学结论，排除文件内容和 `.npy` 均未打开，loader 未运行。

本报告由本次执行者 Codex 在 gate close 后依据本机落盘证据完成，属于执行者自验，不是独立或 cross-family 复审。

## 1. 批准、占用、gate 与执行方式

- 用户只批准动作二 `batch-extract` attempt 1，绑定特定请求 v1 SHA `152b46056c2fd7007a55980db6b849df4913e7c0f3e625e0e392e146863866de`；不授权重试、自动重连或其他服务器动作。
- 本批占用未在动作一后释放。用户重新确认：另一主线当时没有服务器任务；占用由用户本人担保，另一主线没有自己确认；距下一次 preflight/launch 至少 60 分钟；VPN 已连接且本机在动作与验收期间保持唤醒。占用确认文本 SHA `8d2c7cc1da626b310ea6154e61d6dab0224e3002739711b3d245b258f3f64252`。
- `21:30` 只是 plan 占位，不作为另一主线真实安排；用户接受最晚开始 `20:30` 和代码截止线 `20:25`。
- 批准记录 SHA `a5d58d786fdf68890d1b59adc51afaf23cbefcc3bb747c2066492cc448f8b735`；从批准记录最后写入到唯一 worker SSH 启动为 75.206 秒，低于 4 分钟门槛。
- open audit SHA `46a446e7919f241ebe0e7e2ad929b98131db63c25b063e504dbf5a16c5556a7c`；只打开 batch-extract 固定的六个开关。
- 只对固定 runner 命令请求 `sandbox_permissions=require_escalated`；runner 只启动一次并返回 exit 0。是否出现独立宿主确认界面，工具没有提供证据，记为“无法确定”。
- runner 返回后先 close，再读取证据。close audit SHA `849e7ba299ef46ca896fe4a883c0b410570c733bc74fc096334e4cd5a77a94b5`；close 后 policy SHA `e5ddbfbf37b910dbbb59f48b1f2019dc4566d1ae8ad0978c6b8061dd3fbe17e6`，`scaleout_batch_calib07.execution_forbidden=true`，true authorization switches 为空。
- 用户要求登记的 Claude 动作一核对边界已单独写入 `ACTION1_CLAUDE_CROSS_MODEL_CHECK_RECORD.md`（SHA `955930344b7591e3ae483ec263fd4e5f0bc2022bd9d6df72802b22e633fddbc9`）：只读本机证据、未连接服务器、会话不是 fresh。工作区没有独立 verdict、精确模型或回复 SHA，故不补造。该记录同时如实登记动作一上传耗时 2.390 秒、门禁 I/O PSI some/full 均为 0.42，比前几批高，来源未查。

## 2. 批次、worker 与回执证据

- `batch_summary.json` SHA `0efff8ec21338d66df9febfc867ba2300d966d3dae0f8d94a69c042126e6c972`；schema `skillformer_scaleout_batch_driver_summary_v6`，状态 `COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED`，`reason=null`，`unclosed_running_parent=null`，计划与接受列表均只有目标父日志。
- `retry_performed=false`、`automatic_cleanup_performed=false`、单父日志并发数 1。
- `plan_used.json`、`clock_measurement_used.json` 和 `policy_used.json` 的 SHA 分别为 `6625b32d9bcb1fef7cac562a04940379e43a7162591d2210bd96352d7ffa8432`、`5f711ef40d3d561151bcfcd441e4659d005130f23fc69560ed729d05fdaa9bb9`、`9e9ec11c64f0f6bdb79fdd2f5397955e14f698916e717a1c5f6f5e967b2fd956`，与固定 plan、时钟记录和 gate-open policy 一致。
- `worker.stdout.bin` SHA `5c0979b17d101cdd7c1ddd3fe2d74f09f88792cd1004722df411b67bc0188cba`，以固定 worker SHA 的 READY 行开头；READY 后字节与 canonical `worker_result.json` 完全一致。
- 外层 `worker.stderr.bin` 为 0 B；worker 结果记录 `ssh_connections=1`、`retry_performed=false`、`cleanup_performed=false`。
- `parent_receipt.json` SHA `8f1dc78abe74746aa87a1e0a3af4e85ee247b2f892a99d02aaf1a396d6809568`；worker 结果中的 base64 回执解码后与该文件逐字节一致。role、parent、attempt、control SHA、stat、地图、limits 和固定 plan 相符。
- 回执生成链检查了 supervisor 回执、GNU time、summary 和 manifests；两个受监督进程的最终计量均为 `waitid(WNOWAIT) + preopened /proc/PID/io + wait4 before reap`、exit 0，物理读盘交叉核对均为 `both_nonzero`。本父日志最终为 `ENGINEERING_ACCEPTED`。
- 提取器 stderr 只读取回执中的工程元数据，没有打开其服务器文件：13,005 B，SHA `a53f32c50602d4e114615895962946de530b3920bb7353ce14090fac6f51f71d`，45 次固定白名单 warning，处置为 `REVIEWED_NONFATAL`。这是工程白名单，不是科学审查。

## 3. 记录数与提取器实际网格

- 回执：记录数 1,022，正式排除计数 118，合计 1,140。
- 独立比较使用已保存的本地 capture `preflight/timeline_full_run01_b3of4/stdout.json`（SHA `d79eda1069980a6ff8f0a2b9ffb8d70f8f421649cb23a94589e110bcb50ee5da`）中该父日志的 `origin_us=1623513232150620`、`last_frame_us=1623518931101399`。
- 按实际入口继承的 `anchors()` 规则 `range(origin, last_frame + 1, 5,000,000)` 独立复算：`floor((last_frame_us-origin_us)/5,000,000)+1=1,140`，最后一个网格时刻距最后一帧 3.950779 秒。因此 `1,022+118=1,140` 与提取器实际网格相符。
- 冻结 timeline 的 `valid_anchors_provisional=1,013` 是 lidar 代理，不是本次提取器网格门槛。实际记录比该代理多 9 条（约 0.89%）；这里只报告差异，不凭数量推断具体点或原因。
- 没有读取排除 JSON 内容，没有推断 118 个排除分别对应哪些点或原因。

## 4. 资源、估算对照与门禁

| 项 | 实际值 | 上限 | 比例 |
|---|---:|---:|---:|
| `rchar` | 8,600,393,467 B | 15,305,998,336 B | 56.19% |
| 物理 `read_bytes` | 1,243,566,080 B | 5,839,765,504 B | 21.29% |
| 输出字节 | 174,998,709 B | 258,998,272 B | 67.57% |
| 最大 RSS | 1,399,512 KiB（约 1.335 GiB） | 8 GiB 地址空间门槛 | 仅记录，不把 RSS 与地址空间当作同一指标 |
| GNU 墙钟 | 286.71 s | parent timeout 1,080 s | 26.55% |

- 实际物理读为 1.2436 GB：是 Claude 4.4 GB 推断的 28.26%；是本地 3.6923–5.0052 GB 规划区间端点的 33.68%–24.85%，低于整个区间。该差异说明先前物理读外推很保守，不证明未来缓存状态相同。
- 实际 rchar 比例 56.19%，位于本地三个模型的 32.93%–81.25% 范围内，也位于用户转达的 Claude 33%–68% 范围内。单个模型分别预测 32.93%、69.92%、81.25%，仍有明显分歧。
- 实际墙钟 286.71 秒，比 60–180 秒规划上界长 106.71 秒（为上界的 159.28%），但没有触发 900 秒 inner timeout 或 1,080 秒 parent timeout。该偏差需要保留为后续时长规划证据。
- 实际 RSS 1.335 GiB 落在原 1.16–2.24 GiB 规划区间内。实际输出比例 67.57%，接近原 66.97% 线性投影，差约 0.60 个百分点。
- 两个受监督进程分别为：`rchar=836,843 / 8,599,556,624 B`，`read_bytes=4,096 / 1,243,561,984 B`，`ru_maxrss=18,060 / 1,399,512 KiB`；均 exit 0。不根据这些计量推断第一个进程的具体身份。
- 两次服务器保守门禁均通过：样本一 load1 `20.89`、MemAvailable `36,738,320 KiB`、I/O PSI some/full `0.00/0.00`；样本二为 `22.44`、`33,404,152 KiB`、`0.00/0.00`。提取过程中没有连续 I/O 压力检查，本批保护主要来自用户担保的独占窗口。
- GO 决定时距截止线还有 `23,501.067 s`；没有超时、上限触发或阈值放宽。

## 5. 账本链

- V0 账本 revision 4→5→6 的 SHA 链逐项连续；每次只改变目标父日志。
- 目标状态依次为 `NOT_STARTED` → `RUNNING` → `ENGINEERING_ACCEPTED`；已接受父日志数由 2 增至 3，最终没有 `RUNNING` 项。
- revision 4/5/6 SHA 分别为 `081bf416e9c232b9c1fb3a7ea50540f34fd3c4a50f76fff3caf6c31c411c842c`、`bee89f8ce9730ae7ea06cf9291a897f73f6fe51d0a6878855e3d9c08d7925a7e`、`a19669b7cf0664a5e81902d205a4949118f2574683ce21a751314c0f86281821`；最终值与 `batch_summary.json` 一致。

## 6. 七点重估、边界和释放判断

- 七点本地重估见 `RCHAR_SEVEN_POINT_REESTIMATE_REPORT_V1.md`，SHA `74cb6e3d8a60b720f577daf1e8d085b0bbca75f1d126ce792d1c1b75d5dbc410`。脚本/JSON/CSV SHA 为 `b2ce3a1f52d81f3fa732ce7d02526f2ae5ea4452dfa7edc37c88a4f4332f987e` / `3fbc19cc5935baeb3c4c5ffb435903f4eb739f4ea63f46ce257f8bd8cad935e4` / `4f22333023ab74bfff3ad4905e427c59b162ed095cccccb0e964aa72ee659541`。
- 七点留一最大误差为 38.36%–158.85%；模型仍不稳定。没有选择模型、修改固定公式、重新开放用户已经决定的方向 2、解锁 calib04 或授权下一批。
- `arrays_checked=false`、`numeric_arrays_read_by_receipt=false`、`scientific_conclusion=false`。没有打开 `.npy`，没有读取排除文件内容，没有运行 loader 或计算科学指标。
- 本次占用期间动作一和动作二的每条 SSH 都有本机正常结束证据：动作一 control-upload returncode 0、stream complete、无 transport/stream error；动作二唯一 worker SSH 正常返回、外层 stderr 为空，结果与回执通过 driver 校验。
- 唯一已启动父日志为 `ENGINEERING_ACCEPTED`，有通过 driver 检查的 parent receipt；其生成链要求 supervisor 组清空、最终计量完整且无错误或触发；`unclosed_running_parent=null`。
- 因此通用请求 v4 第 5 节的三项正常释放条件全部满足。没有为释放另行连接服务器或查询进程；释放通知应在本轮最终答复中给出。是否已经实际恢复另一主线批准行，须以后续用户说明为准，不能由本报告推测。
