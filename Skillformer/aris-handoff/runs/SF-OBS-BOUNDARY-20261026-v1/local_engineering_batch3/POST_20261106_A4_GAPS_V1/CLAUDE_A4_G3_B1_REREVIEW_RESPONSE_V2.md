VERDICT: PASS（G3 B1 CLOSED，0 blocking）

本结论只针对 G3 B1 修复的交付。G1 v2 是否采纳仍由用户决定。G2 角色汇总和 A4 的每一个真实动作，仍需用户逐项批准。

## B1 已关闭：核对的内容

设 T 为 `action_seconds`，R 为 `ceil(return_bytes / 256 KiB)`。

1. **共同起点。** 远端 bootstrap 先记录 `time.monotonic()`，写入 `SF_A4_MONOTONIC_ORIGIN`，然后 `execv` 到 GNU timeout，再启动远端 python。Linux 的 CLOCK_MONOTONIC 是系统级时钟，父子进程读到的值可以直接比较。远端还核对 `config.timeouts == timeouts(limits)`。
2. **内层。** `a4_remote_stage_v4` 的 deadline 取 `min(started + T, 授权剩余时间, origin + T)`。由于 origin 早于 started，实际生效的是 origin + T。原 `bounded_call` 仍负责终止 worker，清理时间不到 1 s，距离 killpg 还有 20 s。
3. **远端子进程组。** 子进程以 `start_new_session=True` 启动，`timeout = origin + T + 25 − now`。按 `transport_once` 的计算（减去 `REAP_SECONDS`），在 T + 20 时执行 `killpg(SIGKILL)`，T + 25 是硬上限。上一轮“减 5 后实际等于 T”的问题已经消除。
4. **GNU 外层。** 在 T + 55 + R 时发送 SIGTERM，`-k 5`，硬上限 T + 60 + R。transport 期间的 SIGTERM handler 会对子进程组执行 killpg；如果信号在 Popen 返回之前到达，也会补杀。
5. **本地。** `action_seconds(plan) = local_hard = remote_hard + 30 + R + 5`，runner 的 transport 和批准时间窗都按这个值计算。远端检查 `cutoff − now > remote_hard`。
6. `timeouts()` 对这条链断言严格递增：`inner + 5 < child_term < child_hard < remote_term < remote_hard < local_term`。

## 实际复跑

- Windows `test_a4_action_chain_v2.py`（Python 3.9.13，`-I -B`）：4/4 通过，exit 0。
- WSL `/usr/bin/python3 -I -B test_a4_timeout_process_group_v2.py`：exit 0。结果为 `inner_failure = "A4 inner time budget: extraction time budget exceeded; child terminated"`；inner worker、外层后代、GNU 后代都已回收，`gnu_watchdog_exit = 124`。
- 真实预注册的 SHA 为 `d9d617a7…`，真实 policy 为 `410f3886…`，复跑前后都没有变化。
- 26 个文件的 manifest SHA 全部相符。

## 顺带核对：K 已写入预注册

- 快照为 `d54aee7d…`，写入后的预注册为 `d9d617a7…`。
- 去掉 K 这一项后，两者的 JSON 完全相等，键的顺序也相同。
- K 项保留了原有字段，状态为 FROZEN，值为 4/2/2/30。
- 5 条 evidence 的 SHA 都按 `config/` 相对路径逐条核对，全部相符，其中包括批准记录。

## Non-blocking

1. **批准时间记录不准。** 批准记录里 `user_approved_at_utc` 被规范化为台北当天零点（`2026-11-05T16:00Z`），早于实际批准时间。快照时间是 03:59Z，实际批准应在它之前不久。请在 tracker 里注明这一点。记录本身不要改，否则 SHA 链会断。
2. **R 的吞吐量是假设值。** R 按 256 KiB/s 计算，这个数没有实测。第一次真实 upload 动作时，请记下本地和服务器两侧的时间以及字节数，用来校核 R，然后再给 codec-1 任务定回传上限。
3. **SIGTERM 的覆盖范围。** SIGTERM handler 只在 transport 期间生效。如果信号在读取产物阶段到达，远端 python 会直接退出、不写封套。此时子进程已经结束，后果只是丢失这一次的封套，证据仍保留在远端目录里。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family；会话不是 fresh。只读文件，复跑了两项测试，没有连接服务器，没有改动任何真实文件。
