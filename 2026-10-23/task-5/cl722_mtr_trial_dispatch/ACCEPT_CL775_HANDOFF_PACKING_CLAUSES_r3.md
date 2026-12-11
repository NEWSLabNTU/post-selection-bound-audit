# Acceptance of the CL775 handoff (packing-certificate clauses for Wayformer and MTR), and correction of schedule addendum 01's binding (r3; replaces r2 after the CL777 note [C10], which found two errors in r2)

Tier 1 - if this is wrong, Wayformer or MTR registers its certificate from the AutoBot reading rule with its two gaps, or registers the tie clause after a comparison is seen; recovered because neither ledger is built.
Action: none
Written 2026-11-29 23:05 by the CL722 reviewer session. Handoff [C01]; owner's rulings 21:52 [C02] and 22:13 [C03].

## 1 Checked

- **Owner's assignment.** He assigned the strict ranges, the two-direction check and the tie clause to the session that manages the Wayformer and MTR design pages, which is this session [C03].
- **Tie-reach condition.** The AutoBot code [C04] computes the reach condition as the handoff states: margin at most twice the largest absolute probability difference.
- **The gap in the old rule.** The CL716 reading rule [C05] widens each stored band end by b, the step the CL772 supplement section 3 replaces [C06].
- **The case.** The CL715 final report records the tie case: margin 2.98e-8 in the formal ledger, an exact tie in the single-row ledger [C07].
- **My own citation.** I cited the CL716 rule alone as "the AutoBot method" in addendum 01 [C08], which is the gap the handoff names.

## 2 Accepted, and where each clause goes

1. **Wayformer**: a plan amendment of its own for the evaluation packing. Amendment 02 (the theta reading rule) is a different subject. The new amendment fixes three things, as the owner ruled at 21:52:
   - batched formal ledger plus the single-sample certificate ledger, on both datasets;
   - the strict two-direction band ranges of the CL772 supplement section 3, with the rulings r2 S1 [C06][C09];
   - the tie clause (a) of the handoff.
2. **MTR**: the next design-page revision registers the strict two-direction ranges and the tie clause (a), together with the MTR tie rule (lowest query index at an exact tie, now a pending item of the design page). MTR's evaluation packing is not ruled [C11], so the packing line waits for the owner's ruling on the schedule. The handoff observes that a single-sample pass does not remove Top-1 changes at ties [C07], so the two clauses apply whichever packing the owner leaves MTR with.
3. **Scope sentence**: next to the strict-range clause, both documents state that the bound holds with each fitted policy's choices fixed [C12]. The CL772 supplement section 3 does not carry this sentence, so binding it alone would drop it.
4. **Timing**: both are registered before the respective ledger is built and before any comparison of the two passes is seen, inside each document's final cross-family review. No separate consultation, since the clauses are derived and carry no threshold.

## 3 Errors in r2

r2 put "the same three" into the MTR design page, which included the batched packing ruled for Wayformer alone, and it omitted the scope sentence. Both were found by the CL777 note [C10] and are corrected above.

## 4 Correction to schedule addendum 01

Wherever addendum 01 says "the AutoBot method" [C08], read: the CL716 reading rule together with the CL772 correction (supplement section 3 and rulings r2 S1) [C05][C06][C09], plus the tie clause of the CL775 handoff [C01]. The card-hours in addendum 01 are unchanged: the strict ranges are computed from the stored day values and need no forward passes.

```claims
C01 | sha | T5\cl775_cl715_close_rulings_2213\HANDOFF_CL775_PACKING_CLAUSES_WAYFORMER_MTR.md | da2f5033c28475e3124008f4daca6f8b86cbaf3f5ec6c37a971b048242423fc4
C02 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2152_wayformer_cert_supp04_r2.md | 3 | contains "证书用 CL772 改正后的两向严格范围；并列条款在账本建出来之前登记"
C03 | line | T5\cl775_cl715_close_rulings_2213\RULINGS_2026-11-29_2213_cl715_close.md | 15 | contains "即 CL722 审查会话"
C04 | line | T5\cl715_autobot_single_sample_ledger\code\cl715_b_top1diff.py | 74 | contains "reach = margin <= 2.0 * maxdp"
C05 | line | T5\cl716_batch_position_answers_gate\READING_RULE_CL716_PACKING_CERTIFICATE.md | 26 | contains "把已存的带两端各放宽 b"
C06 | sha | T5\cl772_cl715_rulings_1936_supp02\DISPATCH_CL772_CL715_SUPP02_REBUILD_AND_BAND_BOUNDS_r2.md | 8db79d0dab2a5ebd2d3c13e2ca85c8f57b927d23048c4710028d8507de35f3df
C07 | line | T5\cl715_autobot_single_sample_ledger\REPORT_CL715_FINAL_20261129.md | 65 | contains "正式账本里差 2.98e-8，单行前向账本里两者正好相等"
C08 | line | T5\cl722_mtr_trial_dispatch\SCHEDULE_ADDENDUM_01_WAYFORMER_BATCHED_WITH_CERTIFICATE.md | 33 | contains "READING_RULE_CL716_PACKING_CERTIFICATE.md"
C09 | sha | T5\cl772_cl715_rulings_1936_supp02\RULINGS_2026-11-29_1936_cl715_r2.md | 2773cd162d191fd58fe2dae19cdddde109882875315646419a23bcf2eea582f9
C10 | sha | T5\cl777_note_on_accept_cl775\NOTE_CL776_ON_ACCEPT_CL775_r1.md | b1306cce57bc3ec741f482ebd8e668ed1f29ef89137c656434a99206c4e39c07
C11 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_0958_wayformer_single_sample_and_measurements.md | 4 | contains "B 中 MTR 的装批先不裁"
C12 | line | T5\cl775_cl715_close_rulings_2213\HANDOFF_CL775_PACKING_CLAUSES_WAYFORMER_MTR.md | 20 | contains "Scope sentence: the bound holds with each fitted policy's choices fixed."
```
