# CL834 dispatch A r2 — report: pre-send review CLEAN, Fable called once, end_turn

Written 2026-12-01 by the Claude Code executor session. Dispatch: `DISPATCH_CL834_FABLE_PRESEND_AND_CALL_r2.md`, sha256 9011da1ea16202b4c6cdf0f7eef89e91fce6b7c0dbffb30ed3065e74ea9a12ba.
This report sits beside the r1 report `REPORT_CL834_PRESEND.md` (2aa9b0ef…), which is kept unchanged. It does not replace it, because r1 covers the r1 packet.

**Outcome:**

- The pre-send review of packet r2 (56e18428…) is CLEAN (`PRESEND_REVIEW_r2.md`).
- One API call to `claude-fable-5-2`. It finished with `stop_reason` end_turn after 270.0 s: 4,325 input tokens and 24,938 output tokens, of which 21,643 were thinking tokens.
- The answer is 8,960 characters, about 1,594 whitespace-separated words.
- **I have not read the answer.** It goes to the reviewer unread, as in earlier rounds.

## Step 0

- The `CLAIMS_DISPATCH_CL834_FABLE_PRESEND_AND_CALL_r2.txt` receipt ends `RESULT: PASS`. Its recorded digest 9011da1e… equals my Get-FileHash of the received dispatch.
- The `CLAIMS_PACKET_CL834_CL417_PC_FAIL_r2.txt` receipt ends `RESULT: PASS`. Its digest 56e18428… equals the file on disk; I checked it inline, and the check script and send script check it again.
- The dispatch's reasons (r1 review G1/G2 fixed, G3–G6 added, leans handled) match what I found in the r2 review, section 1. Nothing contradicts them.

## Steps

1. **Review.** Script `records\check_packet_cl834_r2.py` (sha256 ad4fcc3b6b0eacb5941ee8e94b0235a3884118bc471edce3b8c84432b2fc8f88, same before and after) ran once with rc 0: 34 checks, 34 OK. Output is in `records\check_packet_cl834_r2.stdout.txt`. Verdict CLEAN, with wording notes n1–n3 and minor notes m1–m2 (see `PRESEND_REVIEW_r2.md`).
2. **Send script.** `send_packet_cl834_r2.py` (sha256 ea7de267843baade285a569784a19daaef4cd9794c98bec8dfc863f9e54d7df3, same before the rehearsal, after it, and at the send).
   - The message is the packet bytes from the title line up to, but not including, the line starting with the claims fence. That is 11,126 bytes, LF, no BOM, ending in the blank line before the fence.
   - It is sent as the only user message, with no system prompt and no preamble.
   - Parameters: max_tokens 64,000, streaming. Thinking and effort are omitted, so the API defaults apply (adaptive thinking, effort high). No `fallbacks`, because a fallback model's answer would not be Fable's. max_retries 0.
   - The key is read from HKCU via winreg and is not written to any file.
   - Output files are opened in create-only mode.
3. **Rehearsal.** The rehearsal used a fake client (`records\rehearsal_r2.stdout.txt`, outputs in `rehearsal_r2\<case>\`):
   - ok gave rc 0;
   - refusal gave rc 4 (INCOMPLETE);
   - max_tokens gave rc 4;
   - an exception gave rc 3 (ERROR, META only);
   - a rerun into an existing folder raised FileExistsError before any call.

   Each case made exactly one call, with keys max_tokens, messages and model.
4. **Send.** I ran it once (`records\send_r2.stdout.txt`, empty stderr). The real SDK path (`anthropic` 0.125.0 `messages.stream` / `get_final_message`) was not covered by the rehearsal and ran without error.

## Files saved to fable\

| File | sha256 |
|---|---|
| `REQUEST_r2.txt` (exact user message bytes) | 365ea5b438fe200c2af6c126da33cb4fa750c5dddcab95f66a09208a20a47e5e |
| `REQUEST_r2.params.json` | 2270b4e6fd074b22421c281a77b48b0966edf1951bdfee185be1d5e1f59deb71 |
| `RESPONSE_r2.md` (answer text, text blocks concatenated) | 4bcd5bedbb8cb260e206b9d7a5696b6cf4c9202332cf268107a6d16d294bdbea |
| `RESPONSE_r2.raw.json` (full message, thinking blocks with signature only) | 42f4690009d64eadb3dd8f116844787d9dc103cd1ac8706fb4e117bcc264d3c1 |
| `META_r2.json` | see `SHA256SUMS_CL834_FABLE_r2.txt` |

Message id `msg_011ChaNkCBHkSjaCSiixLDBA`, model `claude-fable-5-2`, started 12:29:05 +08:00. The digests are also recomputed by `records\verify_r2_outputs.py`, with output in `records\verify_r2_outputs.stdout.txt`.

## Premise files

| File | Kind | Supports |
|---|---|---|
| `PACKET_CL834_CL417_PC_FAIL_r2.md` (56e18428…) | premise | The review and the request bytes. If it differs, the review and the call are void. |
| `EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md` (bbafc814…), lines 17, 98–99, 107, 111–112, 135, 159, 188 | premise | Review checks for §1, §6 and G5 |
| `DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md` (a542788e…), lines 20, 26, 28 | premise | G1, G2, G4 status |
| `recompute.stdout.txt` (d6e80690…), `estimate.stdout.txt`, `CL826_OMIT_ONE_POINTS.csv` (8fa142d0…) | premise | Number checks |
| `check_membership_241.py` lines 14, 17; `REPORT_CL799_TRAIN_WINDOW_LEDGERS.md` lines 9, 15, 23 | premise | Sample counts, steps, action total, elapsed time |
| `PRESEND_REVIEW.md` (06db5e41…, the r1 review) | context | Packet C16 and the status table |
| `DISPATCH_CHECK_DISCIPLINE_v4.md`, `cl637_reviewer_tools_v4\scan_session.py` (9b46d340…), the claude-api skill (Python streaming doc) | tooling | Procedure, scan, SDK call shape |

No file that should exist was missing. No server reads and no SSH.

## Destructive-command scan

Shared `scan_session.py` run from marker `DISPATCH_CL834_FABLE_PRESEND_AND_CALL_r2.md`. Raw output is in `records\scan_session_cl834_r2.txt`; console copy in `records\scan_session_cl834_r2.stdout.txt`. The scan covered 19 tool calls with 0 malformed lines and 0 sidechain records. Flags:

- 5 Write calls into `fable\` (`check_packet_cl834_r2.py`, `PRESEND_REVIEW_r2.md`, `send_packet_cl834_r2.py`, this report, `verify_r2_outputs.py`).
- Shell redirects (`>`) into `fable\records\` in calls 007, 012, 013 and 019.
- Call 019 also flags `del` and `rm`. These are false positives: they come from the literal grep pattern `"rm |del |remove|unlink"` I used in that same command to search the scan output. That command only reads the scan file, plus redirects into `records\`.

The scripts also made create-only writes into `fable\` and `fable\rehearsal_r2\`. I deleted nothing. Not covered by the scan: this edit, the SHA list written after it, and other sessions (no subagents were used).

## Slips and notes

- Three digests in step 0 were checked inline in PowerShell (the dispatch hash, the packet hash, and showing the receipts), not with a saved script. The packet digest is re-checked by both scripts.
- Effort was not set. The dispatch names no parameters, so the API default (high) applied, as in rounds 23–35. max_tokens 64k follows the standing note that 32k has run out before.
- The skill guidance says to add `fallbacks` by default. I deliberately left it out, as explained in step 2.

## For the reviewer

`RESPONSE_r2.md` is ready to read and compare side by side with the Codex answer (dispatch B). The one allowed API call has been used.
