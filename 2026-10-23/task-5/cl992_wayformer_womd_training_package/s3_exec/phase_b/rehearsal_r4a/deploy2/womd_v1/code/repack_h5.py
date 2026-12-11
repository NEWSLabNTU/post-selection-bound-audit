"""CL465: lossless repack of a native UniTraj H5 (one group per sample, small per-sample datasets).
Same group names (same iteration order: the source has no link-creation-order tracking, so order is by name in both),
same dataset names/dtypes/shapes/attrs; non-scalar datasets become chunked (one chunk = the whole per-sample array)
with an h5py built-in filter (lzf or gzip-N); scalar datasets stay contiguous (HDF5 cannot chunk them).
usage: python -B repack_h5.py SRC DST FILTER   (FILTER = lzf | gzip1 | gzip2 | gzip3)
"""
import json, os, sys, time
import h5py, numpy as np

src, dst, filt = sys.argv[1], sys.argv[2], sys.argv[3]
assert not os.path.exists(dst)
if filt == 'lzf':
    kw = dict(compression='lzf')
elif filt.startswith('gzip'):
    kw = dict(compression='gzip', compression_opts=int(filt[4:]))
else:
    raise SystemExit('bad filter')
t0 = time.time()
n_groups = n_ds = n_scalar = 0
with h5py.File(src, 'r') as fi, h5py.File(dst, 'w') as fo:
    assert fi.id.get_create_plist().get_link_creation_order() == 0
    for k, v in fi.attrs.items():
        fo.attrs[k] = v
    for gname in fi.keys():
        gi = fi[gname]
        assert isinstance(gi, h5py.Group)
        go = fo.create_group(gname)
        for k, v in gi.attrs.items():
            go.attrs[k] = v
        for dname in gi.keys():
            di = gi[dname]
            data = di[()]
            if di.shape == ():
                do = go.create_dataset(dname, data=data, dtype=di.dtype)
                n_scalar += 1
            else:
                do = go.create_dataset(dname, data=data, dtype=di.dtype, chunks=di.shape, **kw)
            for k, v in di.attrs.items():
                do.attrs[k] = v
            n_ds += 1
        n_groups += 1
        if n_groups % 2000 == 0:
            print(json.dumps({'groups': n_groups, 'secs': round(time.time() - t0, 1)}), flush=True)
secs = time.time() - t0
out = {'src': src, 'dst': dst, 'filter': filt, 'groups': n_groups, 'datasets': n_ds, 'scalar_datasets': n_scalar,
       'src_bytes': os.path.getsize(src), 'dst_bytes': os.path.getsize(dst), 'secs': round(secs, 1)}
out['ratio'] = out['src_bytes'] / out['dst_bytes']
print('REPACK ' + json.dumps(out), flush=True)
