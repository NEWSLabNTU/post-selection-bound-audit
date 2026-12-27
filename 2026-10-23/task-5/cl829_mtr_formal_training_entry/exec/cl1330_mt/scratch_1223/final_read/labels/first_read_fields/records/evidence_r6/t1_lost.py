"""1. F_statistics refused twice: can the parent finish it from what seed_stage returned?  2. stream faults: is anything left in held?"""
from common2 import *
ALL = ('F','F_product','F_statistics','C','C_product','F_projection','F_profile','F_endpoint','C_profile')
z, box, _ = run('t1_stat_twice', refuse=('F_statistics', 'F_statistics_2'))
print('  attributes returned:', sorted(vars(z)))
print('  held:', z.held, '| product fields:', sorted(vars(z.product)))
gc.collect()
# everything reachable from the returned object that is an array or a sequence of n numbers, by name path
def walk(x, at, depth, seen, out):
    if id(x) in seen or depth > 7: return
    seen.add(id(x))
    if isinstance(x, np.ndarray):
        if x.shape and x.shape[0] == d.n: out.append((at, x.shape))
    elif isinstance(x, dict):
        for k, v in x.items(): walk(v, at + '/' + str(k), depth + 1, seen, out)
    elif isinstance(x, (list, tuple)):
        for i, v in enumerate(x[:4]): walk(v, at + '[%d]' % i, depth + 1, seen, out)
    elif hasattr(x, '__dict__'): walk(vars(x), at, depth + 1, seen, out)
out = []
walk(z, 'out', 0, set(), out)
print('  arrays of one row per window that the returned object still holds:')
for a in out: print('    ', a)
h, v = staged.unpack((SEALED/'s06'/'F_statistics').read_bytes(), json.loads((SEALED/'s06'/'receipts.json').read_bytes())['handed']['receipts']['F_statistics'], 20261006, 'F_statistics')
print('  what the sealed F_statistics of the same seed holds:', [a for a, _ in h['arrays']], '+ choices per fold:', 'choices' in h)
alive = [o for o in gc.get_objects() if hasattr(o, '__dict__') and 'per_fold' in getattr(o, '__dict__', {})]
print('  fitted objects with per_fold still alive anywhere in the process:', len(alive))
from types import SimpleNamespace as NS
fresh = d.Folder(HERE / 't1_fresh')
try:
    staged.keep(z, fresh, 'F_statistics', lambda: staged.statistics_record(z, z))
except Exception as e:
    print('  keep raised', type(e).__name__)
print('  parent calls keep() on a fresh folder with the only object it has:', z.unrecorded, '| still unfinished:', staged.unfinished(z))
print('  other records same bytes as the good seed:', same(HERE/'t1_stat_twice', [a for a in ALL if a != 'F_statistics']))
