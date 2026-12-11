import importlib.util
import json
from pathlib import Path

import numpy as np
import torch

V6 = Path('/mnt/c/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/vae_source_investigation_v6/check_z_stats_binding.py')
OUT = Path('/mnt/c/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/vae_source_investigation_v7/Z_STATS_MINI_SPLIT_RESULT.json')

spec = importlib.util.spec_from_file_location('v6_binding', V6)
v6 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v6)


def main():
    expected = {
        str(v6.CURRENT): '2006c18213da648f06d0cca11e6dda80844906ab33a054d2ca5b4129dc2f0d30',
        str(v6.CONTROL): '9918138beece445613918bc2c2e9528df3ef8837844347a47e8f15dff96300a9',
        str(v6.TRAJS): '209f27948cf6a90f3266744ccc45cd16a4a71b17bd6bdf8374b3106773d06773',
        str(v6.TARGET): '13edb8f53390f02a9aae2d5d3186dce0ef8666d9a6f501853ef5447d1fa7a2b9',
    }
    actual = {p: v6.sha256(Path(p)) for p in expected}
    if actual != expected:
        raise RuntimeError({'expected': expected, 'actual': actual})
    arr = np.load(v6.TRAJS, allow_pickle=False)
    if arr.shape != (1460, 30, 2) or not np.isfinite(arr).all():
        raise RuntimeError({'shape': arr.shape, 'finite': bool(np.isfinite(arr).all())})
    target = v6.tensor_dict(v6.TARGET)
    subsets = {'train_prefix_1195': arr[:1195], 'val_suffix_265': arr[1195:]}
    encoders = {'current_2006': v6.CURRENT, 'control_9918': v6.CONTROL}
    result = {'hashes': actual, 'subsets': {}, 'target': {'mean': target['mean'].tolist(), 'std': target['std'].tolist()}}
    for subset_name, data in subsets.items():
        x = torch.from_numpy(data.astype(np.float32, copy=False))
        result['subsets'][subset_name] = {'n': len(data), 'encoders': {}}
        for encoder_name, path in encoders.items():
            result['subsets'][subset_name]['encoders'][encoder_name] = {
                name: v6.compare(pair, target['mean'], target['std'])
                for name, pair in v6.stats_for(path, x).items()
            }
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    summary = {}
    for subset, block in result['subsets'].items():
        summary[subset] = {enc: {name: row['classification'] for name, row in candidates.items()} for enc, candidates in block['encoders'].items()}
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
