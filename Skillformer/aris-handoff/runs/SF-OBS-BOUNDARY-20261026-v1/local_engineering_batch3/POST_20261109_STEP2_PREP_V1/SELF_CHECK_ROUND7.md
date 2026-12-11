# Self-check before review round 7 (counterexample table)

> 中文摘要：针对第 6 轮的 2 个阻断项，先各自推广成一类问题，再逐条列出反例、预期结果和处理位置。
> - **warm_stop_v7**：每个阶段都必须确认组内进程已经退出，才进入下一阶段；发信号出错或等待超时，就立即停止，不再发出任何信号；只有在其他成员都确认退出后，才会对 timeout 兜底 KILL。
> - **上传扫描器**：恢复原来的严格规则，只豁免 `task-evidence-readback` 这一个完整词。
>
> 测试全部在服务器上运行：单元测试共 16 项（warm_stop 9 项、扫描器 3 项、估算工具 4 项），这批单元测试的清单固定的正是本次提交的版本；dummy 自测 35 项；另做了真实 D0 的只读核对。

Author: Claude Opus 5.5, 2026-11-09 evening. Every test listed ran on the laboratory server; none ran locally.

## Item 1: a stage must not advance past an unconfirmed exit

Generalised: after any KILL, nothing further may be signalled until every process KILLed so far has a confirmed exit (its pidfd reports it); any failure to confirm, or any signalling error, ends all signalling.

| Counterexample | Expected | Where handled / evidence |
|---|---|---|
| The shell's KILL returns an error | Halt at once (STOP_HALTED_SIGNAL_ERROR); nothing else is signalled; the group stays intact and can be stopped later | `stage_kill()` in `warm_stop_v7.py`; selftest `signal_error_halts`, `signal_error_signalled_nothing` (only the injected error recorded), `signal_error_group_intact`, `stop_after_signal_error` |
| The shell stays alive past the stage deadline | Halt at once (STOP_HALTED_EXIT_UNCONFIRMED, stage 0); no xargs/cat/rest KILL, no later round, no leader KILL | `wait_confirmed()` + `stage_kill()`; selftest `parent_alive_past_deadline_halts`, `halt_signalled_only_the_shell` (killed = the shell only), `halt_reported_stage_0`, `halt_group_gone_by_itself` |
| The rounds end with a bound member not confirmed exited | Halt (STOP_HALTED_EXIT_UNCONFIRMED, stage after_rounds); the leader is not signalled | `main()` after the round loop |
| The leader fallback | Reached only when every other bound member has a confirmed exit; its own KILL must succeed and its exit be confirmed, otherwise halt | `main()` leader section |
| The PPID exception in the re-check | Uses the same confirmed-exit test (`gone()`), so a parent that is not confirmed exited never excuses a changed PPID | `recheck()`; unit `test_same_instance_and_ppid_exception` |

How the two failures were produced: no ordinary process survives SIGKILL, and a real KILL error cannot be produced on demand. The regressions therefore use two fault-injection hooks, used only in selftests and empty in real stops. `test_fake_alive` makes `gone()` deny a confirmed exit. `test_kill_error` makes `kill()` return an error without sending. Unit test `test_wait_confirmed_and_fault_hooks` checks that `wait_confirmed()` waits the full deadline before returning the unconfirmed PID, and that the error hook sends nothing.

## Item 2: the upload credential scan must not be weakened

Generalised: the scan must refuse every key-shaped string, plain or embedded. Only the exact known false positive may pass, and the exemption must never change the bytes uploaded.

| Counterexample | Expected | Where handled / evidence |
|---|---|---|
| `prefixsk-proj-<key-shaped tail>` | Refused | `run_server_tests_v1.forbidden()` (original regex restored); unit `test_embedded_and_plain_keys_are_refused` |
| `xsk-ant-…`, `=sk-ant-…`, plain `sk-…`, a private-key header | Refused | same test |
| The exempt word followed by more key characters, or by `-` and more | Refused (the exemption needs no key character right after the word) | same test (built at run time so the test file itself is clean) |
| The exempt word followed by ` sk-…` | Refused | same test |
| `` `task-evidence-readback` ``, the word followed by `:` or a newline | Accepted | unit `test_known_false_positive_is_exempt` |
| The exemption altering what is packed | No: the scan works on a substituted copy; `add(name, raw)` packs the original bytes | unit `test_exemption_does_not_change_the_bytes_sent` |
| Review documents that quote the false-positive string itself (`CODEX_REVIEW_DISPATCH_V6.md`, `SELF_CHECK_ROUND6.md`) | The restored scan refused them, as it should; the test upload now takes only `.py` files from the step-2 preparation folder (its tests need nothing else), so no document is sent and none is exempted | `DIR_SUFFIXES` in `run_server_tests_v1.py` |

While fixing, the restored scan also refused two texts of the author's own: a comment in the runner and a test literal. Both quoted the exempt word with key characters appended. They were rewritten, which shows the strict scan working on new text.

## Evidence notes (round 6, non-blocking)

- The round-6 self-check overstated the FIFO case. It shows the ordinary path: a successful stop and an empty rescan. The alive-parent path is now covered by the fault-injection regression above.
- Version pinning: the unit-test manifest of `w7d2203` pins exactly the submitted `warm_stop_v7.py`, `run_server_tests_v1.py`, `test_warm_stop_v7.py` and `test_upload_scan_v1.py`. The selftest `t2203` and the real D0 check `chk7` ran that same `warm_stop_v7.py`, which has not changed since.
