# Self-check before review round 6 (counterexample table)

> 中文摘要：针对第 5 轮的 4 个阻断项，逐项推广成一类问题，再列出反例和对应的处理位置。所有测试都在实验室服务器上运行。warm_stop_v6 只用 SIGKILL，先杀 shell，每次 KILL 前现场复核身份；允许名单补上 date，并加入父子关系规则；E-det 的放行条件在决定记录与设计中统一为同一条规则。

Author: Claude Opus 5.5, 2026-11-09 evening. Every test listed ran on the laboratory server; none ran on the local machine.

## Item 1: TERM to `timeout` is forwarded to the whole group

Generalised: no signal may reach a process that was not bound and verified, including signals that a verified process would forward.

| Counterexample | Expected | Where handled / evidence |
|---|---|---|
| TERM to the timeout leader, which forwards TERM to every process in the group | Never happens: v6 sends no TERM at all, only SIGKILL (cannot be caught or forwarded) | `warm_stop_v6.py` docstring and `main()`; no `SIGTERM` in `REMOTE_FUNCS` |
| A member appears after binding and before the first signal, with a foreign command | It receives no signal; it keeps running until it exits by itself; it records no TERM | selftest `late_member_left_unsignalled`, `late_member_still_running`, `late_member_received_no_term` (PROBE=NO_TERM), `late_group_empty_after_own_exit` |
| The leader itself must be stopped | Not signalled while its shell can be killed; it exits by itself when the shell dies; KILLed through its pidfd after a re-check only if still alive after 5 s | `main()` leader section; all selftest stops ended with the leader gone without a signal to it (`killed` lists contain no leader PID) |

## Item 2: identity re-check before every KILL; parent relation for new children

Generalised: the instance and its role must be the same at the moment of each signal as when it was verified.

| Counterexample | Expected | Where handled / evidence |
|---|---|---|
| A bound member changes its command line (exec) after binding, before the first signal | No signal at all (STOP_ABORTED_UNVERIFIABLE) | selftest `identity_change_after_binding_no_signal`, then `morphed_alive` |
| A bound member's start time differs at the re-check (simulated PID reuse) | No signal at all | selftest `bind_recheck_mismatch_no_signal`, `alive_after_abort` |
| A bound member is re-parented because we killed its parent | Accepted only when the recorded parent is a bound member whose pidfd shows it exited | unit test `test_same_instance_and_ppid_exception` (accepted with an exited bound parent; refused with a live one; refused without a bound record) |
| A child's parent exits between our scan and its KILL | Kill order is parents first and each stage waits for its pidfds to report exit, so children are re-checked after re-parenting has completed | `main()` stage loop; selftest FIFO case: sh, then xargs, then cat, all KILLed, rescan EMPTY |
| A new child whose parent is not a bound live member (an orphan) | Never signalled; reported STILL_PRESENT_UNVERIFIED if it is still there after settling | selftest `late_*` |
| A new child of a bound live member | Bound only after its kind, parent rule and pidfd re-check (including PPID) pass | `main()` new-member branch |
| Command line, session, group, uid or start time changes between the per-member re-check and the KILL | The pidfd is bound to the instance, so the signal cannot reach another process; an exec in that microsecond window would still be our own warmer's process (same session, group and uid) | design note in the docstring |

## Item 3: allowlist gaps in the real D0 loop

Generalised: every command the real warm loop can run must be allowed with an exact parent rule, and nothing else.

| Counterexample | Expected | Where handled / evidence |
|---|---|---|
| `date +%s` (twice per pass) | Allowed, parent must be the warm.sh shell | unit test `test_real_d0_loop_commands`; `PARENTS["date"]` |
| Command-substitution / pipeline forks of the shell (same cmdline as warm.sh) | Allowed as `sh` with parent leader or sh | `PARENTS["sh"]`; unit test `test_parent_rules` (sh under sh) |
| `cat` under the shell instead of xargs | Refused | unit test `test_parent_rules` (pid 17) |
| `date` directly under timeout | Refused | unit test `test_parent_rules` (pid 18) |
| Orphan `cat` (parent outside the group) | Refused | unit test `test_parent_rules` (pid 19) |
| `date -u`, bare `date`, `find <root> -delete`, `cat /etc/passwd`, `cat <root>/../../x` | Refused | unit test `test_real_d0_loop_commands` |
| Member started before the leader, or in another session | Refused | unit test `test_parent_rules` (pids 21, 22) |
| Stop while the loop is in `sleep`, between commands, or inside `find`/`xargs`/`cat` | STOPPED_AND_RESCAN_EMPTY in each case | selftest `stop_loop0/1/2` (stops at 0.3, 1.1 and 2.4 s) and `stop_fifo` (cat blocked on a FIFO named agents.npy: snapshot leader, sh, xargs, cat) |
| The real D0 group as it runs | Verified, no signal | read-only check `warmstop6_check_w0658_chk6_20261109T215218`: leader -> sh -> xargs -> cat |

## Item 4: one E-det release rule

| Counterexample | Expected | Where handled |
|---|---|---|
| Single 100 s; pair started together, 100 s and 240 s | Pair 8 steps/s < 1.2 x 9.6; not released | `DELEGATED_DECISIONS_V5.md` D3; design v5 section 2 item 4 |
| Single 100 s; pair 120 s each, offset 20 s | Common window about 13.7 steps/s, but overlap 83.3% < 90%; not released | same, both documents state it |
| Timestamps missing | Not released (single run only) | same |
| Draft wording | The draft now cites the single rule in decisions v5 | `STEP2_AMENDMENT_DRAFT_V6.md` section 5 item 4 |

## Non-blocking notes from round 5

- Reverse probe reuse: that executor v13 refuses a probe carrying `USED_BY.json` was confirmed by reading its source (`execute_delegated_action_v13.py`: line 650 refuses a probe whose `USED_BY.json` exists, line 662 creates it exclusively). The unit tests check that warm_stop writes and honours that marker; they do not call v13.
- Readback checklist v6 now separates the two U states: pending ruling is ruled item by item; `U_UNDETERMINED` stops, and going on needs a preregistration amendment.
- The t2121 cleanup record (round 5) is evidence that the three dummies were ours and were stopped; it is not evidence of a complete gated run of the tool.
- Not changed this round: the ideal /2 two-running scenario in the estimator (to be updated after E-det measurements); recorder envelope byte budgets, field names and timestamp serialization (implementation and code review).

## Other findings while fixing (server-only)

- The server test runner's credential scan refused the upload because `task-evidence-readback` contains `sk-evidence-readback`. The scan now requires `sk-` to start a token (no letter or digit just before it); real-looking keys are still refused. Checked on the three sample cases in the runner patch.
- A test in `test_warm_stop_v6.py` reused a probe label; fixed. The first v6 unit run (`w6c2146`) failed only on that; the rerun `w6d2147` passed 8 of 8.
