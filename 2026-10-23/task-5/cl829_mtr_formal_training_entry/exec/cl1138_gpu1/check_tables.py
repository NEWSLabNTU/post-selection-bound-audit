"""CL1138 G-4: one ledger of one seed is computed on one host only.   usage: python -I -B check_tables.py TABLE_133_139.txt TABLE_241.txt CLAIMS.txt [EXTRA_ROW_FOR_241]
Rows are "order SS" (formal order ledger and its twin) and "zero SS LO HI" (arms V and R). Checks: every row is in one table, once; together the tables hold
every ledger of the three seeds once (3 order rows, 24 zero segments that cover 0 to 5858 of each seed); no row of the 241 table was claimed on 133 or 139.
CLAIMS.txt: output of "claim_row.py show" on 139, or a file with the line NO_CLAIM_TABLE_YET. EXTRA_ROW_FOR_241 is the must-fail case. Exit 0 pass, 3 fail."""
import sys
from pathlib import Path

tables = {h: [x for x in Path(p).read_text().splitlines() if x.strip()] for h, p in (("133_139", sys.argv[1]), ("241", sys.argv[2]))}
tables["241"] += sys.argv[4:5]
why = []
for h, rows in tables.items():
    why += ["twice in table %s: %s" % (h, r) for r in sorted(set(rows)) if rows.count(r) > 1]
why += ["listed on two hosts: %s" % r for r in sorted(set(tables["133_139"]) & set(tables["241"]))]
rows = sorted(set(tables["133_139"]) | set(tables["241"]))
for s in ("06", "07", "08"):
    why += [] if rows.count("order " + s) == 1 else ["order row of seed %s is missing" % s]
    seg = sorted((int(r.split()[2]), int(r.split()[3])) for r in rows if r.startswith("zero %s " % s))
    good = len(seg) == 8 and seg[0][0] == 0 and seg[-1][1] == 5858 and all(a[1] == b[0] for a, b in zip(seg, seg[1:]))
    why += [] if good else ["zero segments of seed %s do not cover 0 to 5858 once: %s" % (s, seg)]
claims = Path(sys.argv[3]).read_text()
why += ["already claimed elsewhere: %s" % r for r in tables["241"] if r in claims]
print("TABLES", "PASS" if not why else "FAIL", {h: len(r) for h, r in tables.items()}, why)
sys.exit(3 if why else 0)
