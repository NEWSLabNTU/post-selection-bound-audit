# CL1318 | DenseTNT | Taipei, 17 December 2026 [C01][C02]
Tier 3 - Premature access could invalidate a one-use handoff. Keep the original holds [C01][C24][C41].
Action: none

**No formal results.** Administrative delta and offline code preparation only [C01][C04][C06][C17][C27].

## Production [C03][C05][C10]

The original 118 wrapper ran admin18_118.sh as cl1318_admin01 at 20:32:04, exit 0 [C04][C05]. Seed 06 covered 5,858 windows and 3,299,254 actions, both production exits and independent readback returned 0 with result references, last at 20:22:41.227250 [C05]. Both 06 end builds equal the respective B2 a02 06 identity, as did their earlier actual builds [C05][C10][C11]. Both 07 actual builds match B2 a02 07. Seed 08 has no spawn yet. STOP, YIELD and complete absent [C05]. This establishes 06 administrative closure. Full-wave identity reconciliation still needs the other six exits, phases, complete and outer return [C05][C11][C12][C39].

From 20:23:07 to 20:32:04, seed 07 advanced from 14 windows and 3,197 actions to 135 and 87,958, or 84,761 / 537 = 157.84 actions/s [C03][C05]. At that early rate plus the observed 54.06 s between the final producer and readback exits per seed, estimated completion on 18 December is 02:12 for 07 and 08:01 for 08. The prior full-seed estimate was 02:15 and 08:08. Changing window mix, I/O and transitions can shift these times [C01][C03][C05]. No added launch. The original batch loop checks space and runs both producers followed by the independent lane [C12][C13].

| Bytes after counting completed windows once | Home | Renegade | Basis |
|---|---:|---:|---|
| Lower observed free | 48,868,536,320 | 42,194,628,608 | [C05] |
| Rounded 06 plus 07 credit | 9,216,897,024 | 10,593,808,384 | [C05][C09] |
| Full budget | 57,357,765,632 | 46,555,235,840 | [C09][C10] |
| Full margin | 727,667,712 | 6,233,201,152 | [C05][C09] |
| Projected at 08 without further drift | 40,188,256,256 | 32,092,946,432 | [C05][C09] |
| Original 08 entry minimum | 38,948,588,544 | 25,347,745,280 | [C09][C13] |

Both ext4 parents passed mount and user/group quota checks, 4096-byte blocks, free inodes 226,430,170 and 111,583,047. Reconcile actual quota, blocks, inodes and outstanding commitments at transition. No further reclamation planned [C01][C04][C05][C13].

## Original A and B [C01][C24][C41]

- 241 via ssh_log number 9662, admin18_241.sh at 20:32:43, exit 0. Original writable parent met the ext4 and user/group ESRCH criterion. Target /home/thsxw/womd_recv_v1/densetnt_b_cl1308 absent. Both interpreter paths executable. Available memory snapshots 120,466,520 KiB on 118 and 118,530,508 KiB on 241, with 48 and 24 CPUs in affinity respectively [C04][C05][C06][C07][C08]. No peak or future exclusivity claim [C18][C21].
- 241 has 1,318,448,955,392 B and 232,138,654 inodes free. Three rounded payloads consume 29,030,141,952 B, leaving 1,289,418,813,440 B gross before other commitments, reserve, indexes and peak. Keep nine inodes above reserve. Use the smaller of current free and authenticated remaining allocation, debit each completed intake once [C08][C18][C21][C23][C24].
- Both ends passed the designated private DenseTNT_AB mount and owner checks. The smaller gross reading is 16,204,346,216,448 B. Both SSHFS endpoints returned zero available inodes, which does not establish usable remote file count or account quota. Owner privacy confirmation supplies no quota [C04][C05][C06][C08][C25][C26]. An effective allocation of 51,420,000,000 B plus overhead and competing use initially, and 32,000,000,000 B before each seed, remains to be attested through expiry. Exact concurrent commitments and endpoint execution limits are unresolved [C18][C23][C25][C40].
- One common deadline from the first offer through all three roles of the seed sequence, verification, acknowledgments and outer exits, at most 86,400 seconds, no extension [C18][C19][C20][C40]. The historical two-leg proxy is 14,291 seconds. Starting at the 08:01 estimate gives about 12:00 before additional verification, B4 and reading. Neither a current duration guarantee nor a live expiry exists in this preparation [C01][C09][C40]. No offer, sample, deployment or reservation [C04][C06].

**Exact call chain for the original operators** [C14][C15][C16][C17]

1. The local AB directory contains 28 byte-preserved Python files from DELTA15 C01–02 and C07–22 plus the ten LAB members. AB.sha256 is outside the code tree. Use the real absolute paths to bind code_files independently for each role. Keep the CDE candidate separate [C14][C15][C16][C17][C18][C27].
2. After full B1 close and B2 a02 acceptance, reconcile checkpoints, per-seed build, phase identities and independent receipts, retain a01 failure and CL1205. Bind private journal, unspent register, exact roots, plans, anchors, runtime, quota, actual command, deadline and independent dossier hash in the existing authenticated domain. These are outstanding site inputs [C11][C18][C21][C22][C39]. A uses the original two 118 roots and a fresh exclusive 241 intake directory under the approved parent [C21][C24][C38].
3. Original detached role parent uses the designated interpreter with -I -B, parent14.py, role and private journal path. B3-source and B3-intake use /usr/bin/python3. The independent pin stays outside argv. The parent checks the dossier, worker and signed command before site_parent.supervise. The existing operator uses binding14.snapshot at both ends, join on both authenticated public records and publish once per end before any payload. No new service [C18][C19][C20].
4. After prebinding the two servers complete 06, 07 and 08 autonomously via operator_ab.entry, entry_ab.operate and controller.b3. Retain 60 frames on 118, deliver 30 on 241. Require both outer exits, EOF, acknowledgments and signatures. Verify binding14.closed at each end and accept_on_241 once. An ambiguous exit or lost acknowledgment holds both without retransmission [C19][C20][C21][C23][C24][C38].
5. B4 uses the same intake journal with the accepted A receipt and original unitraj_cu128 interpreter, through parent14.worker, operator_ab.entry and downstream.b4. Verify native inputs, features, order, both views, support and folds with the independent scan. Close via the original journal and binding14.closed. No provider, scoring or GPU dependency [C01][C18][C19][C21][C22][C32][C33].

## Separate decisions [C01][C24][C27]

- C. Local site18.py belongs at bridge/site18.py beside link18.py in a separate review copy. provide118 and consume241 use the original supervised Routes with independent role and scope grants. The original restricted direct encrypted pipes, authenticated signer, registry and consuming release remain unbound. No table on PC or the B3 share [C24][C27][C28][C31][C32]. The earlier 118 to 241 connect and accept timed out. No new probe. A distinct authorization would be needed for one time-bounded, zero-application-payload mutual authentication and paired EOF check at the approved exact private endpoint, no credential or firewall changes [C31][C34].
- D. proposal_from_pins supplies the thirteen original fields. The positive-control disposition locks the method in advance. evidence241 delegates to evidence-only B5 after the signed source ruling and complete evidence. Separate explicit activation still required [C24][C27][C28][C32][C33]. The withdrawn 5/10/5 mm proposal and unresolved use of the descriptive minimum cannot supply the decision [C35][C36].
- E. The reviewed link18 and main delta distinguish internal E9 for K6 synthetic outcomes from T1 including the real placebo. Each needs its own signed scope, reader configuration, restricted pair and reservations. The measured final-reader K6 obligation precedes T1 [C24][C27][C28][C29][C30][C37]. Review of link18 and main does not cover the newly supplied site18 adapter. No real access or scientific pass follows from this local handoff [C01][C27][C30].

```claims
C01 | sha | T5\cl_mainline_next_after1316_20261217\NEXT_KEYAN10_AFTER_CL1316_r2.md | 6d381a6729ec5acb3b76f911656cdd6953e10417c44f3d099bd522a47a89b37f
C02 | sha | T5\cl_mainline_next_after1316_20261217\CLAIMS_NEXT_KEYAN10_AFTER_CL1316_r2.txt | a625232e45e499ed1e52c1af86c2ea346af908fe97a7c9a408598cfc8b859801
C03 | sha | T5\cl_mainline_review_1316_20261217\OBS_POST_CL1316.txt | 3a149cfeabf09a12765838f081621d31e8f29870432e8c6c45d6f8988bdfd829
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1318_dense\admin18_118.sh | 812b60c27ab408485c4bc451aed25cf4f7f2fd5d8d73f3bb1a3e38c1bb0fc6c6
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1318_admin01 | cf1116bf7f8a7cbcd01624b631cd0f23aa1e5e69be87720c8430f2f0c2104d50
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1318_dense\admin18_241.sh | 1579a3202dd0cf0e9dc0e6d9111ea95035fbb909098ef394c8a30b23f8c701f5
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9662_10.4.42.241\meta.json | 7c94b207ffad33167c22857e5dc58122784ad138fcb0de48acabbd1343d8695e
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9662_10.4.42.241\stdout.txt | 78646a5f16e439043ae83f78572904a77bc8af0eff9c14e74d0c8f78cbe5c97b
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1316_dense\CAPACITY_CL1316_DENSE_r2.md | 0c72343947db2a8a13a939034826f54e55269d73d25a236de37dc62da9d0da77
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1315_admission01 | 2656182eb17f33714e1c3abda759bc6dcb069f0653df492b2fccc925f96801da
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1315_dense\ADMISSION_CL1315_DENSE_r2.md | a8664739374e37af7cf938b73eedd8246f96f482120edf1e1adace77925dd150
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\boot.py | fb49f14c84153a04b06906e67c94ed550ae15a5130ff0131941187748aac32d5
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\control.py | b916b20cc4ea3081c828b5d3d6d58d5fd2d83413ba14d12e82bb50af49368a3e
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1315_dense\DELTA15.txt | d29fe48d9aef551a43a6b9c6bff2fe318c5881c1f20af91cc687458c624b845d
C15 | sha | T5\cl1315_keyan10\work\rv2.txt | 1dc56d06491990e9c283b718e217b32830b6d1cc9feed505ef2d8665cfe69067
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\lab\standalone\LAB_ENTRY_PINS.txt | ce453c21a4e5314b6f0a47c49b35392ebe1bfea719c0809e7bba05965b7d29a0
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1318_dense\AB.sha256 | fc962dd7c3194900d7c6e072e4841e6e88b11c4c49b71ea3cbf60f694a392cb1
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1314_dense\parent14.py | 996205095f028398ef984d3320423db53b97d53144caad49379a70071994607a
C19 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1314_dense\binding14.py | 9cfcd079be015ff97795220c03e40fbba371dcc2a4057078064ebce23d3ebaa7
C20 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\lab\standalone\site_parent.py | 8f51f7cd34c4073757eed7ae18b169c1cf2e4b5d31fe82ebe45e94b52ac09df7
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\lab\standalone\entry_ab.py | 285d79b3f3dcab6d677ca0f28ac0d724a2d50e1d45223771d245a06e39b261cc
C22 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\lab\standalone\registry_ab.py | 5d3f57de45471e7325c80b4cc2212a77c08a61becd7dfed275ee1ab1b36fb0fb
C23 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\lab\standalone\operator_ab.py | 59b35df75e7211dbc97c084b7d82c5a30a2749a9728add1fa79e90156dc11850
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_118\DECISIONS.txt | 0a518eee7b43fb6cb351eba25ac4d0b1c415a37825dba0081837bc84bc0d082d
C25 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\lab\standalone\vault.py | 77861ee14def26a0a3111f4598248f4af94592f70d7134edeecebd1ed23f56e1
C26 | sha | T5\cl1313_keyan10\work\owner_home.txt | 4bf88e7516610117918452d2751989f521852d116f3f68e781276ed27a244981
C27 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1318_dense\site18.py | 654f2d848757f23d5982047e7a383c694e7b84b8041b8da660c0d6fff39d1ddc
C28 | sha | T5\cl1318_keyan10\dense\link18.py | aefb6181e1c5151fd5fe495da14941f4026e4e85802fad61d5dcae6641413522
C29 | sha | T5\cl1318_keyan10\dense\main_candidate_CL1318.py | ddbbb97939d45eee55732c912ffdd601bccae112066bd08edbac49439f3b3c8c
C30 | sha | T5\cl1318_keyan10\work\review2.txt | 65fdb5bd4a778d075044cea6cdcbb2386c47f73ea6e6ad92d4c27801d8554f59
C31 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_118\bridge\routes.py | 8a381b48b0247744ca58ea540821832af25b4cdc05c60e15caba1e43f42c4614
C32 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_118\bridge\downstream.py | deb77c63bf49c364a755ec4d510fdfe2190b64ccbdc510695a9db9765b3900b5
C33 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_118\bridge\reader.py | 1f1e2656d0301ca09e3ce1629116d279bb8afb73bd9d21b2b266b187fb815a4c
C34 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_AB\REPORT_CL1312_AB.md | ed491b3109ea460b36bba151f79c40fd205d1a5342f5de75df8efd5475b9257e
C35 | sha | T5\cl1300_handoff_keyan10\HANDOFF_CL1300_KEYAN_10.md | b5aef779f1938fcf16f849ee328823930ea0158d293d71be0db9a8225f5e8cdf
C36 | sha | T5\cl1276_k6_physical\REVIEW_CL1276_AFTER_OPINION.md | 71028ae31ecfd5dbe7cfd7077ecb0d3f50c78f60c88e8b451a8d9202d8bd2944
C37 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C38 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_118\bridge\controller.py | 33322b94a1932959da3287b0d923a80b2f3ab8e3d97db8f42ce9e86bd16421d3
C39 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1315_dense\bridge\origin.py | 2873e3a08ccb307328e2b990359eb58d81da197db349fa3c692d9153d8d01cdc
C40 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1313_dense\HANDOFF_CL1313.txt | 6606af6d4c1c82f9a938e789cd649f831897566be7d0d7bfa332bb29e75d2eb3
C41 | sha | T5\cl1312_keyan10\DECISION_CL1312.md | c2389587323b6bea80bdcbec6e45da70e004cf290940a094e4ede39710e5338a
```
