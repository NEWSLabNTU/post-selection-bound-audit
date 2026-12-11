# worker v9：复审 116 修复报告

状态：`LOCAL_ONLY / NOT_REVIEWED / NO_SERVER_ACTION / ALL_SWITCHES_FALSE`

作者 Claude Opus 5.5。复审 116（OpenAI gpt-6-astra xhigh，ARIS Phase 2.5）判 driver v9 和 worker v8 BLOCK，1 项 BLOCKING。driver v9、supervisor v6 和时钟工具 v2 没有改。旧文件原样保留。本轮没有连接服务器，没有打开 DB、地图、数组或标签，没有改真实 policy。

## 1. 修复

复审 116 的 B1：worker 超时后，即使 supervisor 已退出并被收割，仍向旧进程组号发 SIGKILL。这是我在复审 113 之后加的“两个信号都发”。supervisor v6 就位后，这个信号帮不了提取组，还可能打到编号被复用的其他任务。

现在的流程：

1. 给 supervisor 组发 SIGTERM，最多等 30 秒。
2. 等到了：不再发任何信号。
3. 没等到：supervisor 还未被收割，组号仍属于它，发 SIGKILL，最多等 5 秒。
4. 还没结束：记录错误并返回。

三种情况都返回 `timed_out=True`，都走失败路径，不会变成成功。

## 2. 其他改动

- 变异检查把警告白名单测试需要的证据文件也复制到临时目录，所以 worker 基线现在是干净的，退出码 0（复审 116 N2）。

**没做的非阻塞项：** 失败门禁样本和握手时序记录（N1）；真实回执工具的离线合成测试（N2）；设计文档更新（N3）；transport 和另一主线 launch 规则的离线核对（N4）。这些留到复审通过后，作为 Phase 3 之前的工作。

## 3. 时钟和进程结束的保证

与上一版报告相同：

- `实际启动 < 本机截止点 + 10 秒`，前提是本机时钟准确；接受 GO 到 `Popen` 之间只有调度间隙。
- 30 秒漂移预算和 24 小时期限是我定的参数，不是测得的结果；local basis 不依赖它们。
- 提取链由内层 `timeout -k 5 900` 和 supervisor 收尾限制；`D` 状态等杀不掉的进程没有上限。
- 我没有读过另一主线的 launch 工具。

## 4. 测试

| 测试 | 环境 | 结果 |
|---|---|---|
| `test_formal_scaleout_driver_v9_with_worker_v9` | Windows Python 3.9 | 54 项通过 |
| `test_formal_scaleout_v9_real_reports_with_worker_v9` | Windows Python 3.9 | 3 项通过 |
| `test_server_clock_measure_v3` | Windows Python 3.9 | 6 项通过 |
| `test_formal_scaleout_remote_worker_v9` | WSL，Python 3.9 | 51 项通过 |
| `test_formal_scaleout_worker_v9_real_chain` | WSL | 3 项通过：真实 supervisor v6 和包装链，含外层超时；提取器和回执工具是替身 |

**变异检查：** 58 个，整组重跑，全部有测试明确失败；三个基线都是退出码 0。`worker_drop_margin` 的多项失败不算独立覆盖。

## 5. 未覆盖

- 没有在服务器上运行。真实 `ssh.exe`、sshd、远端 shell 和握手的组合未验证。
- 真实提取器和真实回执工具没有走过这条链。
- 生成真实 plan 和 worker request 的工具、时钟工具的 policy 条目都还没有。
