"""CL1148 final delivery: names of the records in which a frame is invalid only according to the DenseTNT pack (the repository's masks agree with the sizes). Same rule as dry_arrays_02.py, same 100 roots; writers replaced, writes nothing. CPU, no labels of evaluation data, no table. Usage: list_ten.py <i> <n>"""
import contextlib, io, sys
import numpy as np
C = '/home/thsxw/cl1148_ctrain/diag/code_06'; sys.path[:0] = [C, '/home/thsxw/cl1148_ctrain/code']
import ctrain_lib as L, dense_input as D, ego_arrays as E
assert D.__file__.startswith(C) and E.__file__.startswith(C)
i, n = int(sys.argv[1]), int(sys.argv[2]); roots = E.all_roots(); lists, _ = E.member_lists(roots); now = {}; seen_n = 0; ten = []
L.save_npz = lambda p, **a: 'DRY'; L.save_json = lambda p, d: None; L.finished = lambda p: False
keep, scenes = D.agents_equal, E.scenes
def named(r):
    for sid, rec in scenes(r): now['sid'] = sid; yield sid, rec
def counted(item, rec, c):
    global seen_n
    a = rec['agent']; ids = a['id'].tolist(); k = [ids.index(q) for q in rec['ranks'][c][:32]]; size = a['length'][k].numpy() > 0; v, s = D.pack_states(item, len(k)); d = size & ~v; p = size[:, 1:] & size[:, :-1]; seen = (p != a['valid_mask'][k, 1:21].numpy()).any(1); seen_n += 1; q = d.any(1) & ~seen
    if q.any(): ten.append((now['root'], now['sid'], c, [(ids[k[j]], j, np.flatnonzero(d[j]).tolist()) for j in np.flatnonzero(q)]))
    return keep(item, rec, c)
D.agents_equal, E.scenes = counted, named
for r in roots[i::n]:
    now['root'] = r
    with contextlib.redirect_stdout(io.StringIO()): E.arrays(r, lists=lists, out=L.HOME / 'tmp_diag/dry_out')
for x in ten: print('PACK_ONLY', x[0], 'scene', x[1], 'ego', x[2], 'actors (id, place among 32, frames)', x[3], flush=True)
print('PART', i, 'records', seen_n, 'pack_only', len(ten), flush=True)
