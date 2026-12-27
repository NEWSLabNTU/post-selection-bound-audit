"""Runs on one host, read only, python -I -B with CUDA_VISIBLE_DEVICES=''.
usage: side.py ROOT WHAT ...
  members STAGE      name -> SHA-256 and size of every file of one transfer, measured now (W1)
  shapes  STAGE      windows, actions and index digest, read from every shard of one seed (W4)
  dev     STAGE      compare the walk predictions with the archived development ledger (W2, 142)
  opens              all opened-path records of this root, grouped (W5)
Prints one JSON line with digests, counts and verdict inputs. No ACK, no coordinates."""
import hashlib, json, os, re, socket, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

root, what = Path(sys.argv[1]), sys.argv[2]
sys.path.insert(0, str(root / 'code'))
H = lambda b: hashlib.sha256(b).hexdigest()
load = lambda p: json.loads(Path(p).read_bytes())
canon = lambda x: H(json.dumps(x, sort_keys=True, separators=(',', ':')).encode())
out = dict(host=socket.gethostname(), what=what)


def one(p):
    b = p.read_bytes()
    return H(b), len(b)


if what == 'members':
    stage = sys.argv[3]
    if stage == 'project':
        files = sorted((root / 'cache').iterdir())
    else:
        files = sorted((root / stage).iterdir()) + [root / (stage + '.controls.json')]
    with ThreadPoolExecutor(8) as pool:
        got = list(pool.map(one, files))
    table = {str(p.relative_to(root)): list(g) for p, g in zip(files, got)}
    out.update(stage=stage, files=len(table), bytes=sum(v[1] for v in table.values()), table=table if len(table) < 400 else None,
               table_sha256=canon(table))
elif what == 'shapes':
    import numpy as np
    stage = sys.argv[3]
    cache = load(root / 'cache/INDEX.json')['windows']
    index = load(root / stage / 'INDEX.json')['windows']
    from wfledger.ledger import Ledger
    ledger = Ledger(root / stage, H((root / stage / 'INDEX.json').read_bytes()))

    def shard(row):
        xy, p, i = ledger.read_predictions(row)
        n = len(row['actions'])
        occ = sum(x is not None for x in row['slot_ids']) - 1
        ok = (n == 1 + occ + occ * len(row['candidate_ids']) and xy.shape == (n, 6, 60, 5) and p.shape == (n, 6)
              and i.shape == (n,) and bool(np.isfinite(xy).all()) and bool(np.isfinite(p).all()))
        return n, ok

    with ThreadPoolExecutor(6) as pool:
        got = list(pool.map(shard, ledger.windows))
    out.update(stage=stage, windows=len(got), actions=sum(g[0] for g in got), every_shard_ok=all(g[1] for g in got),
               keys_equal_cache=[w['window_id'] for w in index] == [w['window_id'] for w in cache],
               window_ids_sha256=canon([w['window_id'] for w in index]), index_sha256=H((root / stage / 'INDEX.json').read_bytes()),
               header_sha256=H((root / stage / 'HEADER.json').read_bytes()), complete=load(root / stage / 'COMPLETE.json'))
elif what == 'dev':
    stage = sys.argv[3]
    dev = Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_%s/formal' % stage[1:])
    from wfledger.ledger import Ledger
    a = Ledger(root / stage, H((root / stage / 'INDEX.json').read_bytes()))
    # The archived ledger has the older header form, so its rows and shards are opened by digest.
    from wfledger.storage import npz_read
    drows = {r['window_id']: r for r in load(dev / 'INDEX.json')['windows']}
    out.update(stage=stage, dev_index_sha256=H((dev / 'INDEX.json').read_bytes()), windows=0, actions=0, diff={}, arrays={}, first=[])

    def arrays(folder, row):
        return npz_read(folder / (row['window_id'] + '.npz'), row['shard_sha256'])

    def compare(x, y):
        """Names of arrays that differ in any bit, with the largest absolute difference."""
        bad = {}
        if set(x) != set(y):
            return {'array names': 1.0}
        for k in x:
            if x[k].dtype != y[k].dtype or x[k].shape != y[k].shape:
                bad[k] = -1.0
            elif x[k].tobytes() != y[k].tobytes():
                d = abs(x[k].astype('float64') - y[k].astype('float64'))
                bad[k] = float(d.max())
        return bad

    flip = None
    for row in a.windows:
        d = drows[row['window_id']]
        if row['actions'] != d['actions'] or row['input_sha256'] != d['input_sha256']:
            out['diff']['action list or input digest'] = out['diff'].get('action list or input digest', 0) + 1
            continue
        x, y = arrays(root / stage, row), arrays(dev, d)
        bad = compare(x, y)
        for k, v in bad.items():
            out['diff'][k] = max(out['diff'].get(k, 0), v)
        out['arrays'] = {k: [str(v.dtype), list(v.shape[1:])] for k, v in x.items()}
        out['windows'] += 1
        out['actions'] += len(row['actions'])
        if flip is None:
            # Must-fail case: last bit of one coordinate changed in a copy in memory.
            import numpy as np
            name = max((k for k in x), key=lambda k: x[k].ndim)
            z = {k: v.copy() for k, v in x.items()}
            u = z[name].reshape(-1).view(np.uint32)
            u[7] ^= 1
            flip = compare(z, y)
    out['must_fail_one_bit'] = flip
elif what == 'opens':
    bad = re.compile(r'\.h5$|\.hdf5$|/native(/|$)|/cl999_heldout_build(/|$)|label|/gt[_/]|future', re.I)
    res = {}
    for p in sorted((root / 'service/ex').glob('*.opens.json')):
        r = load(p)
        top = {}
        for n in r['paths']:
            k = '/'.join(n.split('/')[:5]) if n.startswith('/') else 'relative'
            top[k] = top.get(k, 0) + 1
        res[r['phase']] = dict(paths=len(r['paths']), h5py=r['h5py_loaded'], refused=[n for n in r['paths'] if bad.search(n)],
                               top=dict(sorted(top.items(), key=lambda t: -t[1])[:12]))
    out['records'] = res
    probe = ['/home/thsxw/cl999_heldout_build/scenes/a.pkl', str(root / 'native/x'), '/data/x.h5', str(root / 'cache/INDEX.json')]
    out['must_fail_paths'] = [bool(bad.search(n)) for n in probe]
print('JSON ' + json.dumps(out, sort_keys=True))
