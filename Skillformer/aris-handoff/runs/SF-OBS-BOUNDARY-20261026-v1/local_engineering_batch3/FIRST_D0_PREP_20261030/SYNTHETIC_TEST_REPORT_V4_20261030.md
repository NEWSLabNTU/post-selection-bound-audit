# proc_io_supervisor v4 第 4 轮本地测试报告

日期：2026-10-30（北京时间）  
合同：`SF-OBS-BOUNDARY-20261026-v1`  
授权：`ROUND4_AUTHORIZATION_20261030.json`，SHA-256 `1b4c56df1755028567dbe8b08786d41329475851bf115f2a2f272d7476927d2a`。  
状态：本地实现与测试完成；未自审；等待 Claude 对 v4-v3 diff 及其测试做 cross-family 复审。

本轮没有连接服务器，没有执行 stat 或地图复查，没有读取真实数据或 mini，没有安装依赖，没有使用 GPU，也没有运行正式提取。v3、stat v1、地图 v2 及其他既有实现文件均未修改。

## 1. v4 相对 v3 的改动

精确实现与测试 diff：`PROC_IO_SUPERVISOR_V4_V3_FULL.diff`，SHA-256 `c9474c15de7c8da8c2a6d98e2daa4a7a103cb0be829ec4b5b507591d750a08a3`。

- 实现 diff：105 行新增、27 行删除。
- 测试 diff：90 行新增、2 行删除。
- 引入 `group_clear`；只有 `sample_group()` 成功且返回零存活成员时才设为 true。任何采样异常立即设为 false。
- 主轮询采样失败后先发 TERM，经过有界 leader 等待后无条件向组发 KILL。
- 残留阶段不再用旧 `live` 决定清理；采样失败立即 TERM，有界 TERM grace 后无条件 KILL。KILL 后必须再成功采样确认清空；若 KILL 后采样也失败，再执行一次有界 TERM→无条件 KILL，并保持 `group_clear=false`。
- `signal_group()` 将 `ProcessLookupError` 记为组不存在；其他 `OSError`（含 `PermissionError`）写入 `termination_actions` 和 `errors`，返回而不逃出回执/句柄关闭路径。
- `final_measurement_complete` 仅在 `group_clear=true`、存在最终记录且没有最终计量错误时为 true。
- 回执新增 `/proc/sys/kernel/pid_max`；读取/解析失败时为 null，并只写 `pid_max_read_error`，不作门禁。
- 回执明确披露：`killpg` 使用数字进程组 ID；采样失败后的强制 KILL 可能与组清空和后续 PGID 复用竞态，记录 `pid_max` 不能消除此残余风险。

## 2. 新增的必需测试

1. leader 响应 TERM、后代忽略 TERM、首次残留采样失败：回执为 `supervisor_error`，含 residual measurement 错误和 SIGKILL；测试等待并确认后代 `/proc/<pid>` 已消失，`group_clear=true`。
2. 第一次 `killpg(SIGTERM)` 抛合成 `PermissionError`：错误进入回执，后续真实 SIGKILL 清理进程；测试完成且回执存在。
3. 正常路径保持 `completed`，并断言 `group_clear=true`、`final_measurement_complete=true`、PID 复用风险已披露，`pid_max` 为整数或 null。

v4 文件还继承并重跑 v3 的最终尾部读盘/输出判定、zombie 最终计量失败关闭、启动失败回执、已计量 PID 权限丢失、预算公式和完整包装链测试。

## 3. 测试结果

环境：

- WSL：`/home/thsxw/skillformer_envs/sf_server_cu128/bin/python`，Python 3.9.25；CUDA 屏蔽，CPU/单线程。
- Windows：`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`，Python 3.9.13。

定向 v4 测试：

```text
python -B -m unittest -v test_proc_io_supervisor_v4
```

- WSL：11/11 PASS，0 skip，3.989 秒，exit 0。
- 这是 v4 的首次定向运行，没有早期失败或重试。

最终联合合成回归：

```text
python -B -m unittest test_stat_first_d0_shards_v1 test_verify_server_parent_map_v2 test_proc_io_supervisor_v4
```

- WSL：19/19 PASS，0 skip，6.371 秒，exit 0。
- Windows：2 PASS、17 个按 Linux `/proc` 或 GPKG 依赖条件 skip，0 FAIL，0.037 秒，exit 0。
- 19 项由冻结 stat 测试 3 项、冻结地图测试 5 项、v4 测试 11 项组成。测试本身没有执行真实 stat 或地图复查。

## 4. 独立持久化完整包装链

包装顺序保持：supervisor v4 → nice → timeout → env -i → choom → prlimit → GNU time → 合成驱动中的真实 `formal_data_extract_v5.main` 与 spawn/store/gate。

- 状态：`completed`，leader exit 0。
- `group_clear=true`；`final_measurement_complete=true`；`final_measurement_error=false`。
- `pid_max=4,194,304`；`pid_max_read_error=null`；PID 复用风险披露字段为 true。
- 轮询观察 6 个进程身份；最终取得 leader 与 resource tracker 两份 waitid/proc-io/wait4 记录。
- 最终 `read_bytes=74,997,997 B`、`rchar=14,854,555 B`、累计输出 `999,799 B`。
- 残留宽限实际使用 `0.000762 s`；无错误、无信号、无重试。
- 回执：`ROUND4_FULL_WRAPPER_E2E_20261030/receipt.json`，SHA-256 `8ea1df21cc52a8d520d26b7a7f742ed8abc9cb8cbe737de93f66cfe81b5d6681`。
- GNU time：`ROUND4_FULL_WRAPPER_E2E_20261030/time.txt`，SHA-256 `1bf9f5642eb0212abf1a87e35cffe0751cb01cc7360a42e4e2c57a58d5cbeca4`。

## 5. 送 Claude cross-family 复审的冻结 SHA

- `aris-handoff/tools/proc_io_supervisor_v3.py`: `6abd57e3f5d5a5514b7a78f94eba2a812f37f545d9a349daab32ce29ffb80343`（保留未改）
- `aris-handoff/tools/proc_io_supervisor_v4.py`: `cb9c70905eebe0176c966a24aa8082629b906b53b275eeac4029a45c32bc279f`
- `aris-handoff/tools/test_proc_io_supervisor_v3.py`: `9520d936bd6e6fc8796aeea957d5bc1a608755bf33136f23d5ed491358612523`（保留未改）
- `aris-handoff/tools/test_proc_io_supervisor_v4.py`: `c9def46a5013b38269df086e69b470bcbd53d6143a99d11b5bc79b2e8a0d29ac`
- `PROC_IO_SUPERVISOR_V4_V3_FULL.diff`: `c9474c15de7c8da8c2a6d98e2daa4a7a103cb0be829ec4b5b507591d750a08a3`

冻结文件复核：

- stat v1：`ed99714ad643f5866a41b4e6ffe2692fcda7b9a0b90b80a619d188f815308f32`
- stat 测试：`2e35ab7798094fb96cc07e53964538eb8b692df05afbca4259b0a7a9b3c5730e`
- 地图 v2：`c3a1c744f05646bb5dacea5f9e16c9f94408782b21651a5e0709822f81676294`
- 地图测试：`ef69a1d1f672eb821a280e6dcfa6fa33207361aff82ea18f64b2806a4ce1a91c`

Claude 复审范围只应包含上述 exact diff、v4 测试及本报告所列测试证据。当前未运行任何 Codex 自审或其他 reviewer。若未来 Claude 判 BLOCK，按用户决定停止且不开第 5 轮。

