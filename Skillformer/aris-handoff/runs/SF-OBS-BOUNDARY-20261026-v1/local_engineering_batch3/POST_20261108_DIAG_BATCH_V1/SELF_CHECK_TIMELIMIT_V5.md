# Self-check for the time-limit amendment v5

> 中文摘要：第 4 轮指出进度规则 (ii) 差了一步。v5 改为保守界限 N_s + 50 < H。§2 E 和自查表同步修改；v4 自查表里那一行错误的判断，本版已更正。

v5 is the entry in `aris-handoff/AMENDMENT_REQUEST.md` from line 1056 (file SHA `2608d408…f4d1`). v4 is archived as `TIMELIMIT_AMENDMENT_DRAFT_V4.md`.

## The defect class and the general rule

**Code fact.** Trainer v6 sets `completed_updates = step` before it calls `recorder.step()` (lines 619–622). The recorder drains its buffer when it reaches 50 rows (recorder v1, lines 94–100). At a hard cutoff, the completed updates that are not on disk are therefore at most 50: up to 49 buffered rows, plus at most one completed update whose row was never appended.

**General rule (v5 §2 (ii) and §2 E).** A validated, contiguous `steps.jsonl` that ends at N_s proves completed ≤ N_s + 50. "H provably unfinished" by the step log therefore needs N_s + 50 < H, that is N_s ≤ 19,100. Every other ending without H-reached evidence is unknown and goes to (四), unless independent authenticated evidence resolves it, such as a corroborated budget record with last < H. §2 E now gives the unwritten tail as at most 50 completed updates.

**Search for other places with the same off-by-one.**
- §2 B (update evidence) and N_c use only written evidence, so neither depends on the bound.
- (二) route 2 needs a missing step-0 row, which proves the loop never started; the bound does not apply there.
- §2 F (i) uses the trainer's own count.
- No other clause relies on the buffer size.

## Cases (corrects v4's table)

| Case | v5 outcome |
|---|---|
| Cutoff during the final V0 evaluation: the 19,200 row is on disk, no final point, no record | H reached: no retry; no completion receipt, so a definitive failure |
| **Cutoff after update 19,200 completed but before `recorder.step()`**: clean file ending at 19,150, no marker, no record | **unknown (N_s + 50 = 19,200, not < 19,200): (四), no retry.** v4's table wrongly called a clean 19,150 ending provably unfinished; this is corrected here. |
| Clean file ending at 19,150 plus a corroborated budget record, phase training, last 19,180 | provably unfinished by (i): eligible if the rest holds |
| Clean file ending at 19,100, no H evidence | (ii): completed ≤ 19,150 < 19,200, so provably unfinished; eligible if the rest holds |
| Clean file ending at 9,600 (lraw1001's committed point; its step log is not yet read back) | (ii) would hold (9,650 < 19,200) if the log is clean and contiguous; open until the readback |
| Partial last line, or `TRUNCATED.json` | unknown: (四) |
| Non-contiguous step rows (a gap) | not a validated contiguous log: unknown, (四) |

The cases from v4's self-check on record agreement (G), the decision branches and the wording are unchanged and still apply.
