"""mark(): same content in another container gives the same digest; other content another one. And counts of acts with gain exactly 0; gate numbers."""
import copy, shutil
from types import SimpleNamespace as NS
from kit import *
import endpoint40 as P
rng = np.random.default_rng(1)
L = rng.normal(size=(9, 3)) * 1000; k = rng.integers(0, 64, (9, 6)); H = rng.normal(size=(4, 21, 10)).astype('f4'); M = rng.random((4, 21)) > .2
m = lambda h=H, q=M: NS(history=dict(s0_obj_trajs=h, s0_obj_trajs_mask=q)); a = lambda x: NS(k=x)
z = staged.mark(m(), a(k), L, True); assert z
same = {'losses Fortran': (m(), a(k), np.asfortranarray(L)), 'losses a view with steps': (m(), a(k), np.repeat(L, 2, 0)[::2]), 'ids int16': (m(), a(k.astype('i2')), L), 'ids big-endian': (m(), a(k.astype('>i4')), L),
        'ids list': (m(), a(k.tolist()), L), 'ids Fortran': (m(), a(np.asfortranarray(k)), L), 'track f8': (m(H.astype('f8')), a(k), L), 'track Fortran': (m(np.asfortranarray(H)), a(k), L),
        'mask u1': (m(q=M.astype('u1')), a(k), L), 'mask f4': (m(q=M.astype('f4')), a(k), L), 'track read-only': (m(np.frombuffer(H.tobytes(), 'f4').reshape(H.shape)), a(k), L)}
for n, x in same.items(): print('same ', n, staged.mark(*x, True) == z)
k2 = k.copy(); k2[3, [0, 1]] = k2[3, [1, 0]] if k2[3, 0] != k2[3, 1] else (1, 2); H2 = H.copy(); H2[0, 5, 1] += 1e-3; M2 = M.copy(); M2[0, 0] ^= True; H3 = H.copy(); H3[1] += 1; H4 = H.copy(); H4[0, :, 3] += 1
L2 = L.copy(); L2[8, 1] = np.nextafter(L2[8, 1], 0)
for n, x in {'two ids exchanged': (m(), a(k2), L), 'own track': (m(H2), a(k), L), 'own mask': (m(q=M2), a(k), L), 'one loss by one ulp': (m(), a(k), L2), 'a neighbour track (not used by 12b)': (m(H3), a(k), L), 'own velocity (not used by 12b)': (m(H4), a(k), L)}.items():
    print('other', n, staged.mark(*x, True) != z)
print('nested list track:', staged.mark(m(H.tolist(), M.tolist()), a(k), L, True))
E = {s: J(T40 / f / 'F_endpoint')['document'] for s, f in zip(d.SEEDS, ('s06', 's07_refused', 's08'))}
print('a failed seed beside two passers:', P.together(E, d.ids, (20261006, 20261008))['pooled'] is not None)
E2 = copy.deepcopy(E); E2[20261007]['seed'] = 1
x = P.together(E2, d.ids, (20261006, 20261008)); print('its record states another seed:', x['pooled'] is not None, x['failure'], x['reason'])
print('acts with a gain of exactly 0, per arm:')
T = R.parent / 'ff10_t1'
for f in (T40 / 's06', T40 / 's07', T40 / 's08', R / 's07_always', T / 's06_menus', T40 / 's06_flat', T40 / 's06_still', T / 's06_six', T / 's06_top1'):
    v = K.record((f / 'F_acted').read_bytes())[1]; s = K.record((f / 'F_statistics').read_bytes())[1]
    print(' ', f.name, {q: int(((x == 1) & (s[q] == s['baseline'])).sum()) for q, x in v.items() if q != 'replaceable' and ((x == 1) & (s[q] == s['baseline'])).any()})
print('a gate-failed seed whose gate numbers are changed in all its records:')
src = T40 / 's07_refused'; g = json.loads((src / 'F_product').read_bytes().partition(b'\n')[0])['gate']; print('  gate', g)
rows = K.journal((src / 'F').read_bytes(), [], 'F')[1]
dd = [x[0, 0] - r['cv_mm'] for r, x in rows if r['cv_mm'] is not None]; print('  mean of S0 minus CV from the F journal', np.mean(dd), len(dd))
def alter(name, src, ch):
    f = R / name; shutil.copytree(src, f)
    for arm in ('F_product', 'F_statistics', 'F_acted'):
        line, _, rest = (f / arm).read_bytes().partition(b'\n'); h = json.loads(line); ch(h['gate']); (f / arm).write_bytes(staged.wire(h) + rest)
    r = K.verdict(f); print('  ', name, r[0], r[1], r[2], r[5])
alter('gate_unchanged', src, lambda g: None)
alter('gate_failed_point', src, lambda g: g.update(point=g['point'] - 500))
alter('gate_failed_high_neg', src, lambda g: g.update(low=-9., high=-5.))
alter('gate_failed_n', src, lambda g: g.update(n=3))
