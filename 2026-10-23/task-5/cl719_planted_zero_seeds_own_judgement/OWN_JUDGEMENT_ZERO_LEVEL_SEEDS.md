# Own judgement before the consultation on the "real run against the zero level" reading (written before the packet is sent; not shown to the answerers or to the pre-send reviewer)

Written 2026-11-28, 15:53 (UTC+08:00), reviewing session that wrote GATE_CL709_CODEX_REPLY.md.

Paper sentence served: "On the real gains the registered pipeline realised what it realises when the link between features and gains is cut" (or its opposite), read beside the planted-signal levels.

1. What is compared. Primary: three-system mean U of G_direct on the real table against the same quantity over K zero-level arrangements (whole rows and columns permuted within window, no plant). Secondary: P_del the same way; and G_direct's within-window rank correlation of scores with gains, which does not pass through the threshold and abstention. Reported as the rank of the real value among the K values (upper tail, with the lower-tail rank also printed), and the difference to the zero-level mean in mm and in Delta units. No V at this level (nothing is planted).
2. Real side. The identity arrangement is run inside the same batch, same code, folds and fit settings, as one more arrangement. Reason: exchangeability with the zero-level runs needs the same code path; the stored first-round number came from another build and a shared machine. Its agreement with the stored -1.577 mm is a reproduction check and is reported. This is a further run on the real labels and needs its reason in the addendum.
3. Number of arrangements. K = 19 for G_direct and for P_del: the smallest K for which the upper-tail rank proportion can reach 1/(K+1) = 0.05. Cost at the synthetic-run speed: 19 x 4,097 s = 21.6 h and 19 x 1,608 s = 8.5 h; at the slowdown seen in the real run, about 60 h and 24 h. If the first set's measured time puts the total beyond two days of one stream and the sets cannot run side by side, K = 9 with the floor 0.10 stated and no wording of significance. K is chosen from timing, never from a U.
4. What varies. The permutation draw. Folds and fit settings held as in the real run; if the fit is not repeatable, that variation enters both sides alike and is reported from two repeats of one arrangement.
5. Planted levels keep the earlier plan (second draw at 0 and 4 Delta); no further draws there.

Outcome regions and sentences: (a) real value inside the central 90% of the zero-level values: "indistinguishable from the pipeline run on gains whose link to the features was cut"; (b) above the 95th percentile: "a link exists and the pipeline used it, below Delta"; (c) below the 5th: "the pipeline did worse on the real link than on none", to be examined (day-level shift) before any sentence.

Probabilities: (a) 0.65, (b) 0.15, (c) 0.20. Both answerers recommend K of 19 or more: 0.40. At least one answerer says the stored first-round number may be used without a run in the same batch: 0.50. At least one answerer objects that a rank among permuted arrangements is not a valid null for this pipeline (for example because windows overlap): 0.45.

Weakest step in my own view: item 2 costs a second real-label run, and item 3 has no information on the spread of the zero-level values; if that spread is of the order of Delta, K matters little and the sentence in (a) says little.
