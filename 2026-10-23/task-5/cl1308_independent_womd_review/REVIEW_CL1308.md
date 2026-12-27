# CL1308 independent WOMD review
Tier 3 - A wrong comparison or an invalid first attempt would compromise the record. Preserve the original evidence and withhold use on any material conflict.
Action: none

Local review under cl635_skills_release_active, v6, research-core and research-analysis [C002][C003]. Scope follows the assigned paragraph at lines 8–10 and 20 of the request [C017][C018][C004] and the later B1/B2 difference check under the original remit [C019][C020][C021]. This document and its verification receipt are the only deliverables [C017]. No host, payload, weight, training record, seal, candidate execution, release, scientific signature or change to an existing job. No extra research access or compute.

## 1. Wayformer WOMD v0.6 scientific text — PASS

The disposition applies only to the exact module at [C006], compared with [C007][C009]. I checked the 41 source register hashes and traced the governing definitions and changes. No scientific correction required. [C005][C008]

- Lines 100–117 separate evaluation-fold calibration B from the training-table gain W3. J is Top-1 ADE in mm over raw frames 21–50. G(X) = J(S0) − J(X). W4 is the primary N6 gain over C-eval. W2 is the key secondary S gain over N6, including differences in policy tuning and cost. W1 = W4 + W2. The direct N6 and S gains agree with B + W4 and B + W1. The calibration contrast B − W3 is J(C-train) − J(C-eval). Replacing B with W3 shifts both totals whenever the calibration gains differ. Abstentions and L = 0 stay in the final population and can retain calibration gain. These are arithmetic distinctions without causal attribution or new W states. [C001][C006][C008]
- Lines 17–19, 84–98, 117 and 170 preserve the pre-exclusion census, signed paired native-minus-CV gate, fixed Delta for at least two passers, original thresholds and the two-of-three disclosure. One passer allows only that seed's numbers [C006][C008]. Zero leaves gates and archives. Neither case permits joint W grading. Average within scene over passing seeds before resampling. Use the original 2000-row prefix plus 18000 further draws on the same stream, paired marginal 95 percent intervals and no endpoint addition. The separate noise interpretations require all three passers. Support, output semantics and calibration tables remain family-specific. The MTR candidate lines 320–323 and DenseTNT/NDPNet r3 D6–D10 and E2–E8 agree on the relevant contrasts. This comparison confers no approval on MTR or a fallback. [C006][C008][C014][C015][C016]
- Lines 121–152 and 186–199 retain AutoBot prediction ownership and prior exposure. Existing results informed the descriptive display. No retrospective Wayformer forecast, discretionary checkpoint choice or reopening of AutoBot follows. Lines 158–172 preserve the chronology of training and P7, WF-T receipt before effect, exact-byte approval and registration push with timestamp, then separately authorized training tables and item 12b. Main, noise and curve uses remain distinct and their analysis rules are fixed before the main read. Existing production keeps its own permissions. [C001][C005][C006][C008]
- Reviewer exposure before this decision includes the prior AutoBot launcher review, available historical AutoBot results and cross-system examples, and technical reviews of WF-T, WF-O and DenseTNT B1/B2. I knew the protocols and production history. I did not inspect WF-T private values, WF-O prediction files, evaluation labels or formal Wayformer WOMD scores. This is an independent review with that history disclosed.

## 2. Paired gain implementation — PASS on both changes

I checked all 30 hashes in CODE.tsv, parsed source without importing the candidates, and reproduced ROUTING.diff against the indicated predecessor files. The three additions are the shared reduction code in two locations and the K31 integration module. This is a static finding about the changed paths. The separate training-table producer and full operational reader release remain outside it. [C010][C011][C012][C013][C029]

- WF/MTR. native.py 126–150 and cl298_core.py 166–175, 298–299, 379 and 442–444 supply direct gains. main.py 42–46 retains independent.review. independent.py 121–122, 146–152 and 247–287 supply the second fold fit and training-table evaluation. three.py 44–85 now preserves both arrays through compact and returns internal.decomposition. dual.py 19–78 checks the eight paired columns, uses the existing W results and checks the bands independently by draw multiplicity. joint.py 30–52 selects passing seeds and grades only pooled W endpoints [C010]. A missing required table fails before this path. MTR certificate rows stay separate. [C010][C011]
- DenseTNT/NDPNet. main_candidate_CL1308.py 188–208, 210–241 and 254–271 carry the original F0-29 gains on aligned products. basis1308.py 8–57 compares direct and reconstructed totals, reduces the paired calibration difference, and checks the same-index summaries. When a passer lacks a table its W3 and calibration difference are unavailable, as are those pooled columns. Other columns retain the passing population. The second reduction checks stored gains and arithmetic, without claiming an independent model refit. A missing seed receipt cannot serve as a failed gate. The original three-seed path still requires all seed products. [C012][C013][C014][C015][C027][C028][C030]
- The K31 caller must use the declared CL1257 overlay and bind its changed code. Only the returned in-memory _private_decomp contains the added K31 contrast [C012][C013]. Lines 345–351 remove it before either JSON write. A consumer reading only those files cannot retrieve the new column from them [C012]. No additional export is authorized. The code change adds no predictor call, target access or new fit. No material repair to either reviewed change. [C010][C011][C012][C029]

## 3. Additional DenseTNT r1 to r2 review — B1 PASS, B2 PASS

Both manifest sets and all members match. The only member changes are B1 control.py and B2 training.py [C022][C023][C024][C025]. parameters_r2.py 16–39 checks both exact revised package identities by domain and binds the original owner, request and receipt. The original issue.sh 12–23 and boot.py 124–145 check the submitted identities. A stale manifest cannot satisfy the revised derivation. Existing single-attempt, resource, separation and close conditions continue. No approval of live parameters, prior attempt status, host readiness, transfer or later use. [C019][C020][C021][C022][C023][C024][C025][C026]

- B1. The prior in-memory insertion order differed from the sorted JSON on disk. storage.digest preserves dictionary iteration order. control.py 132–144 now writes a complete line from boot.encode and retains the decoded canonical object, matching CPU close at 161–174 before combining the lanes. The later sort is by window position. stream.b1_close 41–63 still verifies ordered physical keys, placement, counts, hashes and end of file. Short writes, wrong assignments and changed rows remain failures. [C022][C024]
- B2. b12.b2_table 127–145 and build_table.table 13–22 provide actual eligible counts. training.py 15–19 and 108–119 retain the same ordered pass, check upper-stratum ties and membership, and require independent.verify with zero tolerances before adding ten signed 64-bit support counts to the private NPZ. independent.py 24–41 still requires every layer to have at least five records and checks individual assignments, cut bytes and median bytes [C025]. No additional target read or outward field. [C023][C025]
- This supplies the missing numeric input for CL1257. Its main_candidate_r2.py 329 and reader_r2.py 272–284 still require the bound same-model, seed and checkpoint context with cuts, values and support. A bare NPZ cannot assert that identity. Missing support, identity mismatch or insufficient cells leave W3 unavailable. No change to the reviewed producer is required. [C025][C027][C029][C014]

## Evidence

```claims
C001 | sha | T5\cl1308_keyan10\OWNER_CL1308.txt | ae0aa51dd8ac06502a26aa8df6302dc400c6f911c236d065b699e79657aee394
C002 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C004 | sha | T5\cl1308_keyan10\OWNER_CONTACT_CL1308.txt | c01d3bc12092d0704e38dd0757e1411f15c9de55286834e935bd21ceb64e145e
C005 | sha | T5\cl1034_wfwomd_module_v0_4_freeze_start\FREEZE_START_CL1034_WFWOMD_MODULE_V0_4_r2.md | 3cd7d7d712387b7e7ff312cbbb50936670dba086d4ed40106610afae7168ca79
C006 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C007 | sha | T5\cl1308_keyan10\wf\CHANGES.diff | 9e78ce3fbd3b13658d48bb478fb2f5973c6c74f363b66b54cca47c0009ceae10
C008 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C009 | sha | T5\cl1305_keyan10_mainlines\wayformer\MODULE_WOMD_v0_5_CL1305_DRAFT.txt | 95781ccdc0b50fd1f1a1688fcb5d43f409d960b67b3bbbc57e48444585da0d9f
C010 | sha | T5\cl1308_keyan10\readers\CODE.tsv | 5c17227366b304aa500800c59e3bc7cbdc89283f6c5f4dd4b2dfae36d3f72522
C011 | sha | T5\cl1308_keyan10\readers\ROUTING.diff | 4dbf580437da08c7189afdb9757c7e8df38058a51e4e50a112be0d676802f5bf
C012 | sha | T5\cl1308_keyan10\k31\main_candidate_CL1308.py | 4254c283d37eaf1516a7be3b258bfc8b64b87bf74431353973ff957661134a46
C013 | sha | T5\cl1308_keyan10\k31\basis1308.py | cfb3a77bc6d4aec6f773dfb8f602e99d32a414598e34b42b5fc47ef5a49c99e9
C014 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C015 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C016 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C017 | sha | T5\cl1308_keyan10\LOCAL_CL1308_r3.md | f2f604a06f9144e9e1d9b53872a7619b55644d028550d55db1df6c42a692d9a7
C018 | sha | T5\cl1308_keyan10\CLAIMS_LOCAL_CL1308_r3.txt | 71cf26b493bf9df5462589426c2a8943fe7d90a95c2d832ab0e9c6838a3ca797
C019 | sha | T5\cl1307_keyan10\OWNER_NEXT_CL1307.txt | b24cf9247928eaad8b6341e24e3c1d9f8fec8171f1a439c47022777cbb0e65e5
C020 | sha | T5\cl1307_keyan10\REQUEST_NEXT_CL1307_r2.md | ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec
C021 | sha | T5\cl1307_keyan10\CLAIMS_REQUEST_NEXT_CL1307_r2.txt | 1412aca1fed041ae1fe40b8029863bcf222bec63a224334782c004237e92abb0
C022 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1307_dense118\r1\MANIFEST.B1 | f0ea95e41057bd6cc52673a793d3b9ad7dcf3088d3c301b77fe16b1e27bc493b
C023 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1307_dense118\r1\MANIFEST.B2 | 834f05af1451ccf4d4343bb3e422b519188810491780613901a62ebc84baf68a
C024 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\MANIFEST.B1 | 0ff830ded961471952a148495457f842ded9479114652290241253afd2f2df03
C025 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B2_r2\package\MANIFEST.B2 | 9063b9966e169390d459216122d7409e587c3890e18b7f8eedde4c77579ffcf7
C026 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\parameters_r2.py | 6bc5807fb9673555c2012789be860d5ab25e339cbbcdcd99fd57cc30bd2f1f41
C027 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 1201d3d09145ccc3246f1a40233f230f4171d30547502c36fcfb78860a501bcd
C028 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\draws.py | 526e1b3dfff77039b788549c89ddf8bb434d821c0dbb253629118506928d2b85
C029 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_r2.py | d2c54015b28dd03f6670c0a2b09a3f5e4252e1d58626c69e2314b170be37a613
C030 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\common.py | 01b2b80b24dc0d1bfb981467c123847af9479d42db87cd63c4cc9db2284fb4f4
```
