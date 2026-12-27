```text
# 0 inputs
dense 1754e1062ab38d88ee5ecc8231d4048ce2d3c958fe20106612a0157b9df1fabe cl_mainline_operations_20261222/dense_board_ii_20261222/DENSE_WOMD_SCIENCE.json
ab 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6 cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json
wf 75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964 cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt
sup 78b4d9aa3ead0f26318004b6dd3fcd74462ce12932d9b00190f928410c0c7edc cl_mainline_meeting_20261223/SUPPLEMENT.txt
# 1 difference between models. Lower end = lower minus upper, upper end = upper minus lower of the two 95% bands (both cover with probability >= 90%)
W2 Wayformer-DenseTNT 5.184 [3.130, 7.267]
W2 AutoBot-DenseTNT 4.947 [1.728, 8.251]
W2 Wayformer-AutoBot 0.236 [-2.241, 2.659]
W4 Wayformer-DenseTNT -11.513 [-13.554, -9.505]
W4 AutoBot-DenseTNT 3.306 [-0.751, 7.321]
W4 Wayformer-AutoBot -14.819 [-17.584, -12.045]
W1 Wayformer-DenseTNT -6.329 [-8.548, -4.136]
W1 AutoBot-DenseTNT 8.253 [4.592, 11.922]
W1 Wayformer-AutoBot -14.582 [-17.643, -11.555]
# 2 headroom H against realised gain W1
20261006 H WF 42.459 DT 35.892 | W1 WF 1.560 [0.796, 2.316] DT 8.847 [6.843, 10.943] | E DT 544.955
20261007 H WF 43.003 DT 34.770 | W1 WF 1.675 [0.878, 2.480] DT 7.326 [5.543, 9.185] | E DT 463.503
20261008 H WF 47.055 DT 39.320 | W1 WF 2.863 [1.304, 4.479] DT 8.911 [7.281, 10.581] | E DT 499.895
mean H  WF 44.172 DT 36.660 | E  WF 270.185 DT 502.784 | H/E  WF 0.1635 DT 0.0729
W1      WF 2.033 DT 8.361 | W1/E  WF 0.00752 DT 0.01663 | W1/H  WF 0.0460 DT 0.2281 | W1 ratio WF/DT 0.243
S minus Sdonor  WF 1.499 AB 6.672 DT 2.626 | over E  WF 0.00555 DT 0.00522 | Sdonor/S  WF 0.262 AB 0.598 DT 0.686
# 3 share of headroom left after the error is replaced, mean of three seed ratios
swap donor WF 0.732 AB 0.791 DT 0.788 [0.762, 0.817]
swap sign WF 0.635 AB 0.693 DT 0.722 [0.676, 0.774]
swap rot WF 0.154 AB 0.138 DT 0.178 [0.166, 0.191]
native donor WF 0.692 AB 0.793 DT 0.759 [0.745, 0.773]
native sign WF 0.627 AB 0.774 DT 0.718 [0.692, 0.744]
native rot WF 0.057 AB 0.064 DT 0.108 [0.099, 0.118]
# 4 where S minus the best direct correction and S minus N6 come from (points)
WF S-CG 0.983 = (S-N2) 1.140 + (N2-CG) -0.157 | S-N6 1.445 = (S-N2) 1.140 + (N2-N6) 0.305
AB S-CG 2.309 = (S-N2) 6.925 + (N2-CG) -4.615 | S-N6 1.209 = (S-N2) 6.925 + (N2-N6) -5.716
DT S-CG -44.392 = (S-N2) -1.559 + (N2-CG) -42.833 | S-N6 -3.739 = (S-N2) -1.559 + (N2-N6) -2.180
DT seeds S-N2 -1.988 -3.236 0.548 | kappa 0.1227 0.0819 0.0841 | W2 -3.645 [-5.812, -1.473] -4.405 [-6.397, -2.388] -3.167 [-5.116, -1.210]
# 5 DenseTNT, gain on the target seed of the winner carried from the source seed
20261006>20261007 out 5.887 in 1.085 pair 0.074 | whole 6.251
20261006>20261008 out 6.422 in 0.955 pair 0.110 | whole 6.748
20261007>20261006 out 6.579 in 0.633 pair -0.144 | whole 6.244
20261007>20261008 out 6.637 in 0.243 pair 0.715 | whole 7.009
20261008>20261006 out 6.536 in 0.862 pair -0.300 | whole 6.294
20261008>20261007 out 3.455 in 1.336 pair 0.169 | whole 4.244
mean out 5.919 in 0.852 pair 0.104 | whole 6.132 | not exported (menu mean and single-entrant column) -0.744
# 6 native error minus constant velocity, Wayformer -733.98 -732.35 -735.64 | implied constant-velocity error 1004.2 1002.5 1005.8
# 7 W4 over W1  WF 0.289 AB 0.927 DT 1.447
# 8 empty menus WF [2611, 2611, 2611] windows [5858, 5858, 5858] | DenseTNT [2611, 2611, 2611, 7833]
```
