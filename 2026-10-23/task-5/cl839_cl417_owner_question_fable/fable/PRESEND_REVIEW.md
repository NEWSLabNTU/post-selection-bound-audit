# CL839 pre-send review of PACKET_CL839_CL417_SECOND_PAIR_DECISION_r3.md — verdict: CLEAN (send)

Written 2026-12-01 by the Claude Code executor session (the one that delivered `REPORT_CL834_FABLE_r2.md`) for `DISPATCH_CL839_FABLE_PRESEND_AND_CALL.md` (sha256 5eb179693c6c54a70624b1b9bb15b612292eb9fb326890a9e6076d88e62c0ccf).
Packet: r3, sha256 7592a4579e4d9a82d3c3bbaf1252e3c60e597c30a1fce9036d920a4da20633a8. I read only the files its claims block lists, minus C12 (see section 3). I have not read the coordinator's judgement or the CL834 answers or reviews.

**Verdict: CLEAN.** No lean of substance and no missing fact that would stop the send. The items below are recorded only.

Numbers check: 48 of 49 OK (script `records\check_packet_cl839.py`, sha256 7237c74d1780cfbac3a0355c7174c4791eb656595861cf1af1733b29a18482aa, unchanged after the run; output `records\check_packet_cl839.stdout.txt`). It covers:

- the §3 table (outward-rounded bands) and the READOUT verdict flags;
- the H/Hdel e bands including 0;
- the §4 arithmetic: 6.894 vs 9.279, so no value of m makes both τ bands exclude 0;
- the leave-one-vehicle-out jackknife SE(e) = 2.09 and e/SE = 1.65, recomputed from the J day tables and matching the omit-one CSV to 1e−9;
- the day-formula SE of 1.52 and the omit-one ranges;
- the simulated T3 shares;
- step counts of 100 × ⌈retained/128⌉;
- M_X's 187,436 s (52.1 h, disturbed run);
- the CL799 ledger timing;
- 12 design-line contents.

The one DIFF is a gap probe (m2 below).

## 1 Lean

No lean of substance. Wording notes, sent as is:

- **n1 (option D):** A, B and C each carry a cost or consequence line. D has only "spend no more compute". Its downside is not stated next to it: the referee question that §1 says CL417 exists to answer would stay open, and the frozen design's development read would be dropped. A reader can infer this from §1 bullet 5, but the asymmetry makes D look cheaper than it is.
- **n2 (§5 last bullet):** "the effect there is plausibly smaller" is an inference (N04). It is phrased cautiously, but it tilts toward the dev read being uninformative, which favours B, C or D over A. The trigger shares next to it are explicitly hedged ("ratio unknown", "not a calibrated forecast"), so the net effect is small.
- **n3 (header):** the tier line names both error costs, "two GPU-days and up to three calendar days" and "a one-shot development read on a weak basis". This is balanced.

## 2 Missing facts

Nothing missing that blocks Q1–Q4. Minor:

- **m1 (Q1):** The deadline date and the competing lines' remaining card-days are not given; §1 says only "time as tight". Whether 241 has free cards is stated as unchecked. These facts are not in any listed file. The respondent will have to answer Q1 conditionally, and the owner, who holds the schedule, can apply it.
- **m2 (Q3):** The frozen design says a second pair mainly tests whether the result reproduces under a new seed, on the same days, and that **the band need not narrow; trigger frequency unknown** (`EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md:200`). §2 states the "day count does not double" half but not "band need not narrow". This matters for Q3 (what training now buys). The respondent can likely infer it.
- **m3 (Q1, option A timeline):** How long the first pair's development path takes before T3 is known (dev ledgers, F3, scoring, sealed trigger record) is not given. The design lists the steps (`:120`, `:177`, `:251` P3) but no durations. The training-window ledger time (13 h 48 min for 12,940 windows) is the only proxy, and dev has 2,915 windows per arm.
- **m4 (A's failure branch):** If T3 triggers and the second pair then cannot be trained, the frozen terminal row reports the first pair only, labelled "replicate unavailable" (`:196`). This is not in the packet, and it bears on A's risk when cards are short.

## 3 Facts I could not check

- **C12** (`cl834_cl417_pc_fail_consult\REVIEW_CL834_ANSWERS.md`) is in the packet's claims block, but the dispatch forbids opening CL834 review or answer files. I followed the dispatch and did not open or hash it; the commit_gate receipt matched its digest. The following claims rest on C12 alone and are unverified by me:
  - "M_Y about 38.5 h";
  - "recomputed independently by two reviewer sessions" (C07/C08 are executor outputs; one independent recompute is in C10);
  - possibly "A pair in parallel on two free cards: about 2 days".
- **N02** (the §1 project-state summary: theorem D ≤ g, L ≈ 0.918, placebo ratio about 0.78, pending lines, servers) is declared not re-verified, and no listed file covers it.
- "scoring about 40 min" (N03) is not found in the listed files I read.

## 4 Scope

Not compared: the inside of the C10 gate record beyond what I read in the CL834 round; and the descriptive §1 bullets (N02), which no listed file supports.
