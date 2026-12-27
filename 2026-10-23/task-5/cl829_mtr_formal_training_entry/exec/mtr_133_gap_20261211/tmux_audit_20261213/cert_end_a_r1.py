# End of the seed-08 certificate on 139 from saved records. Part A covers windows 0 to 3644 alone (B ended at its floor 3645), so the
# remaining actions are divided by A's own speed. An extrapolation, not a measurement.
import json, re, sys
from datetime import datetime, timezone, timedelta
from pathlib import Path
R = Path(__file__).resolve().parent.parent / "records"; TZ = timezone(timedelta(hours=8)); TOTAL = 3150786
def last(name, want=None):
    rows = [json.loads(l) for l in (R / name).read_text(encoding="utf-8").splitlines() if l.startswith('{"cum_actions"')]
    return rows[-1]
b = last("ssh133_75_parts.txt"); assert b["ordinal"] == 3645
need = TOTAL - b["cum_actions"]; pts = [(n, last(n)) for n in sys.argv[1:]]
print("B ended at window", b["ordinal"], "with", b["cum_actions"], "actions; A must do", need)
e = pts[-1][1]; left = need - e["cum_actions"]; f = lambda t: datetime.fromtimestamp(t, TZ).strftime("%m-%d %H:%M")
print("A at", f(e["t_end"]), "window", e["ordinal"], "actions", e["cum_actions"], "left", left, "all", round(100 * (e["cum_actions"] + b["cum_actions"]) / TOTAL, 1), "%")
for n, p in pts[:-1]:
    r = (e["cum_actions"] - p["cum_actions"]) / (e["t_end"] - p["t_end"])
    print("from", f(p["t_end"]), n, "rate", round(r, 2), "end", f(e["t_end"] + left / r), "hours left", round(left / r / 3600, 1))
