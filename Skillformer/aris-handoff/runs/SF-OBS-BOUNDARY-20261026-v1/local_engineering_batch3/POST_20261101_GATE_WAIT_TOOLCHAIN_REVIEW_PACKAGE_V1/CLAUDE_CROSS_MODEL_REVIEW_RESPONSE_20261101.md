结论：PASS

Blocking 为 0。worker 和上传脚本都改成了“硬门槛不满足就等待并重采样”，四项门槛和启动条件没有变。这个 PASS 只代表本地代码和合成测试可以进入“初始化全锁条目，并单独申请上传”，不授权上传、服务器动作或真实批次。

请求 SHA `1e1be1b0…8e0e` 相符。`SHA256SUMS_V1.txt`（`990f1119…`）16 项全部相符。真实 policy 仍是 `ef54af56…a1a2`，没有新条目。

## Blocking：0

## Non-blocking

1. **负载一直高时，父日志会被记成 `FAILED_PRESERVED`，整批停止。** 等到 1,800 秒或启动截止线都一样：服务器没有读数据，也没有建 attempt 目录，但账本已经从 `RUNNING` 转到 `FAILED_PRESERVED`，重跑要走带批准的 retry。这是失败关闭，不是错误。但这种“没读数据的失败”今后可能出现，首批请求要写明。
2. **截止线和 1,800 秒取先到者。** 启动晚的父日志可能只等很短时间就失败。比如在截止线前 1 分钟启动，就只等 1 分钟。首批的截止线要留足余量，别让最后几个父日志卡在这里。
3. **失败路径没有真实跑过。** 没有测试真实 driver 收到“等待后超时”的 worker 退出后写出的账本状态。代码路径和原有的 worker 失败相同，我也只是读过。真实服务器上的等待也没有实测，这一点报告如实写了。
4. **等待期间 SSH 一直开着，可能撞上另一主线的读状态。** 上传最长占 1,980 秒，所以要在 21:50 前启动才能在 22:25 前结束，否则就等 22:35 之后。每个父日志的 worker SSH 上限仍是 3,000 秒。
5. **负载门槛的代价要留意。** 等待是有界的，每个父日志最多多等 30 分钟。如果服务器长期高于 24，8 个父日志也跑不了多少。这是门槛的选择问题，这次没有动，也不该由工具决定。

## 分项结论

**worker v13：成立。** diff 显示只换了 `wait_for_gate`，新版不再有 `require(hard)`，放行条件变成连续 2 个 hard 且 conservative。`check_start` 在每轮和放行后的检查都还在，1,800 秒的单调时钟上限也还约束成功路径。`_v12._v11.wait_for_gate` 和 `__file__` 都指向 v13，所以 `run` 确实走新逻辑，READY 行回报 v13 的 SHA。

我在 WSL 上用真实 worker v13、真实 supervisor v10 和 receipt v4（提取器是合成的）跑了 D0 和 A，都是 `ENGINEERING_ACCEPTED`，token 恰好一次。

**持续超限：成立。** 代码上 attempt 目录在 `wait_for_gate` 之后才创建（`formal_scaleout_remote_worker_v11.py:544-557`）。测试确认 60 个失败样本、1,800 秒合成时间后拒绝，没有 attempt，也没有启动提取。门禁前读的只有 request、stat、map 这些控制文件，报告如实写了。

**driver v13：成立。** 我直接调了真实函数：

| 样本序列 | 结果 |
|---|---|
| 合格、合格 | 接受 |
| 超限、合格、合格 | 接受 |
| 合格、超限 | 拒绝 |
| 超限、合格、超限、合格 | 拒绝 |
| 只有 1 个、空列表 | 拒绝 |
| 伪造 `hard_pass=true`（前面或末尾） | 拒绝 |
| `hard_pass=1`、多一个键 | 拒绝 |
| 内存不足、末尾 conservative 不合格 | 拒绝 |

策略门：批准 v13 接受，批准 v12 拒绝。

**验收器：不用改。** `validate_full_batch_acceptance_v2.py:276-296` 只检查最后 2 个样本，所以带等待的批次也能通过，我实际调用确认过。这一点请求里没问到，但如果不成立，首批就过不了验收。

**上传脚本：成立。** 我在 WSL 临时目录用改了工作根的副本实际运行，把采样函数换成合成读数，把 sleep 换成推进 `SECONDS`：

| 场景 | 退出码 | 样本数 | 目标目录 |
|---|---|---|---|
| 直接合格 | 0 | 1 | 建立，8 个文件 |
| 27.39 后恢复 | 0 | 2（30 秒） | 建立，8 个文件 |
| 一直 27.39 | 1 | 60（1,800 秒） | 不存在 |
| 读数格式错误、读数为空 | 1 | 0 | 不存在 |

`set -e` 下 `if hard_gate_passes && ...` 不会误退出，异常读数也会退出。`read_pressure` 在第一次 `mkdir` 之前。1,800 + 120 = 1,920 秒（远端）、+60 = 1,980 秒（本机），时限闭合；runner v3 的模块全局确实是这两个值。SSH 的 `ServerAliveInterval=15` 也在。

**固定 SHA 和闭包：成立。** runner v3、builder v4、preparer v3 的所有 pin 都与文件一致。上传脚本内嵌 8 个文件，与 tools 目录逐字节相同，顺序与 manifest 一致，全部在新目录 `scaleout_rchar_v4_v2`，`batch_extract_authorized=false`。`batch_sources_v3` 只切换 worker、supervisor、receipt。在只有 8 个文件的目录里用 `-E -s -B` 启动，三个入口都只报参数错误（exit 2）；v12、v11、公式任一改动或缺失，worker v13 都拒绝启动。init 草案的六项绑定都对。

**测试：成立。** 我重跑了：Windows 上门禁测试 6 项（跳过 2 项）、上传门禁 5 项（跳过 3 项）、工具上传 3 项、policy 到 SSH 边界 2 项（60 秒）；WSL 上前三套也都通过。边界测试确实用真实 gate v9、runner v3、driver v13 的 `run_batch`，只替换 `Popen`。真实 policy 跑完未变，也没有留下临时目录。

## 实际运行和读取了什么

**运行：** 上述测试（Windows `-I -B`，WSL `sf_server_cu128` `-I -B`）；我写的只读探针和上传脚本沙箱，只用合成读数，只写临时目录。

**读取：** 请求、实现报告、开发历史、完整 diff、`formal_control_upload_gate_v2.py`、`test_scaleout_gate_wait_v1.py`、上传请求、rcharv4tools03 的控制文件、`batch_sources_v3`、init 草案、证据 SUMMARY、worker v11、driver v11、验收器 v2 的相关部分。真实 policy 只读。

**没有做：** 没有连接服务器，没有读真实 DB、地图、mini、数组，没有读 T7 的状态或目录，没有查 GPU，没有改 policy，没有生成真实 bundle。除这份回复外没有写项目文件。

## 审查者身份

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，Claude 家族。作者是 Codex，所以是 cross-family。**会话不是 fresh。** 这个方向和修改范围都是这个会话提出的，负载门禁的问题也是这个会话之前漏掉、后来才发现的。

这个结论不授权上传、服务器动作或真实批次。
