"""CL953 gate probe (session 模态翻转做强). Run as one cell of the Claude Science compute tool on staged copies of
T5\\cl949_heldout_v1_1_scripts\\exec_r2. Synthetic fixture of run_r2.py only; no dev or held-out input."""
import sys, hashlib, tempfile, json, io, contextlib
from pathlib import Path
from dataclasses import replace
SRC = '/mnt/user-data/uploads/task-5/cl949_heldout_v1_1_scripts/exec_r2'
sys.path.insert(0, SRC)
import numpy as np
import displacement
from displacement import SYSTEMS, apply_increments, use_group
from postlabel import check_closure
from prelabel import seal_prelabel, read_after_connection, _weight_check
import run_r2 as r

out = []
def say(s):
    out.append(s); print(s)

for n in ('displacement.py', 'prelabel.py', 'postlabel.py', 'bands.py', 'run_r2.py'):
    say('SHA %s %s' % (n, hashlib.sha256(Path(SRC, n).read_bytes()).hexdigest()))

w, a, xp, x = r.fixture()
code = {'probe': 'cl953'}
led = {'action': hashlib.sha256(b'synthetic actions').hexdigest()}
tmp = Path(tempfile.mkdtemp())
(tmp / 'ok').mkdir()
so, se = io.StringIO(), io.StringIO()
with contextlib.redirect_stdout(so), contextlib.redirect_stderr(se):
    bit = seal_prelabel({s: (w, led, a) for s in SYSTEMS}, tmp / 'ok', code)
say('S0 aligned bit=%s stdout_bytes=%d stderr_bytes=%d' % (bit, len(so.getvalue()), len(se.getvalue())))
sealed = read_after_connection(SYSTEMS[0], tmp / 'ok', w, led)
run = apply_increments(w, sealed, xp, x)
c = check_closure(w, sealed, xp, x, run)
say('C0 correct passed=%s' % ','.join('%s:%s' % (k, v['passed']) for k, v in c.items()))

orig = displacement.use_group
def with_fault(name, key, **change):
    # fault placed where production forms the term: the nth use_group call inside apply_increments
    order = {'V_prime': 0, 'V_double': 1, 'V': 2}[name]
    calls = {'n': 0}
    def patched(windows, inc, acted, geo):
        i = calls['n']; calls['n'] += 1
        if i == order:
            geo = {**geo, **change}
        return orig(windows, inc, acted, geo)
    displacement.use_group = patched
    try:
        res = apply_increments(w, sealed, xp, x)
    finally:
        displacement.use_group = orig
    cc = check_closure(w, sealed, xp, x, res)
    say('%s passed=%s observed=%.12f expected=%.12f' % (key, ','.join('%s:%s' % (k, v['passed']) for k, v in cc.items()),
        cc[name]['observed'], cc[name]['expected']))

s1, s2 = sealed['first']['sigma'], sealed['second']['sigma']
with_fault('V_double', 'F1 V_double with sigma_first', sigma=s1)
with_fault('V_double', 'F2 V_double with sigma=0.9', sigma=0.9)
with_fault('V_prime', 'F3 V_prime with sigma_second', sigma=s2)
with_fault('V', 'F4 V with sigma_second', sigma=s2)
with_fault('V_double', 'F5 V_double with members_first', members=sealed['first']['members'])

def wc(label, alpha):
    res = _weight_check(replace(w, alpha=alpha))
    say('%s passed=%s mismatches=%d' % (label, res['passed'], len(res.get('mismatches', []))))
wc('W0 fixture alpha', w.alpha)
wc('W1 window-equal alpha', np.full(len(w.keys), 1 / len(w.keys)))
wc('W2 float32-rounded alpha', w.alpha.astype(np.float32).astype(np.float64))
b = w.alpha.copy(); b[5] *= (1 + 1e-9); wc('W3 one window off by 1e-9 relative', b)
b = w.alpha.copy(); b[5] *= (1 + 3e-13); wc('W4 one window off by 3e-13 relative', b)
b = w.alpha.copy(); b[5] = np.nan; wc('W5 one window NaN', b)
wc('W6 alpha doubled', w.alpha * 2)

(tmp / 'bad').mkdir()
bad = {s: (w, led, a) for s in SYSTEMS}
bad[SYSTEMS[2]] = (replace(w, alpha=np.full(len(w.keys), 1 / len(w.keys))), led, a)
so, se = io.StringIO(), io.StringIO()
with contextlib.redirect_stdout(so), contextlib.redirect_stderr(se):
    bbit = seal_prelabel(bad, tmp / 'bad', code)
priv = json.loads((tmp / 'bad' / ('%d.json' % SYSTEMS[2])).read_bytes())
say('S1 third system window-equal: bit=%s stdout_bytes=%d stderr_bytes=%d private_input_failure=%s private_has_sigma=%s' % (
    bbit, len(so.getvalue()), len(se.getvalue()), 'input_failure' in priv['checks'], 'first' in priv))

cmp_ = json.load(open(SRC + '/records/R1_SOURCE_COMPARISON.json'))
say('R1 comparison items=%d equal=%d all_equal=%s' % (len(cmp_['comparison']), sum(i['equal'] for i in cmp_['comparison']), cmp_['all_equal']))
Path('PROBE_CL953_OUTPUT.txt').write_text('\n'.join(out) + '\n')
