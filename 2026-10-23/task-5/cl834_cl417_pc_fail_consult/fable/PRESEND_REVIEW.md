# CL834 pre-send review of PACKET_CL834_CL417_PC_FAIL.md — verdict: REVISE (not sent)

Written 2026-12-01 by the Claude Code executor session for dispatch A (`DISPATCH_CL834_FABLE_PRESEND_AND_CALL.md`, sha256 c3d7d532…14cd).
Packet reviewed: `T5\cl834_cl417_pc_fail_consult\PACKET_CL834_CL417_PC_FAIL.md`, sha256 26fac90a75397e7867897b306f4ed20470ce9b55410543d630ef9c9480bae9a3.
Read only the files the packet's claims block lists (C01–C15); I have not seen the reviewer's sealed judgement.

**Verdict: REVISE.** One factual error in the setup (G1) and one omitted result set (G2) are substantive for questions 1 and 3. Under dispatch §1 I stopped: **no API call was made**, and the packet is unchanged.

All numbers in packet §§3, 4 and 6 match their sources (35 of 35 checks OK; script `records\check_packet_cl834.py`, output `records\check_packet_cl834.stdout.txt`). The problems below are about the setup description and what the packet leaves out, not the numbers.

## 1 Missing or wrong facts

| # | Weight | What the packet says / leaves out | Source (file:line) | Question affected |
|---|---|---|---|---|
| G1 | **substantive** | Packet line 9 says M_X has only block X's 21 vehicle-days removed. It says M_Y has block Y's 21 removed "plus one or two further days removed by date". The frozen design says **both** arms also delete by date. M_X additionally deletes `2021.06.14_veh-35` (a Y-vehicle day; 22 days / 69 recordings / 1,006 shards in total). M_Y additionally deletes `2021.06.28_veh-26` and `2021.06.28_veh-38` (two X-vehicle days; 23 / 81 / 1,184). Each deletion is the union of "all days of the block's vehicles" and "all training days on any of the block's dev dates". As written, §1 contradicts §2's day counts: X 19 days needs M_Y to have deleted two X days, and Y 20 days needs **M_X** to have deleted one Y day, which §1 denies. In a packet whose Q1 asks for pipeline faults, this inconsistency invites the respondent to diagnose a mapping fault that does not exist, or to spend the answer on it. | `EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md:107` (union rule), `:111`, `:112`; `DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md:26` (X loses the two 06.28 days, Y loses the 06.14 day) | Q1 (also the reader's model of §2) |
| G2 | **substantive** | H and Hdel are not mentioned anywhere, although they were computed on the same windows and the registered positive control says to print them. Their pattern is relevant: e(H) = 0.95 [−1.21, 3.23], e(Hdel) = 0.81 [−0.61, 2.39], so both bands include 0. e_Y(H) = −6.36 and e_Y(Hdel) = −1.32 are negative, like J. δ(H) = 7.31 [5.12, 9.40] and δ(Hdel) = 2.13 [0.74, 3.75]. Q3 asks whether the disclosure "omit[s] something a careful referee would require", which the respondent cannot judge without knowing these results exist. Leaving them out also makes option A's text look cleaner than the full registered output (see L1). | `recompute.stdout.txt:5` (H), `:6` (Hdel); `DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md:28` ("H、Hdel 用同一套 metrics.py 计算，只印点值与带") and `:46` (pass row prints H, Hdel) | Q3 (also Q1: m-like pattern across all three Q) |
| G3 | minor | The size of the pool option B would draw on is missing. The training pool has 139 vehicle-days. The two deletions together cover 42 days, so 97 days were seen by both arms. The packet also does not say whether B would use all of them or a subset. "The last ledger build of this size" implies a build of about 39 days, but the day count is not stated. Q2 asks how likely the τ_Y band is to exclude 0, and the answer depends on n for the shared-day table (SE(τ_Y)² = SE(e_Y)² + s²_c/n_c). | `EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md:17` (139), `:98–99` (21 + 21), `:111–112` | Q2 |
| G4 | minor | The arms differ in more than block membership: retained samples are M_X 529,498 vs M_Y 526,206, and epoch-100 steps are M_X 413,700 vs M_Y 411,100. The design states that data order and update steps change with the deletion list. This bears on Q1, as a source of m and of training-path-by-block alignment. The registration's own named rival (r5 §2: a single pair's training-path difference aligning with the blocks, which cannot be separated) appears only implicitly, in the last sentence of the draft text. | `check_membership_241.py:14`, `:17` (manifest row counts); `REPORT_CL799_TRAIN_WINDOW_LEDGERS.md:23` (steps); `EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md:90`; r5 `:20` | Q1 |
| G5 | minor | The registration leaves (h_X − h_Y)/2 in e when there is a model-by-block interaction. §1 states the no-interaction assumption but not this consequence. | `EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md:135` ("额外原向交互 h_X、h_Y 会给 e 留下 (h_X − h_Y)/2") | Q1, Q3 |
| G6 | minor | For Q4: the T3 row also says a first pair whose band lies entirely on one side of 0 still triggers on width alone, and that the first-pair result is then labelled provisional. Line 159 fixes how two pairs are combined (four-model common support, day-wise equal seed weights). The cost or time to train one pair is not in any listed file, so the respondent cannot weigh "would you recommend it". | `EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md:188`, `:159`; training cost: not in the listed files | Q4 |

## 2 Lean

No wording lean that by itself would stop the send. Recorded:

- **L1 (omission, ties to G2):** the H/Hdel omission is the one lean of substance. Including them would weaken the impression that e(J) shows a clean effect, which is A's selling point.
- **L2 (asymmetry):** A gets a full ready-to-use disclosure paragraph, and B gets a cost figure ("about 14 h"). A's cost and risk (proceeding as a disclosed deviation with no measured τ) appear only as "labelled a concession". Concreteness favours A. B is framed as "As A, but…". This is mild, and C is open.
- **L3 (order):** "listed without order of preference", but A comes first and the draft text is labelled "for option A" although it serves B equally. This is minor.
- Not a lean: the packet excludes the reviewer's own recommendation in the gate record. That record says to measure m first, which is a blocking variant of B (`GATE_CL826_TRAIN_POSITIVE_CONTROL.md:41`). Leaving out an opinion is correct for a neutral packet, and option C leaves room for that variant.

## 3 What a revision needs (for the reviewer; I changed nothing)

1. Fix §1 line 9 so it states both arms' date deletions, and the union rule (G1).
2. Add the H and Hdel rows, with points and bands, to §3, or state why they are excluded (G2).
3. Optional: G3–G6 in one line each.

## 4 Number check scope

The script compared 38 items:

- 7 digests, including the packet itself.
- 8 cited-line contents.
- The 4 J contrasts (point and band at 3 d.p.).
- Day counts and window means.
- The omit-one ranges over 23 J rows.
- Train SDs, w_train, plug-in w, and the 4 simulated shares with 300 draws each.
- The CL799 action total and elapsed time.
- The 2 design deletion lines.
- 3 gap probes.

The gap probes are G1, G2 and G3. They report DIFF by design here: a DIFF means the gap is confirmed.

The script did not compare: the C11/C14 regex claims (the commit_gate receipt already did; the values themselves are covered by the estimate checks); the scoring outputs behind recompute.stdout; and the SIM code's statistics beyond the stored output.
