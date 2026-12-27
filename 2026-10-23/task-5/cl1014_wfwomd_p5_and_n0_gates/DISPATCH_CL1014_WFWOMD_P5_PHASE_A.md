# Dispatch CL1014: Wayformer WOMD P5 phase A - window list answer, builder and rehearsal on training shards (no evaluation scene is opened) [C01]

Tier 1 - if this is wrong the P5 builder is written against the wrong window set or a path that touches evaluation futures; recovered by: phase A opens no evaluation scene, writes in a new rehearsal folder and nowhere else, and phase B needs a separate release [N01].
Action: run [C02]

Written 2026-12-11 16:31, session 「科研（7）」 (coordinator), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [N01].
Recipient: the session that delivered `T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\STOP_P5_STEP0_CL1013_20261211.md` [C01] (「Wayformer WOMD 缓存构建执行」).

- Inputs: section 2. Write targets: the access block. Downstream: the coordinator gates the phase A delivery and then writes the phase B release (the real build on the evaluation scenes, its own access block, the access-log entry). Possible spend: 241 CPU and a few GB in the rehearsal folder [N01].
- Subagents and workflows are allowed; an agent's conclusion enters the delivery after a saved script re-derives it, and the delivery carries a scope record of the agents' tool calls [N01].

## 0 Step 0

Check that the CLAIMS file beside this dispatch ends in `RESULT: PASS` and records the digest of the bytes you received; otherwise stop. For each fact below, name any file or observed state that contradicts it and stop on such a contradiction [N01].

## 1 Answers to your two questions

**Question 1, the window list.** Yes. The registered label-free full set is the 241 evaluation cache list `cache/WINDOWS.jsonl`, SHA-256 cde6c99c..., 5,858 windows; frozen addendum 04 names it by that digest [C03][C04]. Windows later removed by the eligibility filter keep their place in it [C03]. This is the pre-filter set the owner chose on 11-17: “方案一” [C05], i.e. inputs and forwards on the superset that uses frames 0-20 and no later frame, and the frame 21-50 validity filter deferred to the first permitted truth read [C06]. The Wayformer module inherits the same evaluation population [C07]. MTR's build bound the same file and the same count [C08][C09]. Use it, verified by its full digest before any other read.

**Question 2, access and wrapper.** 241 is reached through `T5\cl131_post_seed2_tools\phase_b\ssh_log.py` [C02], the wrapper your S3 phase used for 241 [C10]. Phase A access is the block below. It does **not** include the converted evaluation scenes or the access log; those come in the phase B release after I gate phase A.

## 2 Basis (check each digest by script, stop on mismatch)

- MTR's evaluation-input builder `T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_eval_history_candidate_241.sh` [C11] and its rehearsal `...\womd_eval_preflight_rehearsal_241.sh` [C12]: the route to follow (registered keys mapped to converted scenes, futures cleared on load, allow-listed fields, readback refusing any other field).
- The form of the access-log entry it published [C13]; phase B will append the same form, labelled "build, not a read".
- CL196's window code, for the refusal rule (ego must remain the centre after clearing) [C14].
- Check discipline v4: `T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md`, from the line `---` to the end [C15].

## 3 Properties

For each property your acceptance plan gives one row: the check script and digest, one passing case and one single-field violation the check must reject; record the plan's digest before the first run [C16].

| ID | Property | What it protects | Single-field violation that must be rejected |
|---|---|---|---|
| P1 | The window set is exactly the keys of the cde6c99c list, checked by digest and count before any scene is opened | the registered population [C16] | one key added to or removed from a copy of the list [C16] |
| P2 | Frames 21 and later are cleared right after a scene is deserialized and before any preprocessing; no code reads their values or valid bits; if the native branch then drops the ego as centre, the builder refuses and reports, with no workaround that restores a future frame | no evaluation future read before all three seeds finish [C16] | a stand-in scene whose frame 21 is left uncleared must be refused at the check [C16] |
| P3 | Stored fields are an allow-list of Wayformer's history, map and identity inputs; readback refuses any other field; the stored future-field count is 0 | nothing future-derived stored [C16] | one extra future-derived field injected into a stored record [C16] |
| P4 | For those fields the transformation is the one your training cache writer applies (32 slots, native map), differing only in split, branch and the clearing | same input definition as training | one constant changed in a copy of the builder is reported by the comparison [C16] |
| P5 | The builder writes only in its own new folder on 241 and nothing leaves 241 from the evaluation side | the 11-29 rule that evaluation shards stay on 241 [C17] | a write target outside the folder is refused [C16] |

## 4 What to do now

1. Step-1 read-only facts, reported together: the Python environment on 241 that can run the Wayformer native dataset code; `df -B1` of `/mnt/evo`; the digest and line count of the cde6c99c list on 241.
2. Write the builder and the acceptance plan.
3. Rehearse on 241 CPU on converted **training** shards (training futures are training data) in the rehearsal folder: run the full builder path on a small fixed set of training windows, then the single-field violations.
4. Deliver: builder and plan with digests, the plan's pre-run digest record, raw rehearsal output, the phase B command you propose (not run), the peak disk and time of the rehearsal. Then stop.

Not now: no evaluation scene opened, no evaluation input written, no access-log entry, no GPU [N01].

## 5 Failure modes and authority

- Changing a check or a criterion until it passes: not allowed; stop and report [N01].
- Environment and path problems inside the properties above: fix them yourself and log them afterwards [N01].
- commit_gate refusals of your own undelivered draft that concern annotation and nothing else (a missing C or N tag, an untagged expectation word or code assertion, a typed time) are engineering, not discipline A class 6: add the tag or reword without changing substance or criteria, re-gate, keep the refused receipt and list the changed lines; a MISMATCH still stops [N01].
- `nvidia-smi` first; touch no other user's process; no sudo; stop and ask when unsure [N01].

SUPERSEDED-OK ssh_log.py this line's S3 phase reached 241 through this wrapper (DISPATCH_CL992_S3 line 129); ssh_log_cl447_s15.py is a CL447-specific variant, not its replacement

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl1014_wfwomd_p5_and_n0_gates
READ   | pc  | T5\cl722_mtr_trial_dispatch\records\supp06_20261129
READ   | pc  | T5\cl196_womd_probe_stage0
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl
READ   | 241 | /mnt/evo/thsxw/womd_train/converted_v2
READ   | 241 | /mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2
WRITE  | 241 | /mnt/evo/thsxw/womd_train/cl992_p5_rehearsal
FORBID | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/converted
FORBID | 241 | /mnt/evo/thsxw/womd_eval/raw
FORBID | pc  | T5\cl250_womd_eval_ledger_forward
FORBID | pc  | T5\cl992s_wayformer_womd_sealed_prior
```

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\STOP_P5_STEP0_CL1013_20261211.md | be7bc2cbcc97cd40d6ba3f5e43809c029c094e56a762ab964acbad04c8ec2b99
C02 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C03 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 210 | contains "cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f"
C04 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 210 | contains "里的 5,858 个窗口"
C05 | ruling | T5\cl250_womd_eval_ledger_forward\RULINGS_2026-11-17_2326_window_eligibility_deferral.md | 6 | contains "「方案一」"
C06 | line | T5\cl250_womd_eval_ledger_forward\RULINGS_2026-11-17_2326_window_eligibility_deferral.md | 5 | contains "推迟到登记允许的第一次真值读取时再筛"
C07 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 15 | contains "T:46–52；W:557–558"
C08 | line | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_eval_history_candidate_241.sh | 36 | contains "WINDOW_SHA = 'cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f'"
C09 | line | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_eval_history_candidate_241.sh | 50 | contains "len(wanted) != 5858"
C10 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 129 | contains "241 through `T5\cl131_post_seed2_tools\phase_b\ssh_log.py`"
C11 | sha | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_eval_history_candidate_241.sh | b55d0073b7e533866e384fe28ecf4d984a3c54fa6f81fcd06dad1dea1fabd47a
C12 | sha | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_eval_preflight_rehearsal_241.sh | 611c31a6be0769211f688259de623538895e6d476470a80bdbfa038c8858e105
C13 | sha | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_eval_published_access_append_20261130.md | e48f1810531f18a183f110ec2022d662b22b6b2c1aeeee41eb80dcb240ecbb59
C14 | line | T5\cl196_womd_probe_stage0\window_candidates_stage0_v2.py | 168 | contains "assert str(output['center_objects_id'])==identity['sdc_id']"
C15 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C16 | plan | CL1014.P1-P5
C17 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2322_builds_and_mtr_packing.md | 3 | contains "评估分片不离开 241"
N01 | nocode | dispatch for a builder and a rehearsal on training shards; no evaluation scene is opened
```
