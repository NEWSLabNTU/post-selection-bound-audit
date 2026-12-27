# project_now_r2.py = project_now_r1.py with a third start for 133 (DenseTNT ledger ends 12-13 12:00, inferred from the disk) reported in its own rows.
from pathlib import Path
G = Path(__file__).resolve().parent; t = (G / "project_now_r1.py").read_text(encoding="utf-8")
def sub(a, b):
    global t; assert t.count(a) == 1, a; t = t.replace(a, b)
sub('usage: project_now_r1.py OUT"""', 'usage: project_now_r2.py OUT. r2: adds the case that the DenseTNT ledger ends 12-13 12:00."""')
sub('for both in (True, False):\n    lo = []; \n    for c, d in (("12-14 02:08", "12-13 22:06"), ("12-14 02:08", "12-14 06:22"), ("12-14 03:27", "12-13 22:06"), ("12-14 03:27", "12-14 06:22")):\n',
    'EARLY, LATE = [("12-14 02:08", "12-13 12:00"), ("12-14 03:27", "12-13 12:00")], [(c, d) for c in ("12-14 02:08", "12-14 03:27") for d in ("12-13 22:06", "12-14 06:22")]\n'
    'for both, tag, cs in ((True, "late", LATE), (True, "early", EARLY), (False, "late", LATE), (False, "early", EARLY)):\n    lo = []\n    for c, d in cs:\n')
sub('say("RANGE %s registered noise', 'say("RANGE %s dense_%s registered noise'); sub('% ("both" if both else "139only", hm(min(x[0]', '% ("both" if both else "139only", tag, hm(min(x[0]')
(G / "project_now_r2.py").open("x", encoding="utf-8", newline="\n").write(t); print("WROTE project_now_r2.py")
