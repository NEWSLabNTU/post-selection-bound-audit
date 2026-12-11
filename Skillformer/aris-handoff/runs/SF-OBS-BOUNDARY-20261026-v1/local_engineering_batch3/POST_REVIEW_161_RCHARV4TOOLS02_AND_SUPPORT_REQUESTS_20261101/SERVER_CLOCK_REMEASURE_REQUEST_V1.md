# 服务器时钟重测请求 v1

状态：`LOCAL_PREPARED / NOT_APPROVED / OLD_ACTION_ALREADY_PASS / NEW_GATE_INSTANCE_REQUIRED`。
本轮不连接服务器、不重测时钟、不修改旧时钟记录。

## 1. 唯一范围

只允许一条 SSH 运行：

```text
/usr/bin/date -u +%s.%N
```

不写服务器，不读 DB、GPKG、数组、标签、`data/h5` 或 `runtime`，不用 GPU。测量结果只
写入新的本机证据目录；旧记录及其 SHA 原样保留。

固定实现：

| 文件 | SHA-256 |
|---|---|
| `aris-handoff/tools/scaleout_light_runner_v4.py` | `fdc29f937093df71fa4b8ce319b527c39f7213ad1c9877f80701a9c178e5eeaf` |
| `aris-handoff/tools/server_clock_measure_v2.py` | `c671beef189a070a87a94aa1d6e6020a382a3b941da7160e154868904f5b5286` |
| `aris-handoff/tools/first_d0_server_request_runner_v3.py` | `2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87` |

## 2. 固定执行命令

代码路径的唯一命令保持：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_light_runner_v4.py' 'clock-measure'
```

只对这条命令请求 `sandbox_permissions=require_escalated`；gate open/close 不提权。runner
必须 `shell=False`，本机 SSH timeout 30 秒；无自动重试、清理或重连。

## 3. 门槛和验收

该动作只运行 `date`，现有已复审实现没有 load、内存或 I/O PSI 预检；不得在请求中
虚构这些门槛。实际 fail-closed 门槛是：

- SSH returncode 0；
- stderr 空；
- stdout 完整匹配 `([0-9]{9,11})\.([0-9]{9})` 加换行；
- 单调时钟测得 round trip `<= 10` 秒；
- transport error 为空，runner 未超时；
- 生成的 canonical `clock_measurement.json` 包含合同、server output、local-before、
  midpoint、offset 和 round trip；
- driver 的时钟验证接受该记录；offset 不慢于 `-300` 秒，记录年龄在使用时小于 24 小时。

任一失败即保留证据并停止，不重试、不放宽；新记录未验收前不能进入任何 plan。

## 4. 占用条件

可与 `rcharv4tools02` 上传和首个 D0 元数据回执放在同一个用户担保窗口，但仍须单独
批准、单独 gate open/close 和执行方式记录。批准时重新确认：另一主线当前没有服务器
动作、下一次 preflight/launch 至少在 20 分钟以后、VPN 已连接、本机保持唤醒、用户
担保占用直到全部获批动作结束并作出释放判断；时间到不自动释放。确认后 4 分钟内启动。

最坏时间预算：确认到启动 240 秒 + 本机 SSH 上限 30 秒 + kill wait 10 秒 = 280 秒。

## 5. 当前不可批准的门禁缺项

真实 policy 的旧 `scaleout_light_actions_v2_20261031 / clock-measure` 已经 PASS；gate v7
按设计禁止重开 PASS action。直接运行第 2 节命令会被 policy 拒绝。要重测，必须先用
同一已复审实现建立一个新的、完全上锁的 action instance（新记录目录、attempt 从 0
开始、请求 SHA 与 runner SHA 固定），并经 Claude 核对其常量差异。当前没有初始化该
实例，也没有打开任何开关；不得通过手工改旧 PASS 状态来绕过。
