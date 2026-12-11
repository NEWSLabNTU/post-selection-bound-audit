# CL298 nine-row acquisition acceptance plan

Tier 1. Reconcile the fixed C08 source with delivery manifest and prior dev33 records.

The checker paths are local to this directory. `originals_receipt.py` has SHA-256 `13276d538ee71b59d6ff157a6cac000ec0b38106e669832fb4b7bdffc267f72c`. `reconcile_originals.py` has SHA-256 `a197aacac22ac35b937354fa09725a207f7a651b3f73c5d2fd573264bcdc92ab`.

| Property | Sources and check | Passing case | Single-field failure |
|---|---|---|---|
| Bound one-shot and request scope | C06–C08 and C03 section 6. Match interpreter, exact host, cwd, timeout and executable SHA; require no previous send record. | One fresh invocation with all pins. | Existing invocation evidence prohibits send. |
| Complete row framing and absence | C08 frame, nine ordered paths and timestamps. | Valid frame or exact missing row with remaining rows intact. | Truncated terminator. |
| Stable source and content | C08 source and resolved identity, matching before/after, identical size and digest; compare historical size and mtime where #2403 recorded both. | All authorized originals match their rows and known metadata. | Change one digest, run path or inode. |
| Layout field | C08 field-only path and row schema; no body. | Nonnegative integer plus stable source identity and SHA. | Add data field to the layout row. |
| T1 scope | Prior part-2 master/receipt, original 28 checker outcomes, rehearsal item JSON and time. | Original names, producer notes, timer and rc reconcile. | Change one rehearsal item value or change the timer's package path. |
| T3-r2 scope | Pinned runner expectations and original case JSON and check text. | Each case's launch, seed and joint fields match the actual producer lines and expected named control. | Set altered-addendum joint wording to success. |
| Budget | Prior verified per-process peaks, T1 GNU time, fresh-process overhead and layout receipt. | Original inputs reproduce budget, with scale checked separately. | Change one original input or scale count. |

The same pinned C08 frame producer is exercised locally via an in-memory stand-in reader. The real read is spent on wrapper invocation. A missing row is a gap rather than a retry trigger. Store the invocation, foreground streams, wrapper receipt and separate local reconciliations.
