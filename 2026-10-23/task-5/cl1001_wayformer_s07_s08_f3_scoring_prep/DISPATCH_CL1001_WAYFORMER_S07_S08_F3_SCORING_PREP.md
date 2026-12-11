# CL1001 | Wayformer nuPlan seeds 20261007 and 20261008: seed-bound scoring entries, paired inputs on 241, full paired synthetic rehearsals, one unsigned F3-and-scoring document per seed, and the Δ_WF lock script

Tier 1 - if this is wrong, a seed's rehearsal or document binds another seed's ledger, gate receipt or checkpoint, or the Δ_WF lock reads rows other than the native S0 rows, and the owner signs on wrong bytes; recovered by: every run here uses synthetic targets in new 241 roots, no development target and no access-log entry is touched, and each real opening needs the owner's signature on a document that I gate first [N01].
Action: run [scoring_entries.py 595839d1… C01] (seed-bound revisions derived from it; synthetic targets alone)
- Recipient: the executor session the owner names, through the owner. Seed 06's F3 and scoring executor was the original CL812 executor, a Codex session [C02]; the owner wrote at 22:18 on 12-06 that Codex quota is exhausted [C03]. My recommendation to the owner is a new Claude Code session [N01].
- Inputs: the owner's agreed order [C05][C06]; plan v1.0 lines 312 and 327 [C07][C08]; seed 06's accepted entry bundle, full paired rehearsal dispatch and handoff, F3 sheet and scoring preparation [C28][C29][C32][C33][C30][C31]; the 07 and 08 deliveries [C12][C13] and the owner's include rulings [C10][C11]; the CL807 07/08 gate roots [C22]; the registered aggregator [C25][C45].
- Write targets: new roots on 241 named in the access block; this folder on the PC. Downstream use: I gate each seed's document and rehearsal; the owner signs; the two real accesses per seed then run serially on the shared development access log; then the Δ_WF lock. Possible spend: CPU and disk on 241 for two full paired rehearsals (seed 06's synthetic fixture run took 2 h 20 min 38 s [C47]) and the relay of two formal and two certificate ledgers; no GPU, no label, no truth or sealed read [N01].

Written 2026-12-07 00:07, session 「Wayformer 装批修订审查（6）」 (reviewer), skills release `T5\cl635_skills_release_active` [C46], reviewer tools v6 r3. Requested by the coordinator 「科研（5）」 for the second step of the order the owner agreed [C48].

## 0 What is settled

1. Order: the 08 certificate and the 07/08 dispositions, then the 07/08 F3 and registered scoring, then the Δ_WF lock, then policy gains [C05]; the owner agreed at noon on 12-06 [C06]. The first step ended with seed 08's DELIVERY [C13].
2. Δ_WF is 0.01 times the arithmetic mean of the three seeds' dev native S0 Top-1 ADE day-equal means, locked before any Wayformer policy gain is viewed [C07]; F3 at matched under the access gate comes first, then registered scoring [C08].
3. Seed 07's formal ledger is settled/include by the owner [C10]; seed 08's comparison is included by the owner's ruling [C11].
4. Seed 06's scoring was accepted with receipts and status alone in view [C18]. Its real scoring and F3 outputs stay unopened until the real lock run reads them [N02].

## 1 One signed document per seed

Each seed gets one unsigned document with two sections: F3 (purpose minimum_usability_gate) and registered scoring (purpose scoring), with a purpose-specific unlock draft and a log transaction of its own for each [N02].

My reading, for the owner to decide by signing: the plan fixes the order F3, then scoring, and does not ask for two signing rounds [C08]. Seed 06 had two rounds because its scoring mask was decided separately before the second access, without blocking F3 [C17]; its WALK and its F3 sheet therefore asked for a separate scoring decision after F3 [C14][C16]. For 07 and 08 the scoring entry is the one already used for seed 06's accepted scoring [C29][C18]. The scoring section states three conditions [N02]:
1. Scoring starts after the F3 log transaction has reconciled and the F3 receipt passes; the plan's pass rule is each comparison's mean and two-sided 95% upper endpoint strictly below zero [C53], and the entry refuses to score on an F3 receipt that has not passed [C54].
2. The final scoring request differs from the signed draft in the F3 receipt reference and the release fields, and in nothing else [N02].
3. A failed or uncomputable F3, an ambiguous reserved exit, or an unreconciled log returns to the owner, and scoring does not start [C16][N02].

The owner may sign the F3 section alone and the scoring section later; the document supports both [N01].

## 2 Order of work

1. Step 0 and step 1 (section 6).
2. Seed 07 first; seed 08 follows without waiting for my gate on 07 [N02].
3. Per seed: the seed-bound bundle (P1); relay and paired inputs on 241 (P2); production A1 for the seed (P3); the full paired synthetic rehearsal (P4); the unsigned document (P5).
4. The Δ_WF lock script and its synthetic run (P6), in parallel with item 3.
5. Deliver each seed as soon as its document is ready.

RANK and B10. The F3 entry refuses to open without the seed's production RANK and B10 receipts, bound to its seed, checkpoint, formal ledger, cache and window set [C20][C19]. CL807 writes them in the access phase of its GPU chain [C23][C24], into the gate root's records folder [C22]. At its 23:29 reading on 12-06 the 07 CPU gate shards were still running [C40]; the 08 GPU chain follows 07 production under the CL807 dispatch [C41]. Until a seed's real receipts exist, run P4 with constructed receipts inside the rehearsal root, which the entry admits in synthetic mode [C49]. Once the real receipts exist, run A1 and F3 again on synthetic targets with the real receipts, and deliver that run too [N02].

## 3 Properties

For each property the executor writes the check, one case that must pass and one single-field case that must fail [N04]; the plan rows and their digest are recorded before the first run [N02].

**P1 Seed-bound bundle.** The bundle for seed s is the module set that ran seed 06's real F3 and real scoring [C28][C29], with every seed-specific constant changed to seed s and no other change. In dev mode the entry refuses any other seed's formal ledger or checkpoint [C21][C19]. Search every file type in the bundle for seed constants and deliver the diff against seed 06's modules [N02]. Must fail: the seed-07 bundle given seed 06's formal ledger in dev mode [N04].

**P2 Paired inputs.** Formal ledger, certificate ledger, packing comparison, settled/include disposition and final checkpoint identity each equal the artefact and digest in the seed's DELIVERY [C12][C13]. Cache, group map, F3 sources, matched-window sources and registration: reuse seed 06's bindings when their producers show nothing seed-specific; otherwise rebuild with the same producer for this seed and report [C30][N02]. RANK and B10 are the seed's production receipts from its CL807 gate root, each checked against its own fields and the seed binding [C20][C22]. The relay keeps no ledger payload on the PC, verifies every file at the receiver, and follows supplement 09's payload-log practice [C37][C34]. Must fail: seed 06's RANK receipt presented with seed 07's formal ledger [N04].

**P3 Production A1.** A1 for seed s is computed on 241 from the seed's formal ledger without opening any H5. Record its matched-identities digest, compare it with seed 06's, and report any difference with its cause [N02].

**P4 Full paired rehearsal.** On 241, CPU, synthetic targets, a fresh private run root per seed: A1, F3, then scoring over both full ledgers, as seed 06's full paired rehearsal ran [C32][C33]. Deliver window coverage for both ledgers against 2,915 windows each [C33], the ORDER sequence, both score receipts, both radius receipts, the paired packing disposition, and the primary-backup comparison [C33][N02]. Must fail: scoring with an F3 receipt whose passed field is false [N04]. Must fail: the certificate INDEX of the other seed [N04].

**P5 Unsigned document.** One per seed, built on seed 06's F3 sheet and scoring preparation [C30][C31]: a static bindings table with full digests and a side-by-side reconciliation, release fields left blank, seed 06's one-use accounting rule carried over word for word [C52], the two sections and three conditions of section 1, and the two unlock drafts. Status UNSIGNED / HOLD; it comes to me first, and the owner signs after my gate [N02].

**P6 Δ_WF lock script.** It reads the three seeds' formal scoring outputs and checks that each RECEIPT is passed and that ACTIONS and WINDOWS match the receipt's digests [C26]. It takes the native S0 row of each scorable window, one row per window. It aggregates through the registered aggregator in the same call the ported CL152 kernel makes: window, then recording, then vehicle-day, equal day weight, NA windows removed [C25][C45]. It computes the three means, their arithmetic mean and 0.01 times that mean at full precision, as the AutoBot rule did [C27][C07]. It recomputes the three means by a second, independent path and stops on any difference [N02]. It writes one JSON with the three means and their window, recording and day counts, the mean, Δ_WF and its repr, every input digest and its own digest, and nothing taken from a non-S0 row [N02].
- Must fail: a constructed table on which the window mean and the day-equal mean differ, given to a variant that averages windows [N04].
- Must fail: a receipt whose status is not passed [N04].
- Must fail: a variant that counts a row other than S0 [N04].
- Must fail: a seed missing or repeated [N04].
- Synthetic run: on the full paired rehearsal outputs of seed 06 [C33] and of seeds 07 and 08 from P4 [N02].
- Real run: a later one-line release from me, once the third seed's scoring is accepted. It runs once, and nobody opens a formal ACTIONS or WINDOWS file of any seed before it [N02].

## 4 Resources

- 241 carries other lines' CPU and disk work; MTR WOMD resumed there at 21:33 on 12-06 as a0011 [C50]. Run one rehearsal process at a time, CPU alone, under nice 15 and ionice best-effort level 7 [N02].
- SSH to 241 through the original ssh_log.py at low frequency: put a step's commands into one call and read status at most every 15 minutes [C35][N02].
- df before any write on 241. Report each write root's filesystem and mount source. Stop if a seed's planned writes (ledger copies and rehearsal outputs, primary and backup) exceed half of that filesystem's free space; the two seeds' sets then leave room for the other lines on that disk [N02].
- 142 is read through ssh142.py [C36], read-only and at low frequency. The MIG launch line on 142 belongs to the CL462 continuation [C51].

## 5 Outside this dispatch

- Any real development opening, unlock signature, log reservation, and the real lock run [N02].
- The T3 and changed-batch controls on the 07 and 08 final checkpoints, which the plan asks for on every seed [C09]: I send those to the CL462 continuation in a supplement [N01].
- WALK and EVIDENCE for 07 and 08 and their cross-family review: my work after your delivery, as for seed 06 [C55][N01].

## 6 Step 0 and step 1

Step 0:
1. The CLAIMS receipt beside this file ends in RESULT: PASS and records the digest of the bytes you received; otherwise stop [N02].
2. For each reason in sections 0 to 3, name any file or observed state that contradicts it; stop on a contradiction backed by a file or raw output [N02].
3. Read before acting: seed 06's full paired dispatch and handoff [C32][C33], its F3 sheet and scoring preparation [C30][C31], its real F3 and scoring transaction scripts [C38][C39], supplement 09 [C37], and the modules named in the candidate manifest [C28] [N02].

Step 1, read-only, reported together: df and mount source of each 241 write root; whether seed 06's 241 roots hold the modules the manifest names [C28]; whether the 07 and 08 artefacts on 142 match their DELIVERY digests [C12][C13]; the byte sizes of the four ledgers; whether the 07 and 08 production RANK and B10 receipts exist yet [C22] [N02].

## 7 Acceptance plan and delivery

The plan has one row per property P1 to P6, each with the check script and its digest, the value it checks for and where that value comes from, a passing case and a single-field failing case; record its digest before its first run [N02]. Deliver per seed: the step 1 readings, the P1 diff, the plan and its digest, the relay record, A1, the rehearsal outputs and receipts (and the rerun with real RANK and B10 if it came later), the unsigned document with its CLAIMS receipt, and actual times. Deliver P6 with its synthetic output. Reports pass the v6 commit gate [N02].

## 8 Stop items

- A step 1 field differs from its DELIVERY or manifest digest [N02].
- The P1 diff touches anything beyond seed constants [N02].
- A must-fail case passes [N02].
- The df rule of section 4 [N02].
- Work that would need a write outside the access block, or any step that would open a development H5 [N02].

SUPERSEDED-OK OWNER_RULING_S08_INCLUDE_20261206.txt OWNER_RULING_S08_INCLUDE_20261206_PROVENANCE.txt is the reviewer's provenance note for the same ruling, not a revision of it; the ruling file holds the owner's words.
SUPERSEDED-OK ssh_log.py ssh_log_cl447_s15.py is a retired copy kept as evidence and is not used; the original ssh_log.py is the 241 wrapper.

```access
READ   | pc  | T5\cl1001_wayformer_s07_s08_f3_scoring_prep
WRITE  | pc  | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\*
READ   | pc  | T5\cl812_wayformer_s06_dev_scoring_prelaunch
READ   | pc  | T5\cl788_wayformer_ledger_stage_b
READ   | pc  | T5\cl807_wayformer_noise_production
READ   | pc  | T5\wayformer_posttraining_ports
READ   | pc  | T5\cl183_seed1_cross_seed_and_slices\cl183_delta.py
READ   | pc  | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py   # the 241 wrapper, executed on the PC [C35]
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py   # the 142 wrapper, executed on the PC [C36]
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
NOWRITE | pc | T5\cl149_seed2_usability_gate   # the shared development access log; no entry in this dispatch
READ   | 142 | /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007
READ   | 142 | /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008
READ   | 142 | /tmp3/thsxw_wf/cl807/s07_gates_r1/records
READ   | 142 | /tmp3/thsxw_wf/cl807/s08_gates_r1/records
READ   | 241 | /home/thsxw/cl812_s06_rehearsal_01
READ   | 241 | /home/thsxw/cl812_s06_production_01
READ   | 241 | /home/thsxw/cl788/full01_20261130_s05/full/cache
READ   | 241 | /home/thsxw/cl131/cl149_gate
READ   | 241 | /home/thsxw/cl131/formal_s20261007/code
WRITE  | 241 | /home/thsxw/cl812_s07_rehearsal_01
WRITE  | 241 | /home/thsxw/cl812_s08_rehearsal_01
WRITE  | 241 | /home/thsxw/cl1001_delta_wf_lock_01
RUN    | 241 | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\scoring_entries.py   # seed-bound revisions derived from it, synthetic targets
FORBID | 241 | /home/thsxw/cl812_s06_production_01/real_f3_06_01
FORBID | 241 | /home/thsxw/cl812_s06_production_01/real_score_06_01
FORBID | 241 | /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5
```

```claims
C01 | exec | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\scoring_entries.py | 595839d1b46373b0f402af439befdbb0f1d8bb227ab4276b57304784fd8fbe5d
C02 | line | T5\cl969_handoff_keyan_3\HANDOFF_CL969_KEYAN_3.md | 112 | contains "原 CL812 执行方（Codex"
C03 | line | T5\cl997_heldout7b_approval_package\OWNER_MESSAGE_2026-12-06_2218.txt | 2 | contains "codex额度耗尽"
C05 | line | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\LEDGER_EXCERPT_20261206_1215_1242_2340.txt | 6 | contains "次序第 4 步改为：08 证书与 07/08 处置 → 07/08 的 F3 与登记打分 → 锁 Δ_WF → 打开 06 策略收益"
C06 | line | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\LEDGER_EXCERPT_20261206_1215_1242_2340.txt | 11 | contains "同意，到时候按计划进行"
C07 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 312 | contains "Δ_WF = 0.01 × 三颗登记的 Wayformer 系统"
C08 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 327 | contains "依访问门在 matched 作 F3，再按登记打分"
C09 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 72 | contains "固定置换与改批测试每颗末轮 checkpoint 均做"
C10 | line | T5\cl807_wayformer_noise_production\records\OWNER_MESSAGE_2026-12-06_S07_GATES.txt | 2 | contains "settled/include"
C11 | sha | T5\cl788_wayformer_ledger_stage_b\records\OWNER_RULING_S08_INCLUDE_20261206.txt | 855f5929008e3ba49d0f3ebad143edc5fb59a71ab0ae50f398bf838f1d6d404f
C12 | sha | T5\cl788_wayformer_ledger_stage_b\records\S07_DELIVERY_20261206.json | cd018fd14de36df110050d3cab096634a37b366cf8da608b7fda668f7c005d84
C13 | sha | T5\cl788_wayformer_ledger_stage_b\records\s08_disposition_142_copies_20261206_02\DELIVERY.json | c3e934b67efe7770ce98ce75d740edd2a9d354abded27f3e43a2df8633764fe4
C14 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\WALK_CL812_S06_DEV_r3.md | 17 | contains "After a real formal F3 pass and owner authorization"
C16 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\UNSIGNED_CL812_S06_MINIMUM_USABILITY_GATE_r2.md | 72 | contains "Later scoring requires a reconciled real formal F3 pass and a separate decision"
C17 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\OWNER_MESSAGE_S06_20261205.txt | 6 | contains "第二次访问前单独审定，不挡 F3"
C18 | line | T5\cl983_keyan3_gate_wayformer_s06_scoring\GATE_CL983_WAYFORMER_S06_SCORING.md | 9 | contains "回执里只有摘要与状态，我没有看到策略收益"
C19 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\preconditions.py | 36 | contains "binding = dict(seed=20261006"
C20 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\preconditions.py | 41 | contains "for gate in ('RANK', 'B10'):"
C21 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\scoring_entries.py | 63 | contains "production requires the registered 20261006 formal ledger and checkpoint"
C22 | line | T5\cl807_wayformer_noise_production\code\run_cl807_s07.py | 124 | contains "json_new(self.records / f'{scope}_{name}.json', data)"
C23 | line | T5\cl807_wayformer_noise_production\code\run_cl807_s07.py | 427 | contains "self.gate('B10'"
C24 | line | T5\cl807_wayformer_noise_production\code\run_cl807_s07.py | 433 | contains "self.gate('RANK', dict(types), scope)"
C25 | line | T5\wayformer_posttraining_ports\cl152_kernel.py | 237 | contains "Window -> recording -> vehicle-day, equal day weight (ego_scorer.aggregate)"
C26 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\score_mask_01\registered_scores.py | 112 | contains "receipt = dict(status='passed', ledger_sha256=ledger.sha256,"
C27 | line | T5\cl183_seed1_cross_seed_and_slices\cl183_delta.py | 1 | contains "Delta = 0.01 x arithmetic mean of the three seeds' dev S0 Top-1 ADE day-equal means"
C28 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\records\candidate_01_manifest.json | 44acb60655cc104ffe73fc8712ea430c506b0a808099cf93a0d22ce67a59920c
C29 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\score_mask_01\registered_scores.py | bec7fac511609dba68e08cc67ff7325388a13a729559b2128be338aee84ef6ec
C30 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\UNSIGNED_CL812_S06_MINIMUM_USABILITY_GATE_r2.md | 0a36b18bb0758ec8107b84869c8663e3e949348185241865c53f8da9d0b46379
C31 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\scoring_preparation\UNSIGNED_SCORING_PREPARATION_r3.md | a3ce6ee785a1ed484b96bb30b7425070fc58fde8260c1aa12c52754064d961fa
C32 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\DISPATCH_S06_FULL_PAIR_SYNTHETIC_20261205.md | 64fcfa50d97c4db2807f2790897d81d76d0adfdab11bb0c3fc6e73214b953b70
C33 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\HANDOFF_S06_FULL_PAIR_SYNTHETIC_20261205_r3.md | c7d21b0b87aa8fceef5f4dad1dc3c14de51c959945047ce8d0568afdcaaa11e4
C34 | exec | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\relay_ledgers.py | 9192c58d497bb82e51f95815d4ec3941ac3e0597703472850d2e76cd8c30c419
C35 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C36 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C37 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\SUPPLEMENT_09_CL812_RELAY_NO_PAYLOAD_LOGS.md | 058815c4801ae753fb149229f156267c71b336107ecd199426e4bb006e62269d
C38 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\real_f3_06_01\reconcile.py | 0052c2c87d0852b400cd88318526848ab94b12348b5d43c043894e52dbf3cb94
C39 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\real_score_06_01\finish_transaction.py | 9010a9bda163549ff97081c785ef90db8227a430fe316eca2ed6894ee26ecd78
C40 | output | T5\cl807_wayformer_noise_production\records\CL807_S07_SHARDS_STATUS_07_RAW.txt | regex shard_k4_of_8 pid=3524870 exit=running | exactly 1
C41 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 29 | contains "step 5 after 07's production has left the MIG"
C45 | output | T5\cl812_wayformer_s06_dev_scoring_prelaunch\records\S03_INPUTS.json | regex 2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5 | exactly 1
C46 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C47 | line | T5\cl983_keyan3_gate_wayformer_s06_scoring\GATE_CL983_WAYFORMER_S06_SCORING.md | 22 | contains "用时 2 小时 20 分 38 秒"
C48 | line | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\LEDGER_EXCERPT_20261206_1215_1242_2340.txt | 24 | contains "负责人 23:38 同意先备材料"
C49 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\preconditions.py | 45 | contains "constructed receipt outside rehearsal"
C50 | line | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\LEDGER_EXCERPT_20261206_1215_1242_2340.txt | 20 | contains "21:33 从第 25 轮检查点续为 a0011"
C51 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 7 | contains "it holds the MIG launch line"
C52 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\UNSIGNED_CL812_S06_MINIMUM_USABILITY_GATE_r2.md | 70 | contains "A successful OS open spends the access"
C53 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 318 | contains "nuPlan F3 两比较各自均值及双侧 95% 上界严格 <0"
C54 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\preconditions.py | 62 | contains "f3['passed'] is True"
C55 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\HANDOFF_S06_FULL_PAIR_SYNTHETIC_20261205_r3.md | 57 | contains "The reviewer still needs to update the 06 WALK and EVIDENCE"
N01 | nocode | my reading, decision or recommendation; not an assertion about what existing code does
N02 | nocode | a property or instruction for the executor; not an assertion about what existing code does
N04 | nonacceptance | a case in which the executor's own check must fail; the executor derives that check and its plan row from this property, so no plan row exists yet
```
