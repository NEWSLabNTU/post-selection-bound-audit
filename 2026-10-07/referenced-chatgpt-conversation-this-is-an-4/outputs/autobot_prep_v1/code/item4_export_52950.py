"""READ-ONLY export on 52950 of the production ScenarioNet output and UniTraj cache record of the cross-machine samples.
Reads production files (h5 opened 'r'); writes only under /root/autodl-tmp/autobot_prep_v1_export/item4/."""
import os, sys
sys.dont_write_bytecode = True
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['HDF5_USE_FILE_LOCKING'] = 'FALSE'
import json, pickle, shutil, hashlib
from pathlib import Path
import h5py, numpy as np
G = Path('/root/autodl-tmp/autobot_prepare_v1'); X = Path('/root/autodl-tmp/autobot_prep_v1_export/item4'); S = json.loads((X / 'crossmachine_samples.json').read_text())['samples']; out = []
for s in S:
    phase = s['role']; src = G / 'sn' / phase / s['unit'] / s['export_file']; dst = X / 'sn' / phase / s['unit']; dst.mkdir(parents=True, exist_ok=True); shutil.copy2(src, dst / s['export_file'])
    idx = G / 'cache' / s['unit'] / phase / 'file_list.pkl'; fl = pickle.loads(idx.read_bytes()); rec = None
    for hp in sorted({v['h5_path'] for v in fl.values()}):
        with h5py.File(hp, 'r') as f:
            for k in fl:
                if fl[k]['h5_path'] == hp and f[k]['scenario_id'][()].decode() == s['sn_id']:
                    g = f[k]; rec = {n: (g[n][()].decode('utf-8') if g[n].dtype.type == np.bytes_ else g[n][()]) for n in g.keys()}      # same decoding as BaseDataset.__getitem__
                    meta = dict(group_name=k, h5_path=hp, file_list_entry={kk: (vv if isinstance(vv, str) else np.asarray(vv)) for kk, vv in fl[k].items()}, h5_dtypes={n: str(g[n].dtype) for n in g.keys()})
    assert rec is not None, s['sn_id']
    (X / 'cache').mkdir(exist_ok=True); p = X / 'cache' / f"{phase}__{s['unit']}__{s['sn_id']}.pkl"; p.write_bytes(pickle.dumps(dict(record=rec, meta=meta), protocol=4))
    out.append(dict(key=s['key'], sn_id=s['sn_id'], sn_file=str(src), sn_sha256=hashlib.sha256(src.read_bytes()).hexdigest(), sn_bytes=src.stat().st_size, cache_group=meta['group_name'], cache_h5=meta['h5_path'], record_keys=sorted(rec)))
(X / 'export_receipt.json').write_text(json.dumps(dict(samples=out, production_script_sha256=hashlib.sha256((G / 'code/prepare_mini.py').read_bytes()).hexdigest(), config_sha256=hashlib.sha256((G / 'source/config_used.yaml').read_bytes()).hexdigest()), indent=1))
print(json.dumps(out)[:1500])
