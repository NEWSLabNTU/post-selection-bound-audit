"""Write build_blindfit_mtr_r2.py from build_blindfit_mtr.py: the CR check covers changed and added files only."""
from pathlib import Path
d = Path(__file__).resolve().parent
t = (d / 'build_blindfit_mtr.py').read_text(encoding='utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, a
    t = t.replace(a, b)
sub("        if b'\\r' in b:\n", "        if b'\\r' in b and old.get(n) != b:\n")
sub('"""Derive the MTR blind-fit entry', '"""Supersedes build_blindfit_mtr.py (records/NOTE_build_r1.txt).  Derive the MTR blind-fit entry')
out = d / 'build_blindfit_mtr_r2.py'
assert not out.exists()
out.write_bytes(t.encode('utf-8'))
