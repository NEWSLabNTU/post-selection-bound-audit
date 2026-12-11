# 第 5 轮送审前的自查反例表

作者：Claude Opus 5.5，2026-11-09 晚。依据项目记忆中"一次修全，先自查"的做法：针对第 4 轮复审的每一项，先把这一类问题推广开，再逐一列出反例，写明每个反例在哪里被处理（文档章节或测试名）。

**这里列出的测试全部在实验室服务器上运行**，没有一项在本机运行（用户 2026-11-09 重申："以后所有的测试都拿去服务器测试"）。

## 第 1 项：U 的裁定与 Q 第一段

**推广后的问题：** 每一种 compute_u 状态、每一种 run 结果，都必须对应到唯一的处理方式，不能留下没有定义的分支。

| 反例 | 期望 | 处理位置 |
|---|---|---|
| 状态为 COMPUTED，用户确认的 U 是合格值但不是预算内最小的 | 拒绝 | 决定记录 v4 D3 入口第 1 条正常路径；设计 v5 `u_approval_check_v1`；测试 6d |
| 状态为 COMPUTED，所有合格值都超出预算上限 | 拒绝，停下报告 | 同上 |
| 状态为 PENDING_RULING，裁定记录漏掉一个未定的 t_k | 拒绝 | D3 入口第 1 条待裁定路径；测试 6d |
| 状态为 PENDING_RULING，裁定齐全 | 按裁定重算合格集合，取预算内最小值 | 同上 |
| 状态为 U_UNDETERMINED（没有合格值） | E 不能开跑；只能通过预注册修订解决，gate 里的裁定不能代替 | D3 入口第 1 条无法确定路径；测试 6d |
| Q 第一段：1 条 NUMERIC 失败已验收，另有 2 条 NOT_STARTED | 走 Q-b，不等另外两条 | D3 第 6 条；设计 v5 第二节；测试 6 |
| Q 第一段：1 条 OTHER 失败（I/O 错误，没有 OOM 或断连证据），其余 5 条通过 | 不走 Q-a；不重试；停下报告 | D3 第 5、6 条 |
| Q 第一段：1 条 OOM 失败（有证据），其余 5 条通过 | 按登记规则重试一次；重试后再判 | D3 第 5、6 条 |
| Q 第一段：6 条都是 COMPLETE_PENDING_RECORDER，第二段还没做 | 不能判定（只认两段验收都通过的结果） | D3 第 5 条；设计 v5 C7 |
| Q 第一段：6 条都是 COMPLETE_ACCEPTED，其中 1 条末尾中位数不优于第 0 步 | 走 Q-b（学习门失败属于经验收的失败） | D3 第 6 条 |
| Q 第一段：1 条 UNKNOWN | 先确认终态和占用，在此之前不开新动作 | D3 第 5 条 |
| E 的其他 run 出现 OTHER 失败，没有基础设施证据 | 停下报告 | D3 第 5 条；设计 v5 第二节 |

## 第 2 项：E-det 的吞吐

**推广后的问题：** 并行吞吐必须按同一个墙钟窗口计算；凡是证实不了的情况，一律按不放行处理。

| 反例 | 期望 | 处理位置 |
|---|---|---|
| 复审给的例子：单跑 100 s；并行两条同时开始，分别用 100 s 和 240 s | 这一对为 1,920/240 = 8 步/秒，低于单跑 9.6 的 1.2 倍，不放行 | 设计 v5 第二节第 4 条；测试 6c |
| 两条并行先后开始，重叠只有 50% | 重叠不足，不放行 | 同上 |
| 缺少训练开始或结束的时间戳 | 无法证实，不放行 | 同上 |
| 吞吐达标但不逐位一致 | 不放行，并登记为种子级可复现 | 同上 |
| E-det 的 run 只完成第一段验收 | 不计入比较 | 设计 v5 第二节第 4 条 |

## 第 3 项：两段验收的状态与合法缺档

**推广后的问题：** 每个动作的前提状态都要与执行驱动对得上；每一种失败阶段，都要说清证据文件哪些可以缺、哪些必须有。

| 反例 | 期望 | 处理位置 |
|---|---|---|
| 第一段已释放占用，第二段照用 task-readback | 会被 executor v13 拒绝，所以第二段改为新的 `task-evidence-readback`，它要求目标**已释放**，并且已登记终态 | 设计 v5 C7；测试 6b |
| 第二段的目标仍有活跃占用 | 拒绝 | 同上 |
| 第二段要读第一段清单以外的文件 | 拒绝 | 同上 |
| 第 0 步评估出现非有限预测（失败阶段 step0_evaluation，没有第 0 步行） | 属于合法缺档，可以成为 FAILED_ACCEPTED，并触发 Q-b | 设计 v5 缺档表；测试 6b |
| 训练阶段失败，但缺少第 0 步行 | EVIDENCE_INCOMPLETE | 同上 |
| 第一段有 pin 的文件，第二段取不到或 SHA 不符 | EVIDENCE_INCOMPLETE；可以重新做证据 readback，不重跑训练 | 同上 |
| COMPLETE 的 run 带有 TRUNCATED 标记 | 证据失败 | 设计 v5 C7 |

## 第 4 项：探测只能用一次

**推广后的问题：** 所有工具都使用同一个独占的消费标记。

| 反例 | 期望 | 处理位置 |
|---|---|---|
| 执行驱动用过的探测（已有 USED_BY.json），交给 warm_stop | 拒绝 | `warm_stop_v5.claim_probe`；测试 `test_probe_used_by_executor_is_refused` |
| warm_stop 用过的探测，交给执行驱动 | 执行驱动检查 `USED_BY.json` 后拒绝（warm_stop 写的正是这个文件） | 测试 `test_claim_writes_the_executor_marker_and_is_single_use` |
| 同一份探测，先停 w0658 再停 w0728 | 第二次拒绝 | 同上（逐个目标测试） |
| v4 的旧标记 probe_claims/<probe> 已存在 | 拒绝 | 测试 `test_v4_claim_is_refused` |

## 第 5 项：信号路径

**推广后的问题：** 每一个信号都必须送到一个经核实的进程实例；凡是无法核实的情况，都不发信号，也不宣告已清场。

| 反例 | 期望 | 处理位置 / 服务器证据 |
|---|---|---|
| 领头进程的 /proc 读不到（并非已退出） | UNVERIFIABLE_LEADER，不发信号 | 自测 `leader_unreadable` |
| 其他任何 /proc 条目读不到（可能是组内成员） | SCAN_INCOMPLETE，不发信号 | 自测 `scan_incomplete` |
| 绑定 pidfd 之后复核，发现起始时间不同（模拟进程号被复用） | STOP_ABORTED_UNVERIFIABLE，一个信号都不发，dummy 仍然存活 | 自测 `bind_recheck_mismatch_no_signal`、`alive_after_aborted_stop` |
| 组内有命令行不属于预热进程的成员 | MEMBER_IDENTITY_DIFFERS，不发信号 | 自测 `foreign_command_member_no_signal`、`odd_alive_after_refusal` |
| 不理 TERM 的组，TERM 之后又生成了子进程 | 经核实的子进程经 pidfd 收到 KILL；孤儿进程不发信号，等它自行退出 | 自测 `stop_resistant_via_pidfd_kill`、`kill_path_used` |
| 停止结果为 STOPPED，但复扫 SSH 的退出码不是 0 | 不能记为成功 | 单元测试 `test_labels_follow_transport` |
| 服务器 Python 没有 `os.pidfd_open` | 走 syscall 回退（434 和 424） | 单元测试 `test_pidfd_fallback_works_here`；第一次自测 t2121 正是因此失败（没有发出任何信号），已保留记录 |
| 另一主线的进程与我们 uid 相同 | 不单凭 uid 判断：还核对进程组、会话、起始时间、命令行，并经 pidfd 发信号 | 单元测试 `test_allowed_commands_of_the_real_warmers`（unitraj 的命令被拒绝） |
| 命令行为 `cat <根目录>/../../etc/passwd` | 不属于允许的集合 | 同上 |

## 未处理的非阻断项

- 估算工具中"两条并行"的情景按理想的 /2 折算。这一假设在 v4 的 assumptions 中只写了"需要 E 验证"，没有说明 /2 是理想值。E-det 实测之后会更新估算工具，届时一并写明。这次不改版本。
- 记录器封套的逐文件字节预算、第二段的字段名、E-det 时间戳的序列化方式：按复审意见，留到实现和代码复审阶段核对。
