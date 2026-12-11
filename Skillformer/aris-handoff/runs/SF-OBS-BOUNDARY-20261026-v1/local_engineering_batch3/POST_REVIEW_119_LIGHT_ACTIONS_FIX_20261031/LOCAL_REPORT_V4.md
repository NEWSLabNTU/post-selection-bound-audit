# 复审 122 之后的修改报告

状态：`LOCAL_ONLY / NOT_REVIEWED / NO_SERVER_ACTION / ALL_SWITCHES_FALSE`

作者 Claude Opus 5.5。复审 122 判 BLOCK，1 项阻塞，2 项非阻塞。没有连接服务器，没有改真实 policy，也没有上传任何文件。

## 1. 阻塞项：连接异常断开

复审者给了两条路，并说这是用户的决定。作者向用户说明了代价，用户选择“事前约定”（原话）。

- 开始之前，另一主线明确确认：收到释放通知之前不启动。时间到了也不自动释放。
- 连接正常结束才释放；断线或状态不明都不释放。
- 解除由用户决定，不自动连接服务器。
- 文档不再声称完全不影响：断线时另一主线可能多等。

规则见 `ISOLATION_BASIS_V5.md` 第 2 节和执行请求 v5 第 2、5 节。这是人工流程，代码不强制。

## 2. 工具

工具代码与上一版相同：supervisor v9、runner v4、gate v7、driver v11、worker v11、批次工具 v2、回执 v3、探针 v2。`test_scaleout_light_actions_v4.py` 只把引用的请求文件名从 v4 改成 v5。上一版的完整报告是 `LOCAL_REPORT_V3.md`。

变异结果（`MUTATION_RESULTS_V3.json`）和压力结果是在这些代码上跑的，这次没有重跑；测试重跑了一次（`TEST_OUTPUT_V4.txt`）。

## 3. 非阻塞项

- **N2 压力记录：** 补了实际命令和脚本（`SUPERVISOR_V9_STRESS_COMMAND.txt`、`stress_real_chain.py`）。逐次回执没有保留，临时目录在每次运行后删除。
- **N1 `run_step` 的文件创建和 kill 异常路径：没有修。** 这些路径不会被当作成功接受，修它要改 runner，再带来一轮改动。留到下一次必须改 runner 时一起做。
- 复审建议把 3 MiB 的断言落到收养子进程自己的记录上：没有做，同样因为这轮不动代码之外的东西。

## 4. 未覆盖

- 没有在服务器上运行。真实 `ssh.exe`、sshd、远端 shell 和握手的组合未验证。
- 真实提取器和真实数据没有走过这条链。
- 批次控制文件上传和批次执行的 gate、请求都还没写。
- 另一主线还没有给出占用确认；这要到真正申请动作时才需要。
