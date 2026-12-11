# calib05 batch-extract attempt 1 工程验收报告

结论：`PASS`。父日志 `2021.09.10.15.00.33_veh-45` 已工程提取完成；这不是科学结论，排除文件内容和 `.npy` 均未打开，loader 未运行。

本报告由本次执行者 Codex 在 gate close 后依据本机落盘证据完成，属于执行者自验，不是独立或 cross-family 复审。

## 1. 批准、gate 与执行方式

- 用户只批准动作二 `batch-extract` attempt 1，绑定特定请求 v1 SHA `237a4433b532982a2ec6c0b3a5a585e8659d9d807bdb241846da86613a68f986`；不授权重试、自动重连或其他服务器动作。
- 本批占用未在动作一后释放。用户重新确认：另一主线当时没有服务器任务；占用由用户本人担保，另一主线没有自己确认；距下一次 preflight/launch 至少 60 分钟；VPN 已连接且本机在动作与验收期间保持唤醒。占用确认文本 SHA `8d2c7cc1da626b310ea6154e61d6dab0224e3002739711b3d245b258f3f64252`。
- `21:30` 只是 plan 占位，不作为另一主线真实安排；用户接受最晚开始 `20:30` 和代码截止线 `20:25`。
- 批准记录 SHA `449f3001ebb64f15c5d08e467b889872bdaaf288f19022ec2483121dc78d63d9`；从批准记录落盘到 D0 账本首次登记 `RUNNING` 为 79.680 秒，低于 4 分钟门槛。runner 实际启动早于该账本写入，因此这是保守上界。
- open audit SHA `5b2ba52969b4effe0524168c8cda497b8db3c9514cd90fb6c6eb73d63113cd33`；只打开 batch-extract 固定的六个开关，其他 52 个 policy 条目相等。
- 只对固定 runner 命令请求 `sandbox_permissions=require_escalated`；runner 只启动一次并返回 exit 0。是否出现独立宿主确认界面，工具没有提供证据，记为“无法确定”。
- runner 返回后先 close，再读取证据。close audit SHA `b272e435ad446bc32bf92e80a00dd574b34c87d4f0001f1e51f55d5502d69ac2`；close 后 policy SHA `44697cc6862f21a845d0b0b966c69e18dec3c40e453e9c4bbf1195d7e67de8a2`，`execution_forbidden=true`，true authorization switches 为空。

## 2. 批次和 worker 证据

- `batch_summary.json` SHA `06bbaaf30e7cab280f0d23e6b6025d1ab62fbd3714db400309e83906c01d73aa`；schema `skillformer_scaleout_batch_driver_summary_v6`，状态 `COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED`，`reason=null`，`unclosed_running_parent=null`，计划与接受列表均只有目标父日志。
- `retry_performed=false`、`automatic_cleanup_performed=false`、单父日志并发数 1。
- `plan_used.json`、`clock_measurement_used.json` 和 `policy_used.json` 分别与固定 plan、时钟记录和 gate-open policy 逐字节哈希一致。
- `worker.stdout.bin` SHA `99fa2d141b36b4e307b84ea902c97c804c3e2507b6d21eb677b67cfe08295b77`，以 `SKILLFORMER_READY f59a2208c586e68da498761d1990c493df3e0a595ed746b8aa5b7aadf242cef4` 开头；READY 后的字节与 canonical `worker_result.json` 完全一致。
- 外层 `worker.stderr.bin` 为 0 B，SHA `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`；worker 退出码 0，`ssh_connections=1`，没有重试或清理。
- `parent_receipt.json` SHA `73e0a439bfdd6c762a90a765ff0ad8a3e9e60bf75e71ac33a371b9375c29ff71`；worker 结果中的 base64 回执解码后与该文件逐字节一致。role、parent、attempt、control SHA、stat、地图、limits 和固定 plan 相符。
- 回执只有在 supervisor 组清空、最终计量完整、无错误或上限触发，GNU time、summary 和 manifests 均通过时才由 worker 生成并被 driver 接受；本父日志最终为 `ENGINEERING_ACCEPTED`。
- 提取器 stderr 只读取回执中的工程元数据，没有打开其服务器文件内容：17,918 B，SHA `c92ce3ff0b831505f75652bb91e515f4bd2ff099e1afbc1cd80b2269f3308f18`，62 次固定白名单 warning，处置为 `REVIEWED_NONFATAL`。这是工程白名单，不是科学审查。

## 3. 记录数与提取器网格

- 回执：记录数 205，正式排除计数 164，合计 369。
- 独立比较使用已保存的本地 capture `preflight/timeline_full_run01_b1of4/stdout.json`（SHA `9188c1516e122c675e8316bce16dab208bba5ff6f16dc84da47bb2e5be108f67`）中该父日志的 `origin_us=1631286151100463`、`last_frame_us=1631287995049963`。
- 按实际入口继承的 `anchors()` 规则 `range(origin, last_frame + 1, 5,000,000)` 独立复算：`floor((last_frame_us-origin_us)/5,000,000)+1=369`。因此 `205+164=369` 与提取器网格相符。
- 该判断没有把冻结表 `grid_points=369` 当作验收门槛；二者数值相同只是本次独立复算的结果。
- 没有读取排除 JSON 内容，没有推断 164 个排除分别对应哪些点或原因。

## 4. 资源与门禁

| 项 | 实际值 | 上限 | 比例 |
|---|---:|---:|---:|
| `rchar` | 976,240,287 B | 1,776,107,520 B | 54.97% |
| 物理 `read_bytes` | 722,370,560 B | 2,457,292,800 B | 29.40% |
| 输出字节 | 35,126,913 B | 85,983,232 B | 40.85% |
| 最大 RSS | 848,708 KiB | 8 GiB 地址空间门槛 | 仅记录，不把 RSS 与地址空间当作同一指标 |
| GNU 墙钟 | 32.12 s | parent timeout 1,080 s | 2.97% |

最终计量中的两个受监督进程均 exit 0：

1. 进程一：`rchar=836,843 B`、`read_bytes=12,288 B`、`ru_maxrss=17,724 KiB`；
2. 进程二：`rchar=975,403,444 B`、`read_bytes=722,358,272 B`、`ru_maxrss=848,708 KiB`。

不根据这些计量推断进程一的具体身份。

两次服务器保守启动门禁均通过：

- 样本一：load1 `6.40`、MemAvailable `37,245,720 KiB`、I/O PSI some/full avg60 `0.00/0.00`；
- 样本二：load1 `7.10`、MemAvailable `36,737,012 KiB`、I/O PSI some/full avg60 `0.00/0.00`。

GO 决定时距截止线还有 `30,836.434 s`；没有超时、上限触发或阈值放宽。

## 5. 账本链

- D0 账本 revision 4→5→6 的 SHA 链逐项连续。
- 目标父日志状态依次为 `NOT_STARTED` → `RUNNING` → `ENGINEERING_ACCEPTED`。
- revision 4/5/6 SHA 分别为 `72fbaed8b982766daa0b5b64f8b792f06f0287a298d1ee98b7636faea11d4b41`、`6ee6ce3f865a7068fa6d4c9f391f82c65cf1e7bc2490430d5db2fa9260a87f17`、`42d245b132c4ec4dfff1a95555b2e6b7d9c8dab762ce66a5549bc40076390bd8`；最终值与 `batch_summary.json` 一致。

## 6. 边界和释放判断

- `arrays_checked=false`、`numeric_arrays_read_by_receipt=false`、`scientific_conclusion=false`。没有打开任何 `.npy`，没有读取排除文件内容，没有运行 loader 或计算科学指标。
- 本次占用期间动作一和动作二的 SSH 均有本机正常结束证据：动作一 control-upload returncode 0、stream complete、无 transport/stream error；动作二唯一 worker SSH exit 0、外层 stderr 为空，并且结果和回执均通过 driver 校验。
- 唯一已启动父日志为 `ENGINEERING_ACCEPTED`，有通过 driver 检查的 parent receipt；其生成链要求 supervisor 组清空、最终计量完整且无错误或触发；`unclosed_running_parent=null`。
- 因此通用请求 v4 第 5 节的三项正常释放条件全部满足。没有为释放另行连接服务器或查询进程；释放通知应在本轮最终答复中给出。
