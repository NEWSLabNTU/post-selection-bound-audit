```text
# 0 inputs
sumx 544b6fcdca9b795c55a4774957fe2a7fb38463d6dcbfefe7ab44a3579a2f7a67 cl1329_keyan11/dense_t1_sum/DenseTNT-CL1330-T1-a01-sumx-r1/sumx.json
dense 1754e1062ab38d88ee5ecc8231d4048ce2d3c958fe20106612a0157b9df1fabe cl_mainline_operations_20261222/dense_board_ii_20261222/DENSE_WOMD_SCIENCE.json
wf 75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964 cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt
# 1 registered sensitivity view F0-36-weight6 beside the main view F0-29
joint W4 36: 11.671 [9.908, 13.426] A | 29: 12.100 [10.467, 13.758] | 36 minus 29 -0.429
joint W2 36: -3.402 [-4.975, -1.862] D | 29: -3.739 [-5.181, -2.301] | 36 minus 29 0.337
joint W1 36: 8.269 [6.783, 9.785] A | 29: 8.361 [6.966, 9.793] | 36 minus 29 -0.092
20261006 W4 36: 12.082 [9.996, 14.150]  | 29: 12.492 [10.563, 14.444] | 36 minus 29 -0.410
20261006 W2 36: -3.228 [-5.559, -0.863]  | 29: -3.645 [-5.812, -1.473] | 36 minus 29 0.417
20261006 W1 36: 8.854 [6.652, 11.148]  | 29: 8.847 [6.843, 10.943] | 36 minus 29 0.007
20261007 W4 36: 12.181 [9.846, 14.511]  | 29: 11.731 [9.865, 13.633] | 36 minus 29 0.450
20261007 W2 36: -5.109 [-7.369, -2.824]  | 29: -4.405 [-6.397, -2.388] | 36 minus 29 -0.704
20261007 W1 36: 7.072 [5.143, 9.079]  | 29: 7.326 [5.543, 9.185] | 36 minus 29 -0.254
20261008 W4 36: 10.750 [8.538, 12.930]  | 29: 12.078 [9.797, 14.327] | 36 minus 29 -1.328
20261008 W2 36: -1.867 [-3.820, 0.086]  | 29: -3.167 [-5.116, -1.210] | 36 minus 29 1.299
20261008 W1 36: 8.883 [7.213, 10.581]  | 29: 8.911 [7.281, 10.581] | 36 minus 29 -0.028
C_eval equal in both views (hex): True
joint direct corrections above S under F0-36: 10 of 10 | S 8.269 min direct 9.038 max direct 52.065
20261006 direct corrections above S under F0-36: 10 of 10 | S 8.854 min direct 9.734 max direct 69.224
20261007 direct corrections above S under F0-36: 10 of 10 | S 7.072 min direct 9.809 max direct 42.071
20261008 direct corrections above S under F0-36: 5 of 10 | S 8.883 min direct 7.571 max direct 44.901
F0-36 joint: S-CG -43.796 = (S-N2) -1.009 + (N2-CG) -42.787 | Sdonor/S 0.693 | S-Sdonor 2.541
  CG|F0      36: 52.065 [43.173, 61.789] | 29: 52.753 [43.806, 62.427]
  C|F0       36: 47.355 [38.423, 57.029] | 29: 48.944 [39.881, 58.702]
  M1         36: 12.548 [10.757, 14.339] | 29: 12.936 [11.262, 14.630]
  N6-1se     36: 11.154 [9.650, 12.668] | 29: 11.525 [9.990, 13.099]
  N5|F0      36: 10.339 [9.367, 11.311] | 29: 11.030 [9.978, 12.063]
  N1|F0      36: 9.278 [8.225, 10.341] | 29: 9.920 [8.886, 10.949]
  N2|F0      36: 9.278 [8.225, 10.341] | 29: 9.920 [8.886, 10.949]
  N3|F0      36: 9.119 [8.076, 10.168] | 29: 9.888 [8.854, 10.916]
  N4|F0      36: 9.038 [8.004, 10.074] | 29: 9.806 [8.772, 10.832]
  Sdonor|F0  36: 5.729 [4.783, 6.715] | 29: 5.735 [4.767, 6.738]
  M2         36: -8.813 [-10.436, -7.223] | 29: -6.654 [-8.188, -5.127]
Wayformer minus DenseTNT(F0-36), ends from the two 95% bands: W2 4.847 [2.691, 7.061] | W1 -6.237 [-8.540, -3.953]
# 2 base quality
20261006 E 544.955 | model minus CV mean -459.214 median -104.708 q25 -1146.129 q75 52.915 | implied CV error 1004.168873 | E/CV 0.5427
20261007 E 463.503 | model minus CV mean -540.666 median -120.425 q25 -1154.941 q75 51.377 | implied CV error 1004.168873 | E/CV 0.4616
20261008 E 499.895 | model minus CV mean -504.274 median -115.058 q25 -1141.088 q75 43.222 | implied CV error 1004.168873 | E/CV 0.4978
Wayformer: mean E 270.184785 | mean (model minus CV) -733.988472 | implied CV error 1004.173257 | E/CV 0.2691
six-mode hindsight (E minus minADE6): DenseTNT 220.526 = 0.4386 of E, 6.02 times H | Wayformer 156.047 = 0.5776 of E | minADE6 DenseTNT 282.258 Wayformer 114.138
# 3 how concentrated the hindsight swap headroom is, and deletion against swap
20261006 H mean 35.892 median 1.151 q75 16.812 | top 293 windows hold 0.5820 [0.5561, 0.6080] | Hdel 29.745 = 0.8287 of H | Hcomb 36.064 | Hdelall 53.297
20261007 H mean 34.770 median 1.969 q75 16.549 | top 293 windows hold 0.5584 [0.5318, 0.5839] | Hdel 28.111 = 0.8085 of H | Hcomb 34.825 | Hdelall 54.575
20261008 H mean 39.320 median 2.276 q75 21.721 | top 293 windows hold 0.5451 [0.5209, 0.5689] | Hdel 31.548 = 0.8024 of H | Hcomb 39.374 | Hdelall 57.838
# 4 raw gain of the chosen swap split into: order only (J0-JO), delete only (J0-JD), add after delete (JD-JR)
hindsight 20261006 selected 3245 | total 35.892 | order -0.008 | delete 25.517 (0.711) | add 10.375 (0.289) | check JO-JR-(JD-JR)+(JD-JO) 0.0e+00
hindsight 20261007 selected 3244 | total 34.770 | order 0.006 | delete 23.844 (0.686) | add 10.925 (0.314) | check JO-JR-(JD-JR)+(JD-JO) 0.0e+00
hindsight 20261008 selected 3246 | total 39.320 | order -0.001 | delete 28.460 (0.724) | add 10.859 (0.276) | check JO-JR-(JD-JR)+(JD-JO) -7.1e-15
S 20261006 selected 3090 | total 8.593 | order -0.008 | delete 6.078 (0.707) | add 2.515 (0.293) | check JO-JR-(JD-JR)+(JD-JO) -8.9e-16
S 20261007 selected 3072 | total 7.291 | order 0.010 | delete 4.451 (0.611) | add 2.840 (0.389) | check JO-JR-(JD-JR)+(JD-JO) 0.0e+00
S 20261008 selected 3108 | total 8.443 | order 0.038 | delete 6.086 (0.721) | add 2.357 (0.279) | check JO-JR-(JD-JR)+(JD-JO) 8.9e-16
# 5 history-only selectors and controls, mean gain against the native prediction, all 5858 windows
R_swap           -1.132 -0.934 -0.750 | mean -0.939 | acted 3247 3247 3247
H_cv_zero        -1.171 0.484 -0.475 | mean -0.387 | acted 1997 1997 1997
H_cv             -0.060 0.453 -0.436 | mean -0.014 | acted 37 2133 298
G_direct         -0.117 -0.572 0.249 | mean -0.147 | acted 51 158 246
G_direct_forced  -3.643 -2.235 -2.617 | mean -2.832 | acted 3247 3247 3247
P_del            -0.034 -0.028 -0.033 | mean -0.032 | acted 65 107 378
G_rank           0.091 0.406 0.694 | mean 0.397 | acted 641 1218 1584
S raw (K7 J0-JR) 8.593 7.291 8.443 | mean 8.109
K2 boundary             -1.870 (n=2677) -0.239 (n=2677) -1.759 (n=2677)
K2 order_mean           -0.021 (n=5858) 0.017 (n=5858) -0.005 (n=5858)
K2 order_absolute_mean  0.022 (n=5858) 0.046 (n=5858) 0.086 (n=5858)
K2 order_max            0.004 (n=5858) 0.107 (n=5858) 0.108 (n=5858)
# 6 projection-sign site S6: {"status": "failed"}
gates [{"high": -423.6985803991402, "low": -496.888679816933, "passed": true, "point": -459.2140431486036, "seed": "20261006"}, {"high": -512.0034847539997, "low": -569.2636878498917, "passed": true, "point": -540.6663537431817, "seed": "20261007"}, {"high": -471.44614561735324, "low": -537.7275547825335, "passed": true, "point": -504.2743180648257, "seed": "20261008"}] delta_mm 5.027839675873124
```
