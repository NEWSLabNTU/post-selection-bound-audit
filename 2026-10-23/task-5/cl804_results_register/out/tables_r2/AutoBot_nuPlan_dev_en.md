# AutoBot / nuPlan / dev

| Quantity | Seed 20261006 | Seed 20261007 | Seed 20261008 | Seed - | Seed 20261006 -&gt; 20261007 | Seed 20261006 -&gt; 20261008 | Seed 20261007 -&gt; 20261006 | Seed 20261007 -&gt; 20261008 | Seed 20261008 -&gt; 20261006 | Seed 20261008 -&gt; 20261007 | Summary pooled | Summary 3seed_mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| scale A of the deletion-table planted form (A_del) [mm] | — | — | — | — | — | — | — | — | — | — | 13.359009896200405 | — |
| scale A of the main planted-signal form (denominator turning kΔ into a coefficient) (A_main) [mm] | — | — | — | — | — | — | — | — | — | — | 35.72695036279739 | — |
| scale A of the negative-control form after multiplying by a_8 (A_neg) [mm] | — | — | — | — | — | — | — | — | — | — | 28.953998529043695 | — |
| scale A of the sparse planted-signal form (A_sparse) [mm] | — | — | — | — | — | — | — | — | — | — | 6.519554336688884 | — |
| Number of dev evaluation windows covered by the prediction ledger of M_X (retrained without block X vehicles and dates, v3) [count] | — | 2915 | — | — | — | — | — | — | — | — | — | — |
| Total number of candidate actions (unchanged input plus each deletion and replacement) in the dev ledger of M_X (retrained without block X vehicles and dates, v3) [count] | — | 1688922 | — | — | — | — | — | — | — | — | — | — |
| Number of dev evaluation windows covered by the prediction ledger of M_Y (retrained without block Y vehicles and dates, v3) [count] | — | 2915 | — | — | — | — | — | — | — | — | — | — |
| Total number of candidate actions (unchanged input plus each deletion and replacement) in the dev ledger of M_Y (retrained without block Y vehicles and dates, v3) [count] | — | 1688922 | — | — | — | — | — | — | — | — | — | — |
| number of same-object pairs across adjacent evaluation windows, candidate role, per draw (N_cand) [count] | — | — | — | — | — | — | — | — | — | — | 554 | — |
| number of same-object pairs across adjacent evaluation windows, slot role, per draw (N_slot) [count] | — | — | — | — | — | — | — | — | — | — | 605 | — |
| windows differing from the stored ledger after rebuild (R_different) [count] | — | — | 0 | — | — | — | — | — | — | — | — | — |
| rebuild outcome class (a all same / b co-tenancy window differs / c control differs) (R_outcome) [category] | — | — | a | — | — | — | — | — | — | — | — | — |
| windows bitwise identical to the stored ledger after rebuild (R_same) [count] | — | — | 28 | — | — | — | — | — | — | — | — | — |
| windows listed for the exclusive-card rebuild (R_windows_listed) [count] | — | — | 28 | — | — | — | — | — | — | — | — | — |
| upper bound on the change of the three-seed mean of "oracle headroom (best-swap gain per window)" between the two packings (b3[H]) [mm] | — | — | — | — | — | — | — | — | — | — | — | 0.07577805191068684 |
| upper bound on the change of the three-seed mean of "realised gain of registered swap policy G_direct" between the two packings (b3[U_G_direct]) [mm] | — | — | — | — | — | — | — | — | — | — | — | 0.0004784267559128675 |
| upper bound on the change of the three-seed mean of "realised gain of registered swap policy H_cv" between the two packings (b3[U_H_cv]) [mm] | — | — | — | — | — | — | — | — | — | — | — | 0.002412428404016012 |
| upper bound on the change of the three-seed mean of "realised gain of registered deletion policy P_del" between the two packings (b3[U_P_del]) [mm] | — | — | — | — | — | — | — | — | — | — | — | 0.0003440467227552349 |
| upper bound on the change of the three-seed mean of "expected gain of a random swap" between the two packings (b3[U_R_swap]) [mm] | — | — | — | — | — | — | — | — | — | — | — | 0.002918130766142993 |
| upper bound on the change of the three-seed mean of "deletion-policy gain (theta1, equal to P_del)" between the two packings (b3[theta1]) [mm] | — | — | — | — | — | — | — | — | — | — | — | 0.0003440467227552349 |
| upper bound on the change of the three-seed mean of "excess gain of the deleted object chosen over deleting a random object" between the two packings (b3[theta2]) [mm] | — | — | — | — | — | — | — | — | — | — | — | 0.00034131694102784775 |
| upper bound on the change of the three-seed mean of "excess gain of the G_direct swap over the mean swap of the same object" between the two packings (b3[theta3]) [mm] | — | — | — | — | — | — | — | — | — | — | — | 0.00045969689097307315 |
| upper bound on the change of the three-seed mean of "excess gain of the G_direct swap over deleting the same object" between the two packings (b3[theta4]) [mm] | — | — | — | — | — | — | — | — | — | — | — | 0.0004550475360697701 |
| upper bound on the change of "oracle headroom (best-swap gain per window)" between the two packings (b[H]) [mm] | 0.1440041138252571 | 0.004541469247944939 | 0.0787885726588585 | — | — | — | — | — | — | — | — | — |
| upper bound on the change of "realised gain of registered swap policy G_direct" between the two packings (b[U_G_direct]) [mm] | 0.00033982147647756685 | 0.0002045693535281242 | 0.0008908894377329115 | — | — | — | — | — | — | — | — | — |
| upper bound on the change of "realised gain of registered swap policy H_cv" between the two packings (b[U_H_cv]) [mm] | 0.002021220165571576 | 0.002833125040274304 | 0.002382940006202156 | — | — | — | — | — | — | — | — | — |
| upper bound on the change of "realised gain of registered deletion policy P_del" between the two packings (b[U_P_del]) [mm] | 0.00018652232801660002 | 0.00035720030835723505 | 0.0004884175318918696 | — | — | — | — | — | — | — | — | — |
| upper bound on the change of "expected gain of a random swap" between the two packings (b[U_R_swap]) [mm] | 0.0027862612739562352 | 0.0029272346666465105 | 0.0030408963578262335 | — | — | — | — | — | — | — | — | — |
| upper bound on the change of "deletion-policy gain (theta1, equal to P_del)" between the two packings (b[theta1]) [mm] | 0.00018652232801660002 | 0.00035720030835723505 | 0.0004884175318918696 | — | — | — | — | — | — | — | — | — |
| upper bound on the change of "excess gain of the deleted object chosen over deleting a random object" between the two packings (b[theta2]) [mm] | 0.00018532150795507767 | 0.0003562980046612185 | 0.000482331310467247 | — | — | — | — | — | — | — | — | — |
| upper bound on the change of "excess gain of the G_direct swap over the mean swap of the same object" between the two packings (b[theta3]) [mm] | 0.00033565958650487085 | 0.00018420786343247505 | 0.0008592232229818735 | — | — | — | — | — | — | — | — | — |
| upper bound on the change of "excess gain of the G_direct swap over deleting the same object" between the two packings (b[theta4]) [mm] | 0.00033446927829969687 | 0.00018135886295368977 | 0.0008493144669559236 | — | — | — | — | — | — | — | — | — |
| upper bound on the change of "gain of transferring the oracle action (20261006 -&gt; 20261007)" between the two packings (b_full) [mm] | — | — | — | — | 0.019456880482810458 | — | — | — | — | — | — | — |
| upper bound on the change of "gain of transferring the oracle action (20261006 -&gt; 20261008)" between the two packings (b_full) [mm] | — | — | — | — | — | 0.019766635596676387 | — | — | — | — | — | — |
| upper bound on the change of "gain of transferring the oracle action (20261007 -&gt; 20261006)" between the two packings (b_full) [mm] | — | — | — | — | — | — | 0.017911689393727708 | — | — | — | — | — |
| upper bound on the change of "gain of transferring the oracle action (20261007 -&gt; 20261008)" between the two packings (b_full) [mm] | — | — | — | — | — | — | — | 0.0293886152136508 | — | — | — | — |
| upper bound on the change of "gain of transferring the oracle action (20261008 -&gt; 20261006)" between the two packings (b_full) [mm] | — | — | — | — | — | — | — | — | 0.07365446121209424 | — | — | — |
| upper bound on the change of "gain of transferring the oracle action (20261008 -&gt; 20261007)" between the two packings (b_full) [mm] | — | — | — | — | — | — | — | — | — | 0.023708085472813757 | — | — |
| max 30-frame mean distance of the highest-scoring trajectory among actions whose highest-scoring mode is the same (d_top1_max) [mm] | 0.03587227398477431 | 0.09679677819566766 | 0.18791519913636562 | — | — | — | — | — | — | — | — | — |
| Candidate role: same statistic (kappa_cand) [ratio] | — | — | — | 0.08464698576478456 | — | — | — | — | — | — | — | — |
| share of the persistence gap recovered by family-2 substitutes, candidate role (kappa_cand) [share] | — | — | — | — | — | — | — | — | — | — | 0.08464698576478456 | — |
| Candidate role: same upper bound (kappa_max_cand) [ratio] | — | — | — | 0.1346 | — | — | — | — | — | — | — | — |
| Slot role: upper bound of that statistic over any permutation family with uniform within-window donors (kappa_max_slot) [ratio] | — | — | — | 0.3469 | — | — | — | — | — | — | — | — |
| Slot role: extra same-donor retention of the continuity-preserving permutation family over within-window permutation, as the feasibility statistic (kappa_slot) [ratio] | — | — | — | 0.2500446189541317 | — | — | — | — | — | — | — | — |
| share of the persistence gap (family 1 to real table) recovered by family-2 substitutes, slot role (kappa_slot) [share] | — | — | — | — | — | — | — | — | — | — | 0.2500446189541317 | — |
| max abs difference of six modes, first 30 frames, x/y, formal batch-128 vs batch-1 (m_xy30) [mm] | 0.1583099365234375 | 0.339508056640625 | 0.8616447448730469 | — | — | — | — | — | — | — | — | — |
| formal-ledger probability margin between the two flipped modes (action 215) (margin_formal) [probability] | 2.9802322387695312e-08 | — | — | — | — | — | — | — | — | — | — | — |
| formal-ledger probability margin between the two flipped modes (action 495) (margin_formal) [probability] | — | — | 0.0 | — | — | — | — | — | — | — | — | — |
| max abs probability difference over six modes for that action (action 215) (max_abs_dp) [probability] | 6.705522537231445e-08 | — | — | — | — | — | — | — | — | — | — | — |
| max abs probability difference over six modes for that action (action 495) (max_abs_dp) [probability] | — | — | 2.9802322387695312e-08 | — | — | — | — | — | — | — | — | — |
| smallest distance from the possible-movement ranges of the interval ends of "gain of transferring the oracle action (20261006 -&gt; 20261007)" to 0 or the registered practical threshold (min_dist_0_delta) [mm] | — | — | — | — | 23.907656900331023 | — | — | — | — | — | — | — |
| smallest distance from the possible-movement ranges of the interval ends of "gain of transferring the oracle action (20261006 -&gt; 20261008)" to 0 or the registered practical threshold (min_dist_0_delta) [mm] | — | — | — | — | — | 24.862884821562623 | — | — | — | — | — | — |
| smallest distance from the possible-movement ranges of the interval ends of "gain of transferring the oracle action (20261007 -&gt; 20261006)" to 0 or the registered practical threshold (min_dist_0_delta) [mm] | — | — | — | — | — | — | 22.42161811062787 | — | — | — | — | — |
| smallest distance from the possible-movement ranges of the interval ends of "gain of transferring the oracle action (20261007 -&gt; 20261008)" to 0 or the registered practical threshold (min_dist_0_delta) [mm] | — | — | — | — | — | — | — | 26.013195447527657 | — | — | — | — |
| smallest distance from the possible-movement ranges of the interval ends of "gain of transferring the oracle action (20261008 -&gt; 20261006)" to 0 or the registered practical threshold (min_dist_0_delta) [mm] | — | — | — | — | — | — | — | — | 18.973134749270116 | — | — | — |
| smallest distance from the possible-movement ranges of the interval ends of "gain of transferring the oracle action (20261008 -&gt; 20261007)" to 0 or the registered practical threshold (min_dist_0_delta) [mm] | — | — | — | — | — | — | — | — | — | 20.994806890694072 | — | — |
| windows whose best swap is certified identical under both packings (n_cert) [count] | 2438 | 2438 | 2439 | — | — | — | — | — | — | — | — | — |
| windows with at least one replacement action (n_repl) [count] | 2455 | 2455 | 2455 | — | — | — | — | — | — | — | — | — |
| number of actions whose highest-scoring mode differs between the two packings (n_top1diff) [count] | 1 | 0 | 1 | — | — | — | — | — | — | — | — | — |
| reading of the stored interval of "gain of transferring the oracle action (20261006 -&gt; 20261007)" relative to 0 and the registered practical threshold unchanged between the two packings (yes/no) (reading_unchanged) [boolean] | — | — | — | — | true | — | — | — | — | — | — | — |
| reading of the stored interval of "gain of transferring the oracle action (20261006 -&gt; 20261008)" relative to 0 and the registered practical threshold unchanged between the two packings (yes/no) (reading_unchanged) [boolean] | — | — | — | — | — | true | — | — | — | — | — | — |
| reading of the stored interval of "gain of transferring the oracle action (20261007 -&gt; 20261006)" relative to 0 and the registered practical threshold unchanged between the two packings (yes/no) (reading_unchanged) [boolean] | — | — | — | — | — | — | true | — | — | — | — | — |
| reading of the stored interval of "gain of transferring the oracle action (20261007 -&gt; 20261008)" relative to 0 and the registered practical threshold unchanged between the two packings (yes/no) (reading_unchanged) [boolean] | — | — | — | — | — | — | — | true | — | — | — | — |
| reading of the stored interval of "gain of transferring the oracle action (20261008 -&gt; 20261006)" relative to 0 and the registered practical threshold unchanged between the two packings (yes/no) (reading_unchanged) [boolean] | — | — | — | — | — | — | — | — | true | — | — | — |
| reading of the stored interval of "gain of transferring the oracle action (20261008 -&gt; 20261007)" relative to 0 and the registered practical threshold unchanged between the two packings (yes/no) (reading_unchanged) [boolean] | — | — | — | — | — | — | — | — | — | true | — | — |
| day-equal share of certified windows among replaceable windows (share_cert) [share] | 0.9929237235717497 | 0.994265092879257 | 0.9934506578947367 | — | — | — | — | — | — | — | — | — |
| pooled share of within-window action pairs whose gain difference is within the bound (share_pairs) [share] | 0.0012466997458595748 | 0.0008382427374917612 | 0.002168124494300259 | — | — | — | — | — | — | — | — | — |
| realised gain of the deletion policy (P_del): half-width of the nominal 98.75% band of the three-seed mean (θ1) [mm] | — | — | — | — | — | — | — | — | — | — | — | 1.182 |
| gain of the deletion chosen by the deletion policy over a random deletion: half-width of the nominal 98.75% band of the three-seed mean (θ2) [mm] | — | — | — | — | — | — | — | — | — | — | — | 1.173 |
| excess gain of the object filled in by the swap policy (G_direct) over a random fill-in at the same deleted slot: half-width of the nominal 98.75% band of the three-seed mean (θ3) [mm] | — | — | — | — | — | — | — | — | — | — | — | 0.732 |
| gain of the object filled in by the swap policy (G_direct) over leaving the slot empty: half-width of the nominal 98.75% band of the three-seed mean (θ4) [mm] | — | — | — | — | — | — | — | — | — | — | — | 0.858 |
| ratio of the largest per-seed half-width above to the 1% reference line Delta [ratio] | — | — | — | — | — | — | — | — | — | — | 0.83 | — |
| adjacent pairs where both windows have a replaceable table [count] | — | — | — | — | — | — | — | — | — | — | 2156 | — |
| Candidate: same either-role share, training-weighted [percent] | — | — | — | 2.3340 | — | — | — | — | — | — | — | — |
| Candidate: same upper bound [share] | — | — | — | 0.0094126442054471 | — | — | — | — | — | — | — | — |
| Candidate: same share, training-weighted [share] | — | — | — | 0.01723615662407183 | — | — | — | — | — | — | — | — |
| Action pair: same upper bound [share] | — | — | — | 0.0027002492724496905 | — | — | — | — | — | — | — | — |
| Action pair: same share, training-weighted [share] | — | — | — | 0.008685171014197872 | — | — | — | — | — | — | — | — |
| number of replaceable evaluation windows [count] | — | — | — | — | — | — | — | — | — | — | 2455 | — |
| Median time gap over matched candidate-object pairs in adjacent windows [s] | — | — | — | 60.0 | — | — | — | — | — | — | — | — |
| number of adjacent evaluation-window pairs within recordings [count] | — | — | — | — | — | — | — | — | — | — | 2769 | — |
| Median time gap between adjacent evaluation windows of the same recording (all adjacent pairs) [s] | — | — | — | 165.000378 | — | — | — | — | — | — | — | — |
| Median time gap over matched slot-object pairs in adjacent windows [s] | — | — | — | 60.0 | — | — | — | — | — | — | — | — |
| Same median gap, adjacent pairs with derived tables in both windows [s] | — | — | — | 224.9869305 | — | — | — | — | — | — | — | — |
| Same median gap, adjacent window pairs sharing a slot object [s] | — | — | — | 74.99962199999999 | — | — | — | — | — | — | — | — |
| number of the 12 per-seed nominal 98.75% bands of realised gain (four registered policies x three training seeds) whose upper end reaches the 1% reference line Delta [count] | — | — | — | — | — | — | — | — | — | — | 3 | — |
| largest half-width among the 12 per-seed nominal 98.75% bands of the four pre-registered mechanism quantities [mm] | — | — | — | — | — | — | — | — | — | — | 2.638 | — |
| smallest half-width among the 12 per-seed nominal 98.75% bands of the four pre-registered mechanism quantities [mm] | — | — | — | — | — | — | — | — | — | — | 0.165 | — |
| Number of (recording, object) identities seen in both roles across replaceable windows [count] | — | — | — | 567 | — | — | — | — | — | — | — | — |
| Number of dev-ledger actions that fall outside the batch holding their window's original input (beyond the window's first 128 actions) [count] | — | — | — | — | — | — | — | — | — | — | 1382526 | — |
| Number of dev windows whose action list spans more than one batch (more than 128 actions) [count] | — | — | — | — | — | — | — | — | — | — | 2200 | — |
| Whether rebuilding the dev ledger layout (one action list per window, original input first, batch size 128, no batch spans windows) reproduces the window, batch and action counts recorded for all three seeds in the noise-control code freeze [boolean] | — | — | — | — | — | — | — | — | — | — | True | — |
| Share of the slot effective-sample reduction contributed by one recording (2021.06.14.13.29.49_veh-16) [share] | — | — | — | 0.8991041584284089 | — | — | — | — | — | — | — | — |
| Slot: training-weighted share of entries whose object reappears in another window of the same recording in either role [percent] | — | — | — | 5.8745 | — | — | — | — | — | — | — | — |
| Slot: training-weighted share of entries whose object reappears in another window of the same recording in the same role [share] | — | — | — | 0.04377595510520442 | — | — | — | — | — | — | — | — |
| Slot: upper bound on the share of entries whose object reappears in the adjacent window in the same role (2 x pairs / entries) [share] | — | — | — | 0.03520512074483561 | — | — | — | — | — | — | — | — |
| adjacent pairs sharing at least one candidate object [count] | — | — | — | — | — | — | — | — | — | — | 150 | — |
| adjacent pairs sharing at least one slot object [count] | — | — | — | — | — | — | — | — | — | — | 246 | — |
| joint substitute retention of G_direct action pairs under family 1 [share] | — | — | — | — | — | — | — | — | — | — | 0.0004730928444707274 | — |
| joint (slot and candidate) substitute retention of G_direct action pairs under family 2 [share] | — | — | — | — | — | — | — | — | — | — | 0.08738024837374335 | — |
| weighted sign balance of the negative control (alpha-weighted sum of signs over sum of weights) [ratio] | — | — | — | — | — | — | — | — | — | — | 0.00680710915435875 | — |
| replaceable windows where the gate (ego speed over the last two frames above its 90th percentile) is open [count] | — | — | — | — | — | — | — | — | — | — | 246 | — |

## Cell sources

- scale A of the deletion-table planted form (A_del) [mm] · Summary pooled · PSC-014
- scale A of the main planted-signal form (denominator turning kΔ into a coefficient) (A_main) [mm] · Summary pooled · PSC-011
- scale A of the negative-control form after multiplying by a_8 (A_neg) [mm] · Summary pooled · PSC-013
- scale A of the sparse planted-signal form (A_sparse) [mm] · Summary pooled · PSC-012
- Number of dev evaluation windows covered by the prediction ledger of M_X (retrained without block X vehicles and dates, v3) [count] · Seed 20261007 · CL765MY-001
- Total number of candidate actions (unchanged input plus each deletion and replacement) in the dev ledger of M_X (retrained without block X vehicles and dates, v3) [count] · Seed 20261007 · CL765MY-002
- Number of dev evaluation windows covered by the prediction ledger of M_Y (retrained without block Y vehicles and dates, v3) [count] · Seed 20261007 · CL765MY-003
- Total number of candidate actions (unchanged input plus each deletion and replacement) in the dev ledger of M_Y (retrained without block Y vehicles and dates, v3) [count] · Seed 20261007 · CL765MY-004
- number of same-object pairs across adjacent evaluation windows, candidate role, per draw (N_cand) [count] · Summary pooled · PSC-004
- number of same-object pairs across adjacent evaluation windows, slot role, per draw (N_slot) [count] · Summary pooled · PSC-003
- windows differing from the stored ledger after rebuild (R_different) [count] · Seed 20261008 · CL715ZP-194
- rebuild outcome class (a all same / b co-tenancy window differs / c control differs) (R_outcome) [category] · Seed 20261008 · CL715ZP-195
- windows bitwise identical to the stored ledger after rebuild (R_same) [count] · Seed 20261008 · CL715ZP-193
- windows listed for the exclusive-card rebuild (R_windows_listed) [count] · Seed 20261008 · CL715ZP-192
- upper bound on the change of the three-seed mean of "oracle headroom (best-swap gain per window)" between the two packings (b3[H]) [mm] · Summary 3seed_mean · CL715ZP-050
- upper bound on the change of the three-seed mean of "realised gain of registered swap policy G_direct" between the two packings (b3[U_G_direct]) [mm] · Summary 3seed_mean · CL715ZP-053
- upper bound on the change of the three-seed mean of "realised gain of registered swap policy H_cv" between the two packings (b3[U_H_cv]) [mm] · Summary 3seed_mean · CL715ZP-052
- upper bound on the change of the three-seed mean of "realised gain of registered deletion policy P_del" between the two packings (b3[U_P_del]) [mm] · Summary 3seed_mean · CL715ZP-054
- upper bound on the change of the three-seed mean of "expected gain of a random swap" between the two packings (b3[U_R_swap]) [mm] · Summary 3seed_mean · CL715ZP-051
- upper bound on the change of the three-seed mean of "deletion-policy gain (theta1, equal to P_del)" between the two packings (b3[theta1]) [mm] · Summary 3seed_mean · CL715ZP-055
- upper bound on the change of the three-seed mean of "excess gain of the deleted object chosen over deleting a random object" between the two packings (b3[theta2]) [mm] · Summary 3seed_mean · CL715ZP-056
- upper bound on the change of the three-seed mean of "excess gain of the G_direct swap over the mean swap of the same object" between the two packings (b3[theta3]) [mm] · Summary 3seed_mean · CL715ZP-057
- upper bound on the change of the three-seed mean of "excess gain of the G_direct swap over deleting the same object" between the two packings (b3[theta4]) [mm] · Summary 3seed_mean · CL715ZP-058
- upper bound on the change of "oracle headroom (best-swap gain per window)" between the two packings (b[H]) [mm] · Seed 20261006 · CL715ZP-023
- upper bound on the change of "oracle headroom (best-swap gain per window)" between the two packings (b[H]) [mm] · Seed 20261007 · CL715ZP-032
- upper bound on the change of "oracle headroom (best-swap gain per window)" between the two packings (b[H]) [mm] · Seed 20261008 · CL715ZP-041
- upper bound on the change of "realised gain of registered swap policy G_direct" between the two packings (b[U_G_direct]) [mm] · Seed 20261006 · CL715ZP-026
- upper bound on the change of "realised gain of registered swap policy G_direct" between the two packings (b[U_G_direct]) [mm] · Seed 20261007 · CL715ZP-035
- upper bound on the change of "realised gain of registered swap policy G_direct" between the two packings (b[U_G_direct]) [mm] · Seed 20261008 · CL715ZP-044
- upper bound on the change of "realised gain of registered swap policy H_cv" between the two packings (b[U_H_cv]) [mm] · Seed 20261006 · CL715ZP-025
- upper bound on the change of "realised gain of registered swap policy H_cv" between the two packings (b[U_H_cv]) [mm] · Seed 20261007 · CL715ZP-034
- upper bound on the change of "realised gain of registered swap policy H_cv" between the two packings (b[U_H_cv]) [mm] · Seed 20261008 · CL715ZP-043
- upper bound on the change of "realised gain of registered deletion policy P_del" between the two packings (b[U_P_del]) [mm] · Seed 20261006 · CL715ZP-027
- upper bound on the change of "realised gain of registered deletion policy P_del" between the two packings (b[U_P_del]) [mm] · Seed 20261007 · CL715ZP-036
- upper bound on the change of "realised gain of registered deletion policy P_del" between the two packings (b[U_P_del]) [mm] · Seed 20261008 · CL715ZP-045
- upper bound on the change of "expected gain of a random swap" between the two packings (b[U_R_swap]) [mm] · Seed 20261006 · CL715ZP-024
- upper bound on the change of "expected gain of a random swap" between the two packings (b[U_R_swap]) [mm] · Seed 20261007 · CL715ZP-033
- upper bound on the change of "expected gain of a random swap" between the two packings (b[U_R_swap]) [mm] · Seed 20261008 · CL715ZP-042
- upper bound on the change of "deletion-policy gain (theta1, equal to P_del)" between the two packings (b[theta1]) [mm] · Seed 20261006 · CL715ZP-028
- upper bound on the change of "deletion-policy gain (theta1, equal to P_del)" between the two packings (b[theta1]) [mm] · Seed 20261007 · CL715ZP-037
- upper bound on the change of "deletion-policy gain (theta1, equal to P_del)" between the two packings (b[theta1]) [mm] · Seed 20261008 · CL715ZP-046
- upper bound on the change of "excess gain of the deleted object chosen over deleting a random object" between the two packings (b[theta2]) [mm] · Seed 20261006 · CL715ZP-029
- upper bound on the change of "excess gain of the deleted object chosen over deleting a random object" between the two packings (b[theta2]) [mm] · Seed 20261007 · CL715ZP-038
- upper bound on the change of "excess gain of the deleted object chosen over deleting a random object" between the two packings (b[theta2]) [mm] · Seed 20261008 · CL715ZP-047
- upper bound on the change of "excess gain of the G_direct swap over the mean swap of the same object" between the two packings (b[theta3]) [mm] · Seed 20261006 · CL715ZP-030
- upper bound on the change of "excess gain of the G_direct swap over the mean swap of the same object" between the two packings (b[theta3]) [mm] · Seed 20261007 · CL715ZP-039
- upper bound on the change of "excess gain of the G_direct swap over the mean swap of the same object" between the two packings (b[theta3]) [mm] · Seed 20261008 · CL715ZP-048
- upper bound on the change of "excess gain of the G_direct swap over deleting the same object" between the two packings (b[theta4]) [mm] · Seed 20261006 · CL715ZP-031
- upper bound on the change of "excess gain of the G_direct swap over deleting the same object" between the two packings (b[theta4]) [mm] · Seed 20261007 · CL715ZP-040
- upper bound on the change of "excess gain of the G_direct swap over deleting the same object" between the two packings (b[theta4]) [mm] · Seed 20261008 · CL715ZP-049
- upper bound on the change of "gain of transferring the oracle action (20261006 -&gt; 20261007)" between the two packings (b_full) [mm] · Seed 20261006 -&gt; 20261007 · CL715ZP-059
- upper bound on the change of "gain of transferring the oracle action (20261006 -&gt; 20261008)" between the two packings (b_full) [mm] · Seed 20261006 -&gt; 20261008 · CL715ZP-060
- upper bound on the change of "gain of transferring the oracle action (20261007 -&gt; 20261006)" between the two packings (b_full) [mm] · Seed 20261007 -&gt; 20261006 · CL715ZP-061
- upper bound on the change of "gain of transferring the oracle action (20261007 -&gt; 20261008)" between the two packings (b_full) [mm] · Seed 20261007 -&gt; 20261008 · CL715ZP-062
- upper bound on the change of "gain of transferring the oracle action (20261008 -&gt; 20261006)" between the two packings (b_full) [mm] · Seed 20261008 -&gt; 20261006 · CL715ZP-063
- upper bound on the change of "gain of transferring the oracle action (20261008 -&gt; 20261007)" between the two packings (b_full) [mm] · Seed 20261008 -&gt; 20261007 · CL715ZP-064
- max 30-frame mean distance of the highest-scoring trajectory among actions whose highest-scoring mode is the same (d_top1_max) [mm] · Seed 20261006 · CL715ZP-003
- max 30-frame mean distance of the highest-scoring trajectory among actions whose highest-scoring mode is the same (d_top1_max) [mm] · Seed 20261007 · CL715ZP-006
- max 30-frame mean distance of the highest-scoring trajectory among actions whose highest-scoring mode is the same (d_top1_max) [mm] · Seed 20261008 · CL715ZP-009
- Candidate role: same statistic (kappa_cand) [ratio] · Seed - · PSDR2-002
- share of the persistence gap recovered by family-2 substitutes, candidate role (kappa_cand) [share] · Summary pooled · PSC-002
- Candidate role: same upper bound (kappa_max_cand) [ratio] · Seed - · PSDR2-004
- Slot role: upper bound of that statistic over any permutation family with uniform within-window donors (kappa_max_slot) [ratio] · Seed - · PSDR2-003
- Slot role: extra same-donor retention of the continuity-preserving permutation family over within-window permutation, as the feasibility statistic (kappa_slot) [ratio] · Seed - · PSDR2-001
- share of the persistence gap (family 1 to real table) recovered by family-2 substitutes, slot role (kappa_slot) [share] · Summary pooled · PSC-001
- max abs difference of six modes, first 30 frames, x/y, formal batch-128 vs batch-1 (m_xy30) [mm] · Seed 20261006 · CL715ZP-001
- max abs difference of six modes, first 30 frames, x/y, formal batch-128 vs batch-1 (m_xy30) [mm] · Seed 20261007 · CL715ZP-004
- max abs difference of six modes, first 30 frames, x/y, formal batch-128 vs batch-1 (m_xy30) [mm] · Seed 20261008 · CL715ZP-007
- formal-ledger probability margin between the two flipped modes (action 215) (margin_formal) [probability] · Seed 20261006 · CL715ZP-010
- formal-ledger probability margin between the two flipped modes (action 495) (margin_formal) [probability] · Seed 20261008 · CL715ZP-012
- max abs probability difference over six modes for that action (action 215) (max_abs_dp) [probability] · Seed 20261006 · CL715ZP-011
- max abs probability difference over six modes for that action (action 495) (max_abs_dp) [probability] · Seed 20261008 · CL715ZP-013
- smallest distance from the possible-movement ranges of the interval ends of "gain of transferring the oracle action (20261006 -&gt; 20261007)" to 0 or the registered practical threshold (min_dist_0_delta) [mm] · Seed 20261006 -&gt; 20261007 · CL715ZP-175
- smallest distance from the possible-movement ranges of the interval ends of "gain of transferring the oracle action (20261006 -&gt; 20261008)" to 0 or the registered practical threshold (min_dist_0_delta) [mm] · Seed 20261006 -&gt; 20261008 · CL715ZP-178
- smallest distance from the possible-movement ranges of the interval ends of "gain of transferring the oracle action (20261007 -&gt; 20261006)" to 0 or the registered practical threshold (min_dist_0_delta) [mm] · Seed 20261007 -&gt; 20261006 · CL715ZP-181
- smallest distance from the possible-movement ranges of the interval ends of "gain of transferring the oracle action (20261007 -&gt; 20261008)" to 0 or the registered practical threshold (min_dist_0_delta) [mm] · Seed 20261007 -&gt; 20261008 · CL715ZP-184
- smallest distance from the possible-movement ranges of the interval ends of "gain of transferring the oracle action (20261008 -&gt; 20261006)" to 0 or the registered practical threshold (min_dist_0_delta) [mm] · Seed 20261008 -&gt; 20261006 · CL715ZP-187
- smallest distance from the possible-movement ranges of the interval ends of "gain of transferring the oracle action (20261008 -&gt; 20261007)" to 0 or the registered practical threshold (min_dist_0_delta) [mm] · Seed 20261008 -&gt; 20261007 · CL715ZP-190
- windows whose best swap is certified identical under both packings (n_cert) [count] · Seed 20261006 · CL715ZP-014
- windows whose best swap is certified identical under both packings (n_cert) [count] · Seed 20261007 · CL715ZP-017
- windows whose best swap is certified identical under both packings (n_cert) [count] · Seed 20261008 · CL715ZP-020
- windows with at least one replacement action (n_repl) [count] · Seed 20261006 · CL715ZP-015
- windows with at least one replacement action (n_repl) [count] · Seed 20261007 · CL715ZP-018
- windows with at least one replacement action (n_repl) [count] · Seed 20261008 · CL715ZP-021
- number of actions whose highest-scoring mode differs between the two packings (n_top1diff) [count] · Seed 20261006 · CL715ZP-002
- number of actions whose highest-scoring mode differs between the two packings (n_top1diff) [count] · Seed 20261007 · CL715ZP-005
- number of actions whose highest-scoring mode differs between the two packings (n_top1diff) [count] · Seed 20261008 · CL715ZP-008
- reading of the stored interval of "gain of transferring the oracle action (20261006 -&gt; 20261007)" relative to 0 and the registered practical threshold unchanged between the two packings (yes/no) (reading_unchanged) [boolean] · Seed 20261006 -&gt; 20261007 · CL715ZP-174
- reading of the stored interval of "gain of transferring the oracle action (20261006 -&gt; 20261008)" relative to 0 and the registered practical threshold unchanged between the two packings (yes/no) (reading_unchanged) [boolean] · Seed 20261006 -&gt; 20261008 · CL715ZP-177
- reading of the stored interval of "gain of transferring the oracle action (20261007 -&gt; 20261006)" relative to 0 and the registered practical threshold unchanged between the two packings (yes/no) (reading_unchanged) [boolean] · Seed 20261007 -&gt; 20261006 · CL715ZP-180
- reading of the stored interval of "gain of transferring the oracle action (20261007 -&gt; 20261008)" relative to 0 and the registered practical threshold unchanged between the two packings (yes/no) (reading_unchanged) [boolean] · Seed 20261007 -&gt; 20261008 · CL715ZP-183
- reading of the stored interval of "gain of transferring the oracle action (20261008 -&gt; 20261006)" relative to 0 and the registered practical threshold unchanged between the two packings (yes/no) (reading_unchanged) [boolean] · Seed 20261008 -&gt; 20261006 · CL715ZP-186
- reading of the stored interval of "gain of transferring the oracle action (20261008 -&gt; 20261007)" relative to 0 and the registered practical threshold unchanged between the two packings (yes/no) (reading_unchanged) [boolean] · Seed 20261008 -&gt; 20261007 · CL715ZP-189
- day-equal share of certified windows among replaceable windows (share_cert) [share] · Seed 20261006 · CL715ZP-016
- day-equal share of certified windows among replaceable windows (share_cert) [share] · Seed 20261007 · CL715ZP-019
- day-equal share of certified windows among replaceable windows (share_cert) [share] · Seed 20261008 · CL715ZP-022
- pooled share of within-window action pairs whose gain difference is within the bound (share_pairs) [share] · Seed 20261006 · CL715ZP-065
- pooled share of within-window action pairs whose gain difference is within the bound (share_pairs) [share] · Seed 20261007 · CL715ZP-066
- pooled share of within-window action pairs whose gain difference is within the bound (share_pairs) [share] · Seed 20261008 · CL715ZP-067
- realised gain of the deletion policy (P_del): half-width of the nominal 98.75% band of the three-seed mean (θ1) [mm] · Summary 3seed_mean · CL685D-002
- gain of the deletion chosen by the deletion policy over a random deletion: half-width of the nominal 98.75% band of the three-seed mean (θ2) [mm] · Summary 3seed_mean · CL685D-003
- excess gain of the object filled in by the swap policy (G_direct) over a random fill-in at the same deleted slot: half-width of the nominal 98.75% band of the three-seed mean (θ3) [mm] · Summary 3seed_mean · CL685D-004
- gain of the object filled in by the swap policy (G_direct) over leaving the slot empty: half-width of the nominal 98.75% band of the three-seed mean (θ4) [mm] · Summary 3seed_mean · CL685D-005
- ratio of the largest per-seed half-width above to the 1% reference line Delta [ratio] · Summary pooled · CL685D-008
- adjacent pairs where both windows have a replaceable table [count] · Summary pooled · PSC-008
- Candidate: same either-role share, training-weighted [percent] · Seed - · PSDR2-012
- Candidate: same upper bound [share] · Seed - · PSDR2-006
- Candidate: same share, training-weighted [share] · Seed - · PSDR2-009
- Action pair: same upper bound [share] · Seed - · PSDR2-007
- Action pair: same share, training-weighted [share] · Seed - · PSDR2-010
- number of replaceable evaluation windows [count] · Summary pooled · PSC-016
- Median time gap over matched candidate-object pairs in adjacent windows [s] · Seed - · PSDR2-023
- number of adjacent evaluation-window pairs within recordings [count] · Summary pooled · PSC-007
- Median time gap between adjacent evaluation windows of the same recording (all adjacent pairs) [s] · Seed - · PSDR2-019
- Median time gap over matched slot-object pairs in adjacent windows [s] · Seed - · PSDR2-022
- Same median gap, adjacent pairs with derived tables in both windows [s] · Seed - · PSDR2-020
- Same median gap, adjacent window pairs sharing a slot object [s] · Seed - · PSDR2-021
- number of the 12 per-seed nominal 98.75% bands of realised gain (four registered policies x three training seeds) whose upper end reaches the 1% reference line Delta [count] · Summary pooled · CL685D-001
- largest half-width among the 12 per-seed nominal 98.75% bands of the four pre-registered mechanism quantities [mm] · Summary pooled · CL685D-007
- smallest half-width among the 12 per-seed nominal 98.75% bands of the four pre-registered mechanism quantities [mm] · Summary pooled · CL685D-006
- Number of (recording, object) identities seen in both roles across replaceable windows [count] · Seed - · PSDR2-013
- Number of dev-ledger actions that fall outside the batch holding their window's original input (beyond the window's first 128 actions) [count] · Summary pooled · CL683M-002
- Number of dev windows whose action list spans more than one batch (more than 128 actions) [count] · Summary pooled · CL683M-003
- Whether rebuilding the dev ledger layout (one action list per window, original input first, batch size 128, no batch spans windows) reproduces the window, batch and action counts recorded for all three seeds in the noise-control code freeze [boolean] · Summary pooled · CL683M-001
- Share of the slot effective-sample reduction contributed by one recording (2021.06.14.13.29.49_veh-16) [share] · Seed - · PSDR2-017
- Slot: training-weighted share of entries whose object reappears in another window of the same recording in either role [percent] · Seed - · PSDR2-011
- Slot: training-weighted share of entries whose object reappears in another window of the same recording in the same role [share] · Seed - · PSDR2-008
- Slot: upper bound on the share of entries whose object reappears in the adjacent window in the same role (2 x pairs / entries) [share] · Seed - · PSDR2-005
- adjacent pairs sharing at least one candidate object [count] · Summary pooled · PSC-010
- adjacent pairs sharing at least one slot object [count] · Summary pooled · PSC-009
- joint substitute retention of G_direct action pairs under family 1 [share] · Summary pooled · PSC-006
- joint (slot and candidate) substitute retention of G_direct action pairs under family 2 [share] · Summary pooled · PSC-005
- weighted sign balance of the negative control (alpha-weighted sum of signs over sum of weights) [ratio] · Summary pooled · PSC-017
- replaceable windows where the gate (ego speed over the last two frames above its 90th percentile) is open [count] · Summary pooled · PSC-015
