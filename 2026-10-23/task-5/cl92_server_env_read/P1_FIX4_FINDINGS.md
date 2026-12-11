# CL v0.92 P1 fix4：runner 启动行为收窄（仅本地；未连接服务器；未登记 SSH 尝试）

状态：修正交付，待审。**P2 与变体 B 均未授权。** 依据 `APPROVAL_NOTE_CL_v0_92_P1_fix4.md`；提示中“不用 -S”一条已被 fix4 取代。

## 0. 后续授权可写死的值

| 项 | 完整路径 / 值 |
|---|---|
| runner | `D:\Codex\2026-10-23\task-5\cl92_server_env_read\tool_fix4\run_env_read.py` |
| runner SHA-256 | `24a067aa43a20bbd2f1a1fca01ee49fd414fb67ef97ea8c41c21a1c622e4b4c8` |
| 变体 A stdin SHA-256（`tool_fix4\stdin_metadata_only.py`，与 fix3 字节相同） | `b3c2912b4b62863201d8bb75b9794f2f883c7d174f50f7faead9301f4764a30b` |
| 远端命令 | `/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -` |

其他文件（`tool_fix4\`，都与 `tool_fix3\` 字节相同）：

| 文件 | SHA-256 |
|---|---|
| `remote_env_read.py` | `011e1f83a189aee613115dce1db993c82005f7d610f309d03817b6e2c6519906` |
| `READ_PLAN.json` | `3cdf4d30da7ce61812dc73cf7abb13ef8c1ff3bcc731ac96d0d8d58553c5425b` |
| `stdin_import_torch.py`（变体 B，仅登记，未授权，见 §5） | `6731ccda6c7a4ff6fa1a876779ca7357b3b486f565d3398c00b7b5d34d97e98f` |

旧版 runner 不获授权，但仍能用同一条启动行运行，且不带 `-S`，所以授权须写死上表的路径和 SHA。两版 stdin 相同，`BOUND_STDIN` 不能区分它们，只有 runner 路径和 SHA 能区分。

## 1. 绑定核对（全写比对，开工前全部相符）

| 文件 | SHA-256 |
|---|---|
| `APPROVAL_NOTE_CL_v0_92_P1_fix4.md` | b1444ee1ccfbe6e1cfc4370cb0a9027435d655ab25824cd8a79d29635768c270 |
| `APPROVAL_NOTE_CL_v0_92_P1_fix3.md` | 28263fe740d865be81a2111215eff205325c457a6234c79a3f76866e41081a9f |
| `APPROVAL_NOTE_CL_v0_92_P1_fix2.md` | f6b4abef8db4f18ce47724fee9cf5c86fe0631ec9c0488d7e9a2e29d997314b3 |
| `APPROVAL_NOTE_CL_v0_92_P1_fix.md` | 603ef17328c3439d9b21103700f70cef85d5a62ee23522fca412ecf689e2052c |
| `APPROVAL_NOTE_CL_v0_92_P1.md` | 2f9174b88127073e4485e3f8d7fbe8f131fb5ba16594443d0dbaf6c06111abda |
| `PROMPT_CL_v0_92_server_env_readonly.md` | 2633a71b84ad343b262eb0c9769e669e295fdcd0759b7ab83a58fa0c4cd7a22a |
| `tool_fix3\run_env_read.py` | 51cc2f84dc129804a2f918d4a33cb8294327331574c99e8d3c7a0c91f5c0ebea |
| `tool_fix3\stdin_metadata_only.py` | b3c2912b4b62863201d8bb75b9794f2f883c7d174f50f7faead9301f4764a30b |
| `DELIVERY_MANIFEST_fix3.sha256` | c76f7c079cf15d222a581c7af236c58e5d4902dadf5217e90ca7a341740a27bc |

交付时四份旧清单复核全部相符。

## 2. 改动

`DIFF_tool_fix3_to_tool_fix4.diff` 只有一行改动：`run_env_read.py` 的 `REMOTE` 从 `-B -I -` 改为 `-B -I -S -`。同一行的尾注原文是“site stays on for metadata”，已不成立，一并改了。

**定性（按附言）：** 旧读取清单确实披露过 site / `.pth` 的启动副作用，它们此前是被允许的。本次是明确采用 `-S` 收窄变体 A 的行为，不是“原来从未允许”。

**stdin 里的旧注释由本说明更正：** `remote_env_read.py` 头注释写着 “It still starts Python with site on, so .pth import lines ... run before the first line here”，字节未改（附言要求），**在 fix4 下该句不再成立**。实际情况是 `no_site=1`，解释器不自动处理 `.pth`。不得据此声称 site 仍开启。

`P1_TOOL_FINDINGS.md` §2 “不用 `-S`” 那一行和相关边界说明，也以本节和 §3 为准。

## 3. 分阶段实测（`fixture_evidence_fix4\`）

**分界：** 整进程原始 trace 中，第一条 `read(0, ` 即解释器开始读 stdin 脚本之处。之前是启动阶段，之后是脚本阶段。stdin 未加任何标记。

**原始 trace 已保存，未做筛选：** `raw_trace_with_S.txt`（1,865 行，分界在第 290 行）、`raw_trace_without_S_control.txt`（1,980 行，分界在第 473 行）。摘要在 `s_flag_comparison.txt`，复现脚本是 `s_flag_probe.py`。这回答了附言指出的“fix3 的启动观测只是筛选后的证据”。

fixture：purelib 里放普通的 `trap.pth`、`sitecustomize.py`、`usercustomize.py`，以及指向外部的 `linked.pth`，每个都含无害哨兵，代码一运行就建一个空文件。

| | 加 `-S` | 不加 `-S`（控制组） |
|---|---|---|
| `no_site` | 1 | 0 |
| 运行过的哨兵 | **无** | `linked.pth`、`sitecustomize.py`、`trap.pth` |
| 启动阶段中提及 purelib 或外部路径的调用 | **0 条** | 12 条，含 `openat(.../linked.pth)` |

`usercustomize.py` 在控制组也没有运行，因为 `-I` 关掉了用户 site。所以它的“未运行”不能单独归功于 `-S`。

| 阶段 / 形式 | 附言要求 | 夹具断言 |
|---|---|---|
| 启动阶段 | 不处理 `.pth`、不执行 import 行、不导入 sitecustomize / usercustomize | 哨兵未运行；启动阶段调用对象无一在 purelib 下 |
| 脚本阶段，普通文件 | 仍可按上限读文本和 SHA，不执行 | `ok`，SHA 相符，文本在；恰一次 `O_NOFOLLOW` 的 `openat`；哨兵未运行 |
| 链接形式 | 只查链接自身和 `readlink` 文本，不打开链接或目标 | 两阶段都以调用对象判定，不靠外部路径字符串：链接路径上只有 `readlink` 和不跟随的 stat，无 `openat`；外部路径不作为任何调用的对象 |

控制组（`test_sentinels_really_run_without_s`）证明这些哨兵确实会触发，所以 `-S` 下没有触发才有意义。

**边界：** 这些断言只限于 purelib 与 fixture 中的外部路径。解释器启动本身还会读标准库等文件，原始 trace 里都有，但本任务没有逐条审查，**不宣称已审完所有启动调用**。`nvidia-smi` 等子进程也在 trace 内。

## 4. 环境含义（`s_flag_comparison.txt` 末段）

conda 式布局（无 `pyvenv.cfg`）：

| | `-B -I -` | `-B -I -S -` |
|---|---|---|
| `no_site` | 0 | 1 |
| prefix | `<fx>/env` | `<fx>/env` |
| purelib | `<fx>/env/local/lib/python3.10/dist-packages` | 相同 |
| `sys.path` | 多一项 purelib | 只有 zip、标准库、lib-dynload |

`-S` 下的 `sys.path` 标为**“本次 -S 解释器路径”，不是训练运行时路径**。本地结果**不替代真实 conda 环境的观测**。purelib 显示为 `local/.../dist-packages` 是 Ubuntu 打过补丁的 Python 的特性，真实 conda 预期是 `lib/python3.10/site-packages`，这一点本地验证不了。

**新发现的风险（夹具也因此改了）：** 带 `pyvenv.cfg` 的布局下，`-S` 使 site 的 venv 处理不运行，prefix 变成基础安装（实测 `/usr`），purelib 随之不符，记 `purelib_differs_from_plan`。服务器路径是 `miniforge3/envs/…`，看起来是 conda 环境，但是否存在 `pyvenv.cfg` 未核。因此之前的 venv 式夹具已不能代表目标环境，fix4 改为 conda 式布局（复制真实二进制，靠 `lib/pythonX.Y/os.py` 地标定位）。

旁证：CL87 报告第 90 行记录的命令就是同一解释器带 `-S`，退出码 0，但 CL87 没有读 `sysconfig`，所以这只说明解释器能以 `-S` 运行，不能说明 purelib 符合计划。

**失败处理：** 服务器 purelib 若与计划不符，现有代码把包、`site_file`、`startup_file`、`torch/version.py` 记 `unchecked`，而 `nvidia_smi`、`date`、`source_file`、`root_listing` 等独立章节继续，最后仍可能是 `rc 0`、`done: ok`。**P3 必须逐项汇总，不能凭 `rc 0` 或 `done: ok` 宣称环境读取齐全；不得现场放宽或补查。**

## 5. 变体 B（不处理）

A、B 共用 `REMOTE`，改参数也影响 B。B 的 stdin 字节未变，但在新 runner 下是否可用**未验证**。fixture 显示 `-S` 下 purelib 不在 `sys.path` 上，由此推断 `import torch` 很可能失败，这只是推断。本轮不修、不测试 torch 导入、不授权。

为此，夹具里运行 B 的两处已撤下：`test_remote_import_variant_no_cuda_calls` 只留静态检查，`test_every_row_has_a_known_status` 只跑 A。

## 6. 仍然成立的局限

- 逐级检查不等于消除了检查与打开之间的所有竞争窗口。
- `absent` 仅表示文件名匹配规则未找到条目，不能写成未安装。
- 元数据读取结果不是环境原子快照，也不是实际导入版本的证明。
- 同尺寸的内容变化检不出。
- 真实环境中经内部链接存放的文件读不到（已接受的信息缺失）。
- 重模块检查只看 `sys.modules`。
- `-S` 只关闭 site；SSH 登录 shell 的启动文件、sshd 与 PAM 的会话记录仍在脚本之外。
- 所有验证都在 WSL Python 3.10.12 上；`purelib_expected` 仍未在服务器上读过，“一次机会”的风险不变。

## 7. P2 前须知（均未满足或未核，不写成已确认）

- 新版本须另行批准，启动行尚未给出。
- 其他会话和闲置终端、VPN：须用户在执行会话中确认。
- SSH 前重新生成 stdin 并与批准附言比对 SHA。

## 8. 本地痕迹

- 目录外写入：scratchpad 下的辅助脚本（`patch_fix4.py`、`check_mut4.py`、`s_flag_probe.py`、清单脚本）；WSL `/tmp` 与 Windows `%TEMP%` 的测试临时目录，交付时 WSL 下 `cl92*` 残留为 0。
- 夹具在 WSL 内实际运行过本机 `nvidia-smi`，并使用了已有的 strace 5.16，未安装任何东西。
- 未访问 CL90 目录，未读也未写记忆目录的文件。
- 未连接服务器；`evidence\` 不存在。
