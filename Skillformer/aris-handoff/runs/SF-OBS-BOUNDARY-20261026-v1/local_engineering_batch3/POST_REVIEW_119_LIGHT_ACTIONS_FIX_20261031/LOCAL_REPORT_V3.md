# 复审 121 之后的修复报告

状态：`LOCAL_ONLY / NOT_REVIEWED / NO_SERVER_ACTION / ALL_SWITCHES_FALSE`

作者 Claude Opus 5.5。复审 121 判 BLOCK，2 项阻塞，2 项非阻塞。没有连接服务器，没有打开 DB、地图、数组或标签，没有改真实 policy，也没有上传任何文件。

## 1. 阻塞项

**B1 supervisor 的错误成功路径：已修复。** 这是作者上一轮修复引入的。v8 把已释放内存、还不是僵尸的进程从 `live` 里删掉，于是收养的子进程可以在还不能被 wait 时让组判为清空，它的 I/O 可能被漏掉而结果仍是 `completed`。v9 的规则见设计 v12 第 2 节：

- `releasing` 不计数，但算还在，组不能判为清空。
- 所有收割结束后，如果还有直接子进程，结果是 `supervisor_error`。

测试用真实的收养子进程，先模拟被拒绝，后变成僵尸：有计量句柄时，等到它结束并计入它实际读的 3 MiB；没有句柄时拒绝；采样被人为判成“清空”时，由最后一道检查拒绝。

压力：同样 6 路并行负载 900 次，0 次失败（`SUPERVISOR_V9_STRESS.txt`）。这只说明没有再观察到；真实竞态窗口下的进程走 `releasing` 分支这件事，压力运行没有单独记录。

**B2 PAM 和用户管理器的退出边界：已按用户提供的材料 C 改写依据。** 见 `ISOLATION_BASIS_V4.md`。用户管理器已连续运行约 19 天，两次连接之间 PID 不变、存活时间连续，所以不是我们的连接带来的；上一版没有依据的推理已删除。

**作者看材料时新发现一个风险：** 连接异常断开时，服务器上的 sshd 可能要等 TCP 超时才退出，这种情况下 20 分钟窗口不够。代码解决不了，已写成人工规则：执行者立刻告诉用户，由用户转告另一主线（依据第 5 节，执行请求 v4 第 5 节）。

## 2. 非阻塞项

| 项 | 处理 |
|---|---|
| N1 run_step 异常路径 | 发送线程自己关闭 stdin，ResourceWarning 不再出现（输出中 0 处，并有测试）。ssh 启动失败时也留下 `outcome.json` |
| N2 文档版本 | 执行请求 v4 第 1 节改为 supervisor v9；报告版本清单按实际提交写 |

## 3. 版本

- 新：`proc_io_supervisor_v9.py`、`scaleout_light_runner_v4.py`、`tool_upload_v4.sh`、`tool_upload_manifest_v4.json`、设计 v12、执行请求 v4、`ISOLATION_BASIS_V4.md`、材料 C。
- 未改：driver v11、worker v11、批次工具 v2、gate v7、回执 v3、探针 v2。
- 测试：`test_proc_io_supervisor_v9*.py`、`test_scaleout_light_actions_v4.py` 是新文件；批次工具和 worker 真实链路测试只改了引用的 supervisor 版本。

## 4. 验证

| 项 | 结果 |
|---|---|
| Windows Python 3.9 | 123 项，9 项跳过（只能在 Linux 运行），其余通过 |
| WSL Python 3.9 | 151 项通过 |
| 变异 | 77 个，75 个抓到，7 组基线全部干净 |
| 本地演练（`LIGHT_REHEARSAL_V3.txt`） | 三个动作的 gate 流程全部走通，ssh 由本机子进程替代 |
| 真实目录 `-I -B` 启动 runner | 三个动作都因 policy 条目不存在而拒绝，没有连接 |

没算作抓到的 2 个变异：

- `runner_send_keeps_pipe_open`：stdin 不关闭，子进程一直等，测试组超过 300 秒被终止。这也能发现问题，但结果里没有失败的测试名。
- `runner_clock_ignores_timeout`：冗余检查，后面的 `measure` 仍会拒绝（理由同上一轮）。

## 5. 未覆盖

- 没有在服务器上运行。真实 `ssh.exe`、sshd、远端 shell 和握手的组合未验证。
- 真实提取器和真实数据没有走过这条链。真实提取器产生多少短命子进程不知道，所以 `releasing` 分支在生产中出现的频率不知道。
- 批次控制文件上传和批次执行的 gate、请求都还没写。
- 材料 B、C 的两条命令是本线新增的服务器连接，由用户本人运行，不是作者运行的。
