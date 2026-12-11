# CL1001 plan part B — addendum 08: real F3 and real scoring of seed 20261008 (recorded before the 08 F3 prelaunch check)

Basis: owner signature of the 08 r2 F3 and scoring sections (records/OWNER_SIGNATURE_P5_S07_R3_S08_R2_20261207.txt). Seed 07's scoring transaction reconciled first (records/RECONCILE_REAL_SCORE_S07_OUTPUT_01.txt, entry 74, PC log 78d2fad3…), so the 08 transactions start from that log.

Rows R08-F3-0…4 and R08-S-0…4 are rows R07-F3-0…4 (addendum 06) and R07-S-0…4 (addendum 07) with the seed changed, using the same tools:
- F3: `exec/gen_real_f3.py` ef29b3e0… 20261008 → `records/real_f3_s08_01/` (prelaunch 5993c00e…, stage_launch f26ccbf9…, collect b28c576e…); run root /home/thsxw/cl812_s08_rehearsal_01/real_f3_08_01; reconcile `exec/reconcile_real_f3.py` 48be03d1….
- Scoring: `exec/gen_real_score.py` 5fafb72a… 20261008 only after the 08 F3 receipt passed and its log reconciled; run root /home/thsxw/cl812_s08_rehearsal_01/real_score_08_01; bwrap view maps the 08 disposition copies to continuation_20261206_02; reconcile `exec/reconcile_real_score.py` 3328497b….
- Same pass conditions and stops; a failed or uncomputable F3, an ambiguous exit or a log conflict stops and goes to the owner.
- The 08 formal receipt digest from the scoring run is the seed-08 input of the real Delta_WF lock config.
