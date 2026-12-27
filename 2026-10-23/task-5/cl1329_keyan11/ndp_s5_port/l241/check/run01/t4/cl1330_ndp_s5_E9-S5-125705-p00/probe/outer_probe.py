"""NDPNet S5 p00 probe launcher (research 11, 2026-12-22). Outside the package; used only under the p00 root.
  python -I -B probe/outer_probe.py <root> <grant5 sha256> <package sha256> <lane>
Executes the unchanged bytes of <root>/code/outer5.py (digest checked first) as __main__ with the same argv and
replaces exactly one thing: in its single Popen call the child script <root>/code/entry5.py becomes
<root>/probe/child5.py.  Interpreter, flags, environment, working directory, child output file, the exclusive exit
record and what it records are the package's own code."""
import hashlib, subprocess, sys
from pathlib import Path

OUTER_SHA = 'dd62131bc501657342fb8b356edc9490178c4af5805da55400e403a33fcc153e'
assert len(sys.argv) == 5
root = Path(sys.argv[1])
assert root.name == 'cl1330_ndp_s5_E9-S5-125705-p00'
outer = root / 'code' / 'outer5.py'
child = root / 'probe' / 'child5.py'
raw = outer.read_bytes()
assert hashlib.sha256(raw).hexdigest() == OUTER_SHA
real = subprocess.Popen
calls = []


def popen(args, **kw):
    expect = [sys.executable, '-I', '-B', str(root / 'code/entry5.py')] + sys.argv[1:5]
    assert not calls and list(args) == expect
    calls.append(1)
    args = list(args)
    args[3] = str(child)
    return real(args, **kw)


subprocess.Popen = popen
sys.argv = [str(outer)] + sys.argv[1:5]
exec(compile(raw, str(outer), 'exec'), {'__name__': '__main__', '__builtins__': __builtins__})
