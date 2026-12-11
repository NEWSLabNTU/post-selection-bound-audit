#!/usr/bin/env bash
set -eu
nvidia-smi -L
exec /usr/bin/python3 -I -S -B - <<'CL788_PY'
import datetime
import hashlib
import importlib.metadata
import json
from pathlib import Path

root = Path('/tmp3/thsxw_wf/formal_v3_2')
state = json.loads((root / 'daemon_state.json').read_bytes())
print('OBSERVED', datetime.datetime.now().astimezone().isoformat())
for seed in (20261006, 20261007, 20261008):
    run = 'formal-s%d-v1' % seed
    config_path = root / 'configs' / (run + '.json')
    row = state.get('runs', {}).get(run, {})
    if row.get('config') != str(config_path):
        print('CONFIG_PATH_UNRESOLVED', seed, row.get('config'), str(config_path))
        continue
    raw = config_path.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    if sha != row.get('config_sha256'):
        raise ValueError('launch config SHA differs from daemon state')
    config = json.loads(raw)
    chosen = ('unitraj_root', 'upstream_config_yaml', 'method_yaml', 'bound_source_sha256',
              'interpreter_path', 'site_pth_bindings', 'bound_import_sha256', 'seed', 'learning_rate',
              'train_batch_size', 'required_process_env')
    print('CONFIG', seed, config_path, sha, json.dumps({k: config[k] for k in chosen}, sort_keys=True))

wanted = {'torch', 'pytorch-lightning', 'lightning-fabric', 'numpy', 'omegaconf', 'h5py',
          'einops', 'wandb', 'matplotlib', 'pillow', 'scipy', 'torchmetrics',
          'metadrive-simulator', 'scenarionet', 'hydra-core', 'tqdm'}
site = Path('/home/thsxw/cl464/venv310/lib/python3.10/site-packages')
for dist in sorted(importlib.metadata.distributions(path=[str(site)]), key=lambda d: d.metadata['Name']):
    name = dist.metadata['Name'].lower().replace('_', '-')
    if name in wanted:
        raw = (dist.read_text('RECORD') or '').encode()
        print('DISTRIBUTION', name, dist.version, hashlib.sha256(raw).hexdigest())
CL788_PY
