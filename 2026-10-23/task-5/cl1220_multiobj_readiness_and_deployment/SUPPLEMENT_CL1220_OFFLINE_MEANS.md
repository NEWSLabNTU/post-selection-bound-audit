# CL1220 | CL253 engineering disposition for the first synthetic stop [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-14 22:29 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

STOP r3 is accepted as a failure record. The aggregate at offline1220.py lines 157–164 uses a flattened floating dot product. The registered hierarchical implementation at core.py lines 183–210 aggregates by recording then day with fsum means. For the fixture, each low-bin recording in a day has either no opportunity or full opportunity, with constant per-system differences on the latter. The exact conditional vector is 1, 2, 3. The observed discrepancy is consistent with rounding and does not support a new tolerance [C04][C05][C06][C07][C08][C09][C10][C11].

Continue inside the original PC scope, using a new revision in the same offline directory. Keep the original failure, fixture, references, sample identities, thresholds and assertions unchanged. Align the subgroup point and opportunity share arithmetic with the already specified hierarchical mean, using the same support and ordering. A direct implementation with math.fsum within recording, then among recordings in the day, then among days is sufficient. The conditional numerator uses the original support with zero contributions where there is no opportunity, divided by the share. No rounding, clipping, special fixture handling or method changes. This direction does not modify any official main estimator [C01][C02][C03][C06][C09][C10][C11][N01].

Rerun the unchanged synthetic checks after the source correction. Preserve every attempt. Report any scientific inconsistency or uncovered dependency. Supply the remaining evidence and an estimate. No deployment, real inputs, network, retention operations or registration edits. The separate counting and signing design remains a proposal [C01][C03][C04][N01].

```access
READ | pc | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\*
READ | pc | T5\cl1005_multi_object_autobot_dev\heldout_port\code\*
READ | pc | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_stats.py
READ | pc | T5\cl1220_multiobj_readiness_and_deployment
READ | pc | T5\cl1218_autobot_dev_scene_groups\LOCK_CL1218_DEV_GROUPS.md
WRITE | pc | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\*
```

```claims
C01 | sha | T5\cl1220_multiobj_readiness_and_deployment\DISPATCH_CL1220_CL253_OFFLINE_r2.md | 5e888eb12b32fbce4b5e8532e85aa5dcc0f3cc3128dd85acbc6d5675704219d4
C02 | sha | T5\cl1220_multiobj_readiness_and_deployment\CLAIMS_DISPATCH_CL1220_CL253_OFFLINE_r2.txt | 3a949426f3d89b3eef4dac8b092bf75c87b115075034a2962340bc9e9993636e
C03 | sha | T5\cl1220_multiobj_readiness_and_deployment\OWNER_CL1220.txt | 0ef405107ce45f07f12941865b46d2c3fe1efb8350fd8d1b378154f2ac545289
C04 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\STOP_CL1220_CL253_r3.md | d0f69a9485b9dfe86af9c365ca8636cc20e297dca90a140a7e15ffde1d10e2e1
C05 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\CLAIMS_STOP_CL1220_CL253_r3.txt | b926f5bc9ed07cda573bb212228951b3f0b18f3453c4795fb03399a38cc879e2
C06 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\synthetic.py | 9b85f31305a99b45a24ffd0bbd51c4bb49bd525af7c1e93916ab0889dd12caab
C07 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\synthetic_01.txt | 4bafe78fa377e3080b3cd4176d6b2099f77b42bc479f30b6558825cadd0aad86
C08 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\diagnostic.txt | f6cdb5b0f7ad90b13f94d288bfe6aa139e6a83a63848ede81de264fb729ea681
C09 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\offline1220.py | cb4db96e33ce15865fe6bf4ceaeda12b4bb310a0ba2d8561154827a8d7eff31c
C10 | sha | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py | 933547dfeb81e5cd035ca8416772cae0f255fd37bece3e6b106a4d9cad1b6a60
C11 | sha | T5\cl1218_autobot_dev_scene_groups\LOCK_CL1218_DEV_GROUPS.md | cdafaf387d13dbe4e17263d9224170ab9e375937623de71e131726d23fbe45f4
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
