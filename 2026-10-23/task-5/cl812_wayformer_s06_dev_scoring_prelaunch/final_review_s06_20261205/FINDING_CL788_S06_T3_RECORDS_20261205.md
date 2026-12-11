# Wayformer 20261006 — T3 records and chronology finding
Tier 3 - An incorrect historical binding could conceal a missed pre-read deadline; this records-only finding grants no access or remedial authority.
Action: none
Kind: disclosure

Audit dated 2026-12-05, prepared at 11:08:54 UTC (19:08:54 Taipei), under the supplied dispatch, research-core, CL635 discipline v4 and reviewer tools v6 r3. [C01]

## 0. Scope and classification

Step zero passed: the dispatch digest is 91980dbe7a7abaa937c80ff034ea17661f7213b30a62e21541814c115a0b740e, its adjacent receipt binds those bytes and ends RESULT: PASS. No documentary contradiction to the dispatch's stated missing-evidence premise was recovered. [C01][C33][C34]

**Finding:** I recovered the seed-06 checkpoint/input bindings, native-repeat and fixed-permutation record, and the paired formal/certificate packing record. I did not recover a dated Wayformer CL143 T3 implementation/dependency/ordered-input acceptance, its original-repeat/P1/P2/P3 execution receipts, or a separately identified B10 changed-batch execution for this checkpoint. No actual event closing the applicable T3 pre-read implementation window is established by the searched evidence. This is an evidence gap, not proof that another custodian never issued or executed an item. [C02][C05][C10][C18][C19][C20][C21]

| Classification requested | Result |
|---|---|
| Original recovered | The component records and separately identified executions listed below, including the original AutoBot CL143 report as a different-model historical record. [C06][C07][C08][C09][C10][C18][C25] |
| Custodian explicitly confirms not executed / not issued | **No such explicit historical attestation was recovered.** Neither the earlier walk's “not found” nor this search is promoted to that category. I cannot certify nonexecution across unsearched custodians or the unavailable interval of the local chat archive. [C02][C05][C20][C21][C31][C32] |
| Not located within the stated search | Wayformer T3 implementation freeze, dependency release, accepted ordered two-arm enumeration, T3 original-repeat and perturbation receipts, independent changed-batch execution/disposition, and an authenticated actual closing event. Last identified records custodian: this CL462 continuation in the CL471/CL788 role named by the dispatch; CL812 holds the downstream release question. [C01][C02][C20][C21] |

## 1. Dated freeze versus recoverable components

The governing Wayformer plan's B10 rows, lines 71–72, retain final-checkpoint tests and require the 31-slot input/list binding within the label-free deadline; item (iv) at line 136 separately requires the model-specific CL143 implementation and dependency digests at the existing pre-read code-freeze points. The inherited T3 specification is Amendment Stage 2 B10, lines 373–383: both input arms, fixed input/random-write order, unchanged masks, same batch splits/positions, an additional original repeat, and P1/P2/P3 comparisons. Its execution deadline is before that seed's dev scoring. These are distinct from having published the plan or built a cache. [C03][C04]

The following original metadata are recovered. Digests identify existing files, not a new freeze. [C06][C07][C08][C09][C30]

| Component | Original locator | SHA-256 |
|---|---|---|
| Final checkpoint binding | cl788_wayformer_ledger_stage_b/records/s20261006_formal_first_readback/final_checkpoint.json | 1e5c598bd2827c0b1d2df6df92536ae9cbbbfdf8ccfa906ac300f537bfa76f54 |
| Input preflight | cl788_wayformer_ledger_stage_b/records/s05_full_01/INPUT_PREFLIGHT.json | da21e253076a4d6e6415bf75ed3000514ae3adf9ef559cc9bf0e9484b27f16f9 |
| Ordered speed-list file | cl788_wayformer_ledger_stage_b/records/s05_full_01/SPEED_WINDOWS.json | 3a290e5b9b2dbb20413ebce8f95c442515db4c54fdc43f1be7e614c8e2f0b30e |
| Window identities/counts | cl788_wayformer_ledger_stage_b/records/s05_full_01/WINDOW_COUNTS.json | e9fc17a52382ae170ced4d4b0923c1ee83a06ba627e130b4ea6fa4f4d14a856f |
| Formal header, including model/control binding | cl788_wayformer_ledger_stage_b/records/s20261006_formal_first_readback/formal_header.json | 147e91e16a8f9c088a6388e3d7c236513ba743dfbffdc497620aa2707d294d7b |

The binding identifies epoch 150 checkpoint /tmp3/thsxw_wf/train/formal-s20261006-v1/checkpoints/epoch=150-bddd2883f92674868.ckpt with digest aee1b31ce302ddc9c10437ce6e2028226b23d8bddcd9ef9f66db9e3504f3056f. The input preflight and formal header bind cache INDEX 7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d. The header embeds the model/control identity for this checkpoint and the same preflight/list. [C06][C09][C10][C30]

Metadata recomputation gives **959** native S0 windows with n_occ below 31 and **3,100** occupied-slot deletions across all **100** speed-list rows; every selected speed window has 31 occupied non-target slots. The list is stored in four strata with rank restarting within each stratum, rather than one global rank. Preserve actual file row order for the delete arm; the registration orders deletion slots ascending within each list row. For the S0 arm the native cache window_id and composite recording/anchor/center identity are both recoverable; a T3 acceptance must specify the enumeration it accepted. No new T3 list was generated here. [C03][C04][C06][C07][C08][C19][C34]

**What these dates establish:** the full cache generation record runs from November 30 12:19:47 to 13:07:13 Taipei; the full-input acceptance and ledger release are documented that afternoon; the formal header and control record bind these components by the documented November 30 formal completion. They do not supply a dated acceptance of a Wayformer T3 script, its dependency closure, or an ordered T3 enumeration containing both arms. The November 30 CL784 r2 walk had explicitly found only the AutoBot CL143 candidate. [C05][C12][C13][C35]

The recovered original cl143_t3_supplement/cl143_t3.py, SHA-256 ed438257bdbadf01a1c926c0e1e4b6041cffa6b7026c3129db0205782025bb85, is the AutoBot implementation with 14-slot assumptions. Its REPORT_CL143.md is dated November 13 and reports AutoBot seed 20261007 epoch 100, 423 S0 inputs and 1,400 delete inputs. It is not an execution or implementation acceptance for the Wayformer checkpoint above. [C25][C26]

## 2. Which actual event closed the pre-read window?

The records establish the following order; all local times below are Taipei. [C05][C12][C13][C14][C15][C16][C17][C18][C35]

| Event | Date established by original record | What it establishes |
|---|---|---|
| Wayformer plan publication / freeze | November 21; push57 README records approval of the exact plan bytes and their registration | Method/plan registration, before training; not a later final-checkpoint implementation freeze. [C16] |
| Final seed-06 checkpoint available | November 28 07:47:30 normal training end, documented in CL784 r2 | Identity and availability of the final training checkpoint, not T3 acceptance. [C05][C09] |
| Stage A acceptance | November 30 09:57, GATE_CL787_STAGE_A_r3 | Accepted the synthetic Stage A package and explicitly retained Stage B work; not a complete T3 or label-free acceptance. [C14] |
| History-cache build signature | November 30 10:40 signature, recorded 10:41 | Authorizes cache construction, expressly distinguished from reading; no T3 implementation/list acceptance. [C15] |
| Full cache / full-input and forward release | November 30 cache interval above; release at 15:15 | Component production and authorization of model_check/formal/certificate/compare/access_check, with stated scope. [C13][C35] |
| Same-checkpoint formal forward | Completed November 30 16:55:50 | The speed-list-before-forward deadline is already historical; this does not itself identify an applicable T3 code-freeze acceptance. [C03][C12] |
| Paired certificate/comparison finish | December 2 14:15:25 terminal, observed December 2 19:12:03 | Packing result, not a dev target opening or T3 acceptance. [C18] |
| Held-out status at CL943 registration | December 5 push README says before step 7b and any held-out label connection | A bounded registration-time statement, not proof of all later or other-host accesses. [C17] |
| Current CL812 pre-read handoff | December 5 HANDOFF r2 retains real F3 and scoring HOLD | No earlier real F3 opening or separate dated acceptance was established there. [C02] |

**Actual closing event: not established.** Plan line 327 specifically closes the speed-list lock interval before speed measurement or ledger forward. Item (iv)/lines 71–72 concern implementation/input binding before the applicable read/freeze point; they do not equate the first formal label-free forward with first real target access. The inherited table at lines 438–439 places the minimum-usability gate after freeze. The recovered Stage A and CL788 releases accept limited component scopes; neither is an original Wayformer T3 acceptance. [C03][C04][C13][C14]

The local shared access log has a Wayformer CL447 build entry, but no CL812/Wayformer scoring-opening entry was returned by the targeted metadata search. Its completeness and current remote reconciliation are unproved, so that absence cannot certify that a real opening never occurred. Likewise the live hypothesis ledger corroborates the November 30 component acceptances and later CL812 prerequisites, without supplying a T3 freeze or first-real-access event. [C22][C23][C24][C34]

Thus **no missed T3 implementation deadline is demonstrated by a recovered closing event**, and timely compliance is also **not established**. It would be incorrect either to backdate a freeze to the November 21 plan or to declare the implementation window still open merely from missing access records. The unresolved event is the earlier applicable acceptance/freeze or first real read, with its actual scope and dated metadata; the supplied CL812 handoff explicitly leaves that question open. This finding makes no replacement deadline or remedial ruling. [C02][C03][C04][C34]

## 3. Same-checkpoint executions, kept separate

| Execution | Producer / original record / date | Coverage and disposition |
|---|---|---|
| Native same-input repeat and fixed permutations | CL788 forward_controls in code/prechecks_r2.py; original model_check.json, SHA-256 98e4845ad719586b7ee3aad126ed6bfef19d607bfc539c67eaf52e4d2eb74b98; delivered November 30 with the formal completion record | Same epoch-150 checkpoint, cache and locked speed list. 100 native S0 repeats record zero xy/probability differences and unchanged Top-1; 400 fixed-permutation comparisons retain hold. The repeat checker compares xy and probabilities numerically, not all five trajectory parameters bitwise. This is a native-repeat/T5 control, not the T3 original-repeat over both padding-test arms. [C10][C11][C12][C19] |
| T3 original repeat over both arms | Not located | No accepted per-input R0/R0-repeat record covering the 959 S0 and 3,100 delete states for this checkpoint. [C20][C21][C31][C32] |
| T3 P1/P2/P3 perturbation execution | Not located | No same-checkpoint invocation, input/batch-position binding, per-input comparison or disposition recovered. The different-model November 13 CL143 record is not substituted. [C20][C21][C25][C26] |
| Independent B10 changed-batch / changed-composition test | Not located | No separate producer invocation, date, same-checkpoint locked-list comparison receipt or disposition recovered. The historical WALK explicitly left batch-composition control for its applicable gate. [C20][C21][C29][C31][C32] |
| Full formal-versus-certificate packing comparison | CL788 r7 a02 original wrapper output in CL807 records/CL788_CURRENT_20261202_191200_RAW.txt | Same 2,915 windows and 2,563,170 actions; formal batch 128 plus tails versus certificate single-action forwards. Terminal completed December 2; comparison ready, access_check settled/include. This is the Amendment 03 paired-packing execution, kept separate from the independent B10 test. [C18][C27][C30][C34] |

The packing evidence binds formal INDEX 0010142df508811959bb2d0f31118ce3bbcdfcd62e6c643bd2a23e0ef51aff95 and certificate INDEX f695e7267eb4c7720dbfd97dc10a0a4c5b301213e4539f47d09ad240732d2d09. Its packing receipt is 03cc9b95659f1ae4efc15584fcc43279adaae6676f444515ed39b9c4d37800cf and access_check is 7facdba8f6e367609ccda6de696aa5540353e8b02f7ee1933c5f3b14d62068b7. These are original remote locators/digests preserved in the local wrapper output; no fresh remote read occurred. [C18]

The actual forward_controls producer explicitly says B10 writeback, T3 and changed-batch receipts are distinct, and performs native repeats/permutations. Its run_stage_b_r6 consumer routes model_check into that producer and routes formal/certificate into the packing writer. Amendment 03 names paired packing and the B10 changed-batch test as separate comparisons; Amendment 04 revises the fixed-permutation/order treatment rather than documenting an independent changed-batch or T3 execution. [C11][C27][C28][C39][C40]

## 4. Search, unavailable records and audit limitations

**Local search:** 813 text/metadata files in CL784, CL788, CL787 dispatch scope, CL471 top-level files and its CL784 evidence directory, plus individually followed registration, manifest, receipt, CL812 and posttraining-handoff sources. SEARCH_INVENTORY.tsv records file bytes/digests; SEARCH_HITS.txt preserves matches and SEARCH_EXCLUSIONS.tsv records excluded binary, oversized or protected-name files. Large ledger payload/index verification was not repeated for this records-only question. [C20][C21][C41]

**Chats:** the local original chat archive searched is rollout-2026-11-24T17-57-42-01a20cfd-64f8-7351-a1cc-9f1b309817cd.jsonl; its last raw timestamp is 2026-12-02T11:12:09.741Z. Its 1,717 extracted tool calls and 117 T3/changed-batch matching rows are saved. The app's ten recent turn summaries were separately read and saved, covering the later 06 continuation and 07/08 work; those summaries are not complete execution logs for the intervening interval. These coverage limits prevent a global “never executed” attestation. [C31][C32][C37]

**Ledger follow-up requested by the owner:** read-only connector retrieval searched all 5,254 returned paragraphs of the hypothesis ledger and 4,045 of the research journal; matching paragraphs and immediate neighbors are saved with document/revision IDs and modified times. The hypothesis-ledger November 30 entries corroborate Stage A, cache signing and full-ledger releases and point back to the original files above. Neither ledger returned a dated Wayformer T3 implementation/list freeze or the independent execution receipt. Their search terms and retained scopes are in the saved JSONs; no ledger was edited. [C22][C23][C34]

**Unavailable / expected originals:** a dated Wayformer CL143 implementation and dependency manifest; accepted two-arm ordered enumeration; T3 repeat and P1/P2/P3 per-input receipts; independent changed-batch invocation/results/disposition; authenticated actual window-closing metadata. No new server invocation, private custodian-chat search, implementation, substitute freeze, experiment, signature, access reservation or target opening was performed. The dispatch requests this records-only boundary. [C01][C20][C21][C34][C36]

**Premise roles:** governing: C01–C04, C27–C28; chronology/component/execution premises: C05–C19, C24–C26, C29–C30, C35; search and coverage premises: C20–C23, C31–C34, C36–C37, C41; producer/consumer premises: C11, C39–C40. Context cross-check: the original AutoBot CL143 report was read only to establish its different identity; it supplies no Wayformer result. The sources' SHA values were returned before being copied here. Unread: remote-only originals, protected payloads, and complete intervening chat execution logs. [C01][C25][C34]

**Check record:** local metadata tools were saved and hashed before execution; originals and outputs remain in records. The initial optional rank diagnostic assumed a global list rank and returned false; source inspection showed rank resets per stratum, and the separately saved final audit confirms the actual convention without changing the list or inference. Two guessed S05 alias filenames and the initially guessed local delivery-gate skill path were absent; these lookup failures do not establish scientific-file nonexistence. Large early tool displays were truncated; conclusions rely on the later bounded reads and saved metadata projections. [C11][C19][C34]

**Destructive-command scan:** Codex app item export covers the current task through the pre-delivery snapshot: 82 items, including 34 command executions. No remote invocation or destructive/process-control command matched the scan. Historical commands appearing inside source text or old receipts were read, not executed. Manual supplement after that snapshot: this report and its adjacent submission receipt/digest are local writes; the only execution remaining is the prescribed local reviewer gate. No server call is part of that completion. [C36][N01]

SUPERSEDED-OK WALK_CL788_DRAFT.md Historical retained scope statement, not an operative launch instruction.
SUPERSEDED-OK REPORT_CL784_WAYFORMER_LEDGER_WALK_20261130_r2.md Exact historical walk named by the dispatch.
SUPERSEDED-OK prechecks_r2.py Exact November 30 producer, identified by the formal control lineage.
SUPERSEDED-OK run_stage_b_r6.py Exact historical consumer of the recovered model_check record.
SUPERSEDED-OK REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md Historical inherited T3 text explicitly named by the dispatch.

No access or experiment is released by this finding. [C01][N01]

```claims
C01 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/DISPATCH_CL788_S06_T3_RECORDS.md | 91980dbe7a7abaa937c80ff034ea17661f7213b30a62e21541814c115a0b740e
C02 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/HANDOFF_CL812_S06_PRE_READ_CLOSURE_r2.md | 46e847c63817555d1de88b3948c1d5b191ad84789388a74b7e020ef15e463974
C03 | sha | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C04 | sha | cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd
C05 | sha | cl471_wayformer_training/REPORT_CL784_WAYFORMER_LEDGER_WALK_20261130_r2.md | 9230fb81c1aef5608ea21b2dd02c9053399bd07f7b45b8474649326cff6b4e90
C06 | sha | cl788_wayformer_ledger_stage_b/records/s05_full_01/INPUT_PREFLIGHT.json | da21e253076a4d6e6415bf75ed3000514ae3adf9ef559cc9bf0e9484b27f16f9
C07 | sha | cl788_wayformer_ledger_stage_b/records/s05_full_01/SPEED_WINDOWS.json | 3a290e5b9b2dbb20413ebce8f95c442515db4c54fdc43f1be7e614c8e2f0b30e
C08 | sha | cl788_wayformer_ledger_stage_b/records/s05_full_01/WINDOW_COUNTS.json | e9fc17a52382ae170ced4d4b0923c1ee83a06ba627e130b4ea6fa4f4d14a856f
C09 | sha | cl788_wayformer_ledger_stage_b/records/s20261006_formal_first_readback/final_checkpoint.json | 1e5c598bd2827c0b1d2df6df92536ae9cbbbfdf8ccfa906ac300f537bfa76f54
C10 | sha | cl788_wayformer_ledger_stage_b/records/s20261006_formal_first_readback/model_check.json | 98e4845ad719586b7ee3aad126ed6bfef19d607bfc539c67eaf52e4d2eb74b98
C11 | sha | cl788_wayformer_ledger_stage_b/code/prechecks_r2.py | 13b88bf6c610f2247997552a8a518219338ae4e9d10534d3415889388e05f5fc
C12 | sha | cl788_wayformer_ledger_stage_b/REPORT_CL788_S20261006_FORMAL_20261130.md | 9024b0c3388253388e8a10b5ae074bc83251380c04a5bd3c57380fb9f0ad3834
C13 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2.md | a6d99fd06f59576369560f2874e664c88b6cfb98003d562f4a742898f4e14dea
C14 | sha | cl788_wayformer_ledger_stage_b/GATE_CL787_STAGE_A_r3.md | bfddd7aac70a61774126a5d9dd4f831bc99abee4a5b457c282837a69637f802b
C15 | sha | cl788_wayformer_ledger_stage_b/SIGNATURE_2026-11-30_1040_CL788_BUILD_REGISTRATION_r2.md | 31fb0c55588c63702eb5cdfe763ec8ead818b841ffece1505fb47929a998ecf4
C16 | sha | cl141_timestamp_repo/repo/push57_2026-11-21/README_push57.md | 14ae50a13400036d1354108f9ed969df2ccf99407306df3711e19f233a662d23
C17 | sha | cl141_timestamp_repo/repo/push_cl943_heldout_v1_1/README.md | ccd937518fdf841bb7642ca4059b4a8ee8a60103dd0294109d867b6786bdb4aa
C18 | sha | cl807_wayformer_noise_production/records/CL788_CURRENT_20261202_191200_RAW.txt | e1eaf2185b26595353150d8627eda7ae32cf3d890268a26ccced301fee6070a0
C19 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/records/METADATA_AND_CHAT_SUMMARY.txt | 648a8a96f07aa24c8cab183df28ed8eadac58cd386700dc6fd6fc6549c8285bf
C20 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/records/SEARCH_INVENTORY.tsv | 187c9daaf8469b75f87879721be9e0fbaef403087d0dfa9bdf351c5035c2e74c
C21 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/records/SEARCH_HITS.txt | 2eacb8fcad373a429d7e2b8cfd89524b561e1d54f9e3eaef48b15f14b35f7a26
C22 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/records/HYPOTHESIS_LEDGER_EXCERPTS.json | 34ebc02a0e3e4bf8b4ecb51d3e57eec5a77c4b3edd698d22c17880384770dc03
C23 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/records/RESEARCH_JOURNAL_EXCERPTS.json | 4bb3e279b151781ab9653a27528f7c89906b66e6753ae3e723c51d90a4715dae
C24 | sha | cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md | 25df09410e5a026ad764e186b835b7476409031f8705ba28ed1cac15e8575c79
C25 | sha | cl143_t3_supplement/REPORT_CL143.md | 6a2ae48c39c67c12c285e8dd8f2cd1a412d4046e1d06d067614f0967207fecfe
C26 | sha | cl143_t3_supplement/cl143_t3.py | ed438257bdbadf01a1c926c0e1e4b6041cffa6b7026c3129db0205782025bb85
C27 | sha | cl141_timestamp_repo/repo/push_cl786_2026-11-30/wayformer_amendment03/AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C28 | sha | cl141_timestamp_repo/repo/push_cl806_2026-11-30/wayformer_amendment04/AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | b3c1b3b3abc43912f37a3bf4b87448433035652edc1f6d70a8f6e063f4e73ffa
C29 | sha | cl788_wayformer_ledger_stage_b/WALK_CL788_DRAFT.md | aa53146ddeffc39abfead340955ac2c9782cd039ed5b4d7fe6011fb1dd09ce45
C30 | sha | cl788_wayformer_ledger_stage_b/records/s20261006_formal_first_readback/formal_header.json | 147e91e16a8f9c088a6388e3d7c236513ba743dfbffdc497620aa2707d294d7b
C31 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/records/OWN_CHAT_T3_HITS.jsonl | 9ab96b86ace9988733a893f1b14bab0fe0acae75ae8d10c01f84f73c3236e3bb
C32 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/records/OWN_CHAT_TOOL_CALLS.jsonl | 2a6d92d6b5129d26c2d5d9e1cd067b122f4a9eb14734cc0b5e9c7b6b4dc3a952
C33 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/CLAIMS_DISPATCH_CL788_S06_T3_RECORDS.txt | b5d5a072aa2017d8ed2f5a4179fe65687f3b7455380d53c4c2d02dc4122e5af9
C34 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/records/FINAL_AUDIT_EVIDENCE.txt | b1fe8e97a2a2e53b1641bd7e276c68625d3b73a372d8d5e89adba503d214a709
C35 | sha | cl788_wayformer_ledger_stage_b/records/S05_FULL_VERIFY_RAW.txt | 19ea1e283fa37e35fbc2012ec9e2ac3cb5451cd7c9eadf6ae85105c1da404f6b
C36 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/records/CURRENT_TASK_APP_ITEMS.json | bed45f6e0e501aaed47a7717ee26ca718300f62b0994a7f63f1540cce77c32d1
C37 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/records/RECENT_CHAT_METADATA.json | b7a0537c184fc044809bdaa21c30afcf672fde3fa871cb3206b002b2248ef376
C39 | sha | cl788_wayformer_ledger_stage_b/code/run_stage_b_r6.py | 0f8bad32627c135db93ebe506845e7314b4e10238e5aace9673aa305cdf4ecd4
C40 | sha | cl471_wayformer_training/cl787_stage_a/wfledger/history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C41 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/records/SEARCH_EXCLUSIONS.tsv | 1f00c300e23fc47d78e19c37b73221468e7e3988e8c4989823ea0c42c9cbf39e
N01 | nocode | This records-only response and its local audit operations confer no experiment, access, freeze or launch authority.
```

