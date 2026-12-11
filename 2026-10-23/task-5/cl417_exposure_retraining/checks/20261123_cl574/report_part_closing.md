
## 7 What this delivery does not show

- The installer's own session was not read; its environment is inferred equal to this query's shell (same route), as section 2a says.
- Values of variables outside the pattern were compared only by hash and only as a record (section 2a); nothing judged them.
- The rebuild of step 6b was not run (it writes). The probe ran once, without the rest of step 6b.
- 241's here-document handling is inferred from the bash version (5.1.16 on both); the rehearsal showed no temporary file under that version, not on 241 itself.
- poll4 still raises no alarm for a card wait (CL534 section 4, WALK row 6); your operator rule 2 stands for that.
- The WALK/EVIDENCE points beyond the fifteen re-derived ones rest on the agents' reading (`records\walk_check_02\summary.txt`), and 19 points could not be checked from local files at all.

## 8 Agents, and the rule 12 scan

Two workflows today, both read-only, each prompt with an exact list of named files and rule 13 verbatim; no agent could write, run a command or reach a server:

| workflow | agents | tool calls | scope record (`E\records\agent_audit_03\`, script `audit_agents_cl574_r3.py`) |
|---|---|---|---|
| `wf_2bc8e7e1-dde` (WALK, EVIDENCE, wrapper) | 36 | 437 | 376 in scope; **36 printed OUT, all of them Greps on single files inside the named `decoded_01` folder**, which the prompt allowed as a folder (my audit accepts only the folder path itself for Grep); 25 printed RANGE? |
| `wf_370f7236-34b` (query and judge review) | 23 | 255 | 242 in scope; **1 OUT: a Read of a mistyped path `checks\20261123_cl526\send_one.py`, which does not exist ("File does not exist"); nothing was read**; 12 RANGE? |

The RANGE? lines, read one by one with `audit_followup_cl574.py` (raw results in `E\records\agent_audit_followup_01\`):
29 reads and 8 Greps in all:
- 24 reads lie inside a prompt's second range that my audit's parser missed ("READ ONLY lines 1-172 **and 7675-7720**", "lines 1-30 **and 440-478**", "lines 1-172 **and 7695-7710**", "**its lines after its last B64_EOF**"): 10 + 1 of the M_Y start script, 6 of the installer, 5 of the M_Y start script, 2 of the M_X v2 script from 7635.
- 5 reads started up to five lines early: three of 7670-7720 of the M_Y start script (7670-7674 are base64 and its last `B64_EOF`), and two from 7634 of the M_X v2 script, where 7634 is its last `B64_EOF` line.
- 7 Greps searched a whole start script (5 on the M_X v2 script, 2 on M_Y's; patterns such as `B64_EOF|SHA_EOF`, `DDIR=|WD=|PRE=`, and a count of `env -i|env -u|export |NVIDIA|TOKEN|KEY|SECRET`). They returned marker lines only, or counts.
- 1 Grep searched all of `mx_shape.stdout.txt` (allowed: lines 1-120). It returned lines 2 and 6, and for lines 287-300 only "[Omitted long matching line]".

None of these left the named files. All of them went past line ranges that I set myself to limit size. I list them for your ruling, as you did for the twelve count searches last time.

**Rule 12 scan** since the step 4 delivery (`finish_step4.sh` onwards, this session and its agents): verbatim in Appendix G, by `E\scan_commands_v9.py` (v8 with `SHA256SUMS_CL417_STEP4.txt` added to the delivered manifests; diff in `E\records\finish_cl574\scan_v8_to_v9.diff`). What it must show: no delete; one local signal (`Stop-Process -Id 16816`, poll3, section 3); the two TaskStops of poll3's tasks; the stray `sed -i` against `/dev/null` (section 4); the in-place writes listed in section 4; no write to a delivered file.
