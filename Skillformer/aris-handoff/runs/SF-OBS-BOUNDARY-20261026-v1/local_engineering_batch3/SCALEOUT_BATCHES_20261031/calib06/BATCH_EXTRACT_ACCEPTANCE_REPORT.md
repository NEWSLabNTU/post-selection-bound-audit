# calib06 batch-extract attempt 1 工程验收报告

结论：`PASS`。父日志 `2021.09.28.08.05.03_veh-53` 已工程提取完成；这不是科学结论，排除文件内容和 `.npy` 均未打开，loader 未运行。

本报告由本次执行者 Codex 在 gate close 后依据本机落盘证据完成，属于执行者自验，不是独立或 cross-family 复审。

## 1. 批准、占用、gate 与执行方式

- 用户只批准动作二 `batch-extract` attempt 1，绑定特定请求 v1 SHA `9a4111afde4026b7e0b1f17f264dd169c54cc11f507dfbc1ad80dc47c183f95e`；不授权重试、自动重连或其他服务器动作。
- 本批占用未在动作一后释放。用户重新确认：另一主线当时没有服务器任务；占用由用户本人担保，另一主线没有自己确认；距下一次 preflight/launch 至少 60 分钟；VPN 已连接且本机在动作与验收期间保持唤醒。占用确认文本 SHA `8d2c7cc1da626b310ea6154e61d6dab0224e3002739711b3d245b258f3f64252`。
- `21:30` 只是 plan 占位，不作为另一主线真实安排；用户接受最晚开始 `20:30` 和代码截止线 `20:25`。
- 批准记录 SHA `8367ff29e3d2e4b3743f2c1d27f65d24d8595c4bb272c7b8b63a8c199b498e24`；从批准记录最后写入到唯一 worker SSH 启动为 75.171 秒，低于 4 分钟门槛。
- open audit SHA `05b4113a3e14e82b9fb55e0cac9de04d78ea518b85dd75a014e0abd1998955c8`；只打开 batch-extract 固定的六个开关。
- 只对固定 runner 命令请求 `sandbox_permissions=require_escalated`；runner 只启动一次并返回 exit 0。是否出现独立宿主确认界面，工具没有提供证据，记为“无法确定”。
- runner 返回后先 close，再读取证据。close audit SHA `7552741926ad6a178342198f2275f9f330730825ec42c431f8d7613d543da9c8`；close 后 policy SHA `2cbb38c58938c3b470d5b7b21fb89d8382b1fa4fe6dd7cb98b5a302428daebd2`，`execution_forbidden=true`，true authorization switches 为空。
- 用户要求登记的 Claude 动作一核对边界已单独写入 `ACTION1_CLAUDE_CROSS_MODEL_CHECK_RECORD.md`（SHA `7f4c76d3c6dcc797ee05cb22e22c5ad013d0d9ad667b9dcab411553a9a4a6717`）：只读本机证据、未连接服务器、会话不是 fresh。工作区没有独立 verdict、精确模型或回复 SHA，故不补造。

## 2. 批次、worker 与回执证据

- `batch_summary.json` SHA `f6e1e0abdab0b02029c25d90059dbf418d3ca73b8988ca1452a1dd4e94bc83ed`；schema `skillformer_scaleout_batch_driver_summary_v6`，状态 `COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED`，`reason=null`，`unclosed_running_parent=null`，计划与接受列表均只有目标父日志。
- `retry_performed=false`、`automatic_cleanup_performed=false`、单父日志并发数 1。
- `plan_used.json`、`clock_measurement_used.json` 和 `policy_used.json` 的 SHA 分别为 `66a8cb3f23930955af42e04b0ad7b941bf73d73ca2559d238dbed693040a8a51`、`5f711ef40d3d561151bcfcd441e4659d005130f23fc69560ed729d05fdaa9bb9`、`a8e321f99338c19bbd1b99fa88cb4668fcdfd9027de641d86a4235df811e7513`，与固定 plan、时钟记录和 gate-open policy 一致。
- `worker.stdout.bin` SHA `3abd74d34add0eff3ecf284ce5c94f2e88631417d06b8543c5b5b04551925bc5`，以固定 worker SHA 的 READY 行开头；READY 后字节与 canonical `worker_result.json` 完全一致。
- 外层 `worker.stderr.bin` 为 0 B；worker 结果记录 `ssh_connections=1`、`retry_performed=false`、`cleanup_performed=false`。
- `parent_receipt.json` SHA `65160344b4f74e250751bf01d71865520395f01bd5c5e4f6ccb4b4684c3eba2a`；worker 结果中的 base64 回执解码后与该文件逐字节一致。role、parent、attempt、control SHA、stat、地图、limits 和固定 plan 相符。
- 回执 v3 生成链检查了 supervisor 回执、GNU time、summary 和 manifests；两个受监督进程的最终计量均为 `waitid(WNOWAIT) + preopened /proc/PID/io + wait4 before reap`、exit 0，且物理读盘交叉核对均为 `both_nonzero`。本父日志最终为 `ENGINEERING_ACCEPTED`。
- 提取器 stderr 只读取回执中的工程元数据，没有打开其服务器文件：47,974 B，SHA `1c33bba7354def231dcf95b7285fcc57cbc0660b52cc9c85953c388f21610af1`，166 次固定白名单 warning，处置为 `REVIEWED_NONFATAL`。这是工程白名单，不是科学审查。

## 3. 记录数与提取器实际网格

- 回执：记录数 436，正式排除计数 88，合计 524。
- 独立比较使用已保存的本地 capture `preflight/timeline_full_run01_b2of4/stdout.json`（SHA `8d5e4dd6cd8fd506677ce42881b6f75751e9e55d23c18926c76cb5d771a85eba`）中该父日志的 `origin_us=1632816393349869`、`last_frame_us=1632819011299894`。
- 按实际入口继承的 `anchors()` 规则 `range(origin, last_frame + 1, 5,000,000)` 独立复算：`floor((last_frame_us-origin_us)/5,000,000)+1=524`，最后一个网格时刻距最后一帧 2.950025 秒。因此 `436+88=524` 与提取器实际网格相符。
- 冻结表 `grid_points=523` 没有被用作验收门槛；这里只如实记录它与提取器实际网格相差 1，不据此推断是哪一个点或为何被排除。
- 没有读取排除 JSON 内容，没有推断 88 个排除分别对应哪些点或原因。

## 4. 资源、估算对照与门禁

| 项 | 实际值 | 上限 | 比例 |
|---|---:|---:|---:|
| `rchar` | 2,301,273,344 B | 2,804,695,040 B | 82.05% |
| 物理 `read_bytes` | 215,166,976 B | 2,714,439,680 B | 7.93% |
| 输出字节 | 74,667,450 B | 120,586,240 B | 61.92% |
| 最大 RSS | 1,010,308 KiB | 8 GiB 地址空间门槛 | 仅记录，不把 RSS 与地址空间当作同一指标 |
| GNU 墙钟 | 31.10 s | parent timeout 1,080 s | 2.88% |

- 实际 rchar 比例 82.05%，比原约 0.72 粗估高 10.05 个百分点（相对高约 13.96%）。
- 实际值位于用户转达的同地图外推 0.81–0.87 内：高于下界约 1.05 个百分点，低于上界约 4.95 个百分点。两个估算此前均明确不是安全保证。
- 两个受监督进程分别为：`rchar=836,843 / 2,300,436,501 B`，`read_bytes=4,096 / 215,162,880 B`，`ru_maxrss=17,800 / 1,010,308 KiB`；均 exit 0。不根据这些计量推断第一个进程的具体身份。
- 两次服务器保守门禁均通过：样本一 load1 `8.83`、MemAvailable `39,629,332 KiB`、I/O PSI some/full `0.00/0.00`；样本二为 `8.57`、`40,531,332 KiB`、`0.00/0.00`。
- GO 决定时距截止线还有 `26,599.003 s`；没有超时、上限触发或阈值放宽。

## 5. 账本链

- D0 账本 revision 6→7→8 的 SHA 链逐项连续；每次只改变目标父日志。
- 目标状态依次为 `NOT_STARTED` → `RUNNING` → `ENGINEERING_ACCEPTED`；已接受父日志数由 3 增至 4，最终没有 `RUNNING` 项。
- revision 6/7/8 SHA 分别为 `42d245b132c4ec4dfff1a95555b2e6b7d9c8dab762ce66a5549bc40076390bd8`、`40560675b1236c324861240cb05c2fd30100832d52799bbae0e39ffa72e3952f`、`b894caf4a47a36676eb0302b42b9717fa65d81689713b600425450022e0aad24`；最终值与 `batch_summary.json` 一致。

## 6. 六点重估、边界和释放判断

- 六点本地重估见 `RCHAR_SIX_POINT_REESTIMATE_REPORT_V1.md`；脚本/JSON/CSV SHA 为 `e5908698ed158993dd1e1ac635447fdac99deea7f3088327361352855dd5f60f` / `cb89fc876c3d54297345189d5e16e143a18cbe49d8a7590784bdc5c27e597984` / `51a696f19d32b71f6b657eb77ec14dd62078291e8ac3431e937cb30ad00d8d53`。三个模型的六点留一最大误差仍为 51.60%–73.98%；没有选模型、修改公式、解锁 calib04 或授权下一批。
- `arrays_checked=false`、`numeric_arrays_read_by_receipt=false`、`scientific_conclusion=false`。没有打开 `.npy`，没有读取排除文件内容，没有运行 loader 或计算科学指标。
- 本次占用期间动作一和动作二的每条 SSH 都有本机正常结束证据：动作一 control-upload returncode 0、stream complete、无 transport/stream error；动作二唯一 worker SSH 正常返回、外层 stderr 为空，结果与回执通过 driver 校验。
- 唯一已启动父日志为 `ENGINEERING_ACCEPTED`，有通过 driver 检查的 parent receipt；其生成链要求 supervisor 组清空、最终计量完整且无错误或触发；`unclosed_running_parent=null`。
- 因此通用请求 v4 第 5 节的三项正常释放条件全部满足。没有为释放另行连接服务器或查询进程；释放通知应在本轮最终答复中给出。

