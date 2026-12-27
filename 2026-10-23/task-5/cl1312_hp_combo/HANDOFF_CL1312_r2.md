# CL1312 | CL253 desktop combo projection for HP07-a01 [C01][C03]
Tier 2 - A duplicate or unsupported count would invalidate reconciliation. Preserve the original number and lock on uncertainty [N01].
Action: none

**PC interface verified with synthetic administrative values. No live acceptance.** No server, registration, operator credentials, real evidence, study input or Q6 run. Revision 2 adds a missing source tag after document refusal and clarifies the weight exclusion. No change to earlier code or the review scope [C01][C02][C03][C04][N01].

## One call after separately authenticated delivery

Use projection.close(activation, pc_link_r2, pc_reconcile, plan, counter, continuation, heldout, source, outer, original_readback). It calls activation.pc_close once at line 61. Do not call both entry points. The original CL1308 adapter.project returns heldout and outer. The separate combination argument belongs at position seven of CL1311 activation.pc_close, lines 85–91 [C01][C05][C06][C07].

The independently verified CL253 source exposes authenticated, run, grant, executor, pc_prelog, admission_sha256 and rows. Preserve the three rows as a sequence until duplicates have been checked. Each contains (item, phase, bindings, attempts, verified, closed, conflict). Use the existing authenticated CL253 summary of the original H operation for each item. Bind it to the same prelog P and continuation A, with executor equal to the designated combo_holder. Never reconstruct it from the plan or the other holder. The plan authenticates obligations. The source attests observed counts [C01][C05][C08][C10][C11][N01].

Return one fresh SimpleNamespace per ticket with the six fields after item. The origin adapter uses exactly that value type at lines 166–174 [C07]. A different class or an extra provenance field on the ticket would break equality at pc_reconcile line 43. Keep provenance on the authenticated envelope. The three singleton H items have counts (1,1,1) and conflict False. They corroborate three of the existing 18 items. The three pair-phase weights stay outside this projection [C01][C10]. No file-level events or private logs enter this interface [C01][C07][C08][C09][C10][C11].

## Evidence and limits

OFFLINE_INTERFACE.txt records a PC-only in-memory interface check using isolated Python with bytecode writes disabled. It used the pinned plan and original pure close functions with invented administrative values. The positive case returned ACCOUNTED_ONLY with retry and technical independence false. The three values were equal but distinct objects, the key union remained 18, and the inputs stayed unchanged. All 17 listed malformed inputs returned LOCK without retry [C01][C02][C06][C08][C09][C10].

No authenticated CL253 observation was supplied. The original operator and desktop must authenticate the complete summary including omissions and conflicts, enforce durable single use and lock any exception or communication loss. The projection has no issuance or replay store. Missing evidence cannot be replaced with holder copies, the static plan or the synthetic check [C01][C05][C08][N01].

## Existing Q6 stand-ins for the coordinator

Under cl1005_multi_object_autobot_dev/heldout_port, cl1252_q6_offline/fixture.py lines 27 and 78–93 supply Service and candidate, with invented identities and stand-in storage. Use a temporary counter.DB with Counter.start at counter.py lines 27–43. The old worker already calls start at line 107. Using that worker before the reader would duplicate registration [C12][C13].

Use cl1311_hp_origin/q6_link.py Accounting.start lines 23–34 with the patched parent's prepared_log and the existing code/v2/ho_reader.py Binding and LabelReader.heldout. Trace the synthetic content path specifically at line 242 after begin at 240. Other earlier digests are approval or source checks. The CL1260 invocation at 292 is late. Reuse the ordering delta in CL1294 lines 11–24 and 38–44 [C03][C14][C15][C16][C17].

The coordinator's current cl1312_keyan10/q6/offline_order.py one(case, root) already wires the invented cache and bytes, desktop_start and traced digest. Lines 60–84 cover refusal, lost reply, uncertain response, success and duplicate begin. Failure should give zero content calls even if a start was committed. Success should give one registration before one content digest. Source inspection here supplies no Q6 execution verdict [C03][C12][C13][C14][C15][C18][N01].

```claims
C01 | sha | T5\cl1312_hp_combo\projection.py | 793e41709cea308c9c3d7c394ec1e99e132753f589f98f6fefadb9f0dba348d1
C02 | sha | T5\cl1312_hp_combo\OFFLINE_INTERFACE.txt | 2ebba38eca6b8722aafc59ba09ed66843e2fd51adebfbfc6dc1fa4e41cc49c09
C03 | sha | T5\cl_mainline_next_after1311_20261216\NEXT_KEYAN10_AFTER_CL1311_r2.md | 013315c572e558a13cdd28069231c80b2c09af26ba222211aa6c4cd944d4e3f1
C04 | sha | T5\cl_mainline_next_after1311_20261216\CLAIMS_NEXT_KEYAN10_AFTER_CL1311_r2.txt | f4020fa32c2f8e0df1cd087a7e8ca9558fdd77f53cc5fe3809161210423a2d4e
C05 | sha | T5\cl1311_hp_origin\HANDOFF.md | 110118ff5d8240bd4d4ebf4123476d40de121bad9a0547af61ea5d3440ab8ad8
C06 | sha | T5\cl1311_hp_origin\activation.py | 783b4eb8a408301df8aa459f009b8b76150a1fd41f5e9a60731bd3a2d421b036
C07 | sha | T5\cl1308_hp_origin\adapter.py | 1f03413a8bb23a6933f411841101f7261f9fd096ccec6b0a42deb25839eb15fa
C08 | sha | T5\cl1309_keyan10\hp\pc_link_r2.py | ae98927747c423e1d835c225689e88b9db87da7e529e0dd18b77a08ec0b02fa4
C09 | sha | T5\cl1307_hp_fd_r2\pc_reconcile.py | 92e0ebe2aa9966009a14893bfc0bb3452fe2317feafd902b40e60498987cb11e
C10 | sha | T5\cl1307_keyan10\hp\PLAN.tsv | 4c32df9542b47a563eca283bf3056d5bb80e18a31c0589b47670aac24193b83f
C11 | sha | T5\cl1307_keyan10\hp\ledger.py | f18e0108b5091d21c1d06528753e6c7fbb55eadfdd80761dfcfb40afd083e9c4
C12 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1252_q6_offline\fixture.py | 2d70a72bed233ab952fe33b1ef11423f0e43373b25bfd2ab3d0f1c1896fa97d6
C13 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1252_q6_offline\counter.py | 5479500a601673cc995a423126d031b123b2197cafcecf8e0911c7e7c431c063
C14 | sha | T5\cl1311_hp_origin\q6_link.py | 0ef747e649f0853e2b01473fa36e809f4308c10061ea49a25973e3f59dab141b
C15 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_reader.py | 1c86cd8ef89e1339a6270cdb56910468db3ab55a8bf2268c280e699bb912d85f
C16 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1260_main\ho_label.py | e93511be76e366ec5eb2fa378c98dab4aee6dfeebe1380ee1e1327fa4066747c
C17 | sha | T5\cl1294_autobot_service\ENTRY_CL1294.diff | 20a13c89ef34296e31950bb57841da7100e3cc418a5658f1358d245ef59bbd99
C18 | sha | T5\cl1312_keyan10\q6\offline_order.py | bf4303241e7870ed8ce03aaaa8f2e6694aaaf5a2d16551d4a835ccf18bc713f8
N01 | nocode | Scope and external authentication limits
```
