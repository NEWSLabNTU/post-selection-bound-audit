"""Shared table: N2 0.01 m of seed 08, then the curves 07, 06, 08 at 0.3, 1.0, 3.0 m; segments in the order 139 already had."""
SEGS = [l.split()[0] for l in open("../reg_s35/tables/ALLOT_139_curves_r2.txt") if l.strip()]
assert len(SEGS) == 8 and SEGS == [l.strip() for l in open("../reg_s35/tables/ALLOT_139_s08_reg_n2_0p01m.txt") if l.strip()]
rows = ["08 reg_n2_0p01m " + g for g in SEGS] + ["%s %s %s" % (s, a, g) for s in ("07", "06", "08") for a in ("amp1_0p3m", "amp2_1p0m", "amp3_3p0m") for g in SEGS]
assert len(rows) == len(set(rows)) == 80
open("SHARE_TABLE.txt", "x", newline="\n").write("\n".join(rows) + "\n")
