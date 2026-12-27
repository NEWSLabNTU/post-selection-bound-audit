"""Research 11, CL1329. PC check of toff29.toff and arm241_toff.projection on synthetic tables.
No server, no real table. Usage: python -B test_toff29.py <T5 root> <output txt>
"""
import csv, hashlib, io, sys
from math import fsum
from pathlib import Path
import numpy as np

T5 = Path(sys.argv[1])
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(T5 / 'cl1321_keyan10/candidate/common'), str(HERE)]
import gain20, toff29_r2 as toff29, arm241_toff_r2 as arm241_toff

out = Path(sys.argv[2]).open('x', encoding='utf-8', newline='\n')
count = failed = 0


def check(name, ok):
    global count, failed
    count += 1
    failed += not ok
    line = '%s %s' % ('PASS' if ok else 'FAIL', name)
    print(line)
    out.write(line + '\n')


def table(rng, n=5858, edit=None):
    repl = rng.random(n) < 0.55
    act = repl & (rng.random(n) < 0.4)
    c = rng.normal(0, 3, n)
    nn = c + np.where(repl, rng.normal(0.5, 4, n), 0.)
    s = np.where(repl, nn + rng.normal(0.3, 5, n), nn)
    row = np.where(act, rng.integers(32, 900, n), -1)
    rows = [dict(scenario_id='w%05d' % i, compact_ordinal=i, fold=i % 5, replaceable=int(repl[i]),
                 S_F0_total_mm=repr(float(s[i])), N6_F0_total_mm=repr(float(nn[i])),
                 C_eval_minus_S0_mm=repr(float(c[i])), S_F0_action_row=int(row[i])) for i in range(n)]
    if edit:
        edit(rows)
    buf = io.StringIO()
    w = csv.DictWriter(buf, list(rows[0]))
    w.writeheader()
    w.writerows(rows)
    d = np.array([float(r['S_F0_total_mm']) - float(r['N6_F0_total_mm']) for r in rows])
    a = np.array([int(r['S_F0_action_row']) >= 0 for r in rows])
    m = len(rows)
    return buf.getvalue().encode('utf-8'), fsum(d) / m, fsum(d[a]) / m, fsum(abs(d[~a])) / m


def world(edit=None, which=None):
    rng = np.random.default_rng(1329)
    buffers, w2, da, t = {}, [], [], []
    for s in gain20.SEEDS:
        b, x, y, z = table(rng, edit=edit if s == which else None)
        buffers[s] = b
        w2.append(x); da.append(y); t.append(z)
    return buffers, w2, da, t


def conflict(call):
    try:
        call()
    except gain20.Conflict:
        return True
    return False


for name in ('toff29_r2.py', 'arm241_toff_r2.py'):
    line = 'sha256 %s %s' % (name, hashlib.sha256((HERE / name).read_bytes()).hexdigest())
    print(line)
    out.write(line + '\n')
check('worker pins toff29', arm241_toff.FROZEN['toff29_r2.py'] == hashlib.sha256((HERE / 'toff29_r2.py').read_bytes()).hexdigest())
frozen = T5 / 'cl1321_keyan10/candidate'
for name, sub in (('gain20.py', 'common'), ('arm20.py', 'arm'), ('tables21.py', 'arm')):
    check('worker pins ' + name, arm241_toff.FROZEN[name] == hashlib.sha256((frozen / sub / name).read_bytes()).hexdigest())

buffers, w2, da, t = world()
toff29.W2, toff29.D_A = tuple(w2), tuple(da)
r = toff29.toff(buffers)
check('flags all true', r['reproduced'] == dict(W2=(True,) * 3, D_A=(True,) * 3))
check('per-seed T_off equals the independent sum', all(abs(a - b) <= 1e-12 for a, b in zip(r['T_off_mm'][:3], t)))
check('equal-weight T_off', abs(r['T_off_mm'][3] - fsum(t) / 3) <= 1e-12)
check('T_off at least |W2 - D_A|', all(x + 1e-12 >= abs(a - b) for x, a, b in zip(t, w2, da)))
p = arm241_toff.projection(dict(r, other='dropped'))
check('projection keeps two fields', set(p) == {'T_off_mm', 'reproduced'} and p['T_off_mm'] == list(r['T_off_mm']))
check('projection is stable after JSON', arm241_toff.projection(__import__('json').loads(arm241_toff.dump(p))) == p)

toff29.D_A = (toff29.D_A[0], toff29.D_A[1] + 2e-9, toff29.D_A[2])
r = toff29.toff(buffers)
check('D_A mismatch on one seed withholds T_off', r['T_off_mm'] is None and r['reproduced']['D_A'] == (True, False, True))
check('projection accepts the withheld form', arm241_toff.projection(r)['T_off_mm'] is None)
toff29.D_A = tuple(da)
toff29.W2 = (w2[0] + 2e-9, w2[1], w2[2])
r = toff29.toff(buffers)
check('W2 mismatch withholds T_off', r['T_off_mm'] is None and r['reproduced']['W2'] == (False, True, True))
toff29.W2 = tuple(w2)

bad = dict(T_off_mm=[1., 2., 3., 4.], reproduced=dict(W2=[True, True, True], D_A=[True, False, True]))
try:
    arm241_toff.projection(bad)
    check('projection refuses cells beside a false flag', False)
except arm241_toff.Hold:
    check('projection refuses cells beside a false flag', True)


def flag_on_fixed(rows):
    i = next(k for k, r in enumerate(rows) if r['replaceable'] == 0)
    rows[i]['S_F0_action_row'] = 40


def gap(rows):
    rows[100]['compact_ordinal'] = 101


def short(rows):
    rows.pop()


def swap_flags(rows):
    i = next(k for k, r in enumerate(rows) if r['S_F0_action_row'] >= 0)
    j = next(k for k, r in enumerate(rows) if r['S_F0_action_row'] < 0 and r['replaceable'] == 1)
    rows[i]['S_F0_action_row'], rows[j]['S_F0_action_row'] = rows[j]['S_F0_action_row'], rows[i]['S_F0_action_row']


for name, edit in (('action on a non-replaceable scene', flag_on_fixed), ('ordinal gap', gap), ('5,857 rows', short)):
    b, _, _, _ = world(edit, gain20.SEEDS[1])
    check(name + ' stops', conflict(lambda: toff29.toff(b)))
b, _, _, _ = world(swap_flags, gain20.SEEDS[2])
r = toff29.toff(b)
check('two flags swapped, totals unchanged: D_A flag false, T_off withheld',
      r['T_off_mm'] is None and r['reproduced']['D_A'] == (True, True, False) and r['reproduced']['W2'] == (True,) * 3)
line = 'checks=%d failed=%d' % (count, failed)
print(line)
out.write(line + '\n')
out.close()
sys.exit(1 if failed else 0)
