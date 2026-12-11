# WK 时钟测量执行方式记录 V1

状态：`LOCAL_RUNNER_ARGUMENT_FAILURE / SERVER_NOT_CONNECTED / POLICY_RELOCKED / HOLD_RETAINED`。

## 已执行步骤

1. 不带参数的 `rasdial` 仅列出当前连接，exit 0，输出包含 `NEWSLAB442`。
2. gate v7 在真实 policy 上全锁 init，随后 open；仅三项固定授权开关为 true。
3. 只对下面这一条 runner 命令申请宿主权限并启动一次：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -I -B 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_clock_runner_v8.py' 'scaleout_clock_remeasure_wk1103b' 'clock-measure'
```

4. runner exit 1，完整输出为：

```text
usage: scaleout_clock_runner_v8.py [-h] [--policy POLICY]
                                   [--test-records-base TEST_RECORDS_BASE]
                                   entry record_root {clock-measure}
scaleout_clock_runner_v8.py: error: the following arguments are required: action
```

原因：命令把 `clock-measure` 误放在必需的 `record_root` 位置，因而缺少 `action`。失败发生在本机 `argparse`，早于记录目录创建和 SSH Popen；没有服务器连接、远端 `date`、数据读取或 GPU 动作。

5. runner 返回后立即用 `execution-started=no` close，close audit 确认全部授权开关 false、`execution_forbidden=true`。close 后 policy SHA 为 `0af073359dc710ea862b26f345211c420087cfadf4c89917e8c423121e42610b`。

## 处理决定

用户批准明确规定只运行一次、失败不重试。因此没有补传参数、没有第二次启动、没有 record-result PASS，也没有生成或运行 v0b02。`wk1103b-clock-hold` 保留，等待用户决定。

若用户以后另行批准，新命令必须显式包含实例记录根，形如：`scaleout_clock_runner_v8.py ENTRY ABS_RECORD_ROOT clock-measure`；本记录本身不构成重试授权。
