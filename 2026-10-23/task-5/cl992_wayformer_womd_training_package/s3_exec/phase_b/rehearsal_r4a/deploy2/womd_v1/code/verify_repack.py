"""CL465: element-wise (byte-wise) equality of a repacked H5 against its source.
Checks root/group/dataset attrs, group names and order, dataset names and order, dtype, shape, and the exact bytes of
every dataset's data (byte equality implies element equality with NaN == NaN). Exits 1 on the first difference class.
usage: python -B verify_repack.py SRC DST
"""
import json, sys, time
import h5py, numpy as np

src, dst = sys.argv[1], sys.argv[2]
t0 = time.time()
bad = []
def attrs_eq(a, b):
    if list(a.keys()) != list(b.keys()):
        return False
    return all(np.asarray(a[k]).tobytes() == np.asarray(b[k]).tobytes() and np.asarray(a[k]).dtype == np.asarray(b[k]).dtype for k in a.keys())
n_g = n_d = n_bytes = 0
with h5py.File(src, 'r') as fa, h5py.File(dst, 'r') as fb:
    if not attrs_eq(fa.attrs, fb.attrs): bad.append(('root_attrs',))
    ka, kb = list(fa.keys()), list(fb.keys())
    if ka != kb:
        bad.append(('group_names_or_order', len(ka), len(kb)))
    for g in ka:
        ga, gb = fa[g], fb[g]
        if not attrs_eq(ga.attrs, gb.attrs): bad.append(('group_attrs', g))
        da, db = list(ga.keys()), list(gb.keys())
        if da != db:
            bad.append(('dataset_names', g)); continue
        for d in da:
            xa, xb = ga[d], gb[d]
            if xa.dtype != xb.dtype or xa.shape != xb.shape:
                bad.append(('dtype_shape', g, d, str(xa.dtype), str(xb.dtype), xa.shape, xb.shape)); continue
            if not attrs_eq(xa.attrs, xb.attrs): bad.append(('dataset_attrs', g, d))
            va, vb = np.asarray(xa[()]), np.asarray(xb[()])
            if va.tobytes() != vb.tobytes():
                bad.append(('data', g, d))
            if np.issubdtype(va.dtype, np.floating) and not np.array_equal(va, vb, equal_nan=True):
                bad.append(('data_equal_nan', g, d))
            n_d += 1; n_bytes += va.nbytes
        n_g += 1
        if len(bad) > 20: break
out = {'groups_compared': n_g, 'datasets_compared': n_d, 'logical_bytes_compared': n_bytes, 'differences': len(bad),
       'first_differences': bad[:20], 'secs': round(time.time() - t0, 1)}
print('VERIFY ' + json.dumps(out, default=str), flush=True)
sys.exit(0 if not bad and n_g > 0 else 1)
