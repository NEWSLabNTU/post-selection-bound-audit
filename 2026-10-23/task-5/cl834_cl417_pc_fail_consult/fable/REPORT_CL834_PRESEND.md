# CL834 dispatch A — report: pre-send review REVISE, Fable not called

Written 2026-12-01 by the Claude Code executor session. Dispatch: `DISPATCH_CL834_FABLE_PRESEND_AND_CALL.md`, sha256 c3d7d532aa8824a9afe6272bcfc8ecb880a49a5deb66c5cd7c14bf9ffdcc14cd.

**Outcome: stopped after step 1.** The pre-send review (`PRESEND_REVIEW.md`) finds two substantive problems:

- **G1:** Packet §1 misstates the two arms' deletions. M_X's date-based deletion of 2021.06.14_veh-35 is missing, so §1 contradicts §2's day counts.
- **G2:** The H and Hdel results are omitted. Both have e bands that include 0, and Q3 depends on them.

Dispatch §1 says to stop and report, with no API call. **No Fable call was made, no request was built or sent, and the packet is unchanged.** Every number in the packet matches its source (35/35).

## Step 0

- `CLAIMS_DISPATCH_CL834_FABLE_PRESEND_AND_CALL.txt`: exists, last line `RESULT: PASS`, recorded digest c3d7d532…14cd equals the received dispatch (Get-FileHash, observed c3d7d532aa8824a9afe6272bcfc8ecb880a49a5deb66c5cd7c14bf9ffdcc14cd). Its C01 (discipline v4 32c8f793…) and C02 (packet 26fac90a…) match my own hashes.
- `CLAIMS_PACKET_CL834_CL417_PC_FAIL.txt`: `RESULT: PASS`, digest 26fac90a… = file on disk.
- The reviewer's reasons in the dispatch have no file or output that contradicts them. The dispatch states no scientific claim beyond the packet.

## What was done

1. I read the dispatch, discipline v4, the packet, and only the files named in the packet's claims block (list in the premise section). I opened no directory ending in `_s` and none containing judgement/truth/sealed/封存.
2. I wrote the check script `records\check_packet_cl834.py`. Its sha256 was 636ca51e5aeaeadb806e09493712d03f54799f177dd41cbfc89e54738af22934 before the run and the same after. I ran it once with rc 0. Output is in `records\check_packet_cl834.stdout.txt`, stderr (empty) in `records\check_packet_cl834.stderr.txt`. Result: 38 checks, 35 OK, 3 DIFF. The 3 DIFFs are the gap probes for G1, G2 and G3, so a DIFF there confirms the gap.
3. I wrote `PRESEND_REVIEW.md`, with verdict REVISE and gaps G1–G6 cited by file:line, leans L1–L3, and the scope of what was compared.
4. Not done: steps 2–3 of the dispatch (Fable call, saving the request and answer). There are no files `REQUEST*`, `RESPONSE*` or `META*` in `fable\`.

## Premise files

| File | Kind | Supports |
|---|---|---|
| `PACKET_CL834_CL417_PC_FAIL.md` (26fac90a…) | premise | The whole review. If it differs, every finding is void. |
| `EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md` (bbafc814…), lines 17, 54, 90, 98–99, 107, 111–112, 135, 159, 173, 188 | premise | G1 (lines 107/111/112), G3 (17, 98–99), G4 (90), G5 (135), G6 (159, 188) |
| `DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md` (a542788e…), lines 20, 26, 28, 46, 47 | premise | G1 (26), G2 (28, 46), G4 (20) |
| `gate_recompute\recompute.stdout.txt` (d6e80690…) | premise | §3 number checks; G2 values (lines 5–6) |
| `gate_recompute\estimate.stdout.txt` | premise | §3/§6 SD, w, simulated-share checks |
| `run_02\CL826_OMIT_ONE_POINTS.csv` (8fa142d0…) | premise | Omit-one range check |
| `check_membership_241.py`, lines 14, 17, 49 | premise | G4 (manifest rows), C12 |
| `REPORT_CL799_TRAIN_WINDOW_LEDGERS.md`, lines 9, 15, 23 | premise | C13 timing, action total, G4 (steps) |
| `GATE_CL826_TRAIN_POSITIVE_CONTROL.md` (723206dc…), line 41 | premise | L-section note (reviewer recommendation excluded) |
| `d5.py` line 99; `estimate_dev_halfwidth.py` (05cabaff…) | context | C02 and C15 identity; SIM method reading |
| `DISPATCH_CHECK_DISCIPLINE_v4.md`, `cl637_reviewer_tools_v4\README.md`, `scan_session.py` (9b46d340…) | tooling / context | Procedure |
| memory notes `cl802-presend-review-clean-sent.md`, `fable52-api-max-tokens.md` | context | Prior send pattern (not used, no send) |

No file that should exist was missing. Server reads: none, and no SSH was used.

## Destructive-command scan

The shared `scan_session.py` (9b46d3408d719d824a60cd29ccaa2697c0f6b32c646394d31f97895c5f8aec03) was run on this session's transcript from the dispatch marker. Raw output is in `records\scan_session_cl834.txt`, with the console copy in `records\scan_session_cl834.stdout.txt`. The scan covers 49 tool calls with 0 malformed lines and 0 sidechain records. Flags:

- 2 Write calls into `fable\` (`check_packet_cl834.py`, `PRESEND_REVIEW.md`).
- 2 shell redirects into `fable\records\` (`> check_packet_cl834.stdout.txt`, `> scan_session_cl834.stdout.txt`).

There were no deletions and no writes outside `fable\`. Not covered by the scan: calls after it ran (this report and the SHA list, both written into `fable\`), other sessions and subagents (none used).

## Slips and notes

- The dispatch SHA in step 0 and a file-size/line-count listing were run inline in PowerShell, not as a saved script. The check script then re-verified the packet and claim digests.
- `python -I` ignores `PYTHONIOENCODING`, so the two `SOURCE design:111/112` lines in the stdout file are in the console code page (GBK) and show as mojibake when read as UTF-8. The ASCII fields the checks used (`2021.06.14_veh-35`, `2021.06.28_veh-26/38`) are intact, and the checks themselves passed.
- In `check_packet_cl834.py` the C05 entry uses an awkward placeholder line number. The actual check reads line 188, as the packet cites.

## For the reviewer

To send: revise the packet for G1 and G2 (G3–G6 optional) and re-run commit_gate. A new dispatch, or a supplement naming the new packet digest, is needed before any call. One API call is still unspent.
