# CL851 r4 report: pre-send review CLEAN, Fable called once (128k cap), end_turn

Written 2026-12-01 by the Claude Code executor session. Dispatch: `DISPATCH_CL851_FABLE_PRESEND_AND_CALL_r2.md`, sha256 c2c9c784f1e740f80ad29e9d4b5a38d32fdb17a5d3fc8c87f6feb4b0948f62a4. All files are in `fable\r4\`; the earlier round's `fable\` files are unchanged.

**Outcome:**

- Pre-send review of packet r4 (d39614e6…) with appendix A r2 (dbb89643…): CLEAN, and my earlier gaps G1–G7 are all addressed (`PRESEND_REVIEW.md`).
- One call to `claude-fable-5-2`: end_turn after 504.6 s.
- Usage: 64,985 input tokens and 44,556 output tokens, of which 39,491 were thinking.
- The answer is 6,044 characters (548 whitespace-separated words; it is probably mostly Chinese).
- **I have not read the answer.** I did not look for the reviewer's sealed judgement.

## Deviation to note: max_tokens 128,000, not 64,000

The request is 167,638 bytes, about 65k input tokens, four times the largest earlier round. My standing note says 64k was already tight for inputs of about 16k tokens, and running out of tokens would have spent the one allowed call on no answer. The dispatch names no parameters, so I raised the cap to 128,000, Fable's maximum with streaming.

To respect the draft-edit rule, I did this in a new file. `send_packet_cl851_r4.py` (ab9f0c50…, 64k) had already run its rehearsal, so the change is in `send_packet_cl851_r4_128k.py` (d8c8da43…). The only difference is the cap (`records\send_script_64k_to_128k.diff`). I rehearsed it again, and its request bytes are identical to the 64k rehearsal.

Actual output was 44,556 tokens, 70% of the old 64k cap. Nothing else changed: same model, no system prompt, no effort setting, no fallbacks, max_retries 0.

## Step 0

- The `CLAIMS_DISPATCH_CL851_FABLE_PRESEND_AND_CALL_r2.txt` receipt ends `RESULT: PASS`, and its digest c2c9c784… equals my hash of the received dispatch.
- C03 (packet r4), C04 (appendix r2), C05 (my report 276e6077…) and C06 (my review 15afa75b…) match.
- The dispatch's statement that "G1–G7 are all correct and addressed" matches what I found (review section 1).

## Steps

1. **Review.**
   - Probe `records\check_packet_cl851_r4.py` (14af9dfc…, unchanged after the run) gave 25 of 26 OK.
   - The one DIFF was a fault in my own section parser: it ran from `wrap_cl168.py` into the config excerpt.
   - The raw-value diagnostic `records\diag_wrap_section.py` (c466c0a8…) shows `wrap_cl168.py` numbered contiguously 1–196, and the config excerpt has the expected gaps.
   - I handled this under discipline E and did not rerun the probe.
   - Verdict CLEAN. Wording notes n1–n2; minor gaps m1–m3:
     - `cl168_cross.py` is omitted, with the appendix's stated reason;
     - whether the run directory and DATA share a filesystem is unverified, and the packet says so;
     - the size figures are estimates, labelled as such.
2. **Send script.**
   - `send_packet_cl851_r4.py` is derived from my CL839 script (cf10936b…); the diff is `records\send_script_cl839_to_cl851_r4.diff`.
   - The message is the packet bytes from the title up to the claims fence, ending in a blank line, followed immediately by the full appendix A r2 bytes. No separator is added; there is no BOM or CRLF; both digests are checked before sending. Total 167,638 bytes.
   - `cmp` during the rehearsal confirmed the request equals packet head + appendix.
3. **Rehearsals** (`records\rehearsal.stdout.txt` for 64k, `records\rehearsal_128k.stdout.txt` for 128k): in both, ok gave rc 0, refusal 4, max_tokens 4, an exception 3, and a rerun into the same folder failed with FileExistsError. The script SHA was unchanged after each.
4. **Send.** I ran it once (`records\send.stdout.txt`, empty stderr).
5. **Verify.**
   - `records\verify_cl851_r4_outputs.py` (7e54ef7a…) gave 9 of 10. Its check 2 compared against the packet head alone, because the sed edit that should have appended the appendix to the expected value did not apply. That is a fault in my own tool.
   - The fix is `records\verify_cl851_r4_outputs_r2.py` (cef196c5…), with the reason in its docstring. It keeps the same checks with the same expected values, corrects check 2's expectation, and adds an appendix-digest check. Diff: `records\verify_r1_to_r2.diff`.
   - I ran it once on the same outputs: 11 of 11 OK (`records\verify_cl851_r4_outputs_r2.stdout.txt`). Both outputs are kept.

## Files saved to fable\r4\

| File | sha256 |
|---|---|
| `REQUEST_CL851_r4.txt` (packet head + appendix A r2) | 415320fca07431fbc1a10e28db86ae8d28a36b7a1284eaee0218df1cc73611bf |
| `REQUEST_CL851_r4.params.json` | 62800161621a67586e23f2c200ec61a6a0aa806b8690fe589cdfc6c96880aaf0 |
| `RESPONSE_CL851_r4.md` | 9b23194373007f5b5733430ce5f4e21d30389454b354897639a96bcc5df3f824 |
| `RESPONSE_CL851_r4.raw.json` | 431c126342498dba42320f8afb63e6a8f5fc7a730206e8e085932fc1857f2989 |
| `META_CL851_r4.json` | see `SHA256SUMS_CL851_r4.txt` |

Message id `msg_011ChadtgKBMhYeWEq1yi81Z`, started 15:47:42 +08:00.

## Premise files

| File | Kind | Supports |
|---|---|---|
| `PACKET_CL851_REV12_CAPACITY_r4.md` (d39614e6…) | premise | The review and the request bytes |
| `APPENDIX_A_CL851_r2.md` (dbb89643…) | premise | G1–G7 status and the request bytes |
| `fable\PRESEND_REVIEW.md` (15afa75b…, my r1 review) | premise | The G1–G7 list re-checked |
| `send_packet_cl839.py` (cf10936b…), `verify_cl839_outputs.py` (6f82b1a7…), my own CL839 scripts | tooling | Templates. The dispatch allows reusing my own send script. The verify template was read the same way and is outside the READ list, so I report it here. |
| `scan_session.py` (9b46d340…), discipline v4 | tooling | Scan, procedure |

No server reads and no SSH.

## Destructive-command scan

Raw output is in `records\scan_session_cl851_r4.txt`, with the console copy in `records\scan_session_cl851_r4.stdout.txt`. It covers 35 tool calls, with 0 malformed lines and 0 sidechain records, and flags 21 of them. Every flag is one of:

- a Write into `fable\r4\`;
- an Edit of `send_packet_cl851_r4.py` (4 Edit calls, each recorded twice);
- a shell redirect into `fable\r4\` or `fable\r4\records\`, or a `>` inside a grep or sed pattern.

There were no deletions. Not covered by the scan: this report and the SHA list.

## Slips

- **Inline Python:** one no-op `python -I -c "pass"` slipped into the rehearsal command. It checked nothing.
- **Probe parser:** the probe's section parser bug (handled under discipline E, as above).
- **Verify script:** the r1 sed edit did not apply (handled under discipline E, as above).

## For the reviewer

`RESPONSE_CL851_r4.md` is ready to compare with your sealed judgement. The one allowed API call has been used.
