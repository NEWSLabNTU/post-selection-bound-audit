# SUPP04 r5 | Independent constants for the two missing branches

This unit is at the input to B3 block and companion, after the prediction and residual tables. No estimator, calibration, world, search or selected record is generated. Invent the numeric tables here. The two numbers naming a ridge and a multiplier are 10 and 1, parameter ordinal 13 (zero based), kappa is 1 and the strict gate is zero. These values come from the original grid. Use outer view a = 0. The donor prior is one unit along x in every frame, so the supplied donor residual is minus (one plus the specified error). The receiver prior and invented target offset are given below, with negative signs for the prediction and residual tables. No label enters the menu scores.

Units. Each scalar is a displacement on x. Use 30 frames with y zero. One unit is 1/8, 2/8 or 4/8 metre respectively for the three synthetic slots. In the first 24 frames all positions are constant. In the last six the receiver prior, target offsets and legal moves are zero. One unit of score on the first 24 frames is therefore 100, 200 or 400 mm, respectively. All three slots share the five scene keys and their ordered speeds. The codes at those keys in each slot are (1,2,3,4,5), (3,5,4,1,2), (4,2,1,3,5). The receiver speed groups are A,B,A,A,C. Only these five receiver rows enter resampling.

Donors. Use 402 donors per speed group A,B,C at 10,20,30, with ascending, zero-padded keys within each group and folds 1 through 4 cycling. Distance and lexical ordering therefore give the first 201 of the same group for each local set, including when a donor is itself ranked. For the first 24 frames repeat twice a block of 201. In A each error is 4. In B and C there are 100 at minus 8 followed by 101 at zero. The donor-local medians are 4,0,0. The original pool reduced by the common factor two has counts (200,202,201) at (−8,0,4). After both centerings the shared cloud has counts (200,403) at (−8,0). In each of the six other frames, each group has 101 at 2 then 301 at 3. The local median is 2, the mixed residual median is 1 and the final common errors are 101 at −1 and 301 at zero in each group. These frames make the final subtraction observable even though their menu contributions cancel.

Hand derivation. The expected improvement at a legal coordinate d is the weighted mean of |t| − |t−d|. Take the greater improvement, using the supplied order. For codes 2 and 5, the local center is 4 and a move to its left by h costs h/201 in the local cloud and 203h/603 in the common cloud. A move one unit to the right costs one in each. The pooled improvement of 5 is 611/603, exceeding the improvement of 1 or 2. For code 1 the local center is also 4 and the local loss is simply distance. The common loss increment for 2 is 406/603, below one. The raw pool instead has median zero. Codes 3 and 4 have the same selected move in both comparisons and opposite gate states. The other legal move loses in each case.

|Code|Prior|Menu|Target offset|Q, shared, near, pool moves|Q, pool flags|Q, pool scores in units|
|---|---:|---|---:|---|---|---|
|1|0|2,5|6|5,2,5,2|1,0|3, −402/603|
|2|4|1,5|6|1,5,5,5|1,1|1/201, 611/603|
|3|0|1,12|6|1,1,1,1|1,0|1, −201/603|
|4|−4|−1,−12|−6|−1,−1,−1,−1|0,1|−1, 201/603|
|5|4|2,5|6|2,2,5,5|1,1|2/201, 611/603|

All winning moves point toward the invented offset and do not overshoot it. Their realized gains are their absolute lengths. Use the two contrasts and two displacement limits in r5 lines 123–136 and 144, 243–244.

|Code|Scoring|Shape|Sum one|Change|Gate|Sum two|Shape limit|Second limit|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|1|−3|3|0|3|2|5|3|5|
|2|0|−4|−4|−4|0|−4|4|4|
|3|0|0|0|0|1|1|0|1|
|4|0|0|0|0|−1|−1|0|1|
|5|−3|0|−3|−3|0|−3|0|3|

The seed means of the two limits, multiplied by 3 and divided by 100 mm, are (3,20,12,6,8) and (11,26,23,15,23). Each is strictly positive at each key. Thus every resample of five keys has both limits positive. Both directions of a missed gate are visible at window level. This construction has no relation to the unknown inputs of hand case 50(ii).
