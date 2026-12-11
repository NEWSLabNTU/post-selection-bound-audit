"""CL465: WayformerDataset reads of the first 1,000 samples from the repacked file vs the original, field by field."""
import json, os, sys, types
import numpy as np
root = '/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch'
sys.path.insert(0, root)
for _n, _r in (('unitraj', 'unitraj'), ('unitraj.datasets', 'unitraj/datasets'), ('unitraj.models', 'unitraj/models')):
    _m = types.ModuleType(_n); _m.__path__ = [os.path.join(root, _r)]; sys.modules[_n] = _m
from hydra import initialize_config_dir, compose
from omegaconf import OmegaConf
from unitraj.datasets.wayformer_dataset import WayformerDataset
P = 'train-s02-batch-0001-wayformer-full-a2'
def build(data_root):
    with initialize_config_dir(version_base=None, config_dir=os.path.join(root, 'unitraj', 'configs')):
        cfg = compose(config_name='config', overrides=['method=wayformer', 'use_cache=True', 'cache_path=%s' % data_root,
                                                       'train_data_path=[/%s]' % P, 'debug=False'])
    OmegaConf.set_struct(cfg, False); cfg = OmegaConf.merge(cfg, cfg.method)
    np.random.seed(1)
    ds = WayformerDataset(config=cfg, is_validation=False)
    for v in ds.data_loaded.values():
        v['h5_path'] = os.path.join(data_root, P, os.path.basename(v['h5_path']))
    return ds
a = build('/tmp3/thsxw_wf/data'); b = build('/tmp3/thsxw_wf/repack/lzf')
assert a.data_loaded_keys == b.data_loaded_keys
bad = []; fields = None
for i in range(1000):
    ra, rb = a[i], b[i]
    if fields is None: fields = sorted(ra.keys())
    if sorted(ra.keys()) != sorted(rb.keys()): bad.append((i, 'keys')); continue
    for k in ra:
        va, vb = ra[k], rb[k]
        if isinstance(va, str) or isinstance(vb, str):
            if va != vb: bad.append((i, k))
        else:
            va, vb = np.asarray(va), np.asarray(vb)
            if va.dtype != vb.dtype or va.shape != vb.shape or va.tobytes() != vb.tobytes(): bad.append((i, k))
print('DSCOMPARE ' + json.dumps({'samples': 1000, 'n_keys_total': len(a), 'keys_order_equal': True, 'fields': fields,
                                 'differences': len(bad), 'first': bad[:10], 'first_key': a.data_loaded_keys[0]}))
sys.exit(1 if bad else 0)
