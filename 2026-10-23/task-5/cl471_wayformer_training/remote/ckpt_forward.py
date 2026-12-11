"""CL471 supp03: load the two-process run's rank-0 checkpoint into a single-process Wayformer on one GPU and run one forward on one batch of 128."""
import json, math, os, sys, types
ckpt = sys.argv[1]
root = '/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch'
sys.path.insert(0, root)
for n, r in (('unitraj', 'unitraj'), ('unitraj.datasets', 'unitraj/datasets'), ('unitraj.models', 'unitraj/models')):
    m = types.ModuleType(n); m.__path__ = [os.path.join(root, r)]; sys.modules[n] = m
import torch
from hydra import initialize_config_dir, compose
from omegaconf import OmegaConf
from unitraj.datasets.wayformer_dataset import WayformerDataset
from unitraj.models.wayformer.wayformer import Wayformer
P = 'train-s02-batch-0001-wayformer-full-a2'
with initialize_config_dir(version_base=None, config_dir=root + '/unitraj/configs'):
    cfg = compose(config_name='config', overrides=['method=wayformer', 'use_cache=True', 'cache_path=/tmp3/thsxw_wf/repack', 'train_data_path=[%s/lzf]' % P, 'debug=False'])
OmegaConf.set_struct(cfg, False); cfg = OmegaConf.merge(cfg, cfg.method)
ds = WayformerDataset(config=cfg, is_validation=False)
for v in ds.data_loaded.values():
    v['h5_path'] = '/tmp3/thsxw_wf/repack/lzf/%s/0.h5' % P
model = Wayformer(config=cfg)
state = torch.load(ckpt, map_location='cpu', weights_only=False)
missing, unexpected = model.load_state_dict(state['state_dict'], strict=True), None
model = model.cuda().eval()
batch = ds.collate_fn([ds[i] for i in range(128)])
for k, v in batch['input_dict'].items():
    if isinstance(v, torch.Tensor):
        batch['input_dict'][k] = v.cuda()
with torch.no_grad():
    out, loss = model(batch)
print('FORWARD ' + json.dumps({'checkpoint': ckpt, 'keys': list(state.keys()), 'global_step': state.get('global_step'), 'epoch': state.get('epoch'),
                               'load_strict': 'ok', 'loss': float(loss), 'loss_finite': math.isfinite(float(loss)),
                               'pred_traj_shape': list(out['predicted_trajectory'].shape), 'device': torch.cuda.get_device_name(0)}))
