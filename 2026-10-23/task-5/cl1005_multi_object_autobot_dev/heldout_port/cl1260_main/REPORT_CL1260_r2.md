# CL1260 | Review of the AutoBot main entry [C20]
Tier 1 - An accounting mistake could permit a second evaluation. Preserve unresolved state and withhold release [N01].
Action: none

**Static candidate, blocked for operation.** The change is confined to a new copy of the CL1230B parent. ENTRY.diff and SHA256_CL1260.txt identify the change and source set. No exercise, execution of the candidate, ticket, data access, deployment or release. The first report gate refused two unbound shell literals. This revision cites their source lines without asserting target identity. The prior fixture supplies interface evidence alone [C01][C02][C11][C17][C18][C19][C20][N01].

## WALK

Paths below start at cl1005_multi_object_autobot_dev/heldout_port. The parent below is cl1260_main/ho_label.py [C01][C19].

1. code/launch_gen/call_formal.sh lines 5–24 pins the common script, checks the interpreter and calls wmo_before, wmo_gate, setsid and wmo_watch. Its CONFIG_SHA literal is at line 7. It takes release path, release digest and start-line digest. The observed argv template in cl1230_interfaces/ho_evidence.py lines 97–99 is reproduced below. No production configuration was opened [C03][C04][C08][N01].

    python -B ho_label.py --mode MODE --config CONFIG --config-sha CONFIG_SHA --root ROOT --release REL --release-sha REL_SHA --shared-line LINE_SHA

2. This is a break in the chain. The historical v2 parent, CL1230B parent and candidate have distinct identities. code/launch_gen/ho_start_common.sh lines 7–8 pins the older evidence digest in EVID_SHA. The guarded evidence copy expects ordinary_namespace at line 22. CLI main() at 408–409 has no injected context and lines 361–376 reject real mode before config loading. The historical shell cannot run this candidate as a formal job [C01][C04][C05][C08][C11][C19].
3. For offline review, main(argv, site=..., caller_run=...) binds an independent run identity and the CL1252 q6.py digest, two verification keys and one accounting handle. Lines 219–241 use the existing loader, verified population and m.CB with the reader cache root. cl1230b_offline/provider.py lines 11–32 checks order, purpose, release, independent run and history before access via cl1230_interfaces/history.py lines 5–29 and isolation.py lines 4–13 [C01][C06][C09][C10][C12][C15].
4. Line 292 calls start(identity, plan, messages) once before entering the reader. Success returns None, refusal raises. This is the contract of cl1252_q6_offline/counter.py lines 26–44, an invented fixture excluded from the candidate. Reconcile that identity with the same evaluation as the existing reader record at lines 85–108. One reader at 293–298 covers systems 20261006, 20261007 and 20261008 from code/v2/ho_common.py line 23 [C01][C06][C16][C17][C21].
5. Lines 129–148 and 305–319 compare 24 registered fields for S versus N6 and N6 versus C-med before the new tables. Primary S_k versus N6 uses error(N6) minus error(S_k). The S comparison stays auxiliary. code/v2/ho_common.py lines 122–159 binds day_bands, postlabel_analysis and registered inference. code/v2/ho_core.py lines 218–247 uses PA.daily, DB.shared_mean, DB.allocate, DB.call and PA.two_way with positions at zero and Delta. No scoring or display change [C01][C02][C06][C07].
6. Lines 320–327 call provider.py lines 33–45 for serialization and the memory audit. cl1252_q6_offline/q6.py lines 116–180 verifies both owner signatures, counts mkdir before creation, requires its signed durable acknowledgment, then counts exclusive creation before writing. It checks length, sync and close, writes the exterior receipt and verifies signed acknowledgment of its digest. The parent compares that exterior file with the acknowledged canonical receipt before sealing. No retained-file readback. A main JSON alone is insufficient. Preserve uncertainty without retry. Descriptive and optional work follows the seal at lines 328–347. CL1232 remains undecided [C01][C02][C12][C13][C14][C15][C20][C21][N01].

## EVIDENCE still needed

The site must bind the process identity and independent caller_run to a trusted bootstrap outside argv, with site.identity, plan, owner_key, counter_key, signatures, accounting, policy, storage, verified index_rows, stats and tokens. Supply durable single-evaluation start, reserve_once and acknowledge on the same service, trusted time and namespace attestation, isolated storage and exterior receipt handling. Confirm prior closure, replay refusal, backup isolation, host capacity and recovery for any pending event. CL1252 q6.py lines 65–105 defines the adapters. The post-import digest comparison cannot establish import provenance. Pin the complete bundle before import, reconcile code/v2/ho_common.py lines 24–25 and 122–129 with new identities, and rebind launcher, evidence guard and PID checks together. No such site binding is claimed [C01][C04][C06][C08][C15][C18][C19][N01].

Owner decision A covers accounting semantics. Separate operation permissions, final WALK and EVIDENCE review and explicit release remain outstanding. No real-mode change in this delivery [C01][C18][C20][C21][N01].

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1260_main\ho_label.py | e93511be76e366ec5eb2fa378c98dab4aee6dfeebe1380ee1e1327fa4066747c
C02 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1260_main\ENTRY.diff | f19a16f61b0acf4b050e5a9ee5b67567ae58c41ee72f5447b09b2094ec3f9991
C03 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\launch_gen\call_formal.sh | 3afd9b878a1067a159bc531770738344cfb8888fa89736277a9bc4179f58bf0a
C04 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\launch_gen\ho_start_common.sh | f0f4c4fc2f8158e328155338205977de428966076bc4fd985bc0afdc5d38bf17
C05 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_label.py | 73aee7e4b1a421a1a21fbfb54881e3a3ad3f57a2bce8e80c823e5ad7fbbebeb1
C06 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_common.py | f3d6c0d5fa915f66c881dd671d3697b759a699796f79b26f08870afe7603408b
C07 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_core.py | cb7279aa0fae83d1271e92048dd74911dfe4994f01df1cfb88d89e20268b5cb0
C08 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230_interfaces\ho_evidence.py | 10274bfa9889fb2e13cc09dd264b4b4593125b553079ea727190959ad350e259
C09 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230_interfaces\isolation.py | af72b376c4f4ab27f036905df46f58f79ece92cd54a1a85c0e0c8d67a5aea2b5
C10 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230_interfaces\history.py | 82f8cb19096717fdbd76fe0414805d331f4a299b47f7ab642d9015d584ca002f
C11 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\ho_label.py | 766bb442331611c39fc315f3e087997139e4980243515542ffd94ada26b2f13a
C12 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\provider.py | 6ef4195b91071eb1c3906f5daf0567df3833932c68d7ea72a06c6096eda2942e
C13 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\audit.py | 8e8a6d95ec6628b64cbe43208ca36df73db2d0fd0629aa14e3dc1536a148ef36
C14 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\scene.py | 3495a47689bff88bd6cf1b39eac576aa1156d7cdb4ec39f0c376beb3db7ea38a
C15 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1252_q6_offline\q6.py | c69e75623cf80f07a51e1acd3ce1264765e597d8b9924df75fa2db80b083c3a9
C16 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1252_q6_offline\counter.py | 5479500a601673cc995a423126d031b123b2197cafcecf8e0911c7e7c431c063
C17 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1252_q6_offline\fixture.py | 2d70a72bed233ab952fe33b1ef11423f0e43373b25bfd2ab3d0f1c1896fa97d6
C18 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1252_q6_offline\REPORT_CL1252_r2.md | 680066668fda488c9ed41a45a1665ea49db54afffc91a7d436cbee2f3b84bbdf
C19 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1260_main\SHA256_CL1260.txt | 1455d2c8d9163ace53bd3b5b588b25ca43f6e107f2f1916fa7c7f26e667f1a2a
C20 | sha | T5\cl1260_autobot_multi_primary_entry\DISPATCH_CL1260_AUTOBOT_MAIN_ENTRY.md | 74bf8932027250f82b429883412fc1fa0278d439a05d1cb22f5315d0e0d8adb0
C21 | sha | T5\cl1235_q6_owner_record\RECORD_CL1235_Q6_COUNTS_A_r2.md | 33f18c3e8654f7b5a54235260231144cc992604612c8b4bc6f69c8de095e49e7
N01 | nocode | Scope, assessment and remaining dependencies
```
