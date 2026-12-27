"""CL1017-35: allotments of the two hosts and the pull table. usage: python make_tables_r1.py OUT_DIR (files created exclusively)"""
import sys
from pathlib import Path
O = Path(sys.argv[1])
LOW = ["seg_0000_0750", "seg_0750_1500", "seg_1500_2250", "seg_2250_3000"]                     # windows 0-3000
HIGH = ["seg_5250_5858", "seg_4500_5250", "seg_3750_4500", "seg_3000_3750"]                    # windows 3000-5858, 133's order
AMPS = ("amp1_0p3m", "amp2_1p0m", "amp3_3p0m")
def put(name, rows):
    with open(O / name, "xb") as f: f.write("".join(r + "\n" for r in rows).encode())
    print(name, len(rows))
for s in ("06", "07", "08"):
    put("ALLOT_139_s%s_reg_0p1m.txt" % s, LOW); put("ALLOT_133_s%s_reg_0p1m.txt" % s, HIGH)
    put("ALLOT_139_s%s_reg_n2_0p01m.txt" % s, LOW + HIGH if s == "08" else LOW)
    put("ALLOT_133_s%s_reg_n2_0p01m.txt" % s, [] if s == "08" else HIGH)
put("ALLOT_139_curves_r2.txt", LOW + HIGH); put("ALLOT_133_curves_r2.txt", [])
rows = []
for s, a in (("06", "reg_0p1m"), ("08", "reg_0p1m"), ("07", "reg_0p1m"), ("07", "reg_n2_0p01m"), ("06", "reg_n2_0p01m"), ("08", "reg_n2_0p01m")):
    rows += [(s, a, g, "noise_reg") for g in (LOW + HIGH if (s, a) == ("08", "reg_n2_0p01m") else LOW)]
for s in ("07", "06", "08"):
    rows += [(s, a, g, "noise_curves") for a in AMPS for g in HIGH]
put("PULL_139.txt", ["thsxw_mtr_womd%s_139_curves_20261212/%s/%s s%s_%s_20261212/%s/%s" % (s, a, g, s, k, a, g) for s, a, g, k in rows])
