# calib03 batch-extract attempt 1 工程验收报告

结论：`PASS`。父日志 `2021.09.30.20.55.20_veh-44` 已工程提取完成；这不是科学结论，数组未打开，loader 未运行。

本报告由本次执行者 Codex 在 gate close 后依据本机落盘证据完成，属于执行者自验，不是独立或 cross-family 复审。

## 1. 批准、gate 与执行方式

- 用户只批准动作二 `batch-extract` attempt 1，绑定特定请求 v2 SHA `2cb6d8cf85a60471da1d24f3f05b39541121677fcd42b7b37b11baebc63e0975`；不授权重试、自动重连或其他服务器动作。
- HOLD_TEXT SHA `441de51dcfbb81ff70f934629920986d8f85ce563b258b30619bcdcb1f62de4e`。占用由用户本人担保，另一主线没有自行确认。用户确认执行时另一主线无服务器动作、距下一次 preflight/launch 至少 60 分钟、VPN 已连接且本机在动作与验收期间保持唤醒。
- `21:30` 只是 plan 占位字段，不作为另一主线真实安排；用户接受最晚开始 `20:30` 和代码截止线 `20:25`。
- open audit SHA `30faefb3a585e76fa45fc75dbb8a229907ab586ceec1f3d6480db2bccf4f28b4`；open 后只打开 batch-extract 的六个固定开关，其他 50 个 policy 条目相等。
- 只对固定 runner 命令请求 `sandbox_permissions=require_escalated`；runner 只启动一次并返回 exit 0。是否出现独立的宿主确认界面，工具没有提供证据，记为“无法确定”。
- runner 返回后先 close，再读证据。close audit SHA `6672843bcafe67d42494acb9d9632176cf829a64801408521df887febe143aad`；close 后 policy SHA `e27652bf753895efa4ecf285992670e824cf83ea4cd013d3bdb133a1fc457b8f`，`execution_forbidden=true`，true authorization switches 为空。

## 2. 批次和 worker 证据

- `batch_summary.json` SHA `20eb843f1da6c11cd42e8d3e9458345ef2b0bf38779cfd1ce7f9b5e8b9904cc7`；schema `skillformer_scaleout_batch_driver_summary_v6`，状态 `COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED`，`reason=null`，`unclosed_running_parent=null`，计划与接受列表均只有目标父日志。
- `retry_performed=false`、`automatic_cleanup_performed=false`、单父日志并发数 1。
- `plan_used.json` 与批准的 bundle plan 逐字节相同；时钟记录 SHA `5f711ef40d3d561151bcfcd441e4659d005130f23fc69560ed729d05fdaa9bb9` 与批准值相同。
- `worker.stdout.bin` SHA `5447c127aee905727d888933d37e446a1673cb749d252aaaf285f7cb20b4797c`，以固定 worker SHA `f59a2208c586e68da498761d1990c493df3e0a595ed746b8aa5b7aadf242cef4` 的 READY 行开头；其余字节与 canonical `worker_result.json` 完全相同。
- 外层 `worker.stderr.bin` 为 0 B，SHA `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`；worker 退出码 0，`ssh_connections=1`，没有重试或清理。
- `parent_receipt.json` SHA `edd9ab227d3439604af9bba3a252ac9a46775d3b77e6d0efd709c91638bd05cd`；base64 回执解码后与该文件逐字节一致。role、parent、attempt、control SHA、stat、地图、limits 和固定 plan 相符。
- 回执生成器 `formal_parent_receipt_v3.py` 的固定校验要求 supervisor v5 为 `completed`、leader exit 0、`group_clear=true`、`final_measurement_complete=true`、无最终计量错误、`errors=[]`、无 monitor/early/final trigger，且无重试或部分输出删除。该回执已由 worker 生成并由 driver 验证后才进入 `ENGINEERING_ACCEPTED`。
- 提取器 stderr 为 4,046 B，worker 记录为 `REVIEWED_NONFATAL`：14 次固定逐字节 warning block，白名单 SHA `0f14263bc38e8d512ba58af5fcc948a67952b5b0030a552a6748d06cef60121f`。这是工程白名单，不是科学审查。

## 3. 记录数与提取器网格

- 回执：记录数 58，排除计数 123，合计 181。
- 独立比较只使用已保存的本地 capture `preflight/timeline_full_run01_b4of4/stdout.json`（SHA `b4ef3c41efb5e53b7ababc7bed5086c615fb9dda08871c826957f2a722daa4c8`）里的 `origin_us=1633035399000029` 与 `last_frame_us=1633036303949423`。
- 按提取器网格口径 `floor((last_frame_us - origin_us) / 5,000,000) + 1` 得 181；因此 `58 + 123 = 181` 与提取器网格相符。
- 本判定没有使用 `grid_points` 作比较条件。没有打开服务器或本机的排除 JSON 内容，只读取回执中的排除计数；没有推断 123 个排除分别对应哪些点或原因。

## 4. 资源和门禁

| 项 | 实际值 | 上限 | 比例 |
|---|---:|---:|---:|
| `rchar` | 290,931,724 B | 1,373,896,704 B | 21.18% |
| 物理 `read_bytes` | 676,454,400 B | 2,356,740,096 B | 28.70% |
| 输出字节 | 9,954,738 B | 42,991,616 B | 23.16% |
| 最大 RSS | 803,060 KiB | 8 GiB 地址空间门槛 | 仅记录，不把 RSS 与地址空间当作同一指标 |
| GNU 墙钟 | 22.82 s | parent timeout 1,080 s | 2.11% |

最终计量中的两个进程均 exit 0：

1. leader：`rchar=290,094,881`，`read_bytes=676,446,208`，`ru_maxrss=803,060 KiB`；
2. 另一受监督进程：`rchar=836,843`，`read_bytes=8,192`，`ru_maxrss=17,728 KiB`。不推断该进程的身份。

两次服务器保守启动门禁都通过：

- 样本一：load1 `6.59`，MemAvailable `41,738,580 KiB`，I/O PSI some/full avg60 `0.06/0.06`；
- 样本二：load1 `6.80`，MemAvailable `41,746,040 KiB`，I/O PSI some/full avg60 `0.06/0.05`。

GO 决定时距截止线还有 `33,564.77 s`；没有超时、上限触发或阈值放宽。

## 5. 账本链

- D0 账本 SHA 链 revision 0→4 逐项连续。
- 目标父日志在 revision 2/3/4 的状态依次为 `NOT_STARTED` → `RUNNING` → `ENGINEERING_ACCEPTED`。
- 最终 revision 4 SHA `72fbaed8b982766daa0b5b64f8b792f06f0287a298d1ee98b7636faea11d4b41`，与 `batch_summary.json` 固定值相同。

## 6. 边界和释放判断

- `arrays_checked=false`、`numeric_arrays_read_by_receipt=false`、`scientific_conclusion=false`。没有打开任何 `.npy`，没有运行 loader，没有计算模型或科学指标。
- 本次占用期间两条 SSH 均有本机正常结束证据：动作一 control-upload 的 returncode 0、`stream_complete=true`、`transport_error=null`、stderr 0 B；动作二只有一条 worker SSH，driver 仅在无 launch/cleanup error、无 timeout、exit 0、外层 stderr 为空且结果/回执校验通过时登记 `ENGINEERING_ACCEPTED`。
- 唯一已启动父日志有通过 driver 检查的回执；回执链要求 supervisor 组清空、最终计量完整且无错误/触发；`unclosed_running_parent=null`。
- 因此执行请求 v4 第 5 节的三项正常释放条件全部满足。没有为释放另行连接服务器或查询进程。
