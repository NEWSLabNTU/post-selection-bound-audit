"""r2 = r1 plus: the end if R and V of the three seeds are appended after the 80 rows on both cards, per case (one line each)."""
import sys
from pathlib import Path
d = Path(__file__).resolve().parent; s = (d / "m0_table_r1.py").read_text(encoding="utf-8")
a = 'for a in ("reg_0p1m", "reg_n2_0p01m"): pass\n'; assert s.count(a) == 1; s = s.replace(a, "")
b = 'for s, a, n in (("08", "reg_n2_0p01m", 8),):'; assert s.count(b) == 1
new = ('for case in s139:\n    f = COUNT[case, "10:02"][1]; e0, e1 = min(COUNT[case, c][2] for c in ce), max(COUNT[case, c][2] for c in ce); h = 3 * (hV + hR) / (1 + f)\n'
       '    say("APPENDED 139 %s: R and V of three seeds on both cards %.1f h, end %s to %s" % (case, h, hm(e0 + h * 3600), hm(e1 + h * 3600)))\n')
s = s.replace(b, new + b); s = s.replace("usage: python -B m0_table_r1.py", "r2: see make_m0_table_r2.py.  usage: python -B m0_table_r2.py")
with open(d / "m0_table_r2.py", "x", encoding="utf-8", newline="\n") as f: f.write(s)
