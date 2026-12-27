# CL1266 | MTR WOMD precision and placement on 139
Tier 1 - Sampled diagnostics only. Preserve the original ledgers and withhold release.
Action: none

Research-core and research-analysis, CL635 release, v6 [C01][C02][C03][N01].

**Owner section I decision.** Reduced precision is not the primary explanation under the specified rule [C01][C04][C05]. With both TF32 flags off and matmul set to highest, 25 of 38,550 actions still exceed 1 mm across placements [C05][C06][C07]. The maximum is 237.510681 mm at 07 random window 4067, row 139, with query 22 winning on both sides [C05][C08]. No full-probability winner or kept_ids changes occurred between these two layouts [C05]. This does not identify the remaining mechanism or establish which predictions are more accurate [N01]. No replacement annex, score, registration change or formal result [C01][N01].

## The original four targets alone would miss the residual

Highest batch versus highest single at the original zero-based targets, in micrometres, was 30.518 at 07/2764/12, 62.943 at 07/5181/511, 26.703 at 08/3219/453 and 41.962 at 08/888/2000 [C09]. All four were below 100, yet seven other actions in those windows exceeded 1000 [C05][C08][C09]. See targets.tsv for action identities, original discrepancies, all three contrasts and both probability gaps [C09].

The recorded Python draw used seed 20261216, sampling without replacement from all 5858 windows of 07 then the first 3645 of 08, 32 per seed with no fixed overlap [C10][C11]. CL1239 windows 08/5660 and 08/5304 fall outside the 139 certificate prefix and 06/1162 outside the seed frame [C01][C12][C10]. No substitutions [N01]. Counts weight actions within these windows and do not estimate a population rate [N01].

## All actions in each selected window

FC compares F_hi with C_hi, FF compares F_hi with stored F, and CC compares C_hi with stored C [C06][C07]. Each action contributes its largest absolute single-coordinate difference across 64 aligned queries and 30 frames [C06]. Thresholds are strict, with peaks rounded here to the nearest micrometre [C05][C13].

| Group | Actions | Pair | Peak µm | >100 µm | >1000 µm | Winner changes | kept_ids changes | Source |
|---|---:|---|---:|---:|---:|---:|---:|---|
| Fixed 4 |5088|FC|5386|63|7|0|0|[C05]|
| Fixed 4 |5088|FF|2529369|5088|5088|276|365|[C05]|
| Fixed 4 |5088|CC|2524115|5088|5088|284|368|[C05]|
| Random 64 |33462|FC|237511|407|18|0|0|[C05]|
| Random 64 |33462|FF|634207|33462|33462|113|1099|[C05]|
| Random 64 |33462|CC|647872|33462|33462|114|1111|[C05]|
| All 68 |38550|FC|237511|470|25|0|0|[C05]|
| All 68 |38550|FF|2529369|38550|38550|389|1464|[C05]|
| All 68 |38550|CC|2524115|38550|38550|398|1479|[C05]|

summary.tsv separates seeds and groups, windows.tsv gives every window peak and counts, and winners.tsv retains both full-distribution top-two gaps for every changed winner without a tie cutoff [C05][C08][C14]. Peak coordinates can belong to any query, including a nonwinner [C06][N01].

## Time and provenance

Each cell covers the same 38,550 actions with original companions, order and tail sizes, or one action at a time [C06][C07][C15]. Synchronized adapter forward wall time includes first calls and excludes action construction, loading and comparisons [C06]. Original medium used both TF32 flags on and reproduced stored trajectories, probabilities, winners and kept indices bytewise [C06][C07]. No comparable selected-window timing was available beforehand [C02][N01].

| ms per action | Original batch up to 128 | Single | Source |
|---|---:|---:|---|
| Highest |3.953048|30.753923|[C15]|
| Medium |3.597717|30.448894|[C15]|

139 GPU0 job ran 13:41:23–14:27:50 UTC+8 on 2026-12-15, 2787 seconds including in-job checks, exit 0 [C07]. All selected comparisons and timings completed [C05][C15]. The 139 preplacement and activation records bind 20,954 existing dependency entries across three manifests and 204 selected input and prediction entries, including shared inputs counted per seed [C16][C17][C18][C19][C20]. The new root was absent before placement, and all four staged files matched before activation with zero outstanding conflicts [C16][C21][C07]. The original authorization refusal was reported before placement, then the owner authorized the unchanged command [N01]. An interim message was blocked, reported and separately reauthorized during the same job [N01]. No relaunch [C07][C22][N01].

```claims
C01 | sha | T5\cl1266_mtr_womd_highest_139\DISPATCH_CL1266_MTR139_HIGHEST.md | 7a5e9b0e95dc07cb917baf069c3cb36ee2199199e5d14d0db16ea6e097936151
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\PLAN_CL1266.md | 0ee79da0279862984f1b781bd66f25238308855cb4e39a1926845ecdf4aae336
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\CLAIMS_PLAN_CL1266.txt | c77da188c5a514d1cc0cea44537766bbb8953d8768d8bf8c43e3fa04fe6d3fd8
C04 | sha | T5\cl1266_mtr_womd_highest_139\OWNER_CL1266.txt | 7c4f3522bfa1eba777b3232ee32f17154027180339f14bda6a9b7708afdca55c
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\summary.tsv | e63e3d0cafebd589f996f61fe9004c05f2152611f1892cfcbb57540a361b35da
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\highest.py | 2bc3ea1128bdf3e4f130329cd0c740dacf11fa1ad1122ae6990805c3f5e3d546
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\view12_139.out | d582a21192f488618ea980e7e53106f5fd846bdabaa9f7273155ce2dccf35dca
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\windows.tsv | 01708193e03728ccdadfbd6168d4df93cfb037cfb6a3afacb2f13291b8a2ebe2
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\targets.tsv | e1663c78ca3f20f08eb689460d97e8b5d56290d68e396faf4edc7ff1d22a8ced
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\draw.json | 789cf0eb9344f0938755453c750270a37a392828fdf96b3caebbde473f397b44
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\draw.py | 73f3215b67b7aaf531eec2222df87e889951814fa0b55d40cbf0bb7bbcb8bc5b
C12 | sha | T5\cl1239_mtr_position_length_241\REPORT_CL1239_POSITION_LENGTH.md | ac5db3ad6c49aa1c133460cfdd436bddd3334619f81651f893d9ec66ee103c7c
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\summarize.py | 3b7e51c83f9d9791a6cbdf2be1e1f3c608f0bf0b8613230db9507055156540a7
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\winners.tsv | fd5560ece487480c9f569edbefff2a99fcdc5d608cc41e673cc4a742b6a765f6
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\times.tsv | 00747f0259ac9e955142ac114e59b2aef7ecca61f53047745bc41022c0080e85
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\placement_139.out | 4dc979cffa21efcd782ddf9bc38961948c4353cf2054fd3c2944a4bb7e7c8685
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\inputs.sha256 | 5bfaa1894bf1618c5c356836cfdb2b2b08df5c944f2d5a814fd02cfed7901e15
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\env.sha256 | a44abd390e3965f453facd0911e899dd7fcecebb55a1b556569c94d809266034
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\tools.sha256 | 8d2cc57c505518befb9def10bdf86eb79dd3443df21a8934109a5321dccad590
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\stage.sh | 1d98fbf026e90f1e8800cecc2e4897e67812b2bab83782f9873a076aa92553b0
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\files.sha256 | 6f0da3d88adb96efb4f572475c9b9a5cfae06783e1713cbce531fdeb68084f51
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\placement_139.json | a9f2f9d75b71499d39faee8be55443552ca1ecf2c840bb51b9ef6675468ce8e5
N01 | nocode | Scope, decision and limitations
```
