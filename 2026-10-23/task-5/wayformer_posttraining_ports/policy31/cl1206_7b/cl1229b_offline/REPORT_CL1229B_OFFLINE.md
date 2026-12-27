# CL1229B | Wayformer B failure receipt correction for review [C11][C13]
Tier 1 - Losing a known failure flag would misclassify a terminal record. Preserve the prior package and withhold admission.
Action: read-only

2026-12-15 Taipei. Executor to 科研（9）. Research-core and research-analysis. The four supplied review and return digests matched [C11][C12][C13][C14]. **Static proposal, no release.** Review the detached production supervisor [C33], its diff [C34], the parallel stand-in diff [C35], proposed ordered manifests [C36][C37] and machine-readable impact [C38]. The PC derivation [C32] read source bytes, parsed syntax and calculated hashes. Neither supervisor ran. No trial, test suite, host connection, deployment, live input, journal access, authority generation, signed-file change or residue access [C13][C32][N01].

## 1. Reconstructed path

1. C06 lines 161–163 and 276–282 can raise NonFiniteStop after the phase change at 249. Lines 374–393 assign exit 3, set nonfinite to 1 for that exception and write the fixed record. Other post-transition exceptions leave the bit null. The earlier RefuseNonFinite case has its own exit 2. No injected event is needed for the post-transition path. This is a source-level counterexample, with no claim of an observed real failure [C06][C07][C11].
2. The bound code check and inherited pipe identify the worker path. C15 lines 29–48 check size, magic, system, status, markers and flag domain. The supervisor checks the child termination and status correspondence. This is the existing channel and validation boundary. It supplies no cryptographic signature. A failed worker record can carry 1 or null in this field, with result presence markers absent [C05][C06][C07][C15].
3. C05 lines 269–276 check for old paths, then create pending before the worker. The function at 118–120 returns the negation of path existence. With that newly created directory present, 329–334 raise residue before copying the valid flag. Line 204 clears it and 221–228 can emit FAILED with a null flag. Even an empty pending directory triggers the defect. This also diverts slot selection from the recorded end time to exception handling time [C05][C11].
4. C33 lines 258–268 retain the same preflight refusal under the lock, with the existence check inlined. After creation there is no failure, refusal or catch-path probe of pending. The success path still checks the linked handoff. No residual content is read or disposed of. The former supervisor deletion comments are corrected. No worker source was edited, including its pre-existing stale comment about the kill-after-link fixture [C05][C06][C33][C34].

## 2. Proposed terminal mapping

| Input at supervisor | Output and time | Basis |
|---|---|---|
| Matching FAILED record, exit 3, flag 1 | FAILED, flag 1, first scheduled slot at or after worker end | C33 lines 309–325 [C07][C15][C33] |
| Matching FAILED record, flag null | FAILED, null at the same slot rule | No inference from a directory or an exception message [C07][C15][C33] |
| Killed child, short or invalid record, unexpected exit, status mismatch or invalid success evidence | Existing FAILED template with null flag if the supervisor can publish | No failure flag copied from a discarded record [C07][C15][C33] |
| Valid REFUSED | Existing immediate refusal, launch-second stamp and permitted flag | No cleanup call [C07][C33][C34] |
| Valid SUCCESS | Existing worker slot and flag zero. Public commit precedes rename | Preserve first success and stop on archival uncertainty [C04][C05][C33] |
| No conclusive permitted receipt | Administrative status stays unresolved | Preserve evidence, pause and report under O4. No automatic reissue [C03][C04][C10] |

The failure branch saves the validated flag before waiting. The outer exception path takes that saved value if present. No successful worker's zero flag can become a failure flag. The existing status-specific result fields remain null on failure. Receipt construction, its separate all-null encoding-error fallback, pipe format and success commit sequence are unchanged. A separate encoding or publication fault remains outside the guarantee of normal forwarding. The field cannot establish whether a reader opened, authorize a retry or diagnose the failure stage [C04][C07][C15][C33][C34][N01].

## 3. Digest propagation

The two manifests follow CODE_FILES order, with each lowercase SHA256 followed by two spaces, its relative filename and LF. C32 measured the original files, reconciled the three binding tables and sign records and separately checked the stand-in file table, platform and prior result. One entry changes in each 43-file list. The other 42 digests stay fixed within that list. C38 contains the full before and proposed hashes. The table gives prefixes [C16][C18][C20][C21][C22][C25][C26][C27][C29][C32][C36][C37][C38].

| Scope | Supervisor | Ordered manifest | Evidence |
|---|---|---|---|
| Production candidate | 256a25eec8ae → 9284c359e7ec | 920f77ad28ed → 1cd6216bf2c4 | [C05][C33][C34][C36][C38] |
| Prior stand-in with equivalent patch in memory | 92371c050251 → 3ce5ce9bb2b3 | b7f842bd7e86 → 78ef2f62e28f | [C24][C32][C35][C37][C38] |

The stand-in calculation preserves the former synthetic guards and paths for comparison. It is not a reusable run root. A new location or change of the fixture guard for future failure acceptance changes the bytes again. C35 applies to C24, not C05 [C02][C24][C35][C38][C40].

- Production binding digests projected by replacing the supervisor hash field alone start a94915972f50 for 20261006, 6ebed4e21c9e for 20261007 and 4fd1c852a419 for 20261008. No replacement binding was written. The three originals and proposed sign table still refer to the old bytes [C18][C20][C21][C22][C32][C38].
- Reconcile the final code table, per-system binding, manifest, release digests and sign table including its change history. Each release depends on the binding and manifest. The derived approval and launch instruction depend on the sign table and seed-specific identities. Revalidate the existing plan and unlock references separately. No unlock change follows from this code substitution alone. Realbind compares non-code fields while the launcher and worker check the code table [C06][C18][C19][C23][C39].
- The synthetic platform, file table, binding, mock permit, control, attempts, transfer scripts and gate evidence depend on the final synthetic bytes. Handoff identity includes code and binding digests. The previous handoff digest is unsuitable as a numerical target for another package [C06][C24][C26][C27][C28][C29][C35][C40].

## 4. Evidence disposition

**Retain.** The old pair establishes repeatability on its own 77 invented windows, 70 arrays and 236,889 bytes, with matching digest prefix ba7e759eb0b3a025. The old 48-file landing and runtime observations remain historical. Production inventory still documents 167 matches, 166 additional metadata hashes without separate pins, 49 missing project targets and 33 deferred references at that observation. The independent review, signed O4 and B scope and original time evidence retain their stated scope [C03][C04][C08][C09][C10][C11][C12][C29][C30][C31].

**Renew before admission.** Review the final source and both diffs, then obtain separate authority for stand-in verification of the affected worker-to-receipt path and renewed repeatability evidence for the final bytes. Cover a valid post-transition nonfinite failure, null and invalid evidence, publication slots and retention without inspecting residues. Previous in-memory rejections and two successful runs did not exercise this branch. The prior stand-in guards reject fault fixtures. Any changed harness and roots require their own review. No such execution is authorized here [C01][C02][C11][C13][C17][C24][C28][C40][C41][C42][N01].

Production still requires final per-host dependency and placement evidence, the section 3 walkthrough and independent review, CL286 and journal coordination, authenticated per-seed authority and the owner's final decision over the complete digests. Preserve the signed originals and the applicable timestamp requirement. No decision on access, attempt counts, retry or 7b follows from this patch [C03][C04][C10][C11][C13][C17][N01].

```claims
C01 | sha | T5\cl1229_wf_b_rehearsal\DISPATCH_CL1229_WF_B_r2.md | 22417e959da7b524b6fa70412d052a2f4358cdfba947157a1a826ce688834a65
C02 | sha | T5\cl1229_wf_b_rehearsal\SUPPLEMENT_CL1229A_SYNTH241_r3.md | 3b2877f1fe9cdccd30401082aecada2292609f256e421504f91b8fe8938eb61c
C03 | sha | T5\cl1226_wf_unknown_exit_and_B\SIGN_CL1226_B_241_FIRST.md | 56c6692315eb04ae45bcf5e2d9b66b5df2b3d02b8b8c31b2c997c226d105e237
C04 | sha | T5\cl1226_wf_unknown_exit_and_B\ADDENDUM_CL1226_O4_UNKNOWN_EXIT_r3.md | 25edf593ede7c4e7c290beeccfa497234c703f1e77bd968ddb2b7bf375ec0ebf
C05 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\supervisor.py | 256a25eec8ae0dc0b7b1a6026f3fe68ee038fcdd06dd0450a29a9ce3cfdc5476
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py | 15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\receipt.py | 3ba1a4bc4cdc22f90d735eda7e55aad1de4bde9b52f9fb91e38489d0fe08e8ef
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\REPORT_CL1229_B_r2.md | db0f03af5ca142401c21b3780f5dfcb4cd6ed13da6b0a9f1b2c6fc2a7ff973e6
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\CLAIMS_REPORT_CL1229_B_r2.txt | 8ec35d78c159166e63f86774450f8f9db4d243ffe9f3e12c372e41b1e1d4b2e1
C10 | sha | T5\cl1227_wf_o4_b_owner_record\REPORT_CL1227_TIMESTAMP.md | b45df95bc81dcecafa64fc8d485b5118ad2e6f743d87372af89e19623a73d5f5
C11 | sha | T5\cl1229_wf_b_rehearsal\independent\REVIEW_CL1229_B.md | f28a259bea18bc5de562fc7658537859d4a8c22ffb42d93933bf000e7b13f5a0
C12 | sha | T5\cl1229_wf_b_rehearsal\independent\CLAIMS_REVIEW_CL1229_B.txt | 33f925fbc106939c420cc9e34592d417bd932bb54cfbccba3fe329f81b7b8102
C13 | sha | T5\cl1229_wf_b_rehearsal\RETURN_CL1229B_OFFLINE.md | 8f7bda00900b9c50e6895b3b2fdf9cec3390ab03439300d1f1f53004f4d1bd39
C14 | sha | T5\cl1229_wf_b_rehearsal\CLAIMS_RETURN_CL1229B_OFFLINE.txt | 9e0623bad6d2bbdf07a263933d10aa30409b8466a2d84454ba496fc5105a0d38
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\wire.py | 47d06b0cf9be920c2e37168ef42539b61991e7ff84fbfc64577cfb66cb647913
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\codefiles.py | b58b01ed08d8437ecede5a400628f47cc9458e146d06266ecd1146d6a2440990
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C18 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\sign.json | 9b8ff88de7a6e3137958acd912ef82b2022faa927069c7cff06a9001d43cb5a9
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\launch241.py | 4f3c7b1f0fef5021fbff03736b36587261d9912b4d54e54d7a34848bf8294ed7
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261006.json | 1b6c94b946bd3d4dca8c6778cc99cea77307d8d0d6e9c1e84874176d0b2c5885
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261007.json | 564eb44ef6a63c6dd992a5153e1111f436d0ca3c37000b0afc1407b530e42e96
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261008.json | ab8a2aae36134db0ca52f9457b4a469e4202cf62f8620b7abdd8b9faa86e9338
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\prepare241.py | 252835378f24e11c8f5b7caa8275cf9cd6414ee9da06dbeb61982cc53057fc65
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\package\code\cl449\supervisor.py | 92371c050251ed5b8852d35ac46ba22aa906ea7d7835c95c271a6d9681f90c6f
C25 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\package\code\cl449\codefiles.py | b58b01ed08d8437ecede5a400628f47cc9458e146d06266ecd1146d6a2440990
C26 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\package\files.json | 05ba70a7413e4347de35f72fd3ef3aa61600d3db4e49c50bbc40958ab594a4c0
C27 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\package\platform.json | 4c71644105dbba8f1f20c34ab20c3c57cb3cc3412e4d6dfae7a1662e52cd5f7e
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\package\exercise.py | 4d8396ddc59e177036116785e563ebc6ebada7697566dee33b7e9713c265ca52
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\result.json | 02b79f5a76d1ab75d65877568e7dfb21699b5acdb34a1213daa9dcbe5039aa69
C30 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\inventory.json | 132856aba600f0a2471411076a5fe86a5496b1b18620cae4bc2b52cc6f93a99a
C31 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\deployment.json | a4fbed21e52ed8bd47ed22d87138a845031c7359f91f6c727a8c8223b6a7d79c
C32 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\derive.py | 2f8e8d7ecafc0f86ff8e2569a6587b83d7cc0fe392b4873008a8704db8eb51bd
C33 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\supervisor.py | 9284c359e7ec8885503da13dde3090406fc5c6951948896e139b376c070b1be8
C34 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\production.diff | 601521e31250ca787dc48ddb9441b133dbe0ffa2ecffef0f2cb979c01981c55f
C35 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\standin.diff | 4821437d6991d59078bc8a4f04bf09dfe7c7b0035117fd30e9fb592255a4253c
C36 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\production.manifest.sha256 | 1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8
C37 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\standin.manifest.sha256 | 78ef2f62e28f741036e619fcd4ec45bb0569235de0bcc2974c6bac87b81c86cd
C38 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\impact.json | 843ea47f124b54bd2c85cea9346ac4ce9f6ae72761cb7a2c5681219c39f63272
C39 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\realbind.py | 6a1555a5d543e31b6532949d2f4a8ff2e7b85ed603bf9e6fedb63e7de8b1667f
C40 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\package\code\cl449\worker.py | 0cd5cbd856aef7750e27d5077b9a4a8afb275ede27758d7d9777f66022c92c38
C41 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\package\code\cl449\wire.py | 47d06b0cf9be920c2e37168ef42539b61991e7ff84fbfc64577cfb66cb647913
C42 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229_rehearsal\package\code\cl449\receipt.py | 3ba1a4bc4cdc22f90d735eda7e55aad1de4bde9b52f9fb91e38489d0fe08e8ef
N01 | nocode | Executor declaration, proposed procedure, scope, limitations and pending decisions
```
