import sys
from pathlib import Path
R = Path(sys.argv[1]) / 'rehearsal'
for old, new, pairs in [
  ('dress42', 'dress49', [("('acted', 'decision', 'endpoint', 'product',", "('acted', 'decision', 'endpoint', 'gain', 'pick', 'product',")]),
  ('decision_try43', 'decision_try49', [("(['F_statistics'], ['F_decision']))\n", "(['F_statistics'], ['F_decision', 'F_gain', 'F_pick']))\n")])]:
    t = (R / (old + '.py')).read_bytes().decode('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    t = t.replace(old, new)
    i = t.index('"""') + 3
    t = t[:i] + 'Supersedes %s.py (kept): F_gain and F_pick (2026-12-25) are in its list of names. ' % old + t[i:]
    with open(R / (new + '.py'), 'xb') as f:
        f.write(t.encode('utf-8'))
    print(new)
