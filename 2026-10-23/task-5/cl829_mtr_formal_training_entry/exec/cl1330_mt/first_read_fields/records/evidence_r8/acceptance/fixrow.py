"""A possible check of the row descriptors: does it pass every good journal at hand, and does it refuse the changed rows of b2.py?"""
from common import *
num = lambda x: type(x) in (int, float)
def bad_row(r, name, seen):
    ids = [s for s in r['slots'] if s is not None]; m, L = len(ids) - 1, len(r['outs'])
    return not (type(r['sid']) is str and r['sid'] not in seen and type(r['ix']) is int and r['ix'] > seen.get('ix', -1) and len(r['slots']) == 32 and all(type(s) is str for s in ids + r['outs'])
                and r['order_rows'] == m and r['rows'] == 1 + m + m * L and (r['cv_mm'] is None or num(r['cv_mm']))
                and (r['selected'] is None and r['fixed'] is None if name == 'F' else type(r['selected']) is int and 0 <= r['selected'] < r['rows'] and all(map(num, r['fixed']))))
def judge(blob, name):
    seen, k = {}, 0
    for r, b in rows(blob):
        if b is None: continue
        k += bad_row(r, name, seen); seen[r['sid']] = 1; seen['ix'] = r['ix']
    return k
good = [(f, a) for f in sorted(S.iterdir()) + [HERE / 'L20', HERE / 'Sm'] for a in 'FC' if (f / a).exists() and f.name not in ('s06_C_breaks',)]
print('good journals', len(good), 'with a refused row:', [(f.name, a) for f, a in good if judge((f / a).read_bytes(), a)])
for name, ch in (('cv_mm list', lambda r: r.update(cv_mm=[r['cv_mm'], 5.])), ('selected', lambda r: r.update(selected=5.5)), ('ix', lambda r: r.update(ix=5.5)), ('slots', lambda r: r['slots'].append(5.5)), ('outs', lambda r: r.update(outs=[[1., 2.]] * 30)), ('sid', lambda r: r.update(sid='same'))):
    out = b''
    for r, b in rows((S / 's06/F').read_bytes()):
        if b is None: out += r; continue
        ch(r); out += wire(r) + b
    print(name, 'rows refused', judge(out, 'F'))
