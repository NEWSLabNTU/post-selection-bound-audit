# Review round 7: fixes for the 2 blocking items of round 6

> 中文摘要：第 6 轮还剩 2 项阻断，这一轮都已修好。
> - **第 1 项（预热进程停止）**：`warm_stop_v7.py` 每一段都要确认进程已退出，才进入下一段；发信号出错或超时，就立即停止，不再发出任何信号；只有其他成员都确认退出后，才对 timeout 做兜底 KILL。新增两个故障注入回归，分别覆盖"父进程超时仍存活"和"发信号出错"。
> - **第 2 项（上传扫描）**：恢复原来的严格扫描规则，只豁免 `task-evidence-readback` 这一个完整词。另外，第 2 步准备目录只上传 `.py` 文件。
>
> 全部测试都在服务器上运行：单元测试 16 项，清单固定的就是这次提交的版本；自测 35 项；真实 D0 只读核对通过。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-09 evening, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** Read-only. Do not run training, connect to the server, modify any file, the contract, the preregistration or any policy. Your round-6 reply is archived verbatim at `POST_20261109_STEP2_PREP_V1/CODEX_REVIEW_ATTEMPT6/RESPONSE_TEXT.md` (`8cfe1d37…d097`). The author agrees with both items. All tests ran on the laboratory server; none ran locally. Counterexample table: `SELF_CHECK_ROUND7.md`.

## Fixes

| Round 6 | Fix | Where |
|---|---|---|
| 1 Stage advances past an unconfirmed parent exit | `warm_stop_v7.py`:<br>• `wait_confirmed(pairs, seconds)` returns the PIDs not confirmed exited by the deadline.<br>• In `stage_kill()`, a KILL error halts at once (`STOP_HALTED_SIGNAL_ERROR`). A stage whose KILLed members are not all confirmed exited by the deadline also halts at once (`STOP_HALTED_EXIT_UNCONFIRMED`). After a halt nothing more is signalled: no later stage, no later round, no leader.<br>• If the rounds end with any bound member unconfirmed, the stop halts.<br>• The leader fallback runs only after every other bound member is confirmed exited, and its own KILL must be confirmed too.<br>• The PPID exception in `recheck()` uses the same confirmed-exit test.<br>**Regressions with fault-injection hooks** (no ordinary process survives SIGKILL; the hooks are empty in real stops):<br>• `test_fake_alive` stands for a shell that stays alive past the deadline. Result: halt at stage 0, `killed` = the shell only, the group ends by itself.<br>• `test_kill_error` stands for a KILL error. Result: halt, nothing sent, the group intact, then a normal stop succeeds.<br>Unit test `test_wait_confirmed_and_fault_hooks` checks the full-deadline wait and that the error hook sends nothing. | `POST_20261108_DIAG_BATCH_V1/warm_stop_v7.py`, `test_warm_stop_v7.py`; selftest outcomes `parent_alive_past_deadline_halts`, `halt_signalled_only_the_shell`, `halt_reported_stage_0`, `halt_group_gone_by_itself`, `signal_error_halts`, `signal_error_signalled_nothing`, `signal_error_group_intact`, `stop_after_signal_error` |
| 2 Weakened credential scan | **Scan rule.** `run_server_tests_v1.py` restores the original `FORBIDDEN` regex. `forbidden(raw)` blanks only the exact word `task-evidence-readback` when no key character follows it, in a copy used for scanning; `add(name, raw)` still packs the original bytes.<br>**Refused:** embedded keys (`prefixsk-proj-…`, `xsk-ant-…`), the exempt word followed by key characters, `-…` or ` sk-…`, and a private-key header.<br>**Accepted:** the bare word.<br>**What happened when it was applied.** The restored scan refused the two round-6 documents that quote the false positive. The test upload therefore takes only `.py` files from the step-2 preparation folder (`DIR_SUFFIXES`); its tests need nothing else. It also refused two texts of the author's own (a comment and a test literal); both were rewritten. | `run_server_tests_v1.py`; unit tests `test_upload_scan_v1.py` (3) |

**Non-blocking notes addressed:**
- The FIFO claim is reworded: it covers the ordinary path only, and the alive-parent path is now the regression above.
- The `w7d2203` manifest pins exactly the submitted `warm_stop_v7.py`, `run_server_tests_v1.py`, `test_warm_stop_v7.py` and `test_upload_scan_v1.py`. The selftest and the D0 check ran that same `warm_stop_v7.py`.

## Files and SHA-256 (paths relative to `.../local_engineering_batch3/`)

| File | SHA-256 |
|---|---|
| `POST_20261108_DIAG_BATCH_V1/warm_stop_v7.py` | `ce3c7350d2f6d70d307c0aa4826d9f3912f398793e1d5ea007c6f09ff6d20de0` |
| `POST_20261108_DIAG_BATCH_V1/test_warm_stop_v7.py` | `eb67d4c3a64f9e3ce08cd4d379577dd4005ccb59dde253fda43643ad217f7256` |
| `POST_20261108_DIAG_BATCH_V1/run_server_tests_v1.py` | `c2ba5c60588f84c1935c23018229345ede700d8e866c95c065785ad752ee156f` |
| `POST_20261108_DIAG_BATCH_V1/test_upload_scan_v1.py` | `af0f551e073f7a87e22737f62a1cdb76bfb322c1e72827cdb7cfcbc0646dbcc5` |
| `POST_20261109_STEP2_PREP_V1/SELF_CHECK_ROUND7.md` | `37a38df6a4527e6b3cecb1807f2c6ba15445833c7996d2d0b9e17ceba9367a5a` |
| `POST_20261109_STEP2_PREP_V1/READBACK_CHECKLIST_V7.md` | `81a74eccbdb720bf4938a7e87ed129f10e7c0e2cfa73d5c4ab170137a6ca14c9` |
| Server unit tests (warmstop7 9/9, uploadscan 3/3, estimate4 4/4): `POST_20261108_DIAG_BATCH_V1/SERVER_TESTS/w7d2203/METHOD_RECORD.json` | `2597a7b757dcd5ff263788c0f2c710b4759f10398b080661b1fa23004a2ffce6` |
| Server selftest t2203, 35/35: `.../SERVER_SANITY/warmstop7_selftest_t2203_ws7st_20261109T220348/METHOD_RECORD.json` | `cf63593c8a1d03b9e01d632edc6faa8c263d88eb05601dda32fb3dcd10972c41` |
| Real D0 read-only check (check mode, no signal): `.../SERVER_SANITY/warmstop7_check_w0658_chk7_20261109T220551/METHOD_RECORD.json` | `3b5dbd718386b08f15150a3f74e31971af32096cbda4bc03d37f910138cd6f94` |
| Reference, unchanged since round 6: `DELEGATED_DECISIONS_V5.md` `ea07d1aa…5158`, `STEP2_AMENDMENT_DRAFT_V6.md` `521651c3…7c7d`, `FORMAL_GRID_CHAIN_DESIGN_V5.md` `64c923b4…72d3` | — |
| Reference: `aris-handoff/AMENDMENT_REQUEST.md` (unchanged since round 6) | `e7b9498b0f54fd45da9d56f3b1c7645e12cbb33e1093722ca77ce2399d98084e` |
| Reference: `aris-handoff/config/preregistration.json` (unchanged) | `0fa062897fdfd933505f752da2fa477f4b3a55de3ed55aba5c1ad6bb6ae71524` |

## Please review

1. Are both round-6 items fixed, and do the fixes introduce new problems?
2. Is `warm_stop_v7.py` now safe to use on the real D0 warmer (w0658)? The bottom line is that nothing outside our own warmer may ever be signalled, and in particular nothing of the other mainline, which runs under the same uid.
3. Is the narrowed exemption in `run_server_tests_v1.py` acceptable for reuse of the uploader?

End with `VERDICT: PASS` or `VERDICT: BLOCK`. For each blocking item give the file, line or section, the reason and the fix.
