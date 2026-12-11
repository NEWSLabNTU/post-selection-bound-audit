# 首个 D0 提取参数、路径与后缀静态核对 v1

合同：`SF-OBS-BOUNDARY-20261026-v1`  
范围：本地只读代码核对；没有连接服务器、读取真实数据/mini、安装或使用 GPU  
结论：`STATIC_ACCEPTANCE_CHECK_COMPLETE / EXECUTION_NOT_AUTHORIZED / MAP_RECHECK_PASS_REQUIRED`

## 1. 核对对象

- `proc_io_supervisor_v4.py`：SHA-256 `cb9c70905eebe0176c966a24aa8082629b906b53b275eeac4029a45c32bc279f`
- `formal_data_extract_v5.py`：SHA-256 `32895ddfeed253cc9c068f03d71714968e9031f832a94f3bbabee506669a4a44`
- `formal_data_boundary_v5.py`：SHA-256 `89d25b391c4e0634b760de7082310be54e1d925c0d7d3ef09ac297bc594641e0`
- `formal_data_boundary_v3.py`：SHA-256 `4eface625cdbb3c60c8f13b547d284a949466b44cb7203d4d54af14e2849a79b`
- `formal_nuplan_source_v3.py`：SHA-256 `8816703783f71b24a0090f2ad86beda2a143b936c48a5cb3d445c1e54464061c`
- `formal_nuplan_processor_v3.py`：SHA-256 `45e1313b633de98ec03dd15c717a72dd25092aa5ade3e395e6d15fd3ece7ae7c`
- 候选执行脚本 `first_d0_extract_execute_v1.sh`：SHA-256 `1f69128abdc2f22c50d24409791a51cd0f76e6dda1bae34ca4a4ce20369ff1a1`
- Python 执行器 `first_d0_server_request_runner_v5.py`：SHA-256 `761f63a764bc80955fb7208ca8451160581d6ff22dc4c357e2e8c89563566656`

## 2. `proc_io_supervisor_v4.py` 参数逐项核对

| 命令参数 | 候选值 | 代码接受条件与核对 |
|---|---:|---|
| `--record` | `$RUN/supervisor_receipt.json` | 必填字符串。`plain_parent` 要求绝对、规范化、位于 `--work-root` 下、父目录为普通目录，且目标和 `.pending` 均不存在；脚本先新建普通 `$RUN`，满足。没有后缀限制，`.json` 可接受。 |
| `--output-root` | `$RUN/formal_output` | 必填。绝对、规范化、位于 `$RUN` 下，父目录已存在，目标必须尚不存在；脚本在调用前只创建 `$RUN`，不创建 `formal_output`，满足。没有 `.json` 或其他后缀要求。 |
| `--work-root` | `$RUN` | 必填。必须是存在且 `realpath` 等于自身的普通目录；脚本创建 mode 700 且检查上级 `runs` 为普通目录。 |
| `--shard-bytes` | `765145088` | `type=int` 且大于 0；满足。 |
| `--map-bytes` | `523767808` | `type=int` 且大于 0；满足。 |
| `--poll-seconds` | `0.1` | 允许范围 `[0.02, 1.0]`；满足。轮询仅用于提前停止，最终判定仍用 `waitid(WNOWAIT)`、预开 `/proc/PID/io` 与 `wait4`。 |
| `--term-grace-seconds` | `5` | 允许范围 `[0.1, 30]`；满足。 |
| `--residual-grace-seconds` | `2` | 允许范围 `[0.1, 10]`；满足。 |
| `--kill-grace-seconds` | `2` | 允许范围 `[0.1, 10]`；满足。 |
| `--` 后命令 | 非空 argv | `argparse.REMAINDER` 接收；代码会去掉首个 `--`。每项均为非空字符串，满足。 |

固定推导结果与 `derived_limits` 一致：

- `read_bytes = 765145088 + 523767808 + 2147483648 = 3436396544 B`；
- `rchar = 4 * (765145088 + 523767808) + 536870912 = 5692522496 B`；
- `output_bytes = 67108864 B`。

监督器自身由 `/usr/bin/nice -n 19` 启动；其受监督 leader 也以第二个 `/usr/bin/nice -n 19` 开头。受监督 argv 严格按方案顺序为：

```text
nice -n 19
  -> timeout -k 5 900
  -> env -i（CUDA 空、三种数学库单线程）
  -> choom -n 1000 --
  -> prlimit --as=8589934592 --fsize=50331648 --
  -> time -v -o $RUN/gnu_time.txt
  -> Python -E -s -B formal_data_extract_v5.py ...
```

## 3. `formal_data_extract_v5.py` 与控制边界逐项核对

提取入口由 `add_control_arguments` 接受以下十个控制参数，候选脚本全部给出且拼写一致：

- `--policy`、`--policy-sha256`；
- `--freeze`、`--freeze-sha256`；
- `--parents`、`--parents-sha256`；
- `--request`、`--request-sha256`；
- `--contract`、`--contract-sha256`；
- 以及提取器自己的 `--output`。

`--output` 由 `Path` 接收，代码只要求绝对、尚不存在、父目录存在；候选 `$RUN/formal_output` 满足。提取器内部才会短暂使用 `summary.json.pending`、`inputs_manifest.json.pending`、`targets_manifest.json.pending` 后原子改名；命令行没有把 `.pending` 当最终输出参数。成功验收要求三个最终 `.json` 存在且对应 `.pending` 不存在，避免复审 081 的后缀错误重现。

五个控制文件的候选 SHA 为：

| 控制输入 | 服务器路径 | SHA-256 |
|---|---|---|
| policy | `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/first_d0_extract_v1/policy.json` | `f28110e5c29bffb055bcdba496df931324922188b2101c7e94dc97fc75ee3223` |
| freeze | `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/code/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/ROLE_FREEZE_RECORD_RUN03_20261028_224554.json` | `e3450a0ca1ba49d74c8bd1ec5c4b30751d2807de89d38270d7e07cfee7944392` |
| parents | `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/code/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run03/parents.csv` | `ff525b696b2e1cae5876a0576ba560f8c578712e47b5f44ac4bcf67b1424b4ca` |
| request | `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/first_d0_extract_v1/request.json` | `51a9eb19fca32dec6a3b79a1461e9a9e46e60540a08e460cf01a1a48b4f79e79` |
| contract | `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/code/aris-handoff/idea-stage/docs/research_contract.md` | `7889bf9af8e8760266f991658c8479226a122c2e30ef2feb7cc7ad66bf674354` |

policy 中 `formal_data_extraction.request_sha256` 等于 request 的 SHA；`control_sha256` 精确绑定 freeze、parents、contract；`tool_sha256` 与 request 的 12 项 `code_sha256` 全等。候选 policy 的 `authorized=true` 只是将来供入口校验的候选控制字节：当前 `execution_policy.json` 的连接、上传、读取和提取开关全部为 false，因此本文件的存在不构成授权。候选过期时间为 `2026-11-01T23:00:00+08:00`；过期后入口会拒绝，必须重新生成并复审，不能现场放宽。

## 4. request 字段和文件名约定

- `contract_id=SF-OBS-BOUNDARY-20261026-v1`、`allocation_id=run03`、`role=D0`、`targets=true`；D0 是冻结角色，未提供 B 通路。
- 父日志列表是一个已排序唯一项；四个 DB 都属于它。每个绝对路径以 `.db` 结尾，stem 以父日志加下划线开头；size/mtime 为 stat v3 的固定身份。冻结 parents.csv 对该父日志登记 `db_shards=4`，与请求一致。
- `all_registered_shards_included=true`、`sampling_rule=nearest_grid_v3`、`store=per_parent_npy_v5`、`max_records=248`，均符合边界。`max_seconds=840`、`per_parent_max_seconds=780` 都是正有限数，且父级不超过角色总限；60 秒留给父日志后的复核和 manifest/summary 发布，再留 60 秒给 900 秒外层硬超时。
- 每个 DB 行补有 `map_name=us-nv-las-vegas-strip`，满足 `NuPlanInputs.read_inputs` 的实际索引；地图白名单仅含该 location。
- map 文件是绝对 `.gpkg`，size/mtime/version 固定；metadata JSON 的 SHA 固定。`ReadonlyVectorMaps` 会再次检查 size/mtime/version，且禁止 raster/cache 层。
- `processor_sources` 恰好是 `wf_dataset` 与 `utils`，各有绝对服务器路径和 SHA；`processor_config` 覆盖 `EXPECTED_CONFIG` 的全部 15 个登记值。路线/人行横道数值保留登记值，但处理器只实现 lane/lane_connector。
- `code_sha256` 的 key 集合与 `formal_data_boundary_v5.CODE_FILES` 精确一致；入口会在打开 DB 前逐文件读回核验。

## 5. 日志、断线和验收

- 提取器 stdout、stderr 分别直接落服务器 `$RUN/stdout.bin`、`$RUN/stderr.bin`；GNU time 落 `$RUN/gnu_time.txt`。监督器回执为 `$RUN/supervisor_receipt.json`。这些路径都不是仅存在于本机编排内存的结果。
- SSH 前台动作由远端 1020 秒 timeout 和本机 1080 秒 timeout 包围；受监督工作本身为 900 秒 timeout。正常结束后，脚本记录 postflight 和 `not_before_next_preflight_utc.txt`。
- SSH 断线、returncode 255、本机 transport error 或 timeout 时，状态一律是远端状态不确定；不重试、不清理。内部 900 秒 timeout 仍限制受监督提取。自本机启动时刻起满 1080 秒，再额外等待 120 秒，才能提出新的服务器 preflight；随后只能通过另一次明确批准的只读验收核对进程已清、回执和文件。
- 正常结束也至少等服务器脚本记录的 120 秒冷却点后，才能启动下一次 preflight。120 秒覆盖两个 I/O PSI avg60 窗口，避免刚结束的读盘立即被下一动作的门槛低估。
- 本机 runner 的 exit 0 不等于验收。正式完成还须逐项满足 HARD_LIMIT_PLAN_V4 第 7 节，以及脚本内对 v4 receipt、summary、双 manifest、无 `.pending`、最终 I/O/输出限额的检查；之后再对本机二进制回执和服务器落盘证据做独立核对。

## 6. 静态结论边界

以上只证明参数名、类型、路径形状、后缀约束、固定包装顺序和候选控制绑定与当前代码相容；没有证明服务器当前文件、环境、地图复查结果或真实提取能够成功。地图复查上传和运行均未获批，故本提取请求在地图复查被独立验收为 PASS 前不可批准。

