# 服务器时钟重测请求 v3

状态：`LOCAL_REPAIRED / NOT_APPROVED / PENDING_CLAUDE_REREVIEW / DO_NOT_EXECUTE`。
本文件只固定未来动作；本轮没有连接服务器、没有初始化真实 policy 条目。

## 1. 唯一范围

一次批准只允许一条 SSH 执行：

```text
/usr/bin/date -u +%s.%N
```

动作不写服务器，不读 DB、GPKG、数组、标签、`data/h5` 或 `runtime`，不用 GPU，
不列举进程。结果只写入新的本机证据目录；旧时钟记录、旧轻量 runner 和本地失败证据
均不改。

固定实现：

| 文件 | SHA-256 |
|---|---|
| `aris-handoff/tools/scaleout_clock_runner_v2.py` | `7f6c1fbeb373bc91de52844f81e6c707495ead5dae55bd6005d6253664bea932` |
| `aris-handoff/tools/update_scaleout_clock_gate_v1.py` | `a4aee7bf8f152988da46a635164678c14ce3438b20e84ae09d2d2a177d7bc902` |
| `aris-handoff/tools/server_clock_measure_v2.py` | `c671beef189a070a87a94aa1d6e6020a382a3b941da7160e154868904f5b5286` |
| `aris-handoff/tools/first_d0_server_request_runner_v3.py` | `2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87` |
| `aris-handoff/tools/formal_scaleout_driver_v11.py`（公式与验收来源） | `49ea0bb4c962fb7adddb65622d07b545a3faa2fd8bcd91891900bbd6faf3d32d` |

旧 `scaleout_clock_runner_v1.py`、旧请求 v2 和旧测试证据全部保留。旧
`scaleout_light_runner_v4.py` SHA 继续为
`fdc29f937093df71fa4b8ce319b527c39f7213ad1c9877f80701a9c178e5eeaf`，本请求不改、
不调用它。新 runner 与固定 gate 继续绑定未初始化的新条目
`scaleout_clock_remeasure_v1_20261101`；attempt 1 的唯一记录目录为本请求同目录下的
`CLOCK_MEASURE_ATTEMPT1`。

## 2. 未来固定命令

真实条目经 Claude 重审、用户决定并以 init 模式完全上锁后，未来 runner 的唯一命令为：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_clock_runner_v2.py' 'clock-measure'
```

只对这一条 runner 命令请求 `sandbox_permissions=require_escalated`。gate 的 init/open/close/
record-result 都是本机 policy 操作，不提权。runner 使用 Windows OpenSSH 固定 argv、
`shell=False`；没有自动重试、清理或重连。批准、open、runner、close 和证据解读之间不得
手工修改 policy。runner 返回后无论成败先 close，再读证据。

本请求**没有**初始化真实条目，也不授权上述命令。未来 approval JSON 必须绑定本请求、
runner、clock tool、driver 公式来源和 Claude PASS 回复的完整 SHA。

## 3. 实际门槛与验收

这个轻量动作没有 load、内存、swap 或 I/O PSI 预检，不虚构这些门槛。固定 fail-closed
条件为：

1. SSH returncode 为 0、无 transport error、未超时；stderr 为空；
2. stdout 完整匹配 `([0-9]{9,11})\.([0-9]{9})` 加一个换行；
3. 单调时钟测得 `0 <= round_trip <= 10` 秒；
4. offset 由原始 server output、local-before 和 midpoint 重算一致；
5. **driver 的实际误差门槛**必须成立：

   ```text
   offset - ceil(round_trip) - 30 >= -300
   ```

   例如 round trip 为 1 秒时，offset 至少为 -269 秒；不能用“offset 不慢于 -300 秒”
   代替这个公式；
6. canonical `clock_measurement.json` 必须**恰好**等于 `clock.measure` 返回的七个字段：
   `schema`、`contract_id`、`server_clock_offset_seconds`、`round_trip_seconds`、
   `measured_at_utc`、`server_output`、`local_before_utc`。派生的 `driver_formula` 只允许出现
   在 `SUMMARY.json`，不得进入时钟记录；
7. 完整 stdout/stderr、command、outcome、时钟记录和 SUMMARY 都存在并互相绑定；SUMMARY
   固定状态为 `CLOCK_MEASURE_PASS_PENDING_ACCEPTANCE`；
8. 验收必须把 runner 原样写出的时钟记录交给固定 SHA 的真实
   `formal_scaleout_driver_v11.validate_clock_measurement`，验证七字段身份、年龄
   `0..86400` 秒、原始证据与同一公式；
9. 工程验收和约定的复审完成后，才能用 gate `record-result PASS`。runner exit 0 本身不
   等于最终 PASS。

任一失败即保留证据、close 并停止；不重试、不清理、不放宽，也不把失败记录放入 plan。

## 4. 占用和时间条件

该动作必须位于一个用户明确担保、尚未释放的占用窗口内，并单独批准。批准时必须确认：

- 另一主线当前没有服务器动作；
- 下一次 preflight/launch 至少在 20 分钟以后；
- 用户从启动前到验收和释放判断期间不给另一主线新的服务器批准行，时间到不自动释放；
- VPN 已连接，本机保持唤醒；
- `occupancy_window_id` 非空，担保状态为 true，未释放状态为 false，并写入 approval JSON。

批准记录完成后 4 分钟内启动，否则本次批准失效。最坏时间预算为：批准到启动 240 秒 +
本机 runner 上限 40 秒 + kill wait 10 秒 = 290 秒，低于 20 分钟窗口。失败、断线或状态
不明时停止并继续占用，释放由用户另行决定。

driver 会在**每个父日志启动前**重新验证时钟记录年龄，整批运行期间都必须保持在 24 小时
有效期内。首批极端串行上界为 6 小时 24 分；为保留余量，建议在首批实际启动前 **17
小时内**完成本次测量。超过这一建议窗口不自动放宽 24 小时门禁，而是重新规划并另行申请。

## 5. 初始化前门禁

Claude 只读重审本请求、runner v2、固定 gate 和新版正式测试并给出 PASS 前，不得在真实
`execution_policy.json` 中初始化新条目。重审后还须由用户明确决定是否初始化；初始化也
只创建完全上锁条目，不构成执行批准。旧请求、旧 runner、旧证据和
`scaleout_light_actions_v2_20261031 / clock-measure` 的 PASS 历史保持不变，禁止改写或重开。
