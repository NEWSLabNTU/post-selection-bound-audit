"""Build checks/s20_rehearse_release_r5_v2.py from v1 (reason: checks/s20_rehearse_release_r5_v2.reason.txt).  One setup line added."""
import difflib
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
src, dst = 'checks/s20_rehearse_release_r5_v1.py', 'checks/s20_rehearse_release_r5_v2.py'
t = (H / src).read_text(encoding='utf-8')
before = t
for a, b in [
    ("def switch(stub):\n    w.fresh(prods=w.products(20))\n",
     "def switch(stub):\n    w.put('/opt/stub/nvidia-smi', NORMAL, 0o755)  # v2: the previous case's stub must not reach the fresh v3.1 daemon\n"
     "    w.fresh(prods=w.products(20))\n"),
    ('"""CL580 section 2: the three new rehearsals', '"""v2 (reason: checks/s20_rehearse_release_r5_v2.reason.txt).  CL580 section 2: the three new rehearsals'),
]:
    assert t.count(a) == 1, a[:60]
    t = t.replace(a, b)
compile(t, dst, 'exec')
with open(H / dst, 'x', encoding='utf-8', newline='\n') as f:
    f.write(t)
with open(H / 'records/s20_rehearse_release_r5_v1_v2.diff', 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(difflib.unified_diff(before.splitlines(), t.splitlines(), src, dst, lineterm='', n=0)) + '\n')
print('GENERATED %s %s' % (hashlib.sha256(t.encode('utf-8')).hexdigest(), dst))
