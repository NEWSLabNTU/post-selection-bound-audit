# calib08 batch-extract attempt 1 工程验收报告

结论：`PASS`。A 父日志 `2021.05.24.16.02.47_veh-35` 已完成工程提取；这不是科学结论。执行者没有打开 `.npy`、没有读取排除 JSON 内容、没有运行 loader、过滤器、K、A4、模型或 GPU 查询。

本报告由本次执行者 Codex 在 gate close 后依据本机落盘证据完成，属于执行者自验，不是独立或 cross-family 复审。

## 1. 批准、占用、gate 与执行方式

- 用户一条批准覆盖 calib08 请求 v2 中两条 runner 命令各一次，绑定请求 SHA `192fa631119443c41e28a9599316744fcc2a24664f84b541a56f36645d204492`；顺序是 control-upload 验收并登记 PASS 后，才运行 batch-extract。本动作没有重试、清理或自动重连。
- 用户确认另一主线当时没有服务器动作、下一次 preflight/launch 至少在 60 分钟以后；本批占用由用户本人担保，从 control-upload 启动到提取结束并完成释放判断，用户不给另一主线新的服务器批准行，时间到不自动释放。VPN 已连接，本机保持唤醒。
- `21:30` 只是 plan 占位；用户接受最晚开始 `20:30`、driver 截止 `20:25` 和时钟记录 `23:06:26` 到期。本批唯一 worker SSH 于 `16:49:38.771648+08:00` 启动，GO 于 `16:50:10.845128+08:00` 作出，距截止线仍有 `12,889.147 s`。
- 动作二批准记录 SHA `2fbdfaa205a14bdf259c3622b9cfa7ef13a0da713cc0c5024c9afcfb6cf7dbff`；从该记录文件完成到 worker SSH 启动为 `72.184 s`。整条合并批准的首个 control-upload 在批准记录完成后 `12.459 s` 启动，满足 4 分钟启动门槛。
- open audit SHA `e2972a87ce96fbb369c7527de9bb398369ec79820cd8816fa6106eebd8e4afe2`；只打开 batch-extract 固定的六个授权开关。只对固定 runner 命令请求 `sandbox_permissions=require_escalated`；runner 只启动一次并返回 exit 0。是否出现独立宿主确认界面，工具没有提供证据，记为“无法确定”。
- runner 返回后先 close，再读取证据。close audit SHA `14049948649a85e6f8f8de783f414ed56ec3889b78795e5efd356c6a0954c2d7`；close 后 policy SHA `31e16210a60197cf1bfb66a4c5e6773219931d27e8c267478e6ca37e63c8c6bb`，`execution_forbidden=true`，true authorization switches 为空。

## 2. 批次、worker 与回执证据

- `batch_summary.json` SHA `ba1b708596aefcf9ab6123c58b8e10ea516051e11544e74189786a83df7749e5`；schema `skillformer_scaleout_batch_driver_summary_v6`，状态 `COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED`，`reason=null`，`unclosed_running_parent=null`，计划与接受列表均只有目标父日志。
- `retry_performed=false`、`automatic_cleanup_performed=false`、单父日志并发数 1。
- `plan_used.json`、`clock_measurement_used.json` 和 `policy_used.json` 的 SHA 分别为 `b1e17fd244451128e65dade09c7212fefdd541e6ce6f74e0ba13d6990d5c3010`、`5f711ef40d3d561151bcfcd441e4659d005130f23fc69560ed729d05fdaa9bb9`、`93b0603e8323a04c3c82d0deb408f2cc62159a7b4b85b632778d7b29d5e88b00`，与固定 plan、时钟记录和 gate-open policy 一致。
- `worker.stdout.bin` SHA `93f788458bb2a02ed60893c36cdfe53a32a2777cb8e01f27b4c6ec9e04ec8543`，以固定 worker SHA `f59a2208c586e68da498761d1990c493df3e0a595ed746b8aa5b7aadf242cef4` 的 READY 行开头；READY 后字节与 canonical `worker_result.json`（SHA `8739ef90d61b387ece17b5652cd8fd85cd8e806602e9aeae724565ee57c21ccc`）完全一致。
- 外层 `worker.stderr.bin` 为 0 B；worker 结果记录 `ssh_connections=1`、`retry_performed=false`、`cleanup_performed=false`。
- `parent_receipt.json` SHA `7cc778979a3b362bd75c7648ae2276b58b7404268e55032e251dc540ec6901ac`；worker 结果中的 base64 回执解码后与该文件逐字节一致。role、parent、attempt、control SHA、stat、地图、limits 和固定 plan 相符。
- 回执由锁定的 `formal_parent_receipt_v3.py`（SHA `8fe86a592f8b5eb5d4ab68d8192c5ef8b6cfc6b20d33114fc4d6cbbf6b95beab`）生成。该工具在签发前要求 supervisor `group_clear=true`、最终计量完整、无 error/trigger，并校验 GNU time、summary 和 manifests；两个受监督进程均 exit 0，物理读盘交叉核对均为 `both_nonzero`。本父日志最终为 `ENGINEERING_ACCEPTED`。
- 提取器 stderr 仅通过回执中的工程元数据核对，没有由本次验收再次打开服务器文件：23,409 B，SHA `310a926ade9536b817c421ba330d8eb9ef529c92ab4b9d1beedbb34c86385660`，81 次固定白名单 warning，处置为 `REVIEWED_NONFATAL`。这是工程白名单，不是科学审查。

## 3. A input-only 边界与记录数门槛

- 回执角色为 A，记录数 `892`，正式排除计数 `83`，合计 `975`。
- 验收使用锁定本地时间线 `preflight/timeline_full_run01_b4of4/stdout.json`（SHA `b4ef3c41efb5e53b7ababc7bed5086c615fb9dda08871c826957f2a722daa4c8`）中该父日志的 `origin_us=1621886666750983`、`last_frame_us=1621891538700967`。按实际入口的 `range(origin_us, last_frame_us + 1, 5_000_000)` 独立复算得到 `975`；最后一个网格时刻距最后一帧 `1,949,984 us`。因此 `892+83=975` 与提取器实际网格完全相符。探针 `grid_points=974` 没有作为验收门槛。
- 实际记录数比准备阶段约 `884` 的非门槛核对值多 8；这里只报告差异，不凭数量推断具体 anchor 或排除原因。
- 回执只含 `inputs` manifest，provenance 的 `target_validity_source` 为 `UNCHECKED_A_INPUT_ONLY`；所有登记的数值产物路径均位于 `inputs/`，没有 targets manifest。
- 锁定提取器 `formal_data_extract_v5.py`（SHA `32895ddfeed253cc9c068f03d71714968e9031f832a94f3bbabee506669a4a44`）要求输出根为新目录；role A 只创建 role 根、`inputs`、`exclusions`，只写 inputs manifest，不走 targets 分支。结合本次 role A 回执和新输出根约束，工程链没有创建 `targets/` 或 targets manifest 的路径；本机回执没有另做服务器目录枚举。
- parent receipt 本身不重复保存 `A_future_read` 字段，但固定回执程序在签发前逐字节读取 summary，并强制要求 `summary["A_future_read"] is False`、`B_access=false`；否则拒绝签发。本次回执已经成功签发，因此该工程门槛通过。这里的 `A_future_read=false` 按已登记解释只排除未来坐标、朝向、物体数据和目标，不否认已披露的未来时间戳元数据读取。
- 没有证据显示读取了 A 的未来坐标、朝向、物体数据或目标。执行者没有打开排除 JSON 内容或任何 `.npy`；回执工具仅登记排除计数和数值文件身份，`arrays_checked=false`、`numeric_arrays_read_by_receipt=false`。

## 4. 资源、估算对照与门禁

| 项 | 实际值 | 上限 | 比例 |
|---|---:|---:|---:|
| `rchar` | 7,822,762,575 B | 15,547,711,488 B | 50.31% |
| 物理 `read_bytes` | 1,842,118,656 B | 5,900,193,792 B | 31.22% |
| 输出字节 | 151,863,700 B | 220,200,960 B | 68.97% |
| 最大 RSS | 1,337,792 KiB（约 1.276 GiB） | 8 GiB 地址空间门槛 | 仅记录，不把 RSS 与地址空间当作同一指标 |
| GNU 墙钟 | 116.39 s | parent timeout 1,080 s | 10.78% |

- 实际物理读约 `1.842 GB`，高于 `1.26 GB` 中心估算，但位于 `0.9–2.5 GB` 宽规划带内；该估算不是安全保证。
- 实际 rchar 约 `7.823 GB`，位于 `6.99–8.48 GB` 规划带；实际比例 50.31%，位于约 45%–55% 规划带。
- 实际输出约 `151.864 MB`，接近 `150.49 MB` 规划值；实际 RSS 位于约 `1.2–1.6 GiB` 规划带。
- GNU 活跃提取 116.39 s，低于 `180–300 s` 规划带；从 worker SSH 启动到返回约 148.76 s。单个成功点不能证明后续父日志具有相同缓存、I/O 或耗时。
- 两个受监督进程分别为：`rchar=836,843 / 7,821,925,732 B`，`read_bytes=8,192 / 1,842,110,464 B`，`ru_maxrss=17,800 / 1,337,792 KiB`；均 exit 0。累计 `write_bytes=151,949,312 B`。
- 两次服务器门禁样本均通过 hard 和 conservative 门槛：样本一 load1 `15.48`、MemAvailable `35,768,372 KiB`、I/O PSI some/full `0.00/0.00`；样本二为 `12.20`、`36,916,540 KiB`、`0.01/0.01`。没有超时、限额触发或阈值放宽。

## 5. A 账本链

- 这是 A 账本第一次真实推进；revision 0→1→2 的 SHA 链逐项连续，每次只改变目标父日志。
- 目标状态依次为 `NOT_STARTED` → `RUNNING` → `ENGINEERING_ACCEPTED`；最终没有 `RUNNING` 项。
- revision 0/1/2 SHA 分别为 `d95fb5d0d24e1e74fe37fe21e4f706c0312076cfc009385aea441849a317e5b5`、`620557bbdc559465781bac33c6b757c290ac39ecb93e750722465c3e6299b272`、`35d2aaa7ce72d66d366464318665f1ae05d92981ea4c1aa7520cc67c29a97e6c`；revision 2 的 terminal receipt SHA 与本机 `parent_receipt.json` 的 `7cc77897…01ac` 一致，最终值与 `batch_summary.json` 一致。

## 6. 边界与释放判断

- 本次是 driver v11 role A 循环、worker v11 调真实 A 提取路径和 A 账本真实转换的首次生产验证。它通过了本批工程门槛，但不替代后续跨模型证据抽查、K 前完整时间规则筛选或科学有效性判断。
- 本次占用期间两条 SSH 都有本机正常结束证据：control-upload returncode 0、stream complete、无 transport/stream error；batch-extract 的唯一 worker SSH 正常返回 exit 0、外层 stderr 为空，canonical worker 结果和 parent receipt 均通过 driver 校验。
- 唯一已启动父日志为 `ENGINEERING_ACCEPTED`，有通过 driver 检查的 parent receipt；其生成链要求 supervisor 组清空、最终计量完整且无错误或触发；`unclosed_running_parent=null`。
- 因此通用请求 v4 第 5 节的三项正常释放条件全部满足。没有为释放另行连接服务器或查询进程；释放通知应在本轮最终答复中给出。实际何时恢复另一主线批准行，须以用户后续说明为准。
