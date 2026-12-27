"""CL1192: the pass case and the required failures of copy_ctrain.py with small made-up files. Usage: must_fail_ctrain.py <new folder>. Deletes nothing."""
import hashlib, json, os, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parent; T = Path(sys.argv[1]); T.mkdir(parents=True); fails = 0; N = [f'C_TRAIN_x_{k}.npz' for k in range(3)] + ['C_TRAIN_x_0_META.json']
def made(n):
    r = T / n; (r / 'src').mkdir(parents=True); t = 'header line\n'
    for x in N: b = os.urandom(50000); (r / 'src' / x).write_bytes(b); t += f'{hashlib.sha256(b).hexdigest()}  {x}\n'
    (r / 'dig.txt').write_text(t + '0' * 64 + '  list of the 600 prediction files\n'); (r / 'c.json').write_text(json.dumps(dict(source=str(r / 'src'), relay=str(r / 'mid'), landing=str(r / 'land'), receipts=str(r / 'rec'), digests=str(r / 'dig.txt'), count=4))); return r
def run(r, m): p = subprocess.run([sys.executable, '-B', str(H / 'copy_ctrain.py'), m, str(r / 'c.json')], capture_output=True, text=True); return p.returncode
def case(n, got, want): global fails; fails += got != want; print('PASS' if got == want else 'FAIL', n, '| observed', got, '| expected', want, flush=True)
def flip(p): os.chmod(p, 0o644); b = bytearray(p.read_bytes()); b[777] ^= 1; p.write_bytes(b)
mark = lambda r: (r / 'land/LANDED_CL1192.json').exists()
r = made('good'); case('unchanged files', ([run(r, m) for m in ('relay', 'land', 'check', 'finalize')], mark(r), all((r / 'src' / x).read_bytes() == (r / 'land' / x).read_bytes() for x in N), {oct((r / 'land' / x).stat().st_mode & 0o777) for x in N}), ([0, 0, 0, 0], True, True, {'0o444'}))
flip(r / 'land' / N[1]); case('a landed byte changed', run(r, 'check'), 7)
r = made('share'); run(r, 'relay'); flip(r / 'mid' / N[0]); case('a byte changed on the share: no finished file, no mark', (run(r, 'land'), (r / 'land' / N[0]).exists(), run(r, 'finalize'), mark(r)), (6, False, 7, False))
r = made('source'); flip(r / 'src' / N[0]); case('a source that is not the listed one', (run(r, 'relay'), (r / 'mid' / N[0]).exists()), (6, False))
r = made('there'); run(r, 'relay'); (r / 'land').mkdir(); (r / 'land' / N[0]).write_bytes(b'x'); case('a file of that name is there', (run(r, 'land'), (r / 'land' / N[0]).read_bytes(), mark(r)), (5, b'x', False))
r = made('one_short'); run(r, 'relay'); run(r, 'land'); os.rename(r / 'rec' / f'{N[2]}.land.json', r / 'rec' / 'gone'); case('one receipt missing', (run(r, 'finalize'), mark(r)), (7, False))
print('RESULT', 'PASS' if not fails else 'FAIL', fails); sys.exit(bool(fails))
