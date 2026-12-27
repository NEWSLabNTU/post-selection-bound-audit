# Reviewer's check of the WOMD pooled-band table (own script; summaries only, no per-window file opened)
table sha256 3ecc488f7c542f30e70d2f1a54da1ff8df4d7a3c8983809be17504c47dfe0942
AutoBot: table vs fetched summary, largest difference after rounding to 3 decimals 1.0e-03 mm; pooled point vs equal-weight mean of the three seeds 0.0e+00 mm; three segments vs total 0.0e+00 mm
AutoBot: status pooled; ordered window lists same True; draw-matrix digests same True; windows 5858, with at least 32 candidates 2046; stored keys reproduced per seed [14, 14, 14]; largest band difference 0.0e+00 and 0.0e+00 mm
Wayformer: table vs fetched summary, largest difference after rounding to 3 decimals 1.0e-03 mm; pooled point vs equal-weight mean of the three seeds 0.0e+00 mm; three segments vs total 3.6e-15 mm
Wayformer: status pooled; ordered window lists same True; draw-matrix digests same True; windows 5858, with at least 32 candidates 1121; stored keys reproduced per seed [14, 14, 14]; largest band difference 0.0e+00 and 0.0e+00 mm
AutoBot raw U1 − Del: pooled band width 0.913; mean of the three seeds' band ends would give width 1.544; seed points range -1.303 to -0.864, standard deviation across the three seeds 0.219, divided by root 3 0.127
AutoBot raw U32 − U1: pooled band width 5.171; mean of the three seeds' band ends would give width 5.895; seed points range 31.015 to 35.335, standard deviation across the three seeds 2.202, divided by root 3 1.271
AutoBot raw Uall − U32: pooled band width 2.639; mean of the three seeds' band ends would give width 3.145; seed points range 9.229 to 10.306, standard deviation across the three seeds 0.549, divided by root 3 0.317
AutoBot raw Uall − Del: pooled band width 7.234; mean of the three seeds' band ends would give width 8.509; seed points range 39.159 to 44.778, standard deviation across the three seeds 2.830, divided by root 3 1.634
Wayformer raw U1 − Del: pooled band width 0.765; mean of the three seeds' band ends would give width 1.190; seed points range -0.586 to -0.037, standard deviation across the three seeds 0.313, divided by root 3 0.181
Wayformer raw U32 − U1: pooled band width 4.071; mean of the three seeds' band ends would give width 5.872; seed points range 18.958 to 25.351, standard deviation across the three seeds 3.197, divided by root 3 1.846
Wayformer raw Uall − U32: pooled band width 2.207; mean of the three seeds' band ends would give width 2.994; seed points range 6.304 to 9.151, standard deviation across the three seeds 1.592, divided by root 3 0.919
Wayformer raw Uall − Del: pooled band width 5.683; mean of the three seeds' band ends would give width 8.429; seed points range 24.676 to 34.450, standard deviation across the three seeds 4.926, divided by root 3 2.844
AutoBot raw, shares of Uall − Del: U1 − Del -0.026, U32 − U1 0.793, Uall − U32 0.233
Wayformer raw, shares of Uall − Del: U1 − Del -0.008, U32 − U1 0.757, Uall − U32 0.251
DenseTNT owner-only copy sha256 8d680e308e5186e33b740b30a35eb2b2e81e625526e3d66a1d156349e74fd488: rows parsed 8; pooled point equals the mean of the three seed points to table rounding: True; three segments add up to the total to table rounding: True; each pooled point lies inside its band: True; support windows [1121]; no value copied here
rounding in the table: points to nearest (64 of 64); band ends outward (lower ends down, upper ends up), cells that break this: 0
pattern test, both variants: (i) U1 − Del point and both band ends are within one tenth of Uall − Del in size; (ii) U32 − U1 is larger than Uall − U32 and both bands are above zero; (iii) U32 − U1 is more than half of Uall − Del. AutoBot all true: True; Wayformer all true: True; DenseTNT all true: True
