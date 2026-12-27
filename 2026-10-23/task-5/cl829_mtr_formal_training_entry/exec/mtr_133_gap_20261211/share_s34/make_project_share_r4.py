"""project_share_r4.py from r3: an own segment of 133 that has started and is not computed yet is counted before the first shared row (r3 left it out)."""
import sys; from pathlib import Path
D = Path(__file__).resolve().parent; t = (D / "project_share_r3.py").read_text(encoding="utf-8")
def sub(a, b):
    global t; assert t.count(a) == 1, a; t = t.replace(a, b)
sub('now = max(e[0] for e in ev); res = {}', 'now = max(e[0] for e in ev); res = {}\nopen_own = [(t, k) for k, t in starts.items() if k not in {x[2] for x in done} and k not in mine]; assert len(open_own) <= 1\nif open_own: say("OWN_RUNNING on 133: %s %s %s since %s" % (*open_own[0][1], hm(open_own[0][0])))')
sub('            own139 = t["139"]\n', '            own139 = t["139"]\n            for st, (s, a, g) in open_own: t["133"] = max(now, st + R[g][key(a)] / sp[("own", key(a))] + over)\n')
sub('project_share_r3.py REC133', 'project_share_r4.py REC133')
(D / "project_share_r4.py").open("x", encoding="utf-8", newline="\n").write(t)
