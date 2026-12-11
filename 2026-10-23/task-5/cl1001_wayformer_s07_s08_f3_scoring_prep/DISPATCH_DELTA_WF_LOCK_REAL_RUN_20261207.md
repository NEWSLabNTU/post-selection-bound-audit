# Δ_WF lock, real run | release of the P6 lock script on the three seeds' real formal registered-scoring outputs, once seed 08's registered scoring has finished

Tier 3 - if this is wrong, Δ_WF is fixed from rows other than the native S0 rows of the three registered systems, or from scoring outputs other than the real formal ones, and every Wayformer policy gain is later read against it; once a policy gain has been viewed, a corrected Δ_WF can no longer be locked blind; recovered by: nothing here opens a policy gain, and until one is opened the script recomputes the same values from the stored outputs [N01].
Action: release [delta_wf_lock.py 0f2ec47c… C01] (one real run on 241, CPU, after the synthetic run of section 1)
- Recipient: the CL1001 executor session, through the owner; it holds the script, its test, the 241 lock root and the seed roots [C02][N01].
- Inputs: the registered rule [C03]; the owner's order and request [C04][C05][C06]; the script, its test and the test output [C01][C07][C08]; the registered aggregator [C09][C10]; seed 06's real formal receipt and scoring request [C11][C12][C13][C27]; the real formal receipts of seeds 07 and 08 from their signed scoring runs [N02].
- Write targets: `/home/thsxw/cl1001_delta_wf_lock_01` on 241 and this folder on the PC (access block). Downstream use: the lock JSON fixes Δ_WF; supplement 02's placebo reads start from it [C14]; I gate it together with the 07 and 08 scoring deliveries before any policy gain is opened [N01]. Possible spend: CPU minutes on 241; no GPU, no forward, no truth read, since the script reads scoring outputs and no labels [N01].

Written 2026-12-07 19:18, session 「Wayformer 装批修订审查（6）」 (reviewer), skills release `T5\cl635_skills_release_active` [C15], reviewer tools v6 r3.

## 0 What is settled

1. Rule: Δ_WF = 0.01 × the arithmetic mean of the three registered Wayformer systems' (20261006, 20261007, 20261008) dev native S0 Top-1 ADE day-equal means, in mm, locked before any Wayformer policy gain is viewed, compared at full precision and displayed to three decimals [C03]. The script forms the mean as the AutoBot lock did [C16][C17] and displays three decimals [C18].
2. Order, as the owner agreed: the 07/08 F3 and registered scoring, then the Δ_WF lock, then policy gains [C04][C05].
3. CL1001 left the real lock run outside its scope [C19] and said it waits for a later one-line release from me [C20]. This file is that release; I found no other lock dispatch in this line's folders [N01]. The owner asks for it now, to run once seed 08's registered scoring has finished [C06].
4. My decision: the lock runs as soon as the real formal receipts of 07 and 08 exist with status passed; it does not wait for my gate of the 07 and 08 scoring deliveries. I gate those deliveries and the lock output together, before any policy gain is opened. Reason: Δ_WF uses S0 rows alone and no policy gain is visible before my gate, so a fault I find there is repaired by a rerun that stays blind to every policy gain [N01]. Rejected: waiting for my gate of 08's scoring first, which adds a round near midnight and protects nothing the later gate does not [N01].
5. No new design: the rule is frozen in plan v1.0 [C03]. This release goes into the 07/08 cross-family final review with their WALK and EVIDENCE [N01].

## 1 Before the real run

1. The P6 synthetic run CL1001 asked for: the same script bytes and the same aggregator on 241, on the formal scoring outputs of seed 06's full paired rehearsal and of the 07 and 08 P4 rehearsals; both paths agree and the JSON is written [C21][N02]. It is the first run of the script on files the registered scoring entry wrote; the constructed tables of the P6 test do not show that it parses them [C08][N01].
2. The real config, written and its digest recorded before the run [N02]:
   - aggregator: `/home/thsxw/cl131/cl149_gate/ego_scorer.py`, digest 2c422b83… [C09][C10];
   - seed 06: the formal-role RECEIPT.json, ACTIONS.jsonl and WINDOWS.jsonl under the destination of seed 06's real scoring request [C12]; the receipt's digest equals the PC copy 309dacb5…, whose status is passed [C11][C27], and formal_sha256 is that request's formal digest, which the receipt also carries [C13][C28];
   - seeds 07 and 08: the same three files under the destination their signed scoring requests name, and formal_sha256 from the same requests [N02].

## 2 Real run

1. Start: once seed 08's real registered scoring has written its formal receipt with status passed, and seed 07's has too; one CL1001 process at a time on 241, as your own plan sets [C22][N02].
2. One run on 241, CPU, under nice 15 and ionice best-effort level 7 [C23]: `delta_wf_lock.py CONFIG CONFIG_SHA256 OUT.json`, with OUT.json in a new folder under `/home/thsxw/cl1001_delta_wf_lock_01` [N02].
3. Apart from the script and digest computations, no person and no other program opens a formal ACTIONS or WINDOWS file, an INVALID_WINDOWS file, a radii receipt or an F3 output of any seed [C20][N02].
4. The JSON and the script's stdout line come to the PC, into `records\delta_wf_lock_real_01` of this folder; recording the JSON's digest there is supplement 02's start condition [C14][N02]. The JSON holds the three means and counts, their mean, Δ_WF and the input digests, and no number from a non-S0 row [C24].
5. A STOP from the script: report its line; no edit and no second run without my written ruling [N02]. A receipt with status owner_disposition_required stops it [C25][C26]; that goes to the owner through me [N01].

## 3 Delivery

The synthetic run's JSON and stdout; the real config and its digest; the real JSON, its digest and stdout; clock times; the ssh_log numbers. One delivery [N02].

## 4 Outside this dispatch

- Opening any policy gain or any number from a non-S0 row [N02].
- A second real run [N02].

## 5 Step 0, step 1 and stop items

Step 0: the CLAIMS receipt beside this file ends in RESULT: PASS and records the digest of the bytes you received; name any file that contradicts a reason in sections 0 to 2, and stop on a contradiction backed by a file [N02].
Step 1, read-only, reported with the delivery: df for the lock root; the script's digest on 241 equal to C01 [N02].
Stop: the synthetic run stops or its two paths differ; a receipt not passed or a digest that differs; a write outside the access block [N02].

```access
READ   | pc  | T5\cl1001_wayformer_s07_s08_f3_scoring_prep
WRITE  | pc  | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\*
READ   | pc  | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\real_score_06_01
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py   # the 241 wrapper, executed on the PC
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw/cl812_s06_rehearsal_01
READ   | 241 | /home/thsxw/cl812_s07_rehearsal_01
READ   | 241 | /home/thsxw/cl812_s08_rehearsal_01
READ   | 241 | /home/thsxw/cl812_s06_production_01/real_score_06_01   # by the lock script and digest computations alone
READ   | 241 | the real scoring roots of seeds 07 and 08 as their signed scoring requests name them   # by the lock script and digest computations alone
READ   | 241 | /home/thsxw/cl131/cl149_gate   # the registered aggregator, ego_scorer.py
WRITE  | 241 | /home/thsxw/cl1001_delta_wf_lock_01
RUN    | 241 | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\exec\delta_wf_lock.py
FORBID | 241 | /home/thsxw/cl812_s06_production_01/real_f3_06_01
FORBID | 241 | /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5
```

```claims
C01 | exec | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\exec\delta_wf_lock.py | 0f2ec47ce3b2768c03f7ff23df55b637e3ab1c0b1929e815c4cacb0472184e4e
C02 | line | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\ACCEPTANCE_PLAN_CL1001_PART_A_r1.md | 8 | contains "exec/test_delta_wf_lock.py"
C03 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 312 | contains "必须在查看任何 Wayformer 策略收益前锁定，比较用全精度，展示用三位小数"
C04 | line | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\LEDGER_EXCERPT_20261206_1215_1242_2340.txt | 6 | contains "07/08 的 F3 与登记打分 → 锁 Δ_WF →"
C05 | line | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\LEDGER_EXCERPT_20261206_1215_1242_2340.txt | 11 | contains "同意，到时候按计划进行"
C06 | line | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\OWNER_REQUEST_DELTA_WF_LOCK_DISPATCH_20261207_REVIEWER_COPY.txt | 4 | contains "在 08 登记打分完成后即可执行"
C07 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\exec\test_delta_wf_lock.py | 109784f594feda66ebe376d140f988cbec7f2b8a19fc53470716242d4cad9c09
C08 | output | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\P6_TEST_01_OUTPUT.txt | regex overall PASS | exactly 1
C09 | output | T5\cl812_wayformer_s06_dev_scoring_prelaunch\records\S03_INPUTS.json | regex /home/thsxw/cl131/cl149_gate/ego_scorer\.py | exactly 1
C10 | sha | T5\cl162_policy_pipeline_code\code\inputs\scorer\ego_scorer.py | 2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5
C11 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\real_score_06_01\primary\formal\RECEIPT.json | 309dacb555fa5d74afb9ff09e86c362918c0d7b4ca81cf13f068d23f7c5ff4e2
C12 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\real_score_06_01\request.json | 31 | contains "/home/thsxw/cl812_s06_production_01/real_score_06_01/primary"
C13 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\real_score_06_01\request.json | 7 | contains "0010142df508811959bb2d0f31118ce3bbcdfcd62e6c643bd2a23e0ef51aff95"
C14 | line | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\SUPPLEMENT_02_CL1001_PLACEBO_READS_UNDER_OWNER_RULE.md | 21 | contains "the real Δ_WF lock run has written its JSON"
C15 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C16 | line | T5\cl183_seed1_cross_seed_and_slices\cl183_delta.py | 24 | contains "out['mean_of_three_mm'] = sum(means) / 3.0"
C17 | line | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\exec\delta_wf_lock.py | 145 | contains "mean = sum(means) / 3.0"
C18 | line | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\exec\delta_wf_lock.py | 148 | contains "delta_wf_mm_display=f'{delta:.3f}'"
C19 | line | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\DISPATCH_CL1001_WAYFORMER_S07_S08_F3_SCORING_PREP.md | 70 | contains "Any real development opening, unlock signature, log reservation, and the real lock run"
C20 | line | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\DISPATCH_CL1001_WAYFORMER_S07_S08_F3_SCORING_PREP.md | 59 | contains "a later one-line release from me, once the third seed's scoring is accepted"
C21 | line | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\DISPATCH_CL1001_WAYFORMER_S07_S08_F3_SCORING_PREP.md | 58 | contains "Synthetic run: on the full paired rehearsal outputs of seed 06"
C22 | line | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\PLAN_PART_B_ADDENDUM_04.md | 15 | contains "one CL1001 process at a time on 241"
C23 | line | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\DISPATCH_CL1001_WAYFORMER_S07_S08_F3_SCORING_PREP.md | 63 | contains "under nice 15 and ionice best-effort level 7"
C24 | line | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\exec\delta_wf_lock.py | 9 | contains "Only S0 rows enter any number"
C25 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\score_mask_01\registered_scores.py | 117 | contains "receipt.update(status='owner_disposition_required'"
C26 | line | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\exec\delta_wf_lock.py | 48 | contains "if receipt.get('status') != 'passed':"
C27 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\real_score_06_01\primary\formal\RECEIPT.json | 1 | contains "passed"
C28 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\real_score_06_01\primary\formal\RECEIPT.json | 1 | contains "0010142df508811959bb2d0f31118ce3bbcdfcd62e6c643bd2a23e0ef51aff95"
N01 | nocode | my reading, decision or recommendation; not an assertion about what existing code does
N02 | nocode | a property or instruction for the executor; not an assertion about what existing code does
```
