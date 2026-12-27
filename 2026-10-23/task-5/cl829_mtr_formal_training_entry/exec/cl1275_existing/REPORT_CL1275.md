# CL1275 | MTR WOMD precision choice before T1
Tier 1 - Identity changes can inflate apparent coordinate differences. Keep scientific use on hold.
Action: none

CL635 release, research-core and research-analysis, v6 [C01][N01]. The original P10 refusal is preserved [C24]. Owner-authorized citation repair only, then plan PASS and one logged CPU read on 139, exit zero [C02][C03][C05][C06][C23][C26]. No remote file placement, forward, score or label access [C01][C04][C05][C06][N01].

**Preference B for placement stability, conditional on the governing precision rule and separate approval** [C23][N01]. In the random group alone, original F versus C changed 23 winners and 214 ordered vectors versus zero for both at highest [C09][C13]. Even the upper bound for highest winner discrepancies above 1 mm is 18 there, versus 2553 observed originally [C09][C11]. Changing precision itself changed 389 batch and 398 single winners across all selected actions [C13]. This is a choice of numerical regime before T1, with no evidence of superior accuracy [N01]. The 237.511 mm residual prevents an equivalence claim [C13]. Hold CL1245 and the 1358 windows, with no production authorization [C23][N01].

## Original F versus C

All 68 windows from the unchanged draw contributed 38550 actions, with shard hashes, input identities, action keys, tensor and post identities paired [C04][C06][C07][C14]. The metric is the maximum absolute coordinate difference per action over the indicated queries, 30 frames and both axes [C04]. Counts use strict thresholds [C04]. original.tsv separates seeds and fixed versus random groups for every row below, with peak locations [C08][C09]. winner_gaps.tsv gives both top-two gaps and IDs for each of the 51 changed winners [C10].

| Paths | Actions | >100 µm | >1000 µm | Peak mm | Evidence |
|---|---:|---:|---:|---:|---|
| All 64 by query ID |38550|38550|38550|2467.791|[C09]|
| Respective winners |38550|34173|4376|1303.885|[C09]|
| Same winner only |38499|34122|4325|10.582|[C09]|
| Changed winner only |51|51|51|1303.885|[C09]|
| Six in stored order |38550|38550|18153|17299.782|[C09]|
| Identical ordered IDs |38293|38293|17896|56.000|[C09]|
| Changed ordered IDs |257|257|257|17299.782|[C09]|
| Six matched by shared ID |38550|38550|18015|56.000|[C09]|
| Matching ID at same rank |38550|38550|17996|56.000|[C09]|

The positional six include 107 changed sets and 150 pure reorderings [C09]. Shared-ID matching covers 231193 pairs, of which 230893 agree in position [C09]. Different IDs can measure a path switch. The two largest positional peaks occur on changed-identity rows [C09][N01].

## Highest comparisons and identification limits

CL1266 highest.py lines 157–195 reduced arrays to extrema, counts, changed winners and target details [C12][C25][C27]. Highest coordinates were transient. Exact winner and retained-path cells for FC (highest batch versus highest single), FF (highest batch versus original batch) and CC (highest single versus original single) stop here because recovering those arrays requires new forwards [C12][C25][N01].

For FC the winner and six identities always match. Each restricted peak lies between zero and 237.510682 mm, counts above 100 µm between zero and 470 and above 1000 µm between zero and 25 [C11][C13]. These are outer bounds from subset inclusion [C08][N01]. For FF and CC the same-ID peak ceilings are 2529.370 and 2524.115 mm respectively [C11][C13]. Their changed-winner and changed-rank positional maxima have no such ceiling from the aligned statistic. bounds.tsv gives per-group conservative intervals including possible unmatched identities, with unidentified peaks marked explicitly [C08][C11]. No four-target extrapolation [N01].

## Three-seed original identity reconciliation

CL1244 source rows 2–6 sum to 3150786 actions per seed [C15][C16]. Counts include mixed-host pairs in 06 and 08 and cannot isolate placement there [C15][C16].

| Seed | Winner | Ordered six | Membership | Evidence |
|---|---:|---:|---:|---|
|06|1529|14023|4445|[C15]|
|07|1472|17368|6408|[C15]|
|08|1737|19574|6938|[C15]|
|All 9452358 actions|4738|50965|17923|[C15][C16]|

## Precision sources and unresolved constraint

- Training handoff line 60 records FP32 32-true and medium matmul [C17]. The archived trainer uses those configuration fields at lines 232 and 570, and fits with no validation loader at lines 301–302 [C18]. A separate validation precision is unestablished [N01].
- WOMD inference inherits configured matmul and checks 32-true at lines 243–245, recording the setting at lines 704 and 719 [C19]. The 06 identity line 1 reports medium [C20]. CL1266 lines 117–133 and 150 bind original medium and the highest intervention for 07 and 08 [C12][C25].
- The explicit highest guard at inputs.py line 139 belongs to nuPlan per its acceptance plan line 1 [C21][C22]. The permitted PC material does not establish a frozen WOMD inference precision clause or a waiver. Confirm with the registration and contract owner before a change [C01][N01].

```claims
C01 | sha | T5\cl1275_mtr_existing_precision\DISPATCH_CL1275_MTR139_EXISTING_r2.md | f018867ffe8655137b809ed729bb1d2018daab399f37057e6bf9ed309692e414
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1275_existing\PLAN_CL1275_r2.md | 6fcce9e81379ec3690ef01c8c730b7910cc0e708c0ac958b595ff1d71933d96e
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1275_existing\CLAIMS_PLAN_CL1275_r2.txt | f5c4c7b953569440643bd8de5fcbd18a96d0b0f9e0e59992b00eab9fb1bfce70
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1275_existing\compare.py | 028d7fb1a1579a2809f824a8a2669017d71e589c8d803f5864c86abc3bcdfbd3
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1275_existing\read.sh | d9729c14a0cd97a60c7caa9959c6ec7a963ca83998ab2379abe895a282387842
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1275_existing\original_139.json | 6c6f89d3d33f63622106087a1ba28a92757c27f4ecf23d79ad33e9b5be5d5e50
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1275_existing\original_139.out | 759fc583cdbb53713a7ee8e8b5a2b72d8130dad648f442287d754365a6cfcc9c
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1275_existing\tables.py | a2b4d93be90a8a3310bf61734ad0004b3b6acd72174704da724f138af040e962
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1275_existing\original.tsv | 54e1597d2838a2519bf792c7b5e4dc02d4d4e8c4eba0a6777fa86a41a3f15d82
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1275_existing\winner_gaps.tsv | d0a89b9a52788983867623cea942c15cd7317718d822f7a0c49611a0c8e7c132
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1275_existing\bounds.tsv | c3381265d6bfcd72da199dd1c02997431c2db98d76b2f89f4b0ff20fc95126cd
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\highest.py | 2bc3ea1128bdf3e4f130329cd0c740dacf11fa1ad1122ae6990805c3f5e3d546
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\summary.tsv | e63e3d0cafebd589f996f61fe9004c05f2152611f1892cfcbb57540a361b35da
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\draw.json | 789cf0eb9344f0938755453c750270a37a392828fdf96b3caebbde473f397b44
C15 | sha | T5\cl1244_mtr_womd_formal_single_compare\TABLE_CL1244_SOURCES.tsv | 552120e70d9629c131827bb1e42f990168e50ab96273df9e0ff7c2e5717df5f4
C16 | sha | T5\cl1244_mtr_womd_formal_single_compare\REPORT_CL1244_MTR_WOMD_FORMAL_SINGLE_r2.md | ecff35989fe612ba9484e51a18e9cde09e2faa17a9d10915c12de48feddf08d5
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\HANDOFF_CL829_WOMD_241_20261206.md | 3fc2fe3dce88982f313615f4472dd8eb7f39a9b2542788175d711d6e25cc8ae4
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\records\entry_evo_6124\train_entry.py | 2330bcf6591eff78f3ec946e66f831439a63be10ea90da54f70f8850fddb86af
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\tools\derived\womd_throughput.py | 8cf38d3d187a0ac6f4bd7b2fab302c581eeeae61e125f54773a3bdb2e7443f05
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\241__s06_formal__RUN_IDENTITY.json | 0f81d9197123a7ce04205ac533a505de42b2621c64d0e388ab14c7aadb1bfb27
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl449\inputs.py | 9953befdf994d3a57c0f791721192aa58ac476865126b0297c6b9f85cfad2398
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\ACCEPTANCE_PLAN_APPLY_MTR_r3.md | c80ecc318ed5d4909ecad773e3a2be6db8921e6ba13f3a5fc494c4e50e807959
C23 | sha | T5\cl1273_wayformer_full_standin\OWNER_CL1273.txt | 8d2d4ba958a0d17c3561a3d9f2799d8c93d1585743abfea4dcef2c7d299c9dca
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1275_existing\CLAIMS_PLAN_CL1275.txt | b2de8d61670991a3f4ba25f85b0fdad2f5882f29d8472987fc32b1eae15cbff5
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\view12_139.out | d582a21192f488618ea980e7e53106f5fd846bdabaa9f7273155ce2dccf35dca
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1275_existing\link.py | 579f82766a16ebddac37068bdb388d6f5aabd70e221eb1e3487d2904502066a8
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\winners.tsv | fd5560ece487480c9f569edbefff2a99fcdc5d608cc41e673cc4a742b6a765f6
N01 | nocode | Scope, decision and limitations
```
