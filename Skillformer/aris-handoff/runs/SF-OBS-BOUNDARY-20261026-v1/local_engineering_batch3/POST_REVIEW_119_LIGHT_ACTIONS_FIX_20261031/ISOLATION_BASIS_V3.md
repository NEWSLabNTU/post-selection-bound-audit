# 轻量动作不影响另一主线的依据 v3（待补材料）

状态：`INCOMPLETE / WAITING_FOR_USER_MATERIAL_C`。替代 v2。材料 A、B 不变。

## 1. 另一主线的规则（材料 A）

- preflight 和 launch 各做三次单轮扫描：开始后约 0.1–0.5 秒、约 2–3 秒、约 1,813–1,967 秒。扫描之间不看进程。
- 同账号的进程，只要 cwd、exe、fd、root 读不到，就拒绝，与它访问什么路径无关。`sshd: thsxw@notty` 和 `(sd-pam)` 都属于这种情况；后者有一次真实停止记录（CL83.2）。
- 命中项目根，或 cmdline 里有 11 个脚本名之一，也拒绝。
- 已退出或僵尸不拒绝。
- launch 被拒会用掉一次性机会。

要求：它的工具运行期间（约 30–33 分钟），我们不能有任何同账号 SSH。

## 2. 我们启动的命令（已闭合）

- 账号 shell 是 `/bin/sh`，SSH 远端命令由 `sh -c` 执行，不读 `~/.bashrc`、`~/.profile`（材料 B）。这是 shell 的文档行为，`/bin/sh` 的实际指向没有查。
- `~/.ssh/rc`、`/etc/ssh/sshrc` 不存在。匹配到的启动文件行里没有 `/mnt/disk1`、`conda`、`nohup`、后台 `&`，也没有 `cd`。起始目录是 `/home/thsxw`。
- 这些命令从用户确认算起，最坏 435、525、280 秒结束（执行请求 v4 第 2 节）。

## 3. sshd 外侧的会话进程（未闭合）

`pam_systemd` 可能为账号启动 `systemd --user` 和 `(sd-pam)`。上面的上限不约束它们。

我们现在**不知道**：该账号是否启用 linger；用户管理器在最后一个会话结束后何时停止；另一主线的工具运行前它们是否已存在。

上一版写的“没有 linger 就短时间退出；有 linger 就与我们无关”没有依据，已删除。“675 秒”只是剩余时间，不是退出的证据。18:08 上传后 18:14 扫描通过只是一个样本，不是上界。

材料 C 要回答：

| 问题 | 取自 |
|---|---|
| linger 是否启用，当前有哪些会话 | `loginctl show-user` |
| PAM 是否启用 `pam_systemd` | `/etc/pam.d/sshd`、`common-session` |
| 会话结束后的停止延迟和是否杀用户进程 | `/etc/systemd/logind.conf` 的 `UserStopDelaySec`、`KillUserProcesses` |
| 用户管理器的状态和启动时间 | `systemctl show user@UID.service` |
| 这些进程是否在两次连接之间延续 | 相隔约 1 分钟两次运行时 `systemd`、`(sd-pam)` 的存活秒数 |

## 4. 轻量动作的条件

见执行请求 v4 第 2 节。第 3 节闭合之前，不用这份依据申请服务器动作。

## 5. 批量提取

提取进程打开另一主线树下的 DB，fd 必定命中项目根。它只能在对方 preflight 或 launch 开始之前全部退出，这就是 48 分钟规则。`true_next_mainline_action_utc` 必须是下一次 preflight 或 launch 的开始时间。第 3 节同样适用。

## 6. 仍未核实

- 材料 A 是另一主线会话的转述，作者没有读过工具源码。规则属于 v0.88.1；下一版工具还没写，需要再次确认。
- CL90 P2 要求清空其他会话，以及 `memory.events` 比较，都靠用户确认窗口，不靠代码。
