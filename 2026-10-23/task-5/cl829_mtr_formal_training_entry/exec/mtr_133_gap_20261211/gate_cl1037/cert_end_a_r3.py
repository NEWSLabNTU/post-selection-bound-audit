# r3 (r2 plus the span since the T check ended at 16:43) of tmux_audit_20261213/cert_end_a_r1.py (kept): all points come from the snapshots saved by the server-side recorder (one fetched file),
# and the end is given for several trailing spans. Extrapolation, not a measurement. usage: cert_end_a_r2.py FETCH_139
import json, sys
from datetime import datetime, timezone, timedelta
from pathlib import Path
R = Path(__file__).resolve().parent.parent / "records"; TZ = timezone(timedelta(hours=8)); TOTAL = 3150786
rows = lambda n: [json.loads(l) for l in (R / n).read_text(encoding="utf-8").splitlines() if l.startswith('{"cum_actions"')]
b = rows("ssh133_75_parts.txt")[-1]; assert b["ordinal"] == 3645
p = rows(sys.argv[1]); assert all(x["t_end"] < y["t_end"] for x, y in zip(p, p[1:]))
need = TOTAL - b["cum_actions"]; e = p[-1]; left = need - e["cum_actions"]; f = lambda t: datetime.fromtimestamp(t, TZ).strftime("%m-%d %H:%M")
print("B ended at window", b["ordinal"], "actions", b["cum_actions"], "; A must do", need)
print("A at", f(e["t_end"]), "window", e["ordinal"], "actions", e["cum_actions"], "left", left, "both parts", round(100 * (e["cum_actions"] + b["cum_actions"]) / TOTAL, 1), "%")
t0 = rows("ssh139_54_tfull.txt")[-1]; old = rows("ssh139_69_cert.txt")[-1]; old2 = rows("ssh139_71_now.txt")[-1]
for name, q in [("ssh139_54", t0), ("ssh139_69", old), ("ssh139_71", old2)] + [("back %d snapshots" % k, p[-1 - k]) for k in (18, 12, 8, 4, 2)]:
    r = (e["cum_actions"] - q["cum_actions"]) / (e["t_end"] - q["t_end"])
    print("SPAN from", f(q["t_end"]), name, "rate %.2f" % r, "end", f(e["t_end"] + left / r), "hours left %.1f" % (left / r / 3600))
