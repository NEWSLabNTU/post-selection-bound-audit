#### `T1_B1.csv`（`943cc123af369762`，7 行）

| 项 | 指标 | 层 | 统计量 | 值 | 名义带 | 窗口 / 日 | NA 窗 / NA 日 | 注 |
|---|---|---|---|---|---|---|---|---|
| H (oracle headroom) | Top-1 ADE | all | day-equal mean | 57.35374316482015 | [49.69041667187625, 65.01706965776407] | 2915 / 40 | 0 / 0 |  |
| H_w > 0 | Top-1 ADE | all | count | 2455 | — | 2915 / 40 | 0 / 0 |  |
| H_w > 0 | Top-1 ADE | all | share (window count ratio) | 0.8421955403087479 | — | 2915 / 40 | 0 / 0 |  |
| H_w > 0 | Top-1 ADE | all | share (day-equal mean of 0/1 indicator) | 0.87203125 | — | 2915 / 40 | 0 / 0 |  |
| H^del (policy-legal deletion oracle) | Top-1 ADE | all | day-equal mean | 27.708335410948035 | [24.02520520892333, 31.391465612972738] | 2915 / 40 | 0 / 0 |  |
| H^{del,all} (all-slot deletion reference, B9) | Top-1 ADE | all | day-equal mean | 30.966974950827193 | [27.214974672748575, 34.71897522890581] | 2915 / 40 | 0 / 0 |  |
| H^{comb} (swaps + policy-legal deletions) | Top-1 ADE | all | day-equal mean | 57.3839735681561 | [49.715999911528634, 65.05194722478358] | 2915 / 40 | 0 / 0 |  |

#### `T2_B2.csv`（`82b526d2c28ee9d3`，38 行）

| 项 | 指标 | 层 | 统计量 | 值 | 名义带 | 窗口 / 日 | NA 窗 / NA 日 | 注 |
|---|---|---|---|---|---|---|---|---|
| W (worst loss) | Top-1 ADE | all | day-equal mean | 78.66975550896936 | [68.76468473059545, 88.57482628734333] | 2915 / 40 | 0 / 0 |  |
| boundary swap D(b_w) | Top-1 ADE | all | day-equal mean | 0.21545682748312317 | [-1.6725698512190577, 2.103483506185304] | 2349 / 40 | 566 / 0 | windows with identified i (three tiers + d_i-d_o<0) |
| boundary swap \|D(b_w)\| | Top-1 ADE | all | day-equal mean | 10.263414929618591 | [7.775032299622927, 12.751797559614255] | 2349 / 40 | 566 / 0 | windows with identified i (three tiers + d_i-d_o<0) |
| boundary swap \|D(b_w)\| distribution | Top-1 ADE | all | min | 4.367237394525825e-05 | — | 2349 / 40 | 566 / 0 | window distribution, numpy.quantile linear (type 7) |
| boundary swap \|D(b_w)\| distribution | Top-1 ADE | all | q25 | 0.15508758532314904 | — | 2349 / 40 | 566 / 0 | window distribution, numpy.quantile linear (type 7) |
| boundary swap \|D(b_w)\| distribution | Top-1 ADE | all | median | 1.2845806328857066 | — | 2349 / 40 | 566 / 0 | window distribution, numpy.quantile linear (type 7) |
| boundary swap \|D(b_w)\| distribution | Top-1 ADE | all | q75 | 6.56145067444362 | — | 2349 / 40 | 566 / 0 | window distribution, numpy.quantile linear (type 7) |
| boundary swap \|D(b_w)\| distribution | Top-1 ADE | all | max | 712.0887518601468 | — | 2349 / 40 | 566 / 0 | window distribution, numpy.quantile linear (type 7) |
| boundary swap class d<=1 | Top-1 ADE | d<=1 | windows | 1327 | — | 1327 / 40 | 0 / 0 |  |
| boundary swap D(b_w) in tier | Top-1 ADE | d<=1 | day-equal mean | 0.07704364306756376 | — | 1327 / 40 | 0 / 0 |  |
| boundary swap \|D(b_w)\| in tier | Top-1 ADE | d<=1 | day-equal mean | 10.995715023399597 | — | 1327 / 40 | 0 / 0 |  |
| boundary swap class 1<d<=5 | Top-1 ADE | 1<d<=5 | windows | 871 | — | 871 / 40 | 0 / 0 |  |
| boundary swap D(b_w) in tier | Top-1 ADE | 1<d<=5 | day-equal mean | 0.14218964172348392 | — | 871 / 40 | 0 / 0 |  |
| boundary swap \|D(b_w)\| in tier | Top-1 ADE | 1<d<=5 | day-equal mean | 9.78077506926542 | — | 871 / 40 | 0 / 0 |  |
| boundary swap class d>5 | Top-1 ADE | d>5 | windows | 151 | — | 151 / 39 | 0 / 0 |  |
| boundary swap D(b_w) in tier | Top-1 ADE | d>5 | day-equal mean | 0.5167874968132404 | — | 151 / 39 | 0 / 0 |  |
| boundary swap \|D(b_w)\| in tier | Top-1 ADE | d>5 | day-equal mean | 12.5615992771116 | — | 151 / 39 | 0 / 0 |  |
| boundary swap class d<0 | Top-1 ADE | d<0 | windows | 0 | — | 0 / 0 | 0 / 0 |  |
| boundary swap class distance undefined | Top-1 ADE | distance undefined | windows | 106 | — | 106 / 27 | 0 / 0 |  |
| boundary swap class L_w=0 | Top-1 ADE | L_w=0 | windows | 460 | — | 460 / 25 | 0 / 0 |  |
| boundary swap: exact cache-distance tie for nearest candidate | Top-1 ADE | all | windows | 0 | — | 2455 / 40 | 0 / 0 | taken in ledger order (G1) |
| boundary swap: nearest - second-nearest cache distance < 1e-4 m | Top-1 ADE | all | windows | 0 | — | 2455 / 40 | 0 / 0 |  |
| random swap E_a[D_w(a)] | Top-1 ADE | all | day-equal mean | -1.3265377158189022 | [-2.1972019964851794, -0.45587343515262546] | 2915 / 40 | 0 / 0 | L_w = 0 windows: 0 (zero extension) |
| random swap within-window SD of D (ddof=1) | Top-1 ADE | all | day-equal mean | 26.126285443115016 | — | 2455 / 40 | 460 / 0 | L_w = 0 windows undefined, excluded |
| S0 loss dispersion (i): SD across vehicle-days of the day mean J(S0) | Top-1 ADE | all | SD ddof=1 | 71.52925624611183 | — | 2915 / 40 | 0 / 0 |  |
| S0 loss dispersion (ii): window-equal SD of J_w(S0) | Top-1 ADE | all | SD ddof=1 (window-equal) | 421.77305323830274 | — | 2915 / 40 | 0 / 0 |  |
| H by L_w layer | Top-1 ADE | L_w=0 | windows | 460 | — | 460 / 25 | 0 / 0 |  |
| H by L_w layer | Top-1 ADE | L_w=0 | vehicle-days | 25 | — | 460 / 25 | 0 / 0 |  |
| H by L_w layer: H | Top-1 ADE | L_w=0 | day-equal mean | 0.0 | — | 460 / 25 | 0 / 0 |  |
| H by L_w layer | Top-1 ADE | L_w 1-26 | windows | 837 | — | 837 / 40 | 0 / 0 |  |
| H by L_w layer | Top-1 ADE | L_w 1-26 | vehicle-days | 40 | — | 837 / 40 | 0 / 0 |  |
| H by L_w layer: H | Top-1 ADE | L_w 1-26 | day-equal mean | 46.64447995627631 | — | 837 / 40 | 0 / 0 |  |
| H by L_w layer | Top-1 ADE | L_w 27-52 | windows | 818 | — | 818 / 39 | 0 / 0 |  |
| H by L_w layer | Top-1 ADE | L_w 27-52 | vehicle-days | 39 | — | 818 / 39 | 0 / 0 |  |
| H by L_w layer: H | Top-1 ADE | L_w 27-52 | day-equal mean | 64.39614811398256 | — | 818 / 39 | 0 / 0 |  |
| H by L_w layer | Top-1 ADE | L_w>=53 | windows | 800 | — | 800 / 35 | 0 / 0 |  |
| H by L_w layer | Top-1 ADE | L_w>=53 | vehicle-days | 35 | — | 800 / 35 | 0 / 0 |  |
| H by L_w layer: H | Top-1 ADE | L_w>=53 | day-equal mean | 75.78818327032494 | — | 800 / 35 | 0 / 0 |  |

#### `T3_B4.csv`（`3281604f5025d7f3`，22 行）

| 项 | 指标 | 层 | 统计量 | 值 | 名义带 | 窗口 / 日 | NA 窗 / NA 日 | 注 |
|---|---|---|---|---|---|---|---|---|
| item 1: oracle action switches the Top-1 mode (among H_w > 0) | Top-1 ADE | all | count | 126 | — | 2455 / 40 | 0 / 0 |  |
| item 1: oracle action switches the Top-1 mode (among H_w > 0) | Top-1 ADE | all | share (window count ratio) | 0.05132382892057027 | — | 2455 / 40 | 0 / 0 |  |
| item 1: oracle action switches the Top-1 mode (among H_w > 0) | Top-1 ADE | all | share (day-equal mean of 0/1 indicator) | 0.04850229333071203 | — | 2455 / 40 | 0 / 0 |  |
| tie at the maximum gain (H_w > 0) | Top-1 ADE | all | windows | 0 | — | 2455 / 40 | 0 / 0 | earliest in ledger order (G2) |
| tie at the maximum gain: tied best actions disagree on mode switch | Top-1 ADE | all | windows | 0 | — | 2455 / 40 | 0 / 0 |  |
| item 2: share of H from switching windows | Top-1 ADE | all | ratio of day-equal means (sum H*s / sum H) | 0.1955932415647042 | — | 2915 / 40 | 0 / 0 |  |
| item 3: H^same (no-switch swaps) | Top-1 ADE | all | day-equal mean | 49.1597162608624 | [42.50021034413516, 55.81922217758966] | 2915 / 40 | 0 / 0 |  |
| item 4: S0 top-1 minus second mode probability, switching windows | Top-1 ADE | all | min | 1.3470649719238281e-05 | — | 126 / 33 | 0 / 0 | window distribution, numpy.quantile linear (type 7) |
| item 4: S0 top-1 minus second mode probability, switching windows | Top-1 ADE | all | q25 | 0.0020211972296237946 | — | 126 / 33 | 0 / 0 | window distribution, numpy.quantile linear (type 7) |
| item 4: S0 top-1 minus second mode probability, switching windows | Top-1 ADE | all | median | 0.005951046943664551 | — | 126 / 33 | 0 / 0 | window distribution, numpy.quantile linear (type 7) |
| item 4: S0 top-1 minus second mode probability, switching windows | Top-1 ADE | all | q75 | 0.015210412442684174 | — | 126 / 33 | 0 / 0 | window distribution, numpy.quantile linear (type 7) |
| item 4: S0 top-1 minus second mode probability, switching windows | Top-1 ADE | all | max | 0.11695843935012817 | — | 126 / 33 | 0 / 0 | window distribution, numpy.quantile linear (type 7) |
| H | prob-weighted ADE | all | day-equal mean | 45.14297299856205 | [39.53141180991006, 50.75453418721404] | 2915 / 40 | 0 / 0 |  |
| W | prob-weighted ADE | all | day-equal mean | 78.5385699457889 | [70.75116864358212, 86.32597124799564] | 2915 / 40 | 0 / 0 |  |
| H^del | prob-weighted ADE | all | day-equal mean | 21.600490350301296 | [19.256816526768695, 23.944164173833904] | 2915 / 40 | 0 / 0 |  |
| H^{del,all} | prob-weighted ADE | all | day-equal mean | 24.654336915120265 | [22.3671790781752, 26.941494752065342] | 2915 / 40 | 0 / 0 |  |
| H^{comb} | prob-weighted ADE | all | day-equal mean | 45.17904613742493 | [39.57379023036984, 50.78430204448006] | 2915 / 40 | 0 / 0 |  |
| H | minADE@6 | all | day-equal mean | 24.53865844746399 | [21.585624985173805, 27.491691909754177] | 2915 / 40 | 0 / 0 |  |
| W | minADE@6 | all | day-equal mean | 34.551457148073204 | [29.619814763441564, 39.483099532704856] | 2915 / 40 | 0 / 0 |  |
| H^del | minADE@6 | all | day-equal mean | 13.005611511530484 | [11.503450870993854, 14.50777215206712] | 2915 / 40 | 0 / 0 |  |
| H^{del,all} | minADE@6 | all | day-equal mean | 15.077345652831045 | [13.514876937521901, 16.6398143681402] | 2915 / 40 | 0 / 0 |  |
| H^{comb} | minADE@6 | all | day-equal mean | 24.5530617677944 | [21.59855486557256, 27.50756867001624] | 2915 / 40 | 0 / 0 |  |

#### `T4_B5.csv`（`05d8db49bc98875c`，45 行）

| 项 | 指标 | 层 | 统计量 | 值 | 名义带 | 窗口 / 日 | NA 窗 / NA 日 | 注 |
|---|---|---|---|---|---|---|---|---|
| L_w | Top-1 ADE | L_w=0 | windows | 460 | — | 460 / 25 | 0 / 0 |  |
| L_w | Top-1 ADE | L_w=0 | vehicle-days | 25 | — | 460 / 25 | 0 / 0 |  |
| L_w: S0 loss | Top-1 ADE | L_w=0 | day-equal mean | 378.0350383332279 | — | 460 / 25 | 0 / 0 |  |
| L_w: H | Top-1 ADE | L_w=0 | day-equal mean | 0.0 | — | 460 / 25 | 0 / 0 |  |
| L_w: W | Top-1 ADE | L_w=0 | day-equal mean | 0.0 | — | 460 / 25 | 0 / 0 |  |
| L_w | Top-1 ADE | L_w 1-26 | windows | 837 | — | 837 / 40 | 0 / 0 |  |
| L_w | Top-1 ADE | L_w 1-26 | vehicle-days | 40 | — | 837 / 40 | 0 / 0 |  |
| L_w: S0 loss | Top-1 ADE | L_w 1-26 | day-equal mean | 325.5499341484968 | — | 837 / 40 | 0 / 0 |  |
| L_w: H | Top-1 ADE | L_w 1-26 | day-equal mean | 46.64447995627631 | — | 837 / 40 | 0 / 0 |  |
| L_w: W | Top-1 ADE | L_w 1-26 | day-equal mean | 73.78073777592951 | — | 837 / 40 | 0 / 0 |  |
| L_w | Top-1 ADE | L_w 27-52 | windows | 818 | — | 818 / 39 | 0 / 0 |  |
| L_w | Top-1 ADE | L_w 27-52 | vehicle-days | 39 | — | 818 / 39 | 0 / 0 |  |
| L_w: S0 loss | Top-1 ADE | L_w 27-52 | day-equal mean | 315.22501351844056 | — | 818 / 39 | 0 / 0 |  |
| L_w: H | Top-1 ADE | L_w 27-52 | day-equal mean | 64.39614811398256 | — | 818 / 39 | 0 / 0 |  |
| L_w: W | Top-1 ADE | L_w 27-52 | day-equal mean | 93.91674597997842 | — | 818 / 39 | 0 / 0 |  |
| L_w | Top-1 ADE | L_w>=53 | windows | 800 | — | 800 / 35 | 0 / 0 |  |
| L_w | Top-1 ADE | L_w>=53 | vehicle-days | 35 | — | 800 / 35 | 0 / 0 |  |
| L_w: S0 loss | Top-1 ADE | L_w>=53 | day-equal mean | 320.11119827942525 | — | 800 / 35 | 0 / 0 |  |
| L_w: H | Top-1 ADE | L_w>=53 | day-equal mean | 75.78818327032494 | — | 800 / 35 | 0 / 0 |  |
| L_w: W | Top-1 ADE | L_w>=53 | day-equal mean | 113.74135388606534 | — | 800 / 35 | 0 / 0 |  |
| ego v0 | Top-1 ADE | v0<0.5 | windows | 966 | — | 966 / 40 | 0 / 0 |  |
| ego v0 | Top-1 ADE | v0<0.5 | vehicle-days | 40 | — | 966 / 40 | 0 / 0 |  |
| ego v0: S0 loss | Top-1 ADE | v0<0.5 | day-equal mean | 92.24218498072727 | — | 966 / 40 | 0 / 0 |  |
| ego v0: H | Top-1 ADE | v0<0.5 | day-equal mean | 8.030085202214515 | — | 966 / 40 | 0 / 0 |  |
| ego v0: W | Top-1 ADE | v0<0.5 | day-equal mean | 17.35590267109354 | — | 966 / 40 | 0 / 0 |  |
| ego v0 | Top-1 ADE | 0.5<=v0<5 | windows | 698 | — | 698 / 40 | 0 / 0 |  |
| ego v0 | Top-1 ADE | 0.5<=v0<5 | vehicle-days | 40 | — | 698 / 40 | 0 / 0 |  |
| ego v0: S0 loss | Top-1 ADE | 0.5<=v0<5 | day-equal mean | 443.3716361212907 | — | 698 / 40 | 0 / 0 |  |
| ego v0: H | Top-1 ADE | 0.5<=v0<5 | day-equal mean | 88.70397264006262 | — | 698 / 40 | 0 / 0 |  |
| ego v0: W | Top-1 ADE | 0.5<=v0<5 | day-equal mean | 158.18829933984645 | — | 698 / 40 | 0 / 0 |  |
| ego v0 | Top-1 ADE | v0>=5 | windows | 1251 | — | 1251 / 40 | 0 / 0 |  |
| ego v0 | Top-1 ADE | v0>=5 | vehicle-days | 40 | — | 1251 / 40 | 0 / 0 |  |
| ego v0: S0 loss | Top-1 ADE | v0>=5 | day-equal mean | 439.3635782056981 | — | 1251 / 40 | 0 / 0 |  |
| ego v0: H | Top-1 ADE | v0>=5 | day-equal mean | 88.58241685892628 | — | 1251 / 40 | 0 / 0 |  |
| ego v0: W | Top-1 ADE | v0>=5 | day-equal mean | 101.99260808196382 | — | 1251 / 40 | 0 / 0 |  |
| 783 completion windows | Top-1 ADE | in 783 | windows | 783 | — | 783 / 40 | 0 / 0 |  |
| 783 completion windows | Top-1 ADE | in 783 | vehicle-days | 40 | — | 783 / 40 | 0 / 0 |  |
| 783 completion windows: S0 loss | Top-1 ADE | in 783 | day-equal mean | 13.203343528156472 | — | 783 / 40 | 0 / 0 |  |
| 783 completion windows: H | Top-1 ADE | in 783 | day-equal mean | 3.5113118658739824 | — | 783 / 40 | 0 / 0 |  |
| 783 completion windows: W | Top-1 ADE | in 783 | day-equal mean | 4.247824841529231 | — | 783 / 40 | 0 / 0 |  |
| 783 completion windows | Top-1 ADE | not in 783 | windows | 2132 | — | 2132 / 40 | 0 / 0 |  |
| 783 completion windows | Top-1 ADE | not in 783 | vehicle-days | 40 | — | 2132 / 40 | 0 / 0 |  |
| 783 completion windows: S0 loss | Top-1 ADE | not in 783 | day-equal mean | 442.14612180954754 | — | 2132 / 40 | 0 / 0 |  |
| 783 completion windows: H | Top-1 ADE | not in 783 | day-equal mean | 83.53260395969703 | — | 2132 / 40 | 0 / 0 |  |
| 783 completion windows: W | Top-1 ADE | not in 783 | day-equal mean | 116.04459776312763 | — | 2132 / 40 | 0 / 0 |  |

#### `T5_B9.csv`（`51982a29dd7bf9bb`，6 行）

| 项 | 指标 | 层 | 统计量 | 值 | 名义带 | 窗口 / 日 | NA 窗 / NA 日 | 注 |
|---|---|---|---|---|---|---|---|---|
| N_w <= K (L_w = 0) | Top-1 ADE | all | count | 460 | — | 2915 / 40 | 0 / 0 |  |
| N_w <= K (L_w = 0) | Top-1 ADE | all | share (window count ratio) | 0.15780445969125215 | — | 2915 / 40 | 0 / 0 |  |
| N_w <= K (L_w = 0) | Top-1 ADE | all | share (day-equal mean of 0/1 indicator) | 0.12796875000000002 | — | 2915 / 40 | 0 / 0 |  |
| N_w = 0 | Top-1 ADE | all | windows | 3 | — | 2915 / 40 | 0 / 0 |  |
| n_occ = 0 (H^{del,all} = 0) | Top-1 ADE | all | windows | 3 | — | 2915 / 40 | 0 / 0 |  |
| L_w >= 1 | Top-1 ADE | all | windows | 2455 | — | 2915 / 40 | 0 / 0 |  |
