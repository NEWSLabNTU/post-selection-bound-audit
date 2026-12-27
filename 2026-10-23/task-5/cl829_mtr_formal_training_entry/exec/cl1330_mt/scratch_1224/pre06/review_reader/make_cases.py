"""Review of read53.py: copies of run_b with one thing changed. Usage: make_cases.py <run_b> <new folder>"""
import json
import shutil
import sys
from pathlib import Path

import numpy as np

base, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
out.mkdir()
J = lambda p: json.loads(p.read_bytes())
W = lambda p, x: p.write_text(json.dumps(x, sort_keys=True, separators=(',', ':')) + '\n', 'utf-8', newline='\n')


def rec(p):
    b = p.read_bytes()
    i = b.index(b'\n') + 1
    h, v = json.loads(b[:i]), {}
    for k, s in h['arrays']:
        n = int(np.prod(s))
        v[k] = np.frombuffer(b, '<f8', n, i).reshape(s).copy()
        i += 8 * n
    return h, v


def save(p, h, v):
    p.write_bytes((json.dumps(h, sort_keys=True, separators=(',', ':')) + '\n').encode() + b''.join(v[k].astype('<f8').tobytes() for k, _ in h['arrays']))


def stage(h, which):
    return Path(J(h / which / 'root/admin/HANDED_20261006.json')['folders'][-1])


def edit(p, f):
    h, v = rec(p)
    f(h, v)
    save(p, h, v)


def places(d):
    s, g, a = rec(d / 'F_statistics')[1], rec(d / 'F_gain')[1], rec(d / 'F_acted')[1]
    size = g['replacements'].astype(int)
    return s, g, a, size, np.cumsum(size) - size


def nan_beside(h):
    d = stage(h, 'blank')
    s, g, a, size, first = places(d)
    i = np.flatnonzero((s['S_choice'] >= 0) & (size > 1))[0]
    k = first[i] + (int(s['S_choice'][i]) + 1) % size[i]
    edit(d / 'F_gain', lambda q, v: v['gain'].__setitem__(k, np.nan))


def nan_window(h):
    """A whole window in which S did not act has no number at all."""
    d = stage(h, 'planted')
    s, g, a, size, first = places(d)
    i = np.flatnonzero((s['S_choice'] < 0) & (size > 1))[0]
    edit(d / 'F_gain', lambda q, v: v['gain'].__setitem__(slice(first[i], first[i] + size[i]), np.nan))


def w2_only(h):
    edit(stage(h, 'planted') / 'F_product', lambda q, v: v['W2'].__isub__(v['W2'].mean()))


def w4_only(h):
    edit(stage(h, 'blank') / 'F_product', lambda q, v: v['W4'].__iadd__(1.))


def s_nowhere(h):
    """What the program itself would write if S abstained in every fold."""
    d = stage(h, 'blank')
    edit(d / 'F_acted', lambda q, v: v['S|F0'].__imul__(0.))
    edit(d / 'F_statistics', lambda q, v: (v['S_choice'].fill(-1.), v['S|F0'].__setitem__(slice(None), v['baseline'])))

    def p(q, v):
        v['W1'][:] = 0.
        v['W2'][:] = -v['W4']
    edit(d / 'F_product', p)
    c = h / 'blank/root/admin/CHECK_20261006_01.json'
    x = J(c)
    x['out'] = x['out'].replace('HELD F_projection', 'HELD F_gain: no value could be compared with W1\r\nHELD F_projection')     # check_records42.py, every_gain
    W(c, x)


def picks(h):
    for w in ('planted', 'blank'):
        edit(stage(h, w) / 'F_pick', lambda q, v: v['pick'].__setitem__(v['pick'] >= 0, 0.))


def flag(h):
    d = stage(h, 'planted')
    s, g, a, size, first = places(d)
    w1 = np.abs(rec(d / 'F_product')[1]['W1'])
    i = np.argmax(w1)
    print('flag of S taken away in window', i, 'W1 there', w1[i])
    edit(d / 'F_acted', lambda q, v: v['S|F0'].__setitem__(i, 0.))


def programs(h):
    m = J(h / 'MADE.json')
    m['programs'] = '0' * 64
    m['design'] = 'other,across,9,9,9'
    W(h / 'MADE.json', m)
    for w in ('planted', 'blank'):
        p = h / w / 'root/admin/HANDED_20261006.json'
        x = J(p)
        x['release'] = '1' * 64
        W(p, x)


def seed(h):
    for w in ('planted', 'blank'):
        for arm in ('F_gain', 'F_pick'):
            edit(stage(h, w) / arm, lambda q, v: q.update(seed=20261008, source='2' * 64, index='3' * 64))


def exits(h):
    p = h / 'planted/root/admin/EXIT_prelabel_20261007_01.json'
    x = J(p)
    x['rc'] = 10
    W(p, x)


def refused(h):
    p = h / 'blank/root/admin/CHECK_20261006_01.json'
    x = J(p)
    x['rc'], x['out'] = 1, x['out'].replace('F ACCEPTED, C accepted', 'F REFUSED, C accepted')
    W(p, x)


def second_check(h):
    """The first acceptance refused, a second one accepted, and no stop was written."""
    a = h / 'blank/root/admin'
    shutil.copyfile(a / 'CHECK_20261006_01.json', a / 'CHECK_20261006_02.json')
    refused(h)


def moved_size(h):
    def f(q, v):
        i, k = np.flatnonzero(v['replacements'] > 1)[:2]
        v['replacements'][i] -= 1
        v['replacements'][k] += 1
    edit(stage(h, 'blank') / 'F_gain', f)


def item12a(h):
    edit(stage(h, 'planted') / 'F_pick', lambda q, v: q['item_12a'].update(same_mean=q['item_12a']['same_mean'] - 1))


def second_try(h):
    """As staged_r11.keep() and store41.Sink leave it: F_pick.unsealed and F_pick_2, and the acceptance tells of the partial file."""
    d = stage(h, 'planted')
    (d / 'F_pick').rename(d / 'F_pick_2')
    (d / 'F_pick.unsealed').write_bytes(b'part')
    p = h / 'planted/root/admin/CHECK_20261006_01.json'
    x = J(p)
    x['out'] = x['out'].replace('F ACCEPTED', 'HELD 1 files in the folder that are no records, not looked at: F_pick.unsealed\r\nF ACCEPTED')
    W(p, x)


def not_handed(h):
    (h / 'planted/root/admin/HANDED_20261006.json').unlink()


def empty_pool(h):
    """Right: one window without a donor."""
    def f(q, v):
        v['draws'][7], v['pick'][7] = 0., -1.
        q['item_12a'].update(windows=399, same_mean=399)
    edit(stage(h, 'blank') / 'F_pick', f)


def f_gain_missing(h):
    (stage(h, 'planted') / 'F_gain').unlink()
    w2_only(h)


CASES = [('as_it_is', lambda h: None), ('nan_beside', nan_beside), ('nan_window', nan_window), ('w2_only', w2_only), ('w4_only', w4_only), ('s_nowhere', s_nowhere), ('picks', picks), ('flag', flag),
         ('programs', programs), ('seed', seed), ('exits', exits), ('refused', refused), ('second_check', second_check), ('moved_size', moved_size), ('item12a', item12a), ('second_try', second_try),
         ('not_handed', not_handed), ('empty_pool', empty_pool), ('gain_missing_and_w2_zero', f_gain_missing)]
SKIP = shutil.ignore_patterns('C', 'F', 'C_p*', 'F_endpoint', 'F_projection', 'F_profile', '*.md')          # read53.py does not open them
for name, f in CASES:
    h = out / name
    shutil.copytree(base, h, ignore=SKIP)
    for w in ('planted', 'blank'):
        p = h / w / 'root/admin/HANDED_20261006.json'
        x = J(p)
        x['folders'] = [str(h / Path(q).resolve().relative_to(base)) for q in x['folders']]
        W(p, x)
    f(h)
print('made', len(CASES))
