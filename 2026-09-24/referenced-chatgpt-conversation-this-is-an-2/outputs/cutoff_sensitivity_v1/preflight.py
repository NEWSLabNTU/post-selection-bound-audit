"""Read-only validation before the predefined sensitivity run."""
import hashlib
import json
from pathlib import Path

here = Path(__file__).resolve().parent
root = Path.cwd()
design = json.loads((here / 'panel_manifest.json').read_text(encoding='utf-8'))
ids = json.loads((here / 'scene_ids.json').read_text(encoding='utf-8'))
assert len(ids) == len(set(ids)) == 12
assert set(ids) == {r['scene_id'] for r in design['rows']}

def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024*1024), b''):
            h.update(chunk)
    return h.hexdigest()

reference = json.loads((root / 'diagnostic_r2_cloud_replay_v1/run_manifest.json').read_text())
assert sha(root / 'output/wayformer.skill_only/version_3/checkpoints/epoch=64-val_loss=0.1399.ckpt') == reference['checkpoint_sha256']
assert sha(root / 'pth/trajectory_vae_8d_best.pth') == reference['vae_sha256']
for file, value in reference['code_sha256'].items():
    assert sha(root / file) == value, f'Source changed: {file}'
for row in design['rows']:
    assert sha(root / 'diagnostic_pools_val_v1' / (row['scene_id']+'.npz')) == row['pool_sha256']
    assert sha(root / row['reference_40_path']) == row['reference_40_sha256']
    assert row['r2_full'] <= design['exact_limit']

import numpy as np
import torch
import pytorch_lightning as pl
assert np.__version__ == '2.0.2'
assert torch.__version__ == '2.7.1+cu118'
assert pl.__version__ == '2.6.0'
assert torch.cuda.is_available()
print('Preflight passed: 12 scenes; checkpoint, VAE, code, pools and cutoff40 references match.', flush=True)
print('GPU:', torch.cuda.get_device_name(0), flush=True)
print('Exact r2 unique forward calls across cutoff60/full:', design['total_new_r2_unique_forward_calls'], flush=True)
