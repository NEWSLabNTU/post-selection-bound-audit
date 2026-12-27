"""Version 3 of rehearse_cl1055.py, the altered log of n09 only.  Reason (rehearsal 02): two starts were added without their readings, so r4 rightly named three faults
where the case is to have one.  The altered log now has two more failed starts WITH their readings; the number of starts is the one thing wrong.  The check is unchanged."""
from pathlib import Path
f = Path(__file__).resolve().parents[1] / 'code/cl1055_rehearsal/rehearse_cl1055.py'
t = f.read_bytes().decode()
for old, new in [("bent(lambda w: w['first'].extend([w['first'][0]] * 2))", "bent(more)"),
                 ("    other = v['tries'][0]['console']", "\n    def more(w):\n        w['first'].extend([w['first'][0]] * 2)\n        w['step'].extend([e for e in w['step'] if e['kind'] in ('launched', 'failed') and e['attempt'] == 1] * 2)\n    other = v['tries'][0]['console']")]:
    assert t.count(old) == 1, old
    t = t.replace(old, new)
f.write_bytes(t.encode())
