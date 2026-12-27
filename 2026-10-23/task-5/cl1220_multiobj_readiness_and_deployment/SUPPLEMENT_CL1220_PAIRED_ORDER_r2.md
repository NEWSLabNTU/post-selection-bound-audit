# CL1220 | CL253 · match the executed paired estimator [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-14 22:32 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

C04 is a stop, not a pass. CL1218 paired supplement uses the following fixed order. Compute the three-system mean within each window (math.fsum divided by three, dev_groups.py line 83). Form recording means from that scalar first (line 120). Resample complete recordings inside each sampled day. Aggregate and contrast bins on the scalar stream (lines 128–139). Compute per-system streams beside it using the same draws. Do not derive the combined column from already divided per-system endpoints. This defines the estimator independently of the failed endpoint. Leave the standard held-out primary bands alone [C04][C06][C07][C08][C09][C10][C11].

Use the actual development supplement draw schedule, preserving strata and paired units. PCG64 20261021. In sorted city order, first draw all day index matrices as int32, 10000 by number of days in that city, ordered by vehicle day. Then visit cities and days in order. Each occurrence of a given day in row-major order draws a full vector of its recording indices as int32 with replacement from that day's sorted recordings. Reuse the same picks for every group and system. Keep estimates on their actual support. The development script implements this in lines 107–139. Read the source only in the allowed scope [C03][C10]. Do not run that script or access any of its data [C10][C11][N01].

Under the original offline authorization, revise in a new folder. Test the existing unchanged synthetic fixture with this implementation. Keep original failed runs, all assertions, references and thresholds. Report any remaining difference and stop. Do not use special cases or rounding to force a match. No live inputs, network, deployment or registration changes [C01][C02][C03][C04][C09][N01].

```access
READ | pc | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\*
READ | pc | T5\cl1005_multi_object_autobot_dev\heldout_port\code\*
READ | pc | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_stats.py
READ | pc | T5\cl1220_multiobj_readiness_and_deployment
READ | pc | T5\cl1218_autobot_dev_scene_groups\LOCK_CL1218_DEV_GROUPS.md
READ | pc | T5\cl1218_autobot_dev_scene_groups\dev_groups.py
WRITE | pc | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\*
```

```claims
C01 | sha | T5\cl1220_multiobj_readiness_and_deployment\DISPATCH_CL1220_CL253_OFFLINE_r2.md | 5e888eb12b32fbce4b5e8532e85aa5dcc0f3cc3128dd85acbc6d5675704219d4
C02 | sha | T5\cl1220_multiobj_readiness_and_deployment\CLAIMS_DISPATCH_CL1220_CL253_OFFLINE_r2.txt | 3a949426f3d89b3eef4dac8b092bf75c87b115075034a2962340bc9e9993636e
C03 | sha | T5\cl1220_multiobj_readiness_and_deployment\OWNER_CL1220.txt | 0ef405107ce45f07f12941865b46d2c3fe1efb8350fd8d1b378154f2ac545289
C04 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\means_r1\STOP_CL1220_MEANS.md | f8310198aeec0cd75aad4f7bed6d46975f78a17148dd0e73d61433c174841838
C05 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\means_r1\CLAIMS_STOP_CL1220_MEANS.txt | b72ec13a224e9c547834f37ecc039b7303d7727fd697f1ac89ade487757fc61d
C06 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\means_r1\offline1220.py | caa4b4976a834500c266e9d03d8225f01c448a55b6406d66df375b139c539680
C07 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\means_r1\endpoint_reference.txt | dcac5dacc1b7f83b4cf53843075f58de2dcf76513f30b07c8d1a1b20f1d75aa0
C08 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\means_r1\synthetic_02.txt | f435350a07a243506a0a49f551452a35b839b01406a963e8c3c348ffd067c26e
C09 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\synthetic.py | 9b85f31305a99b45a24ffd0bbd51c4bb49bd525af7c1e93916ab0889dd12caab
C10 | sha | T5\cl1218_autobot_dev_scene_groups\dev_groups.py | a230ca8f110837de19d22977dbd669c639bda0a749ce12e72e64df4638b5ed01
C11 | sha | T5\cl1218_autobot_dev_scene_groups\LOCK_CL1218_DEV_GROUPS.md | cdafaf387d13dbe4e17263d9224170ab9e375937623de71e131726d23fbe45f4
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
