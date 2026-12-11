"""Label-free AutoBot forward and checkpoint loading.

AutoBotEgo.forward (autobot.py ab3e1f1e..., lines 355-380) assembles ego_in / agents_in / roads from the batch,
calls _forward, then get_loss, which reads center_gt_trajs.  The ledger must not hold future truth, so this adapter
repeats the same assembly (same ops in the same order) and calls _forward only.  tests/test_model_adapter.py shows
the outputs are bit-identical to forward(batch)[0] with a dummy truth on the bound source.
"""
import hashlib
import importlib
import os
import sys

import numpy as np

from .common import InvariantFailed, sha256_file

AUTOBOT_SHA256 = 'ab3e1f1ef9b6859536c90eb6d817a854dd25780f3cc9b27f86cf0c22cb24a431'
MATMUL_CHOICES = ('highest', 'high', 'medium')


class LabelFreeAutoBot:
    """forward(obj_trajs, obj_trajs_mask, map_polylines, map_polylines_mask, track_index) -> (traj, probs) numpy."""

    def __init__(self, model, device, identity):
        import torch
        self.torch = torch
        self.model = model.to(device)
        self.model.eval()
        self.device = torch.device(device)
        self.identity = identity   # dict: checkpoint sha, source shas, matmul precision, device, versions
        self.calls = 0
        self.items = 0

    def assemble(self, obj_trajs, obj_trajs_mask, map_polylines, map_polylines_mask, track_index):
        torch = self.torch
        agents_in, agents_mask = obj_trajs, obj_trajs_mask
        ego_in = torch.gather(agents_in, 1, track_index.view(-1, 1, 1, 1).repeat(1, 1, *agents_in.shape[-2:])).squeeze(1)
        ego_mask = torch.gather(agents_mask, 1, track_index.view(-1, 1, 1).repeat(1, 1, agents_mask.shape[-1])).squeeze(1)
        agents_in = torch.cat([agents_in[..., :2], agents_mask.unsqueeze(-1)], dim=-1)
        agents_in = agents_in.transpose(1, 2)
        ego_in = torch.cat([ego_in[..., :2], ego_mask.unsqueeze(-1)], dim=-1)
        roads = torch.cat([map_polylines[..., :2], map_polylines_mask.unsqueeze(-1)], dim=-1)
        return {'ego_in': ego_in, 'agents_in': agents_in, 'roads': roads}

    def to_tensors(self, obj_trajs, obj_trajs_mask, map_polylines, map_polylines_mask, track_index):
        t = self.torch
        d = self.device
        return (t.from_numpy(np.ascontiguousarray(obj_trajs)).to(d), t.from_numpy(np.ascontiguousarray(obj_trajs_mask)).to(d),
                t.from_numpy(np.ascontiguousarray(map_polylines)).to(d), t.from_numpy(np.ascontiguousarray(map_polylines_mask)).to(d),
                t.from_numpy(np.ascontiguousarray(track_index, dtype=np.int64)).to(d))

    def forward(self, obj_trajs, obj_trajs_mask, map_polylines, map_polylines_mask, track_index):
        if self.model.training:
            raise InvariantFailed('model is in training mode')
        with self.torch.no_grad():
            tensors = self.to_tensors(obj_trajs, obj_trajs_mask, map_polylines, map_polylines_mask, track_index)
            out = self.model._forward(self.assemble(*tensors))
            traj = out['predicted_trajectory'].float().cpu().numpy()
            probs = out['predicted_probability'].float().cpu().numpy()
        self.calls += 1
        self.items += traj.shape[0]
        return traj, probs


def top1(probs):
    """argmax over modes, lowest index on exact ties (ego_scorer convention)."""
    return np.argmax(probs, axis=-1).astype(np.int16)


def install_unitraj(unitraj_root, bound):
    """Verify the bound AutoBot chain, then import it without running unitraj/__init__ files (rev11 route)."""
    from .native_rows import install_namespace
    for rel in ('unitraj/models/autobot/autobot.py', 'unitraj/models/base_model/base_model.py',
                'unitraj/datasets/common_utils.py', 'unitraj/configs/config.yaml', 'unitraj/configs/method/autobot.yaml'):
        got = sha256_file(os.path.join(unitraj_root, rel))
        if bound.get(rel) != got:
            raise InvariantFailed('bound source %s: expected %s, found %s' % (rel, bound.get(rel), got))
    if bound['unitraj/models/autobot/autobot.py'] != AUTOBOT_SHA256:
        raise InvariantFailed('autobot.py binding is not the seed-2 one')
    install_namespace(unitraj_root, ('unitraj', 'unitraj.datasets', 'unitraj.utils', 'unitraj.models',
                                     'unitraj.models.base_model', 'unitraj.models.autobot'))
    return importlib.import_module('unitraj.models.autobot.autobot')


def load_checkpoint_model(unitraj_root, bound, ckpt_path, ckpt_sha256, device, matmul_precision, deterministic=True):
    """Server side: AutoBotEgo(config) from the bound YAMLs, strict load of the checkpoint state_dict."""
    if matmul_precision not in MATMUL_CHOICES:
        raise SystemExit('--matmul-precision must be given explicitly: %s' % (MATMUL_CHOICES,))
    got = sha256_file(ckpt_path)
    if got != ckpt_sha256:
        raise InvariantFailed('checkpoint SHA %s != %s' % (got, ckpt_sha256))
    import torch
    from omegaconf import OmegaConf
    torch.set_float32_matmul_precision(matmul_precision)
    if deterministic:
        torch.backends.cudnn.deterministic = True
        torch.backends.cudnn.benchmark = False
        torch.use_deterministic_algorithms(True, warn_only=False)
    mod = install_unitraj(unitraj_root, bound)
    base = OmegaConf.load(os.path.join(unitraj_root, 'unitraj/configs/config.yaml'))
    method = OmegaConf.load(os.path.join(unitraj_root, 'unitraj/configs/method/autobot.yaml'))
    OmegaConf.set_struct(base, False)
    base.method = method
    cfg = OmegaConf.merge(base, method)
    model = mod.AutoBotEgo(config=cfg)
    ck = torch.load(ckpt_path, map_location='cpu', weights_only=False)  # our own training checkpoint (rev11 publisher)
    missing, unexpected = model.load_state_dict(ck['state_dict'], strict=True)
    meta = ck.get('cl89_meta', {})
    identity = {'checkpoint_sha256': got, 'checkpoint_path': ckpt_path, 'epoch_completed': meta.get('epoch_completed'),
                'run_id': meta.get('run_id'), 'global_step': meta.get('global_step'),
                'autobot_sha256': AUTOBOT_SHA256, 'matmul_precision': matmul_precision, 'deterministic': deterministic,
                'device': str(device), 'torch': torch.__version__, 'cuda': torch.version.cuda,
                'cudnn': torch.backends.cudnn.version(),
                'config_fingerprint': hashlib.sha256(OmegaConf.to_yaml(cfg).encode()).hexdigest()}
    del ck
    return LabelFreeAutoBot(model, device, identity)
