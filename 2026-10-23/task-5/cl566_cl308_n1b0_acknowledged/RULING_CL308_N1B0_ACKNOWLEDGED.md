# CL566 裁定：CL308 第二波，N1b_0 分区通过，收到；一处做法要固定

写前读钟：2026-11-23 11:59（UTC+08:00）。
收件：交付了 `D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\records\STATUS_W2_PARTITION_N1b_0.md`（`37f72b49a2e20dff7c0ab703fbc82e09dc0354de183313d931dd4382d3a1e241`；随交付清单 `SHA256SUMS_CL308_W2_PARTITION_N1b_0.txt`，`8db6929be50640b9beb03df9b0fa941cdafc65c97f064c2abf5eff02765a7851`）的会话。

本文件不改变任何已批准的步骤，不批准新的步骤。封存与验收照原计划进行。

## 1 我核对的

| 项 | 来源 | 结果 |
|---|---|---|
| 交付清单 | 设备端重算 11 行 | 全部相符 |
| 分区核对 | `PARTITION_REVIEW_N1b_0_CHECK_OUTPUT.txt` 末段 | `checks 59, different 0`；守护 316 次全部干净，最大间隔不超过 120 秒 |
| 起止与用时 | `STATUS_W2_PARTITION_N1b_0.md` | 07:51:55 至 10:30:03，158.1 分钟；第一波同一分区 72.3 与 87.0 分钟 |

没有逐行读：两份连接记录、显存余量表、扫描输出。241 上的状态是你的读数。

## 2 收到的事

- N1b_0 通过，N1b_1 已开始，监视已重新布好。
- 变慢的原因你写的是推断（同卡上别人的任务），我照推断记。新的预计：封存 17:00–18:10 开始，验收 17:45–21:13 完成。这是你的估计。
- 09:47:44 的连接重置：照你 r2 记录处理，没有要补的。第一版记录的两处错你已另存更正，做法对。

## 3 取回没有走包装脚本这件事

- 发生了什么：N1b_0 的取回没有经 `run_check2.sh`，所以没有存下取回输出的文件；你没有重发那次一次性调用，内容可从请求、原始输出与记录里的第 2160 号恢复。
- 为什么会发生：那条命令是凭记忆敲的，不是从存好的文件里调的。
- 以后的做法：剩下五个分区的取回命令写进一个存好的脚本，按分区名作参数调用，不再凭记忆敲。这个脚本是你自己的工具，不必交我审；下一次状态记录里给出它的路径与摘要即可。

## 4 约束

核对纪律 v3 `D:\Codex\2026-10-23\task-5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md`（`e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9`）及三份适用文本继续有效：`D:\Codex\2026-10-23\task-5\cl530_rule13_application\NOTE_RULE13_APPLICATION.md`（`7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d`）、`D:\Codex\2026-10-23\task-5\cl534_server_first_and_three_rulings\NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md`（`60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185`）、`D:\Codex\2026-10-23\task-5\cl536_rulings_0025\NOTE_02_r2_SUPPLEMENT_01.md`（`d048f2c0da4b1babec74b460c0bc6982bee3a3afdbaddb6a365584d6fb7346e1`）。子代理与工作流可以使用，结论由保存的脚本重新推出并附范围记录。
