# 服务器时钟重测请求 v4（T7 共存版）

状态：`LOCAL_PREPARED / NOT_APPROVED / PENDING_CLAUDE_REVIEW / DO_NOT_EXECUTE`。
本文件只固定未来动作；本轮没有连接服务器，也没有在真实 policy 中初始化新条目。

## 1. 唯一范围与固定字节

一次批准只允许一条只读 SSH：

```text
/usr/bin/date -u +%s.%N
```

它不写服务器，不读 DB、GPKG、数组、标签、`data/h5`、`runtime`，不用 GPU，也不列举
进程。不得读取 T7 的 `terminal.json`、`ps` 或 T7 目录中的任何文件。

| 文件 | SHA-256 |
|---|---|
| `aris-handoff/tools/scaleout_clock_runner_v3.py` | `2cb8c8ec6a4d5750437d8d05de60793253803f8d8f02930d92a35ac23f47ab33` |
| `aris-handoff/tools/update_scaleout_clock_gate_v2.py` | `267e905579d6ead7864013ac5524b23806d111731180090c89bc37a91d5c1e96` |
| `aris-handoff/tools/server_clock_measure_v2.py` | `c671beef189a070a87a94aa1d6e6020a382a3b941da7160e154868904f5b5286` |
| `aris-handoff/tools/first_d0_server_request_runner_v3.py` | `2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87` |
| `aris-handoff/tools/formal_scaleout_driver_v11.py`（公式与验收来源） | `49ea0bb4c962fb7adddb65622d07b545a3faa2fd8bcd91891900bbd6faf3d32d` |
| 另一主线 T7 共存回复 | `a70a32f1bb99aedfbf26bf891551d74d59b68e9387f410bd078474a507ad0b5c` |

新 runner/gate 绑定待未来初始化的全新条目
`scaleout_clock_remeasure_v2_t7_coexistence_20261101`。旧请求 v3、runner v2、gate v1、
已初始化的旧时钟条目和全部旧证据保持不变，不重开也不覆盖。Claude 对本包判 PASS 之前，
不得初始化这个新条目。

## 2. 共存与占用语义

approval JSON 使用 `skillformer_scaleout_clock_remeasure_user_approval_v2_t7_coexistence`。
两条路径只能选一条：

1. `other_mainline_server_action_running_user_confirmed=false`：沿用旧规则；共存原文和回复
   SHA 两字段必须为 `null`，下一次另一主线新动作至少 20 分钟以后。
2. 该字段为 `true`：只表示**既有 T7 已在运行**。approval 必须逐字携带：

   > 我决定接受 SkillFormer 的 CPU 提取和时钟测量与另一主线 T7 重叠，并接受这些代价：T7 运行期的吞吐读数会被污染，内存争用无法排除。

   并绑定回复 SHA
   `a70a32f1bb99aedfbf26bf891551d74d59b68e9387f410bd078474a507ad0b5c`；缺一或有一字
   不同均拒绝。T7 可能在其既有流程中自行开始训练，这不等于用户又批准了一个新动作。

两条路径都必须有非空占用窗口编号、用户担保且未释放、VPN 已连接、本机保持唤醒。
“占用”现在表示：用户在释放判断前不给另一主线**新的批准行**；已经运行的 T7 不因本线
占用停止，且可能自行进入训练。若 T7 之外出现另一主线的新动作，必须另行向用户确认，
不能沿用本 approval。T7 运行期吞吐读数会被污染、内存争用无法排除，均由用户明确接受；
它们不改变本线的任何门槛。

## 3. 固定命令和时间隔离

未来真实条目全锁初始化、Claude PASS 和用户逐字批准后，唯一 runner 命令为：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_clock_runner_v3.py' 'clock-measure'
```

只对这条命令申请 `sandbox_permissions=require_escalated`；gate 的 init/open/close/
record-result 都是本机动作，不提权。runner 用固定 Windows OpenSSH argv、`shell=False`，
无重试、清理或自动重连。批准后仍执行“open → runner 一次 → 无论结果先 close → 再读证据”。

这条 SSH **不得覆盖或跨越**下列 Asia/Shanghai 时刻：

- `2026-11-01 20:30:00`；
- `2026-11-01 22:30:00`；
- `2026-11-02 09:00:00`。

runner 本机上限 40 秒，kill wait 10 秒；若计划启动时刻到任一尚未过去的禁入时刻不足
50 秒，或不能确认 SSH 会在该时刻前结束，则本次不启动。批准记录完成后 4 分钟内启动的
旧规则不变；它不能用来绕过上述禁入时刻。开始和结束时间必须写入最终报告，由用户转告
另一主线。

## 4. 其余门槛与验收不变

本动作仍没有 load、内存、swap 或 I/O PSI 预检，不虚构这些门槛。固定 fail-closed 条件仍为：

1. SSH returncode 0、无 transport error、未超时、stderr 为空；
2. stdout 完整匹配 `([0-9]{9,11})\.([0-9]{9})` 加一个换行；
3. 单调时钟测得 `0 <= round_trip <= 10` 秒；
4. offset 从原始证据重算一致；
5. `offset - ceil(round_trip) - 30 >= -300`；
6. `clock_measurement.json` 只含 clock tool 的七个字段，派生公式只进 SUMMARY；
7. 真实 `formal_scaleout_driver_v11.validate_clock_measurement` 接受固定 SHA 的记录，年龄
   `0..86400` 秒；
8. runner exit 0 只表示 `PASS_PENDING_ACCEPTANCE`，须另经工程验收、约定复审和
   `record-result PASS`。

任一失败都保留证据、上锁并停止，不重试、不清理、不放宽。时钟记录须覆盖整批运行的
24 小时有效期，仍建议在首批实际启动前 17 小时内测量。

