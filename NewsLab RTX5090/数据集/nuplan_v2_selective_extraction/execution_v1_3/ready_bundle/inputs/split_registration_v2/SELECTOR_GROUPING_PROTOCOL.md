# Selector grouping protocol locked by split_registration_v2

- Final method follows Q2's evaluation-set internal cross-fitting, strengthened to group by vehicle-day.
- Every recording and window from one vehicle-day must remain in the same fold.
- development_v2_full supplies all recordings for development-side selector cross-fitting.
- development_v2_matched is a preselected one-recording-per-day subset used only to compute matched variance/power from those full-cross-fit out-of-fold predictions.
- The final confirmation selector is cross-fitted internally on the 243 confirmation vehicle-days after stage 7b is frozen.
- Strategy-outcome power estimates from 40 development days are approximate and potentially conservative; they cannot alone trigger claim downgrade or repartition. Oracle outcomes are not selector-dependent.
