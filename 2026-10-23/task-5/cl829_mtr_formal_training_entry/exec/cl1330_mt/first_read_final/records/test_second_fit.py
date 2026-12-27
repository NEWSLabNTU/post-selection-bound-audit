"""second_fit_check41.py: the delivered folder must hold; each changed copy must not."""
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FOLDER, ZIP, OUT = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
OUT.mkdir()


def call(folder):
    p = subprocess.run([sys.executable, '-B', '-s', '-X', 'utf8', str(HERE / 'second_fit_check41.py'), str(folder), ZIP], capture_output=True)
    return p.returncode, [x[:110] for x in p.stdout.decode().splitlines() if x.startswith('FAIL')], p.stderr.decode()[-200:]


ok = call(FOLDER)
print('delivered', ok)
ok = ok[0] == 0
I, M = 'independent.py', 'main.py'
for k, (word, name, a, b) in enumerate([
    ('one byte (a space at the end)', I, None, ' '), ('imports the main fit', I, 'import math\n', 'import math\nfrom . import native\n'), ('imports importlib', I, 'import math\n', 'import math, importlib\n'),
    ('threshold not compared', I, " and abs(h['tau']-v[3])<=eps", ''), ('actions not compared', I, "check(np.array_equal(observed.acted[key],reference['acted'][arm]))", 'pass'),
    ('settings not compared', I, "check((h['alpha'],h['p' if arm=='N6' else 'lam'],h['grid'])==v[:3])", 'pass'), ('choice not compared', I, "check(np.array_equal(observed.s_choice,reference['choice']))", 'pass'),
    ('W2 left out', I, "('W1',u['S|F0']-observed.baseline),('W2',u['S|F0']-u['N6|F0'])", "('W1',u['S|F0']-observed.baseline)"), ('W1 compared with itself', I, 'expected=reference[key]', 'expected=value'),
    ('series not compared', I, ' and np.all(np.abs(value-expected)<=eps)', ''), ('features not compared', I, 'np.max(abs(r.X-x))<=tol_feature and ', ''), ('review does not compare', I, 'compare_fold(result.fit,ref,tol_mm)', 'pass'),
    ('main does not call it', M, 'z.independent=independent.review(rows,independent_inputs,z,seed,draws,train,*tolerances)', 'z.independent=None')]):
    d = OUT / str(k)
    shutil.copytree(FOLDER, d)
    s = (d / name).read_bytes().decode()
    assert a is None or s.count(a) == 1, (word, s.count(a))
    (d / name).write_bytes((s + b if a is None else s.replace(a, b)).encode())
    rc, bad, err = call(d)
    own = [x for x in bad if 'byte for byte' not in x]
    good = rc == 1 and bool(own if a is not None else bad) and not err
    ok &= good
    print('refused' if good else 'NOT REFUSED', word, bad, err)
print('ALL AS EXPECTED' if ok else 'NOT AS EXPECTED')
sys.exit(0 if ok else 1)
