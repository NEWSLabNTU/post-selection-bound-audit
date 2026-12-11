# 07 owner disposition settled and 08 certificate continuation launched

Tier 2 - this receipt describes a running GPU certificate and its predecessor disposition; preserve the launch identities, original stops and durable commits.
Action: none

Written: 2026-12-06 11:13
Research-core and reviewer-tools v6 r3 apply [C01][C02][C07].

## 07 disposition

The owner's explicit include decision has been applied through the existing access_gate, producing `status=settled`, `comparison=include` and a binding to the exact owner decision and original packing receipt [C01][C03][C06][C08].

The access_check was created at `/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/certificate_r7_a01/access_check.json`, with a byte-identical verified local copy in `records/S07_ACCESS_CHECK_20261206.json` [C01][C02][C03].

The new S07_ADJUDICATION records completion through the owner disposition, and original.delivery created the complete 07 DELIVERY from the existing formal/certificate/audit/comparison artifacts [C01][C04][C05][C08].

The original investigation retains `cause_resolved=false`, all actions and original e(a)/e6(a) remain unchanged, and neither 07 predictions nor the full comparison was rerun [C01][C02][C06][C08].

## 08 certificate launch and first observed progress

The independent continuation parent launched at 2026-12-06 11:10:44.651 Taipei, PID 101371, under the recorded new controller and configuration [C01][C02][C08][C09].

It entered the unchanged original certificate_route, whose r7 certificate parent launched at 11:10:48.269, PID 102935, using eight batch-one workers on the registered GPU0 MIG [C02][C08][C09].

At **2026-12-06 11:11:27.373 Taipei**, both parents were alive, eight worker processes were present, and **1/2915 windows, 12/2,563,170 actions** had durable JSON/NPZ commit pairs [C02][C09].

The latest committed window was written at 11:11:23.285, neither parent had an exit receipt, and the observed continuation/certificate stderr files were empty [C02][C09].

The 08 formal INDEX was verified unchanged from its completed identity, and no model_check or formal regeneration was submitted [C01][C02][C08][C09].

The server continues the existing certificate, four-window serial audit, comparison and access_check path, including its original investigation and fallback conditions [C08][C10].

## Site, preservation and execution identity

The actual pre-submit admission read the correct MIG idle and approximately 2.66 TB free on /tmp3, above the original work reserve [C01].

Original 07 and 08 scope stopped receipts were retained and their hashes were rechecked after launch [C02][C09].

Execution uses the new `continuation_20261206_01` orchestration record alongside the unchanged r6/r7 scientific manifests, rather than relabeling old stopped runs as successful [C01][C02][C07][C08].

Deployment, CPU adjudication and launch08 submission returned rc=0 through SSH #2160, and the first-progress read returned rc=0 through SSH #2161 [C01][C02].

The initial execution-document access checker required explicit read-only declarations for the interpreter and wrapper path literals, plus write tracing for the parent root [C07].

The corrected execution packet passed before deployment, without a scientific change or an extra experiment [C07][C08].

## Evidence closure and next read

Premises closed: explicit owner decision, digest-bound investigation/coordinator review, original comparison and both 07 ledgers through access_gate, 08 completed formal/control/checkpoint identity, actual source/config-bound launch and committed progress [C01][C02][C03][C04][C05][C06][C07][C08][C09].

Tooling closed: saved deployment/controller, original certificate route and the read-only first-progress script [C07][C08][C10][C11].

Context credited: previous full-ledger and segmented WALK/EVIDENCE, plus this orchestration delta walk and evidence inventory [C07][C12][C13].

Unread: development labels, truth, scientific scoring outputs and unrelated prediction payloads [C08][C11].

Chat-side continuous waiting ends after this first committed progress, while the server parent and its existing internal checks continue [C02][C08][C10].

A later status read should use `continuation_20261206_01/S08_CERTIFICATE_CONTINUATION.launch.json` and its distinct terminal together with `seed_20261008/certificate_r7_a01`, while retaining the old S08_SCOPE stopped receipt as historical evidence [C02][C08][C11].

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/records/S07_DISPOSITION_S08_CONTINUE_SUBMIT_20261206_01_RAW.txt | 625d83dc10fb9eb62b4e9dc62195ac2c81b985ef9363b3bbca89b78d99d40ed3
C02 | sha | cl788_wayformer_ledger_stage_b/records/S07_DISPOSITION_S08_FIRST_PROGRESS_20261206_01_RAW.txt | ed8c338f88cf5a6d2a771af76f13b783a51ec21e2d17df631d8228ef53801fa6
C03 | sha | cl788_wayformer_ledger_stage_b/records/S07_ACCESS_CHECK_20261206.json | 864ec4109828ae53da58130a604087954ed805d8391f7bea252afbd78f35c9aa
C04 | sha | cl788_wayformer_ledger_stage_b/records/S07_ADJUDICATION_20261206.json | 6a664569cf8705a4303a3f35cdd21460febceba751cf7d40e636706da33bb23f
C05 | sha | cl788_wayformer_ledger_stage_b/records/S07_DELIVERY_20261206.json | cd018fd14de36df110050d3cab096634a37b366cf8da608b7fda668f7c005d84
C06 | sha | cl788_wayformer_ledger_stage_b/OWNER_S07_INCLUDE_20261206.json | f0f50c678826d7b5e284dc427b8849c5d58ed39505f4e8166095d46598bba536
C07 | sha | cl788_wayformer_ledger_stage_b/EXECUTE_S07_DISPOSITION_S08_CONTINUE_20261206_r2.md | c1a376e9c2500ecab51d047ced628a44feff065d0050db94e684df596def39d7
C08 | exec | cl788_wayformer_ledger_stage_b/records/continue_s07_disposition_s08_certificate_20261206_01.py | 72422a074c8cfa67d2a5612051b7104b440bd20f1801734fa5fb8620cf69c036
C09 | sha | cl788_wayformer_ledger_stage_b/records/S07_DISPOSITION_S08_FIRST_PROGRESS_20261206_01_SUMMARY.json | c9812818f04e8e8f08732e445c486e123750e76f19f2d30592f41542f8973094
C10 | exec | cl788_wayformer_ledger_stage_b/records/run_full_ledger02_r7.py | 6815a2d805df3abd6d968bf29cfe462153d1fda2974ee7d213cdd011f6f7501d
C11 | exec | cl788_wayformer_ledger_stage_b/records/read_s07_disposition_s08_first_progress_20261206_01_142.sh | 602fc6c5ae472329286322c7436481786f6dad6615f6dcef21fc5dc00fadefb4
C12 | sha | cl788_wayformer_ledger_stage_b/WALK_S07_DISPOSITION_S08_CONTINUE_20261206.md | 3dc18e89fb4fa7197192ea2d81f40c38570c4ffcd508dadb2cad8f42009c22f5
C13 | sha | cl788_wayformer_ledger_stage_b/EVIDENCE_S07_DISPOSITION_S08_CONTINUE_20261206.md | 0c8db89738a7d34003e52c18e1b613a74be2d055075133ea47d610de16757ea9
```
