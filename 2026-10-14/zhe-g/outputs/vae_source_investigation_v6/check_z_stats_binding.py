import hashlib
import json
import platform
from pathlib import Path

import numpy as np
import torch
from torch import nn


CURRENT = Path('/home/thsxw/real-Skillformer-master/real-Skillformer-master/pth/trajectory_vae_8d_best.pth')
CONTROL = Path('/home/thsxw/real-Skillformer/pth/trajectory_vae_8d_best.pth')
TRAJS = Path('/home/thsxw/real-Skillformer-master/real-Skillformer-master/traj_data/ego_trajs.npy')
TARGET = Path('/home/thsxw/real-Skillformer-master/real-Skillformer-master/z_stats.pt')
OUT = Path('/mnt/c/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/vae_source_investigation_v6/Z_STATS_BINDING_RESULT.json')


def sha256(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


class EncoderOnly(nn.Module):
    def __init__(self):
        super().__init__()
        self.encoder = nn.Sequential(
            nn.Linear(60, 128), nn.LayerNorm(128), nn.ReLU(),
            nn.Linear(128, 128), nn.LayerNorm(128), nn.ReLU(),
            nn.Linear(128, 16),
        )

    def forward(self, x):
        packed = self.encoder(x.reshape(x.shape[0], -1))
        return torch.chunk(packed, 2, dim=-1)


def tensor_dict(path):
    obj = torch.load(path, map_location='cpu', weights_only=True)
    if not isinstance(obj, dict) or not all(torch.is_tensor(v) for v in obj.values()):
        raise TypeError(f'Unexpected tensor container: {path}')
    return obj


def stats_for(weight_path, x):
    full = tensor_dict(weight_path)
    expected = EncoderOnly().state_dict()
    enc = {k: v for k, v in full.items() if k.startswith('encoder.')}
    if set(enc) != set(expected):
        raise RuntimeError({'missing': sorted(set(expected) - set(enc)), 'extra': sorted(set(enc) - set(expected))})
    model = EncoderOnly().eval()
    model.load_state_dict(enc, strict=True)
    with torch.no_grad():
        mu, logvar = model(x)
    mean = mu.mean(dim=0)
    candidates = {
        'mu_sample': (mean, mu.std(dim=0, correction=1)),
        'mu_population': (mean, mu.std(dim=0, correction=0)),
        'posterior_mixture_population': (
            mean,
            torch.sqrt(torch.mean(torch.exp(logvar) + (mu - mean) ** 2, dim=0)),
        ),
    }
    return candidates


def compare(pair, target_mean, target_std):
    got = torch.cat(pair).to(torch.float64)
    target = torch.cat((target_mean, target_std)).to(torch.float64)
    absdiff = torch.abs(got - target)
    reldiff = absdiff / torch.clamp(torch.abs(target), min=torch.finfo(torch.float64).tiny)
    max_abs = float(absdiff.max())
    max_rel = float(reldiff.max())
    strong = bool(torch.all(absdiff <= 5e-7) and torch.all(reldiff <= 5e-6))
    compatible = bool(torch.all(absdiff <= 1e-5) and torch.all(reldiff <= 1e-4))
    return {
        'mean': pair[0].tolist(), 'std': pair[1].tolist(),
        'max_abs_diff': max_abs, 'max_rel_diff': max_rel,
        'classification': 'strong_match' if strong else ('numerically_compatible' if compatible else 'no_match'),
    }


def main():
    expected = {
        str(CURRENT): '2006c18213da648f06d0cca11e6dda80844906ab33a054d2ca5b4129dc2f0d30',
        str(CONTROL): '9918138beece445613918bc2c2e9528df3ef8837844347a47e8f15dff96300a9',
        str(TRAJS): '209f27948cf6a90f3266744ccc45cd16a4a71b17bd6bdf8374b3106773d06773',
        str(TARGET): '13edb8f53390f02a9aae2d5d3186dce0ef8666d9a6f501853ef5447d1fa7a2b9',
    }
    actual = {p: sha256(Path(p)) for p in expected}
    if actual != expected:
        raise RuntimeError({'expected': expected, 'actual': actual})
    arr = np.load(TRAJS, allow_pickle=False)
    if arr.shape != (1460, 30, 2) or not np.isfinite(arr).all():
        raise RuntimeError({'shape': arr.shape, 'finite': bool(np.isfinite(arr).all())})
    x = torch.from_numpy(arr.astype(np.float32, copy=False))
    target = tensor_dict(TARGET)
    if set(target) != {'mean', 'std'} or tuple(target['mean'].shape) != (8,) or tuple(target['std'].shape) != (8,):
        raise RuntimeError({'target_keys': sorted(target), 'shapes': {k: list(v.shape) for k, v in target.items()}})
    result = {
        'environment': {'python': platform.python_version(), 'torch': torch.__version__, 'numpy': np.__version__, 'device': 'cpu', 'dtype': 'float32'},
        'hashes': actual,
        'input_shape': list(arr.shape),
        'target': {'mean': target['mean'].tolist(), 'std': target['std'].tolist()},
        'encoders': {},
    }
    for label, path in [('current_2006', CURRENT), ('control_9918', CONTROL)]:
        result['encoders'][label] = {
            name: compare(pair, target['mean'], target['std'])
            for name, pair in stats_for(path, x).items()
        }
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({label: {name: item['classification'] for name, item in rows.items()} for label, rows in result['encoders'].items()}, indent=2))


if __name__ == '__main__':
    main()
