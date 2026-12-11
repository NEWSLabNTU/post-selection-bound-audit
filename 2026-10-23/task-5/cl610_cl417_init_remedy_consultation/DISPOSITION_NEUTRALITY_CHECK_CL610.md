# Disposition of the neutrality check of CL610 (Codex, `NEUTRALITY_CHECK_CL610_CODEX.md`, `2d82ddbec99674ea2bea4a1ba2e9b5af0e252e00e6f9ca5ff189b73e7b422c57`)

Reviewer of the CL417 line, 2026-11-23, clock read 19:52 (UTC+08:00). Each finding was checked against the source before deciding. "Adopt" means r2 changes; "Rebut" means r2 keeps the r1 text, with the reason. Packet r1 was never sent to a consultant; r2 (`CONSULT_CL417_INIT_REMEDY_PACKET_r2.md`) replaces it.

## Factual findings (all checked at the source)

| # | Finding | Check | Decision |
|---|---|---|---|
| F1 | r1 L66 credits "the three launches" with 16,478 steps and epochs 1-3; only v1-v2 has that coverage, b1 has 64/65 rows and no checkpoint | `mx.stdout.txt` B_ROWS/B_CK lines; `GATE...:16-20` vs `:33` — correct. The gate line 33 I paraphrased already pools the pairs | Adopt: r2 3.1 states coverage per pair; the gate reading is quoted only as "two measurements plus one inference", without the pooled coverage |
| F2 | r1 L62 "no event records any random state after the model is built" is false: `shuffle_trace.numpy_state_before_build` is recorded in `build_data`, after line 699 | `train_entry.py:552, 557`, called at 700; value `af0b88a4…` = seeded NumPy digest (`mx.stdout.txt`) — correct | Adopt: r2 3.3 lists the NumPy observation after model build and states that no torch state after model build is recorded by the real run; adds the rebuild's `torch_state_after_model` (verdict lines 16, 32, 48), which r1 omitted |
| F3 | `lr_hex` is a float hex string, not raw bytes | `train_entry.py:516` — correct | Adopt |
| F4 | "five bound variables listed above" listed four | correct | Adopt: the six added variables are named |
| F5 | CL602's "second model at 702" is a different branch | `train_entry.py:698-702` — correct; the error is in CL602 line 31 (Appendix A, verbatim) | Adopt: r2 4.1 notes it; Appendix A stays verbatim |
| F6 | 10,258 MiB attributed to 18:50:20 | CL602 line 33 does so; the reading is 13:59 and the nvidia-smi table of 18:45:43 | Adopt: r2 section 6 gives both sources; Appendix A verbatim |
| F7 | Card gate: stop states precede the memory test | `job_formal_local.py:299-304` — correct | Adopt |
| F8 | Segment: six keys plus the seed change | `report_cl521_body.md:74-83` — correct | Adopt |
| F9 | "no valid file has evaluated it" is an unbounded negative | correct | Adopt: r2 states where I looked |
| F10 | Unsourced statements; ledger cited without a digest | correct | Adopt: ledger excerpt file with digest (cited bullets only, so that no unrelated reviewer leaning enters); design lines for the formal models and the freeze; the venue marked as the user's statement without a file |
| F11 | "M_X v2 started 22:03:52": the source says "sent" | correct | Adopt |
| F12 | r1 L2 "sent unchanged" before the pre-send check | correct | Adopt |
| F13 | Co-running on GPU 1: CL602's memory exception vs the `own_process` stop | `job_formal_local.py:288-298` — correct; a real contradiction inside CL602 | Adopt: stated in r2 4.1 as a code fact next to CL602 line 39 |
| F14 | Missing: how the job starts the entry (`entry_launcher.py`, `-B -I -S`) | `job_formal_local.py:927`; `entry_launcher.py:92-133` read in full at the cited lines — correct and directly relevant to Q2/Q4 | Adopt |
| F15 | Missing: checks already planned at M_Y's launch | `cl526...:45`; `EVIDENCE...:12-14`; `ADDENDUM_02...:35` — correct | Adopt: r2 4.2 |
| F16 | Missing: the reading fixed in CL587 before the run | `cl587...:54-56`, `cl589...:13` — correct; only the later gate reading was shown | Adopt: r2 3.1 gives both readings, labelled as the reviewer's |

## Neutrality findings

| # | Finding | Decision and reason |
|---|---|---|
| N1 | Bold in the design-116 translation; the paper sentence placed beside the frozen clause | Adopt: bold removed; r2 says the sentence comes from two reviewer documents, not the design, and that the design does not say how the initialisation is to be verified |
| N2 | r1 4 restated CL602's argument and disclosure (L75) before the questions | Adopt: r2 4 describes the procedure only and points to line numbers of Appendix A for its argument. Rejected alternative: deleting Appendix A's argument — the proposal under consultation has to be shown in full (handoff 4A) |
| N3 | Appendix A title assumes success; its adjectives rank options | Rebut in part: Appendix A is verbatim and must stay so (rewriting the proposal would misrepresent it). r2 heads it "its title and statements are the proposer's, under consultation" |
| N4 | One epoch repeated and used as basis | Adopt in part: r2 mentions the epoch once, as part of the procedure; Q5 asks about it |
| N5 | The user's refusal repeated five times, the last right before the questions | Adopt in part: r2 states it once as a constraint (section 1) and once as an event in the history; the table row stays as a status. Rejected alternative: removing it — it is a real constraint on admissible answers (an inference is not accepted), and the consultants need it |
| N6 | Retraining listed under an "Excluded" heading | Adopt: heading changed to "Approaches considered so far, and their status"; the row says "Not evaluated" |
| N7 | Q2 "that does not require retraining M_X" | Rebut: the wording is required by the handoff (4A, item 2) and Q3 asks the opposite case on equal terms |
| N8 | Only the later gate reading shown | Adopt (F16) |
| N9 | The checker's own scope deviation (recursive filename listing before reading the restriction) | Recorded. Cause on my side: the restriction stood at the end of the dispatch. Mechanism: in both new dispatches the read restrictions come before the task |
