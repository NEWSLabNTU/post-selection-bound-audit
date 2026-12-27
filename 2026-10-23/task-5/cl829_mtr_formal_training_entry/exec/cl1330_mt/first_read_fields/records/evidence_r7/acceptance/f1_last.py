from common3 import *
for line in (SRC / 'records/PLAN_DIGEST_r7.txt').read_text('utf-8').splitlines()[1:]:
    h, name = line.split(' *')
    p = SRC / name
    if not p.exists() or d.H(p.read_bytes()) != h: print('digest differs', name)
print('digests compared')
for f, arm in (('b1_1', 'F_projection'), ('b1_13', 'F_product'), ('b1_19', 'C_product')):
    try:
        x = staged.restore(J(SEALED / 's06/receipts.json')['handed'], lambda a: (HERE / f / a).read_bytes(), d.index)
        print(f, arm, 'restore with the digests of the seed process:', x.unrecorded, x.failure)
    except Exception as e:
        print(f, arm, 'restore raises', type(e).__name__)
# a whole folder of seed 07 handed over as that of seed 06
import subprocess
r = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(SRC / 'check_records36.py'), str(SEALED / 's07')], capture_output=True, text=True)
print('output for a folder:', repr(r.stdout), r.returncode)
