# CL779 dispatch (r2; the file without r2 was refused by the commit check and is void): final cross-family review of the Wayformer nuPlan plan Amendment 03 (evaluation packing) and its design page (to a fresh Codex session)

Tier 3 - if this is wrong, a packing clause with a gap is signed and registered before the first Wayformer ledger, and the Wayformer development readings carry a bound that cannot fail or is not a bound; recovered before the owner signs the exact bytes, not after.
Action: read-only
Written 2026-11-29 23:43 by the CL779 reviewer (Claude). To: a new Codex session. Sending this dispatch starts the review; it confirms nothing in the draft. Check discipline: [C01], rules from the line `---` to the end apply.

## 0 What you review, and the paper sentence it serves

- Draft amendment [C02] and its one-page design [C03]. Nothing runs; you read files on this PC only.
- Paper sentence: "Each registered Wayformer development reading differs between the formal batched forward and the per-action single-sample forward by at most b, and its reading relative to 0 and Delta is unchanged."
- The amendment carries three clauses the owner ruled at 21:52 [C04]: batched formal ledger plus a single-sample certificate ledger; the strict two-direction band ranges of the CL772 supplement section 3 with ruling r2 S1 [C05][C06]; the tie clause (a) of the CL775 handoff [C07], with its scope sentence. Three further choices are the reviewer's and are not ruled: batch 128 within a window with the actual tail batch (amendment section 1 item 1); the held-out certificate ledger (section 7); WOMD left outside the amendment (section 8).

## 1 Files to read (all of them, in full, before answering; nothing outside this list)

- [C02] draft amendment; [C03] design page.
- [C08] frozen Wayformer nuPlan plan v1.0; [C09] its Amendment 01. Lines the draft cites: 3, 72, 276, 308, 342, 414, 500.
- [C10] AutoBot reading rule CL716; [C05] CL772 supplement (section 3 and the acceptance table, section 5); [C06] rulings 19:36 r2 (section 3, S1); [C07] CL775 handoff.
- [C11] CL715 final report, the tie-case lines around line 207; [C12] `cl715_b_top1diff.py`, the reach condition at line 74.
- [C13] schedule addendum 01 (card-hours); [C14] acceptance record of the CL775 handoff, r3.

## 2 Questions

1. Does each section of the draft state what the owner ruled at 21:52 [C04], no more and no less? Name any ruled element missing, and any element written as normative that the ruling does not cover (other than the three reviewer choices listed in section 0).
2. Strict range (draft section 5): is it the same construction as the CL772 supplement section 3 and S1, with nothing dropped (the se and q terms, both directions, reproduction first, undefined stops)? Is the draft's short form unambiguous without the supplement, or must it restate the formulas?
3. Tie clause (draft section 3): is the reach condition correct for Wayformer, whose Top-1 is the first highest of six mode probabilities (plan line 308)? Is "the largest absolute difference of that action's six mode probabilities" the right vector? Does the clause leave any Top-1 change that is neither counted nor failed?
4. Certificate (section 4): does each inequality follow from the triangle inequality on the 30-frame mean loss, for the abstain case too? Any case where it certifies wrongly?
5. Can each check in the draft fail when its property is false? Name any check that cannot fail.
6. The three reviewer choices: for each, is it sound, and is anything in plan v1.0 or Amendment 01 against it (for batch 128 within a window: lines 276, 414 and 500; for section 7: lines 331 to 345 and the 7b items)?
7. Do the four outcome rows (section 6) give four different paper sentences, and are the "may not write" cells right?
8. List any fact a reviewer would need to answer these questions that the files above do not give.

## 3 Answer format

One file `REVIEW_CL779_CODEX.md` in `D:\Codex\2026-10-23\task-5\cl779_wayformer_amendment_03_packing\`. Verdict first: CLEAN, or REVISE with items marked MUST (would put a wrong or unfailing clause into a registration), SHOULD, NIT. Each item cites `file:line` of what you read, and for a MUST gives the concrete counter-example or derivation. Do not edit the draft or any other file. Stop after writing the review.

## 4 Rules for this session

- Read the files listed in section 1 and no others (rule 13). If a cited line points to a file that is not listed, stop and ask.
- Subagents may be used; any conclusion of an agent that enters the review is re-derived by you from the cited lines; list the agents' tool calls (count, tools, any path outside section 1).
- Do not open any truth, label, sealed or held-out file; none is needed.
- When unsure whether a question touches a ruled matter, say so in the review instead of guessing.

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r1.md | 5485e10d159067035b8f4591c503af38a05f3c03af2de64f36a6d3f0f2b92d3e
C03 | sha | T5\cl779_wayformer_amendment_03_packing\DESIGN_WAYFORMER_AMENDMENT03_PACKING_20261129.md | a1d5587a8c4545772621f26d9f609039ea2c6e9a3abecf570440235ffc6a58fc
C04 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2152_wayformer_cert_supp04_r2.md | 3 | contains "Wayformer 评估照日程补充 01 改成批量前向加单样本证书，两个数据集都做"
C05 | sha | T5\cl772_cl715_rulings_1936_supp02\DISPATCH_CL772_CL715_SUPP02_REBUILD_AND_BAND_BOUNDS_r2.md | 8db79d0dab2a5ebd2d3c13e2ca85c8f57b927d23048c4710028d8507de35f3df
C06 | sha | T5\cl772_cl715_rulings_1936_supp02\RULINGS_2026-11-29_1936_cl715_r2.md | 2773cd162d191fd58fe2dae19cdddde109882875315646419a23bcf2eea582f9
C07 | sha | T5\cl775_cl715_close_rulings_2213\HANDOFF_CL775_PACKING_CLAUSES_WAYFORMER_MTR.md | da2f5033c28475e3124008f4daca6f8b86cbaf3f5ec6c37a971b048242423fc4
C08 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C09 | sha | T5\wayformer_plan_amendment_01\AMENDMENT_01_WAYFORMER_NUPLAN_v1_0.md | 756e5335b1564ba310a140b7e929b4215e99ac495313c93bc7ecd18902d0a1df
C10 | sha | T5\cl716_batch_position_answers_gate\READING_RULE_CL716_PACKING_CERTIFICATE.md | a0d1b29aea0ddd00822f5c08453a7be8c27d34dcb5dd035f4199fa5490375b83
C11 | line | T5\cl715_autobot_single_sample_ledger\REPORT_CL715_FINAL_20261129.md | 207 | contains "边距 正式 2.98e-08、单行 0.0000"
C12 | line | T5\cl715_autobot_single_sample_ledger\code\cl715_b_top1diff.py | 74 | contains "reach = margin <= 2.0 * maxdp"
C13 | sha | T5\cl722_mtr_trial_dispatch\SCHEDULE_ADDENDUM_01_WAYFORMER_BATCHED_WITH_CERTIFICATE.md | 53a8c3639a2b6f15879b8617ed83342d04e5eea39a60f57200add18388dc903e
C14 | sha | T5\cl722_mtr_trial_dispatch\ACCEPT_CL775_HANDOFF_PACKING_CLAUSES_r3.md | e7e1207831e16dd5e503cb548083f2ef7002f97760aabb32996b612924f4d7ca
```
