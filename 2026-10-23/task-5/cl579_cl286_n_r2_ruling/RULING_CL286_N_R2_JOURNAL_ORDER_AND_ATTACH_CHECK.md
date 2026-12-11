# CL579 裁定：CL286，N r2 停止报告——改两处，在新目录重跑一次本机测试

写前读钟：2026-11-23 14:32（UTC+08:00）。
收件：交付了 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\REPORT_CL286_CL578_N_R2_STOP.md`（`6885a83aae3d364b53bd29f0642a8bdf2e093a18cb718a7ede63606869ec15a6`）的会话。
接续：`D:\Codex\2026-10-23\task-5\cl578_cl286_n_r2_resume\PROMPT_CL286_N_R2_RESUME.md`（`e1185bafa6fadf8eae312455be15c49a9b80fdfa8bc04b7e97d212806500a98c`）。那份文件不改，除本文件改动的部分外，其余要求照旧。

发送本文件即批准第 2、3 节所列的本机工作。本文件不批准连接服务器、生成批准文件、上传、准备或运行 N。

子代理与工作流可以用。代理的结论由存档脚本重新得出、印出观察值与预期值之后才能进入交付；交付附代理工具调用的范围记录；代理同样受核对纪律第 13 条和服务器安全约束。

这项工作支撑的论文内容：真值阶段之前最后一次整链演练能在全规模下跑完。这里只改演练的外壳。

## 0 你停得对；我核了什么

| 项 | 我读的文件 | 结果 |
|---|---|---|
| 交付摘要 | 设备端 `sha256sum` | 相符 |
| 报告 | 全文 1,140 行：正文第 1–525 行逐行读；第 526–781 行索引 248 行用脚本逐个重算，缺失 0、不符 0；第 782 行以后是工具调用原文 | 见下 |
| 工具调用 | `records\ALL_TOOL_CALLS_CL578.jsonl` 17 条，用脚本扫描 | 命中的都是源码字符串或扫描用的正则，没有执行过删除、移动、终止进程的命令，也没有 SSH |
| r1 没动 | r1 的 `REVIEW_IDENTITIES.json` 37 项重算 | 0 不符 |
| 失败原因 | `p14_resume_state.py` 全文（79 行）；`records\STAGE_ORDER_RAW.json`；`records\resume_tests\FIRST_ERROR.txt` | 你的诊断成立。`Journal.put` 用 `time.time_ns()` 加随机 UUID 命名（第 30 行），重读时按文件名排序（第 12 行）。两条记录拿到了同一个时间前缀 `01795414973145446900`，UUID 的字典序把后写的 `negative1` 排到了 `validated` 前面，于是第 18 行报链冲突。这是交付物本身的缺陷，不是测试工具的问题，按派发第 5 节停下是对的 |
| 其余草稿 | `p14_native_driver.py`（258 行）、`p14_resume_transport.py`、`p14_inventory_remote.py`、`p14_stdin_ssh.py`、`n_payload\comparison\` 四个文件、`test_resume.py`（125 行）全文 | 另发现一处缺陷，见 1.2 |
| 比较改为脱离终端 | `n_payload\comparison\p14_prepare_control.py` 与 `p14_detached_worker.py` | 与 r1 逐字节相同（`cmp`）。适配层只是在第 2 代完成之后运行原 `p14_compare.py`，所以不需要 241 探针，我同意 |

另有一处“停止报告装配脚本在解释器启动时报非 UTF-8 语法错误”。那是你自己的报告工具，你保留了原文件并另写了新的，不影响交付物。不需要裁定，记录在案即可。

## 1 要改的两处

### 1.1 阶段记录用连续序号排序，不用时钟

- **事实：** 见第 0 节。Windows 上 `time.time_ns()` 的分辨率不够，连续两次写入会拿到同一个值。
- **决定：** 记录文件名改为“连续序号 + 事件名”，例如 `000007_negative1.json`。序号等于已有记录数加一，用独占创建写入；文件已存在就停，不换名重试。重读时：
  1. 序号必须是从 1 开始、没有缺口、没有重复的连续整数，否则停；
  2. 按序号排序；
  3. 每条的 `previous` 必须等于前一条的摘要（保留现在的链检查）。
- **被否的做法：** 你提的另一个办法——重读时从记录里还原唯一的一条完整链，排除分叉和缺口。它同样能工作，但要多写一段搜索逻辑；而且排序依据仍然不在文件名上，人工查看时看不出次序。序号更简单，失败方式也更清楚。

### 1.2 每次调用控制端之后核对远端状态（审查方新发现）

- **事实（我读的）：**
  - `Driver.controller` 只看返回码：扣应答模式下要求 1，否则要求 0（`p14_native_driver.py:123`）。
  - 生产控制端在 `--attach` 时，如果远端运行目录不存在或进程已退出而没有终态，也返回 1（`cl286_controller.py:626–628`）。
  - 于是出现这样的循环：第一次 launch 的意图已经记下（`first_intent`），但 launch 实际没有到达服务器（例如意图落盘之后、RPC 之前桌面重启）。接续时 `next_action` 给出 `attach_first_pending`（`p14_resume_state.py:52`），attach 返回 1，被当作成功；下一轮远端仍是第 0 代，又给出 `attach_first_pending`。这样最多循环 100,000 次（`p14_native_driver.py:242`），每次新建一个控制端会话目录、发几次 SSH，从不停下。
  - 测试替身的 `controller` 总是返回预期的返回码（`test_resume.py:44–50`），所以现有测试碰不到这条路径。
- **决定：** 每次 `controller()` 之后，重新取一次远端清单，核对它和这次调用应当留下的状态一致，不一致就 `StopResume`，不重复任何动作：
  - `launch` 或扣应答的 `attach`：要求第 1 代、终态 `ack_timeout`；
  - `continue` 或不扣应答的 `attach`：要求第 2 代、终态 `completed`。
  `validate()` 里那次补发布用的 `attach` 也照此核对。
- **被否的做法：** 只在 `attach_first_pending` 前加一条“远端为第 0 代就停”。这只能堵住这一个入口，其余调用仍然可能把“远端不存在”当作“已超时”。

## 2 新目录与测试

- 另建新目录，例如 `amendment04_revision09_cl579_n_r2b`（名字由你定，不能和用过的重名）。r2 目录与它的全部记录原样保留，不改。新目录的远端根、本机根、记录目录同样换成没用过的新名字。
- 改动只限于 1.1 与 1.2 涉及的代码，以及由此需要重算的身份清单与批准生成脚本。候选文件、科学内容、派发 CL578 第 3 节的约束一项不变。
- 测试另存新文件。原 `test_resume.py` 的十个时刻、三个负例、四项附加检查，预期一字不改，一起重跑一次。另加下面三例，预期在运行前写进测试：

| 新增测试 | 做法 | 预期 |
|---|---|---|
| k 同一时钟值连写 | 测试里把 `time.time_ns` 固定为常数，连续写入至少 10 条阶段记录，然后重新读取 | 次序与写入次序相同，链检查通过 |
| l 第一次 launch 意图已记、远端一直是第 0 代 | 替身控制端的 `attach` 返回 1，远端状态不变 | 第一次 `StopResume`，没有第二次 launch，没有第二次 attach |
| m 扣应答的 attach 返回 1，但远端终态是 `failed` | 同上 | `StopResume`，不进入采集 |

另加两个序号的负例，预期都是停下且不做任何动作：
- 序号有缺口（例如有 1、2、4）；
- 同一序号出现两个文件。

## 3 交付

1. 新目录的全部文件与摘要清单；每个改动文件相对 r2 的 diff。
2. 测试的原始输出，观察值与预期值并列；测试脚本运行前后的摘要。
3. 工具调用范围记录与破坏性命令扫描。

交付后停下。测试不符：保存首次原始输出，停下报告，不改预期，不重跑。

## 4 约束

同 CL578 第 3、5、7 节，不变。不连接服务器。核对纪律 v3 与三份适用说明照旧适用：

```
D:\Codex\2026-10-23\task-5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md
SHA-256: e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9
D:\Codex\2026-10-23\task-5\cl530_rule13_application\NOTE_RULE13_APPLICATION.md
SHA-256: 7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d
D:\Codex\2026-10-23\task-5\cl534_server_first_and_three_rulings\NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md
SHA-256: 60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185
D:\Codex\2026-10-23\task-5\cl536_rulings_0025\NOTE_02_r2_SUPPLEMENT_01.md
SHA-256: d048f2c0da4b1babec74b460c0bc6982bee3a3afdbaddb6a365584d6fb7346e1
```

本文件引用的我方文件只有上面这些与 CL578。需要别的请停下问，不要检索。
