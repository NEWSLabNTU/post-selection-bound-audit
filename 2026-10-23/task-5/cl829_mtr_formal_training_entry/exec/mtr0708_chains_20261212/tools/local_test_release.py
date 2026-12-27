"""make_release.py on a temporary release document: one case that must pass, five single changes that must be refused.
usage: python -B local_test_release.py OUT_DIR"""
import hashlib
import subprocess
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
O = Path(sys.argv[1]).resolve()
O.mkdir(parents=True, exist_ok=False)
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
cfg = sha(H.parents[1] / 'nuplan_mig08_acceptance_20261206/configs/r2/MTR_NUPLAN_S20261008_CANDIDATE.json')
lau = sha(H.parent / 'launchers/launch_08_a0001.py')
good = 'release 20261008 config %s launcher %s\n' % (cfg, lau)
res = []
for name, doc, last, mod, want in (('good', good, 'RESULT: PASS', 0, 0), ('receipt_fail', good, 'RESULT: REFUSED', 0, 1), ('digest', good, 'RESULT: PASS', 1, 1),
                                   ('other_seed', good.replace('20261008', '20261007'), 'RESULT: PASS', 0, 1), ('no_config', good.replace(cfg, 'x'), 'RESULT: PASS', 0, 1),
                                   ('no_launcher', good.replace(lau, 'x'), 'RESULT: PASS', 0, 1)):
    d, r = O / (name + '.md'), O / (name + '.txt')
    d.write_text(doc)
    h = sha(d) if not mod else '0' * 64
    r.write_text('%s\n%s\n' % (h, last))
    p = subprocess.run([sys.executable, '-B', str(H / 'make_release.py'), '--seed', '8', '--doc', str(d), '--doc-sha256', h, '--receipt', str(r), '--out', str(O / (name + '.sh'))],
                       capture_output=True, text=True)
    ok = (p.returncode != 0) == bool(want)
    res.append(ok)
    print('PASS' if ok else 'FAIL', name, 'rc', p.returncode, (p.stdout + p.stderr).strip()[:160])
print('LOCAL_RELEASE %s %d/%d' % ('PASS' if all(res) else 'FAIL', sum(res), len(res)))
sys.exit(0 if all(res) else 1)
