# CL807 review (r2; replaces the unsent r1): production dispatch for Wayformer noise controls and the B10 synchronised permutation gate (to the Codex session that wrote CONFIRM2_CL805_CODEX.md)

Tier 2 - if this is wrong, the Wayformer noise-control code is built on a wrong binding or a gate that cannot fail before about 60 to 80 GPU hours of forwards; recovered before the dispatch is sent.
Action: read-only
Written 2026-11-30 19:49 by the reviewer session "Wayformer装批修订审查" (Claude). To: the Codex session that delivered `CONFIRM2_CL805_CODEX.md` [C01]. Check discipline [C02].

## 0 What is under review

The dispatch [C03] (Chinese) asks the CL788 executor to build the Wayformer-bound version of the frozen CL286 noise-control production code with Amendment 04's re-sorted version S, to build the B10 synchronised permutation gate and the full-ledger rank check, to pass every label-free gate, to rehearse on four windows of one checkpoint, and to stop before the full forwards. It authorises no label access and no full run.

## 1 Read scope

Read in full: [C03]; Amendment 04 r5 [C04] sections 2 and 3; the plan v1.0 [C05] lines 136, 261 to 280 and 318. Read the gate definitions of the frozen specification [C15] section 4 (P, T, U, K, R, V, seventh and eighth gates) and section 3. Read the bound code the dispatch names, so that your review rests on the code and not on the dispatch's description of it: [C06] to [C11], and [C12] to [C14] from the Wayformer ledger package. Open read-only any other file a claims line of [C03] cites. Use `Get-FileHash -LiteralPath`. No truth, label, sealed, held-out data, confirmation or access-log files, no folder whose name contains `judgement` [N01].

## 2 Questions

1. Does the dispatch conflict with the plan, the noise registration as applied by the plan, or Amendment 04, or leave a choice that changes a registered computation to the executor?
2. Section 1 item 6 lists four places where the re-sorted version S needs more than a change of constants (position-wise checks of gate T, the independent reference, the N2 ledger of S, the constructed part of the seventh gate). Is any other place in [C06] to [C11] or in the specification that compares or keys by slot position, and that S would break, missing from that list?
3. Given the bound code, are the listed substitutions (section 1 item 1) complete for a 31-slot model: is any AutoBot-specific constant, count, slot layout or packing rule in [C06] to [C11] not covered, and is any listed substitution wrong (for example the N1b angle count, the batching, or the N2 action engine)?
4. For each gate the dispatch requires (P, T, U, K, pseudo-truth, R, V, zero-amplitude S = R, the S check, the synchronised gate with its witness, the rank check): can it fail when its property is false, and which pipeline fault would still pass it?
5. Is the rehearsal (section 2) in the real order and process layout of the later full run, and does it reach every code path the full run uses (S and R, N1, N1b, N2, sealing)?

## 3 What counts as MUST

A MUST shows a conflict with a registered rule, a registered computation left to the executor's choice, a missing or wrong substitution, a gate that cannot fail when its property is false, or a rehearsal that misses a path of the full run. Give each its counter-example or derivation with `file:line`. Engineering details the executor can settle inside the stated constraints are NIT.

## 4 Answer

One file `REVIEW_CL807_CODEX.md` in `D:\Codex\2026-10-23\task-5\cl807_wayformer_noise_production\`. First line CONFIRMED or REVISE. Do not edit any file. Stop after writing.

```claims
N01 | nocode | read restrictions for the reviewer, not a statement about code
C01 | sha | T5\cl805_wayformer_amendment_04\CONFIRM2_CL805_CODEX.md | 662b88201876382622f79f7f5ac0b04be883354e64801a119c4d353c315cb4c8
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl807_wayformer_noise_production\DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r2.md | 7744765d41ed1335a168edf5e33327e0950c8d3a5e1e23c8c6a38ccb004d9433
C04 | sha | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | b3c1b3b3abc43912f37a3bf4b87448433035652edc1f6d70a8f6e063f4e73ffa
C05 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C06 | sha | T5\cl286_noise_controls_execution\stageB\code\cl286_forward.py | 713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2
C07 | sha | T5\cl286_noise_controls_execution\stageB\code\cl286_gates.py | 8c8892bdd0a1dea06bff8d487fb1783376f41fcc552763f14abeccbd77bcd535
C08 | sha | T5\cl286_noise_controls_execution\stageB\code\cl286_gpu.py | 728a5ff4ff484a9db9321e710b6c978e68ad78f1f5065b0d95504469ed781e2e
C09 | sha | T5\cl286_noise_controls_execution\stageB\code\cl286_constructed.py | 4bce4301396bd8fa97f7f4957c21142c98af8796b872c3476fbdd8ffdd9af0f6
C10 | sha | T5\cl286_noise_controls_execution\stageB\code\cl286_rinv.py | bf75c99affa9febe2b9f10022b2f86daa3295523cd20532fecc9bc48b26b78a7
C11 | sha | T5\cl286_noise_controls_execution\stageB\code\tests\cl286_reference.py | cde91487e0b1e48f22e5c06c1a569a9fe005e84bc4432d570576636559da7c69
C12 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C13 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C15 | sha | T5\cl286_noise_controls_execution\SPEC_CL286_v0_3.md | 4f7030b3da600d0a5a2902ab0b4b50794edc15d0c817beb274ae0cd2d963c3a7
C14 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\adapter.py | 21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a
```
