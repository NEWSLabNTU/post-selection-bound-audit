# Review request: time-limit amendment v5 (round 5)

> 中文摘要：第 4 轮唯一的阻断（进度规则 (ii) 少算了一步）已在 v5 中修正。
> - 界限改为保守的 N_s + 50 < H（即 N_s ≤ 19,100）。
> - 文件干净地停在第 19,150 步时，判为"无法确定"，归入 (四)，不给额外尝试。
> - §2 E 的尾段改为"最多 50 步已完成但未写出"。
> - 自查表更正了 v4 中那一行错误的判断，并补上"放入缓冲之前就被截断"的用例。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-10, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** Read-only review. Do not connect to the server, run anything, or modify any file, the contract, the preregistration or any policy. The diagnostic batch still runs unchanged.

**Prior round.**
- Your round-4 reply: `POST_20261108_DIAG_BATCH_V1/CODEX_REVIEW_TIMELIMIT_ATTEMPT4/RESPONSE_TEXT.md` (`a5339d70…8d77`).
- v4, archived byte-exact: `TIMELIMIT_AMENDMENT_DRAFT_V4.md` (`a9c77981…d6b0`).
- The v1–v3 archives are unchanged.

**The draft.** `aris-handoff/AMENDMENT_REQUEST.md` (`2608d4087269c0aff3d3473ecaeee1b5605225fb3204e17590a1e2d1aea0f4d1`), entry "…一次性诊断例外（方案 2，v5）", from line 1056 to the end. Nothing before line 1056 changed. Compared with v4, only these lines differ:
- the title and status lines;
- §2 progress rule (ii);
- the "unknown" bullet;
- the tail bullet in §2 E.

**Self-check.** `POST_20261108_DIAG_BATCH_V1/SELF_CHECK_TIMELIMIT_V5.md` (`92d0ac39…e8c5`).

## The fix

- **The code fact.** Trainer v6 marks an update complete before `recorder.step()` (lines 619–622). The recorder drains its buffer only at 50 rows. So at a hard cutoff at most 50 completed updates can be unwritten: up to 49 buffered rows, plus one completed update whose row was never appended.
- **Rule (ii).** A validated, contiguous, cleanly ending `steps.jsonl` with no truncation marker proves "H provably unfinished" only when **N_s + 50 < 19,200**, that is N_s ≤ 19,100.
- **Unknown.** A clean ending at 19,150, or any other ending with N_s + 50 ≥ H and no H-reached evidence, is unknown and goes to (四). Independent authenticated evidence can still resolve it, for example a corroborated budget record in phase training with last < H (rule (i)).
- **§2 E.** It now says at most 50 completed updates may be unwritten.
- **Search for the same off-by-one elsewhere.** Update evidence (B), N_c and the pre-training route (二) use only written or never-started evidence, so the bound does not apply to them. Rule (i) uses the trainer's own count. No other clause depends on the buffer size.
- **Self-check.** It adds the cutoff-before-drain case (clean file at 19,150 gives unknown) next to the final-evaluation case (the 19,200 row is on disk, so H was reached). It also corrects v4's wrong row.

## Please review

1. Is the round-4 item closed? Does v5 introduce a new problem?
2. Anything else blocking.

End with `VERDICT: PASS` or `VERDICT: BLOCK`. For each blocking item, give the section, the reason and the fix.
