# Review round 6: fixes for the 4 blocking items of round 5

> 中文摘要：第 6 轮复审（沿用同一会话）。第 5 轮的 4 项：
> - 前 3 项（timeout 转发 TERM、KILL 前复核、允许名单漏 date）由 `warm_stop_v6.py` 解决：只用 SIGKILL，先杀 shell 并分段等待，每次 KILL 前现场复核身份，允许名单加入父子关系规则。
> - 第 4 项（E-det 放行条件不一致）由决定记录 v5 统一。
>
> 测试全部在服务器上运行：单元测试 8 项，自测 27 项，另做了真实 D0 的只读核对。从本轮起，复审材料改用英文。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-09 evening, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** Read-only. Do not run training, connect to the server, modify any file, the contract, the preregistration or any policy. Your round-5 reply is archived verbatim at `POST_20261109_STEP2_PREP_V1/CODEX_REVIEW_ATTEMPT5/RESPONSE_TEXT.md` (`f8fd8350…6cde`). The author checked all 4 items and agrees with each. Every fix is a new versioned file; older versions are kept. All tests listed ran on the laboratory server; none ran locally. From this round on, review material is in English (user's decision).

## Fixes

| Round 5 | Fix | Where |
|---|---|---|
| 1 TERM to `timeout` is forwarded to the group | `warm_stop_v6.py` sends **no TERM at all**, only SIGKILL, which no process can catch or forward. The timeout leader gets no signal while its shell can be killed: it exits by itself when its child shell dies; only if it is still alive 5 s later is it KILLed through its pidfd after its own re-check. **Server regression:** a member with a foreign command appears after binding and before the first signal (`test_touch`/`test_pause` hook). It received no signal, kept running until it exited by itself, and did not record a TERM (`PROBE=NO_TERM`). Its trap would have recorded a forwarded TERM. | `POST_20261108_DIAG_BATCH_V1/warm_stop_v6.py`; selftest steps `late*`, `got_term_check` |
| 2 Identity re-check before every KILL; parent relation of new children | **Kill order and waits.** Parents first, stage by stage: shells, then xargs, then the rest. Each stage waits until its pidfds report exit, so children are re-checked only after re-parenting has completed.<br>**Re-check before each KILL.** Start time, group, session, uid, cmdline and PPID are read fresh before each KILL. The PPID may differ only when the recorded parent is a bound member whose pidfd has exited. All members are also re-checked after binding, before the first signal; any difference means no signal at all.<br>**New children.** Bound only if kind, parent rule, live bound parent (re-checked) and pidfd re-check (PPID included) all pass. Orphans are never signalled.<br>**Server tests.** Identity change after binding gives no signal. The PPID exception is accepted with an exited bound parent and refused with a live parent or without a bound record. Orphan left unsignalled. | same file; unit `test_same_instance_and_ppid_exception`; selftest `identity_change_after_binding_no_signal`, `bind_recheck_mismatch_no_signal` |
| 3 Allowlist gap (`date +%s`) and parent rules | **Allowed kinds with parent rules (whole chain up to the leader):**<br>• sh (leader or sh)<br>• `date +%s` (sh)<br>• `sleep N` (sh)<br>• `find <root> <loop tokens>` (sh)<br>• `xargs -0 cat` (sh)<br>• `cat <files under root>` (xargs)<br>**Stops during loop transitions.** Three stops of a dummy with the real loop shape, at different moments. One FIFO case named `agents.npy` makes `cat` block inside `find \| xargs cat`: snapshot leader, sh, xargs, cat; KILLed in the order sh, xargs, cat; rescan EMPTY.<br>**Real D0 read-only check.** At 21:52 the real group was leader → sh → xargs → cat, all verified, no signal. | same file; unit `test_real_d0_loop_commands`, `test_parent_rules`; selftest `stop_loop0-2`, `fifo_snapshot_has_xargs_and_cat`, `stop_fifo`; check record |
| 4 One E-det release rule | `DELEGATED_DECISIONS_V5.md` D3 now holds the single rule, identical to design v5 section 2 item 4:<br>• common wall-clock window;<br>• overlap ≥ 90% of each run's training time;<br>• bitwise equality;<br>• pair ≥ 1.2 × single.<br>Missing timestamps or unprovable overlap mean single only. Your 120 s / 20 s-offset example (overlap 83.3%) is written in. The step-2 draft v6 cites this rule. | `DELEGATED_DECISIONS_V5.md`; `STEP2_AMENDMENT_DRAFT_V6.md` |

**Non-blocking items addressed:**
- The self-check now states that the reverse probe reuse (executor refusing a probe that warm_stop used) was confirmed by reading v13: line 650 refuses, line 662 creates. The unit tests do not call v13.
- Readback checklist v6 separates the two U states: pending ruling is ruled item by item; `U_UNDETERMINED` stops and needs a preregistration amendment.
- The t2121 cleanup is described only as evidence of stopping our own dummies, not as a gated run of the tool.

**Other findings while fixing, both on the server:**
- The test runner's credential scan refused the upload because `task-evidence-readback` contains `sk-evidence-readback`. The regex now requires `sk-` to start a token; real-looking keys are still refused.
- One test reused a probe label (run `w6c2146`, 7/8). After the fix, `w6d2147` passed 8/8.

## Files and SHA-256 (paths relative to `.../local_engineering_batch3/`)

| File | SHA-256 |
|---|---|
| `POST_20261108_DIAG_BATCH_V1/warm_stop_v6.py` | `48b2ee3248504fff8b105f4b444fe33a37a0218f0e748fa696367332dbd96a30` |
| `POST_20261108_DIAG_BATCH_V1/test_warm_stop_v6.py` | `95a81d395c0ccaf89e66ab5b44495bc320717fac957fc1c0f9e661e0b5a4d209` |
| `POST_20261108_DIAG_BATCH_V1/run_server_tests_v1.py` (scanner regex fix) | `75c198cdf616d70bd25b08f188cf5b5533f857ced99edb403d1891778b9c30db` |
| `POST_20261109_STEP2_PREP_V1/DELEGATED_DECISIONS_V5.md` | `ea07d1aa150bae410d638f960ada0e5730b71daa112f6fc97032d743f6525158` |
| `POST_20261109_STEP2_PREP_V1/STEP2_AMENDMENT_DRAFT_V6.md` | `521651c3c9feccad54748327c3ccf338172bc4254b8d7a1e682c476c777dfc7d` |
| `POST_20261109_STEP2_PREP_V1/READBACK_CHECKLIST_V6.md` | `c32653f6762ace3b312e7c55dc326a40d9af515cc8209ce58cb89e47a53cc993` |
| `POST_20261109_STEP2_PREP_V1/SELF_CHECK_ROUND6.md` | `901846780007b24d643e012cca1d153b38ecfa9da74817417d920cdda4e25a91` |
| `POST_20261109_STEP2_PREP_V1/FORMAL_GRID_CHAIN_DESIGN_V5.md` (unchanged since round 5) | `64c923b42f43c12e5c05c994706c764fbe948734471612c8a211a685735672d3` |
| Server unit tests, first run, 7/8 (test label bug): `.../SERVER_TESTS/w6c2146/METHOD_RECORD.json` | `f4748e59d951579d27437749b4c5cb80818d00bb4b393bcdfc55297e0245b21a` |
| Server unit tests, 8/8: `.../SERVER_TESTS/w6d2147/METHOD_RECORD.json` | `f9c3fc8c0dc321428c3c4d8c8d17f2458c88c6f7e5b0b8e602fe78b2599b7174` |
| Server selftest t2147, 24/24 (before the FIFO case was added): `.../SERVER_SANITY/warmstop6_selftest_t2147_ws6st_20261109T214751/METHOD_RECORD.json` | `c4ef53a67b52cf9ec4a7d0d86a1ad16c9817133a70e20ee898f632b7147e10c8` |
| Server selftest t2150, 27/27 (with the FIFO case): `.../SERVER_SANITY/warmstop6_selftest_t2150_ws6st_20261109T215026/METHOD_RECORD.json` | `be2e6978d3c02771e062eb2bb019a4295d19d20c7cc6779964f6162204387eeb` |
| Real D0 read-only check (check mode, no signal): `.../SERVER_SANITY/warmstop6_check_w0658_chk6_20261109T215218/METHOD_RECORD.json` | `479b33dcaf7f72d20a387c35dccc425ebcb692f2bda940a82447bc95227fd544` |
| Reference: `aris-handoff/AMENDMENT_REQUEST.md` (pointer to decisions v5 added) | `e7b9498b0f54fd45da9d56f3b1c7645e12cbb33e1093722ca77ce2399d98084e` |
| Reference: `aris-handoff/config/preregistration.json` (unchanged) | `0fa062897fdfd933505f752da2fa477f4b3a55de3ed55aba5c1ad6bb6ae71524` |

## Please review

1. Are the 4 round-5 items fixed, and do the fixes introduce new problems?
2. Is `warm_stop_v6.py` now safe to use on the real D0 warmer (w0658)? Bottom line: never signal anything outside our own warmer, in particular nothing of the other mainline, which runs under the same uid.
3. Does `SELF_CHECK_ROUND6.md` miss a counterexample or cite the wrong evidence?
4. Anything left that would make the design fail once implemented? Please mark implementation-only details as non-blocking for code review.

End with `VERDICT: PASS` or `VERDICT: BLOCK`. For each blocking item give the file, line or section, the reason and the fix.
