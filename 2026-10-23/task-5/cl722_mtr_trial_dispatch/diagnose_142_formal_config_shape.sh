nvidia-smi -L
set -eu
timeout 20s /usr/bin/python3 -I -S -B - <<'PY'
import json
from pathlib import Path

cfg = Path('/tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261008-v1.json')
fields = json.loads(cfg.read_text(encoding='utf-8'))['fields']
for name in ('train_roots', 'frozen_root_record', 'upstream_config_yaml', 'method_yaml',
             'bound_source_sha256', 'seed', 'float32_matmul_precision', 'benchmark', 'deterministic'):
    value = fields[name]
    info = {'type': type(value).__name__}
    if isinstance(value, dict):
        info['keys'] = list(value)[:8]
        info['value_type'] = type(value.get('value')).__name__
        if isinstance(value.get('value'), list) and value['value']:
            info['value_first_type'] = type(value['value'][0]).__name__
            if isinstance(value['value'][0], dict):
                info['value_first_keys'] = list(value['value'][0])
    elif isinstance(value, str):
        info['value'] = value[:120]
    elif isinstance(value, list) and value:
        info['first_type'] = type(value[0]).__name__
        if isinstance(value[0], dict):
            info['first_keys'] = list(value[0])
    print('CONFIG_SHAPE', name, json.dumps(info, sort_keys=True))
PY
