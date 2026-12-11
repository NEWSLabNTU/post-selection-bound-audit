# CL839 report: pre-send review CLEAN, Fable called once, end_turn

Written 2026-12-01 by the Claude Code executor session that delivered `REPORT_CL834_FABLE_r2.md`. Dispatch: `DISPATCH_CL839_FABLE_PRESEND_AND_CALL.md`, sha256 5eb179693c6c54a70624b1b9bb15b612292eb9fb326890a9e6076d88e62c0ccf.

**Outcome:** the pre-send review of packet r3 (7592a457…) is CLEAN (`PRESEND_REVIEW.md`). One call to `claude-fable-5-2`: end_turn after 143.3 s, 3,878 input and 12,489 output tokens (10,921 thinking). The answer is 4,573 characters, about 832 words. **I have not read the answer.** I did not open the coordinator's judgement or any CL834 answer or review file.

## Step 0

- The `CLAIMS_DISPATCH_CL839_FABLE_PRESEND_AND_CALL.txt` receipt ends `RESULT: PASS`, and its digest 5eb17969… equals my hash of the received dispatch. Its C02 is my own CL834 r2 report (99159d6d…), which matches what I delivered.
- The `CLAIMS_PACKET_CL839_CL417_SECOND_PAIR_DECISION_r3.txt` receipt ends `RESULT: PASS`, and its digest 7592a457… equals the packet on disk.
- **Contradiction found (not a stop; reported):** the dispatch says to read only files the packet's claims block lists, and also not to open CL834 review or answer files. The packet lists C12 = `cl834_cl417_pc_fail_consult\REVIEW_CL834_ANSWERS.md`. I followed the stricter rule and left C12 unopened and unhashed. The facts that rest on it are listed as unverified in `PRESEND_REVIEW.md` section 3: "M_Y about 38.5 h", and "two reviewer sessions" recomputed the result.

## Steps

1. **Review.** I wrote `records\check_packet_cl839.py` (sha256 7237c74d…82aa, the same after the run). It ran once with rc 0: 49 checks, 48 OK. The one DIFF is a deliberate gap probe for m2: the packet does not carry design line 200's "the band need not narrow". The verdict is CLEAN, with wording notes n1–n3 and minor gaps m1–m4. The main notes:
   - Option D has no downside line.
   - The packet omits that a second pair's band need not narrow.
   - No deadline or main-line card-days are given.
   - The time option A needs before T3 is known is not given.
   - The "replicate unavailable" branch is not mentioned.
2. **Send script.** `send_packet_cl839.py` (sha256 cf10936bce239313dce49e75a588fa4780d83a8249c96f1d48be054af97d98a6) is derived from my CL834 script `send_packet_cl834_r2.py` (ea7de267…). The changes are the packet digest, the output file names and the docstring; the diff is in `records\send_script_cl834_to_cl839_r2.diff`. My first sed pass wrongly substituted the docstring lines. I saved that diff as `records\send_script_cl834_to_cl839.diff`, fixed the docstring before any run, and saved the new diff.

   Behaviour is unchanged from the CL834 script:
   - The message is the packet bytes from the title up to the claims fence: 10,535 bytes, LF, no BOM. It is the only user message, with no system prompt.
   - max_tokens 64,000, streaming. Thinking and effort are omitted, so the API defaults apply. No fallbacks, max_retries 0.
   - The key is read from HKCU via winreg. Output files are created in create-only mode.
3. **Rehearsal** with a fake client (`records\rehearsal.stdout.txt`, outputs in `rehearsal\<case>\`): ok gave rc 0, refusal rc 4, max_tokens rc 4, an exception rc 3, and a rerun into the same folder raised FileExistsError. Each case made exactly one call. The script SHA was the same before and after.
4. **Send.** I ran it once (`records\send.stdout.txt`, empty stderr). `records\verify_cl839_outputs.py` (6f82b1a7…) passed 10 of 10 (`records\verify_cl839_outputs.stdout.txt`). The request equals the packet's opening bytes, the params content equals the request, and the saved answer equals the text blocks of the raw response. Every digest equals META.

## Files saved to fable\

| File | sha256 |
|---|---|
| `REQUEST_CL839.txt` | 099403319d68fb0110a5bae5f797e3c9441c21f95cd3a731b58551c5e175a7e6 |
| `REQUEST_CL839.params.json` | edc19fe905fadf9b3adbe59471bf9095aaa48b07bba09b25f380bebc1283c9fb |
| `RESPONSE_CL839.md` | 57e697e8da6395531d305fdb3a0da09100b28000ed01bc819caf03e47cccba06 |
| `RESPONSE_CL839.raw.json` | d24b856e30fccb0eeb59b873a03d1a1efe2ac4f856caef56fa3cec143ce0c6e7 |
| `META_CL839.json` | see `SHA256SUMS_CL839.txt` |

Message id `msg_011ChaSjtHUoVX8BzkC9nGMj`, started 13:21:28 +08:00.

## Premise files

| File | Kind | Supports |
|---|---|---|
| `PACKET_CL839_CL417_SECOND_PAIR_DECISION_r3.md` (7592a457…) | premise | The review and the request bytes |
| `EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md` (bbafc814…), lines 9, 22, 54, 111, 112, 171, 173, 176–200, 251 | premise | Design-fact checks and m2–m4 |
| `READOUT.json` (c6de4fbc…), `J_daily_tables.json` (36ed1562…), `CL826_OMIT_ONE_POINTS.csv` (8fa142d0…), `estimate.stdout.txt` (0ca1008c…) | premise | §3–§5 numbers and the jackknife |
| `cl645…\terminal.json` (93ff114e…) | premise | M_X elapsed time and steps |
| `REPORT_CL799_TRAIN_WINDOW_LEDGERS.md` (0e6f6b1f…) | premise | Ledger time and window count |
| `GATE_CL826_TRAIN_POSITIVE_CONTROL.md` (723206dc…), `DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md` (a542788e…) | premise | Audit and positive-control facts. Hashed this round; content read in the CL834 round. |
| `send_packet_cl834_r2.py` (ea7de267…, my own CL834 script) | tooling | Base of the send script |
| `DISPATCH_CHECK_DISCIPLINE_v4.md`, `scan_session.py` (9b46d340…) | tooling | Procedure and scan |
| C12 `REVIEW_CL834_ANSWERS.md` | not opened | Should exist per the claims receipt. Left unopened on the dispatch's instruction. |

No server reads and no SSH.

## Destructive-command scan

The shared `scan_session.py` was run from the dispatch marker. Raw output is in `records\scan_session_cl839.txt`, with the console copy in `records\scan_session_cl839.stdout.txt`. It covers 23 tool calls, with 0 malformed lines and 0 sidechain records, and flags 11 of them.

What it flagged:

- Write and Edit calls, all into `fable\`.
- Shell redirects into `fable\` and `fable\records\`.

Two flags are not real problems:

- Call 016 is the same Edit recorded twice (once without a timestamp).
- Call 017's `>]` is a grep pattern, not a redirect.

I deleted nothing. Not covered by the scan: this report and the SHA list, written after it.

## Notes

- The step 0 digests were hashed inline in PowerShell. The scripts re-check the packet digest.
- This dispatch was not listed in the scan's "read" list because I read it through PowerShell `Get-Content`. The same applies to the result files I peeked at in PowerShell before the check script ran. The scan does not capture shell reads.

## For the reviewer

`RESPONSE_CL839.md` is ready for your comparison with the coordinator's own judgement, whose 8-character digest prefix you will provide. The one allowed API call has been used.
