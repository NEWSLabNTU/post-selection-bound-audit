# CL1247 | Wayformer WOMD 08 · on-site dependency inventory for 241 [N01]
Tier 2 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: read-only

科研（9） · 2026-12-15 10:15 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

To Wayformer WOMD. Resume only the CL1220 predeployment inventory using both skills [C11][C91][C92]. P6 has landed. This is not the separate preflight or launch release. No change to the existing generation or placement plan [C01][C02][C03][C04][C05][C06][C07][C08][C09][C11][C12][C13][C14][C15][C16][N01].

Use the final dependencies.tsv rows on 241 only. Read the matching deployed code, P6, predecessor metadata, exit receipts and input gate metadata. Hash only the named interpreter and P5 input-only cache among the additional runtime files [C03][C10][C11]. CL1014 P5B records zero future fields, 5,858 records and a successful P3 readback [C03][C05][C06][C07][C10][C11]. The CL1019 fit EXIT is for status and identity only. No access to fit payloads or other evaluation material. Check GPU1, tmux, space on both volumes and absence of conflicting outputs. Record each approved source, observed digest, missing or staged status and destination. Identify actual unpinned prerequisites separately from future package files. Respect the completed 07 predecessor. New files go only to PC records and SSH logs [C12][N01]. Stop on conflict, mismatch or uncertain access. Return the live table and transcript with SHA256 together. No server writes, no invocation of the model or preflight, no placement or send. Engineering fixes within those limits are delegated and logged [C01][C03][C05][C10][C11][C12][C13][C14][N01].

```access
READ | pc | T5\cl1247_wayformer08_p7_gate
READ | pc | T5\cl992_wayformer_womd_training_package
READ | pc | T5\cl1220_multiobj_readiness_and_deployment
READ | pc | T5\cl1204_wf_womd_s08_p6_p7_supplement
WRITE | pc | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\*
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ | 241 | /mnt/evo/thsxw/womd_eval/wf_p6_cl1020/s08
READ | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
READ | 241 | /home/thsxw/wf_p7_cl1020
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
READ | 241 | /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014/out/0.h5
READ | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_fit_cl1019_a01/EXIT.json
```

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\DELIVERY_CL1204_S08_P6_P7.md | fbd0636afa9096f59437e4e298530bd7816acf6ea1a47c739cafdf73f3aa9019
C02 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\CLAIMS_DELIVERY_CL1204_S08_P6_P7.txt | 5aa0d79e085923911ad76a4cb10820498a007e80f30b05ca88a5a1ab27cec095
C03 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\final\dependencies.tsv | 10b60c73a2e6f51270babe0abb493e594c38654d28228a80bf959de322402d2c
C04 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\final\SHA256SUMS.txt | 578b02a7b1a2d52246c5ef7497401b81b8ea131cddaee1ca3234fe850f7dd10f
C05 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\read_cl1204_241_01.txt | 259b056c876ad3fca3d9eab68bbc7c3fb86ee8a40825ea69990e26bddf5e07e5
C06 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\p6_s08\LANDING_RECEIPT.json | e8a20dafe37aa596d58aee6d23c2a7fd768c5053c190b5cfcbd3a03c597035e4
C07 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\p6_s08\MANIFEST.json | 8d2a5e3b8810ec4928b9b4b875f90de07b4b5bf529e72f0709abc1c0072dadfc
C08 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204\final\main\preflight_241.sh | 57f5ffa2aa8f56911c47848c6e0561fb18c36ac137b8e2082165174bbff1dbf9
C09 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\preflight_cpu.py | 91ae1700a4324b1ae0bc8546a6a333b88dbf5c8f9d3390f7e06074f157a2083e
C10 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\DELIVERY_P5B_CL1014_05_20261211.md | 23a506a711e277f40c8bb3cc6bbacd5cf9c260b85edfed36230d18896fcab9db
C11 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C12 | sha | T5\cl1204_wf_womd_s08_p6_p7_supplement\SUPPLEMENT_CL1204_WF_WOMD_S08_AFTER_P6_r3.md | 6ee2f8cbedefbd99b5f84b8d5cb30d6179574a1328069813d1bc4b716354bcb5
C13 | sha | T5\cl1171_approval_wf_womd_s08_generators_sets_on_home\APPROVAL_CL1171_WF_WOMD_S08_GENERATORS_SETS_ON_HOME_BY_SHA.md | c1634b60f3e7312b50ff5892ff7ec0e4db492c907f4288c7de6fe94439478393
C14 | sha | T5\cl1173_gate_wf_womd_s07_later_chain_complete\GATE_CL1173_WF_WOMD_S07_LATER_CHAIN_COMPLETE.md | 44eec1fbd37b3e187402280510aeb299ccd8d64b6197de318bd316e7cf80597d
C15 | sha | T5\cl1236_wayformer08_p7_preparation\GATE_CL1236_P7_PREVIEW.md | 038a5a46ce6108ddb16f3c35c2150e71c707d5b5327748401faa2d7a4a1c385e
C16 | sha | T5\cl1058_gate_cl1038_wfwomd_main_first\RELEASE_CL1058_WFWOMD_S07_MAIN_FIRST_r4.md | 50c609c990be52eeecd36658c183a951d1a4cb37b72e0d02ddf9a7d941229485
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
