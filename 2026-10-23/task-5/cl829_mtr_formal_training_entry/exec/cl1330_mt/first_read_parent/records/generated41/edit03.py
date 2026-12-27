from pathlib import Path
p = Path(__file__).resolve().parents[2] / 'rehearsal/generated41.py'
t = p.read_text('utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
sub("Usage: generated41.py prepare|seal <root> <n> shared|<seed> [<part>] <of>      code/ must be on PYTHONPATH (store41, fit29)",
    "Usage: generated41.py prepare <root> <n> shared|<seed> [<part> <of>]   or   seal <root> <n> shared|<seed> <of>\ncode/ must be on PYTHONPATH (store41, fit29).")
p.write_text(t, 'utf-8', newline='\n')
