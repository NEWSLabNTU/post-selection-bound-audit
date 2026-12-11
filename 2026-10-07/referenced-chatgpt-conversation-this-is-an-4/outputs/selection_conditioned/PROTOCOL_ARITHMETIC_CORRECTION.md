# Arithmetic correction only

The registered protocol's calibration model count omitted one factor of two. The registered training loops and nested domains are correct and unchanged:

- Deep: 2 new risk arms × 2 backbones × 5 folds × 3 seeds × 6 excluded-group pairs = 360 fits.
- Calibration: 2 new risk arms × 2 backbones × 5 folds × 3 seeds × 4 excluded groups = **240** fits, rather than the stated120.
- Outer: 2 new risk arms × 2 backbones × 5 folds × 3 seeds = 60 fits.
- Total: **660**, rather than540. Forty motion10 and120 B20 counts are unchanged.

The frozen `audit.py` therefore has an incorrect `calibration=120` count assertion. Its original bytes and experiment contract are preserved. `audit_repair.py` runs the identical complete audit with only that expected count corrected to240 and saves a repair record. No fit, checkpoint, threshold, sampling or result is altered. The postfit support audit similarly expects330 R1 training domains ×3 diagnostic arms =990 rows. This is an accounting correction, not an experimental protocol change.
