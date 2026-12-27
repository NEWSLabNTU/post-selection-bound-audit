"""Acceptance of a record in which abstentions are told as acts (counts and M1 follow), and acts of gain 0 told as abstentions."""
import sys, json, shutil
from kit import *
src = Path(sys.argv[1]); out = R / ('flags_' + src.parent.name + '_' + src.name); out.mkdir()
h0, v0 = K.record((src / 'F_acted').read_bytes()); st = K.record((src / 'F_statistics').read_bytes())[1]
names = [k for k in v0 if k != 'replaceable']
def write(name, change, noC=False):
    f = out / name.replace('|', '_'); shutil.copytree(src, f, ignore=shutil.ignore_patterns('later*', *(['C', 'C_*'] if noC else [])))
    v = {k: x.copy() for k, x in v0.items()}; change(v)
    can = v['replaceable'] == 1
    h = dict(h0, counts={k: dict(acted=int((v[k] == 1).sum()), abstained=int((can & (v[k] == 0)).sum()), not_replaceable=int((~can).sum())) for k in names})
    (f / 'F_acted').write_bytes(staged.wire(h) + b''.join(x.astype('<f8').tobytes() for x in v.values()))
    r = K.verdict(f)
    print('%-40s exit %d F %s C %s' % (name, r[0], r[1], (r[2], r[3])), '| new HELD', [x for x in r[4] if 'F_acted' in x])
can = v0['replaceable'] == 1
for k in names:
    off = np.flatnonzero(can & (v0[k] == 0))
    if not len(off): print(k, 'never abstains'); continue
    write('one_%s' % k, lambda v: v[k].__setitem__(off[0], 1.))
    write('all_%s' % k, lambda v: v[k].__setitem__(off, 1.))
off = np.flatnonzero(can & (v0['N6|F0'] == 0)); print('N6 abstains in', len(off), 'windows, N6-1se acts/abstains', int(v0['N6-1se'].sum()), 'S acts among them', int(v0['S|F0'][off].sum()))
for q, idx in (('one', off[:1]), ('all', off)):
    write('N6_and_M1_%s' % q, lambda v: [v[k].__setitem__(idx, 1.) for k in ('N6|F0', 'M1')])
    write('N6_M1_1se_%s' % q, lambda v: [v[k].__setitem__(idx, 1.) for k in ('N6|F0', 'M1', 'N6-1se')])
# effect on the table of joint acts
b = st['baseline']; X = st['S|F0'] - b; Y = st['N6|F0'] - b; A = v0['S|F0'] == 1
for q, F in (('true', v0['N6|F0'] == 1), ('N6 told to act everywhere', can)):
    n = len(b); print('%-28s B_S %.4f D_I %.4f O %.4f W2 %.4f sum ok %s' % (q, (X * (A & ~F)).sum() / n, ((X - Y) * (A & F)).sum() / n, -(Y * (~A & F)).sum() / n, (X - Y).mean(), np.isclose((X * (A & ~F)).sum() + ((X - Y) * (A & F)).sum() - (Y * (~A & F)).sum(), (X - Y).sum())))
