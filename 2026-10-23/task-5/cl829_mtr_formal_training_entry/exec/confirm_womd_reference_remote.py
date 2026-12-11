"""Confirm bound CL213 v2 configs and the reference-order inputs on 241."""

import json
from pathlib import Path

import numpy as np


def out(marker, record):
    print(marker, json.dumps(record, sort_keys=True), flush=True)


def confirm(configurations, expected_order):
    base = Path('/home/thsxw/womd_training/cl213/restart_v2')
    caches = Path('/home/thsxw/cl417_evo_relocated/womd_train/cache_v2')
    seed_one = configurations[0]
    code = Path(seed_one['unitraj_root']) / 'unitraj/datasets/base_dataset.py'
    expected = seed_one['base_dataset_sha256']
    actual = file_sha256(code)
    out('AUTOBOT_BOUND_DATASET_SOURCE', {'path': str(code), 'expected_sha256': expected, 'observed_sha256': actual})
    if actual != expected:
        raise ValueError('CL213 dataset source binding differs')
    matches = [(n, row) for n, row in enumerate(code.read_text().splitlines(), 1)
               if 'def get_data_list(' in row or 'np.random.shuffle(data_list)' in row]
    if not any('np.random.shuffle(data_list)' in row for _, row in matches):
        raise ValueError('Bound reference shuffle is missing')
    out('AUTOBOT_ORDER_SOURCE_LINES', matches)

    root_bindings = {}
    for cfg in configurations:
        name = cfg['run_identity']
        path = base / name / 'configs' / (name + '.json')
        observed = file_sha256(path) if path.is_file() else None
        out('AUTOBOT_CONFIG_CONFIRM', {'path': str(path), 'observed_sha256': observed,
                                      'local_sha256': cfg['config_sha256'], 'seed': cfg['seed'],
                                      'using_local_fallback': observed is None})
        if observed is not None:
            fields = json.loads(path.read_bytes())['fields']
            for field in ('seed', 'data_order_seed', 'train_shuffle', 'train_roots'):
                if fields[field]['value'] != cfg[field]:
                    raise ValueError(f'{name}: actual and bound reference configs disagree on {field}')
        frozen = cfg['frozen_root_record']
        frozen_path = Path(frozen['path'])
        if not frozen_path.is_relative_to(base / name / 'frozen'):
            raise ValueError('Frozen roots are outside the authorized CL213 v2 directory')
        if frozen_path.is_file():
            if file_sha256(frozen_path) != frozen['sha256']:
                raise ValueError('CL213 frozen root record digest differs')
            receipts = json.loads(frozen_path.read_bytes())['roots']
            for row in receipts:
                root_id, digest = row['root_id'], row['file_list_sha256']
                if root_bindings.setdefault(root_id, digest) != digest:
                    raise ValueError('CL213 seeds bind different reference file lists')

    roots = []
    for root in seed_one['train_roots']:
        name = root['root_id']
        if not name.startswith('training-') or not name.removeprefix('training-').isdigit():
            raise ValueError('Unexpected WOMD training root')
        keys, digest = read_root_manifest(caches / name / 'file_list.pkl', root_bindings.get(name))
        roots.append({**root, 'keys': keys})
        out('AUTOBOT_LIST', {'root': name, 'observed_sha256': digest, 'expected_sha256': root_bindings.get(name),
                            'observed_count': len(keys), 'expected_count': root['h_count']})

    for cfg in configurations:
        if (cfg['train_roots'] != seed_one['train_roots'] or cfg['data_order_seed'] != cfg['seed']
                or cfg['train_shuffle'] is not False):
            raise ValueError('CL213 order configuration differs from the ruling')
        seed = cfg['seed']
        observed = hashlib.sha256()
        count = 0
        for row in replay(roots, seed, np):
            observed.update(canonical_line(row))
            count += 1
        expected = expected_order.get(str(seed))
        out('AUTOBOT_ORDER_REPLAY', {'seed': seed, 'numpy': np.__version__, 'roots': len(roots),
                                     'records': count, 'observed_sha256': observed.hexdigest(),
                                     'expected_published_sha256': expected})
        if (count != 486484 or len(roots) != 100 or
                (expected is not None and observed.hexdigest() != expected)):
            raise ValueError('CL213 reference order does not match published evidence')
