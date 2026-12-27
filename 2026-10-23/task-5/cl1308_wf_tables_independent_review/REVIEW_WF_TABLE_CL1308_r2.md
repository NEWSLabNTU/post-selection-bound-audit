# CL1308 Wayformer WOMD training tables · independent review
Tier 3 - A wrong calibration or an unauthorized read would compromise the comparison. Preserve custody and withhold execution on failure.
Action: none

**PASS for the submitted source and proposed scope.** No material correction identified in the table producer or its consumer interface [C021][C022][C023]. This finding covers the new table package under the local review assignment [C001][C002][C020]. Review followed cl635_skills_release_active, research-core and research-analysis, v6 [C024][C025]. The review and adjacent verification receipt are the local deliverables. No launch, signature, host inspection, real receipts from WF-T, private archives, model weights, data or prior jobs were involved. Prior exposure includes the WF-T technical review and the preceding review of the scientific text and readers.

## Source and access

- I matched the six implementation and identity members against application claims C021–C026 and both enclosed documents against the supplied external copies. I parsed the five Python sources without importing or running the candidate [C021][C022][C023].
- All 100 ordered triples of root index, record count and scenario count match the original root list. Those totals describe inventory. Inclusion comes from the writer's ego selection and masks plus the accepted per-root counts. The three identities match the Wayformer checkpoints, configurations, model source, epoch and P6 manifests [C005][C006][C007][C008][C011][C012][C027][C028].
- train_private_r2.py lines 14–49 and 87–126 supply the order, eligibility, signs, units and archive layout. The planned private.py lines 45–148 match the collector and writer. They check the receipt links, counts, unique root/group keys, order by root, dtypes and shapes. Exact within-root order depends on the pinned producer and authenticated archive digest. Neither names nor the proposed table pass independently reconstruct the H5 order or original validity masks [C005][C006][C007][C009][C010][C013][C019][C021].
- The proposed use is one CPU invocation with one read of RECORDS.npz. Memory buffers supply both calculations. The extra two directory entries receive metadata checks. Unused ADE arrays receive header checks. No separate gate-value read, training H5, model call, evaluation source or new eligibility pass is needed. Six private outputs go to an exclusive sibling directory. Administrative return is limited to run identity and digests [C021][C022].

## C-train and training item 12b

- tables.py lines 51–69 use included records with speed at least half a metre per second. Nine linear deciles assign ties to the upper layer. Each seed uses its own signed Top-1 prediction minus target in metres. Ten per-frame, per-coordinate medians have shape (10,30,2). Any layer below five records, nonfinite required value or failed independent comparison stops production [C003][C004][C013][C014][C021].
- tables.py lines 15–48 retain every speed marginal including slow records, and the nine speed-by-acceleration cells [C003][C004][C021]. Missing acceleration leaves the speed marginal intact. Both acceleration cut points belong to the middle tier. Longitudinal values at seconds 1, 2 and 3 use record-equal means and medians for Top-1, mixture, CV and displacement residual u. CV error is minus u. The half-sample mode uses u and the leftmost shortest interval on ties. Cells of four records or fewer carry just the count. There are no training intervals [C003][C004][C013][C015][C021].
- independent.py lines 13–77 rebuild the cuts, layer assignments and cell memberships from speeds and acceleration, compare the two stored tier arrays, use sorted order statistics for medians and separately reconstruct profile statistics, including the mode and counts. private.py lines 172–176 compare before writing. The verification addresses derivation from the accepted arrays. It does not independently verify model predictions [C005][C021].

## Downstream and actual parent

- consumer.py lines 9–30 bind the accepted hash, identity, dimensions and counts. The fast-row total comes from the accepted count minus below-half count. Supply the returned cuts and signed medians as the seed's table to three.py and main.py. native.py lines 131–149, analysis_core.py lines 22–36 and independent.py lines 247–257 agree on subtraction, upper ties and uncorrected slow windows. This is W3. It cannot replace the evaluation-fold baseline [C003][C016][C017][C018][C021][C026].
- consumer.py lines 33–50 provide the training mean T and count for the passing seed's high-speed cell at three seconds, or the count alone when small. The future reader supplies the corresponding evaluation mean E and count. It must retain all passing seeds, withhold the pooled reading with fewer than two passers or any insufficient required cell, and apply the original sign and ratio rules. The historical P3 forecast stays with AutoBot. No pooled decision or fresh prediction grading occurs here [C003][C004][C021][C022].
- Actual parent and reader wiring remain outside this package. APPLICATION_r2 lines 7–15 and 19–27 describe the caller contracts. The parent authenticates the original administrative chain and exit, checks actual runtime and code, enforces closure, scientific approval of the exact bytes, timestamp, push and separate grant, and persists a single claim before source inspection. It isolates diagnostics, records actual closure and exit, retains the six hashes and locks uncertain attempts without retry. The final authorized reader must bind those hashes and supply the real gate and count arguments. No live receipt, site readiness, custody or execution outcome has been certified here [C001][C003][C004][C009][C010][C021][C022][C026].

## Evidence

```claims
C001 | sha | T5\cl1308_keyan10\LOCAL_CL1308_r3.md | f2f604a06f9144e9e1d9b53872a7619b55644d028550d55db1df6c42a692d9a7
C002 | sha | T5\cl1308_keyan10\OWNER_CONTACT_CL1308.txt | c01d3bc12092d0704e38dd0757e1411f15c9de55286834e935bd21ceb64e145e
C003 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C004 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C005 | sha | T5\cl1307_wf_womd_origin\train_private_r2.py | bb7c8cdba0d08dd1badde9554dcbc465083ef07e3892cc34e84c231e58076d34
C006 | sha | T5\cl1307_wf_womd_origin\origin.py | ee8c18bd9d31771118ab35bf8cd8c74acc6843c4c4adcd2f0b470179ba9df1db
C007 | sha | T5\cl1307_keyan10\wft\submit.py | b05e5de79ea8d81897d0b7b64b3b5934abda23af00039c3fbc354a3fc904f06c
C008 | sha | T5\cl1307_keyan10\wft\FILES.json | 002c3dea833534c5d8fba6f27f139d164ae19cd35a387f2eb816cbc5801d5dfe
C009 | sha | T5\cl1307_wf_womd_origin\a01\collect.py | 077ce65935b54f8048d5224f2b3124368827715235afd066cc1a233487baf879
C010 | sha | T5\cl1307_keyan10\REQUEST_WFT_CL1307.md | f6c04fafb92975b5823bee1c31b08598cb35c918396b634b1e9dc6147b22f1cb
C011 | sha | T5\cl1306_keyan10\wayformer\ROOTS.tsv | f954732f842c03020f597de55f0e030416f050ce681bb1d969aec5d1c5b06be9
C012 | sha | T5\cl1306_keyan10\wayformer\MODELS.tsv | 9456d69a76c44c7755af2f802ea2a7e5bd754625966face539bd0c2292c4fadd
C013 | sha | T5\cl254_training_split_bias\code\cl254_core.py | e1457b229ba90e058362e79421c04207270e4c36fcec9d8fe7c874f270171ec0
C014 | sha | T5\cl254_training_split_bias\code\cl243_core.py | 5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8
C015 | sha | T5\cl254_training_split_bias\code\cl247_core.py | 4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db
C016 | sha | T5\cl1308_keyan10\readers\analysis_core.py | 5028de3591189d8d30650ae8c21b05dcdca765c7ecb433ebab6e15df200b8f35
C017 | sha | T5\cl1308_keyan10\readers\native.py | 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d
C018 | sha | T5\cl1308_keyan10\readers\independent.py | df18666243086be57ede90403b0eafd33d3d13ab18609d461173ca523330e2d9
C019 | sha | T5\cl268_womd_training_ego_bias\SPEC_CL268_v1_1.md | c887c1f8ce6ae3a358327af82cf5fadf2a7a887e1ac3a6bc3948ad8d28c7f3cc
C020 | sha | T5\cl1308_keyan10\CLAIMS_LOCAL_CL1308_r3.txt | 71cf26b493bf9df5462589426c2a8943fe7d90a95c2d832ab0e9c6838a3ca797
C021 | sha | T5\cl1308_wf_womd_tables\WF_TABLE_REVIEW_CL1308.zip | d6cb8fde29e2955d939801e844f6c80c084c580181f7204f34be3701e340bfbc
C022 | sha | T5\cl1308_wf_womd_tables\APPLICATION_r2.md | dfdd08e0240efbaca25c6474c73af603eb327c08e407027599d81305bca61f8e
C023 | sha | T5\cl1308_wf_womd_tables\CLAIMS_APPLICATION_r2.txt | 6ba1d77867163f1a3ddda9eadbf3a34b160fbf299efef77f6c7d92b6e411e988
C024 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C025 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C026 | sha | T5\cl1308_keyan10\readers\CODE.tsv | 5c17227366b304aa500800c59e3bc7cbdc89283f6c5f4dd4b2dfae36d3f72522
C027 | sha | T5\cl1306_keyan10\wayformer\binding.py | 3da305fc6688ae44743d6dc8e7df0d463946ca5a256c5ccca02dda025e0f0869
C028 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\adapter.py | 21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a
```
