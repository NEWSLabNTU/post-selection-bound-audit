# Early stop of qraw1002 k=1 and the v5.5 void (2026-11-12)

中文摘要：
- **用户决定（原话）：** "同意，提前停掉"。
- **工具：** stop_rerun_child_v1，只对训练子进程组长 3901933 发一次 SIGKILL。发之前用 pidfd 绑定，逐项核对身份；其余清理全部交给阶段代码。
- **241 自测：** SELFTEST_PASS，覆盖 6 种拒绝、1 次真实停止，无残留。
- **自测前两轮出过问题：**
  - 第 1 轮：脚本太早去找假工作进程，出错退出，假进程在 241 上留了约 5 分钟，SSH 也因此超时。核对整个会话只有这 4 个假进程后，按进程组清理干净；之后加了 /dev/null 重定向和 finally 清理。
  - 第 2 轮：241 的 Python 没有 os.pidfd_open，改为照搬 warm_stop_v7 的系统调用后备。
- **作废代码：** common 新增 voided()，check_reservation 的两处改为排除作废的预约；amended_state 对作废的尝试仍做完整复核。

## Sequence
1. Probe (CLEAR, shows 3901933's run-one line) -> `stop_rerun_child_v1.py check <probe>` -> IDENTITY_VERIFIED, starttime recorded.
2. New probe -> `stop_rerun_child_v1.py stop <probe> <check record dir>`:
   - one SIGKILL to 3901933 via pidfd after the identity re-check;
   - KILLED_EXITED within 30 s;
   - batch_state.json status of qraw1002 leaves RUNNING; expected CHILD_FAILED, because exit -9 is not 3/5.
3. The stage's own end_groups ends the child group: SIGTERM, then SIGKILL to pgid 3901933, i.e. the resource tracker 3901996 and the trainer 3901997. The stage writes batch_result and exits; the supervisor and watchdog close as designed.
4. Hourly monitor (read-only) until state.json is terminal; then readback1 of LIVE3 (a4_dr_qraw1002_r1) with its batch_call probe/clock slots and the executor, under the current (v1) chain.
5. After amended_state (v2 code) shows the voided attempt re-verified and NEXT_ATTEMPT(qraw1002, 2): back up RERUN_V1_241, deploy derive v2 (byte-equal to the reviewed staging), rerun site241/classify_241/siteiso_241 and the logic check, build BATCH_LIVE4 (60 h window, evo, items starting with qraw1002 k=2), review, user approval reply.

## Risks I see
- The trainer 3901997 is in D state; SIGKILL is delivered when its I/O returns. end_groups waits for the leaders only, so a briefly lingering member could be seen by the watchdog census; that path is designed (the watchdog proof records it).
- classify on a CHILD_FAILED attempt with no failure log may return report_user flags. The void path accepts any class and flags; it requires only that the classifier re-verifies without an exception and that its outcome equals the terminal registration. If the classifier raises, amended_state returns REPORT_USER and I report to the user; nothing is launched.
