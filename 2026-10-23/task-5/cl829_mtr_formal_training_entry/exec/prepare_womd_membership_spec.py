"""Bind the WOMD physical mapping to CL213 v2 and completed CL722 products."""

import json
from pathlib import Path

from reference_order import file_sha256


ROOT = Path('/home/thsxw/cl722_supp06_20261129')
OLD = Path('/home/thsxw/cl417_evo_relocated/womd_train/cache_v2')
V2 = Path('/home/thsxw/womd_training/cl213/restart_v2')
BINDING_SHA = '9c12bbdbb28e006afd42755215b92f2ec3dc4f346a4a6ad904674fef1f24a90f'


def build(configs, published):
    summary = json.loads((ROOT / 'training_identity_disclosure/summary.json').read_bytes())
    if len(summary['shards']) != 100 or any(row['cl211_only_keys'] for row in summary['shards']):
        raise ValueError('The bound attribution has not established complete CL211 membership')
    binding = ROOT / 'build_bindings.json'
    if file_sha256(binding) != BINDING_SHA:
        raise ValueError('CL722 WOMD build binding differs')
    specifications = {item['shard']: item for item in json.loads(binding.read_bytes())['work']}
    roots = configs[0]['train_roots']
    if len(specifications) != 100 or len(roots) != 100:
        raise ValueError('The required hundred WOMD roots are unavailable')
    list_bindings = {}
    for config in configs:
        if (config['train_roots'] != roots or config['seed'] != config['data_order_seed']
                or config['train_shuffle'] is not False):
            raise ValueError('CL213 v2 roots or seed order differs')
        frozen = config['frozen_root_record']
        frozen_path = Path(frozen['path'])
        if not frozen_path.is_relative_to(V2 / config['run_identity'] / 'frozen'):
            raise ValueError('Reference root record outside the authorized v2 directory')
        if file_sha256(frozen_path) != frozen['sha256']:
            raise ValueError('CL213 frozen root record differs')
        for row in json.loads(frozen_path.read_bytes())['roots']:
            name, digest = row['root_id'], row['file_list_sha256']
            if list_bindings.setdefault(name, digest) != digest:
                raise ValueError('CL213 seeds disagree on a reference input list')
    paired = []
    total_mtr = 0
    for reference in roots:
        root_id = reference['root_id']
        if not root_id.startswith('training-'):
            raise ValueError('Unexpected reference root identity')
        shard = root_id.removeprefix('training-')
        specification = specifications[shard]
        if reference['h_count'] != specification['identity_rows']:
            raise ValueError('CL211 and formal reference root counts disagree')
        current = ROOT / 'products' / shard
        certificate = current / 'complete.json'
        receipt = json.loads(certificate.read_bytes())
        if receipt['scope_sha256'] != BINDING_SHA or receipt['label'] != shard:
            raise ValueError('Unexpected CL722 WOMD certificate')
        files = receipt['pack']['files']
        h5_path = current / 'lzf/0.h5'
        if h5_path.stat().st_size != files['0.h5']['bytes']:
            raise ValueError('MTR H5 size differs from its certificate')
        total_mtr += receipt['build']['mtr_count']
        paired.append({'reference': {**reference, 'h5_path': str(OLD / root_id / '0.h5'),
                       'file_list_path': str(OLD / root_id / 'file_list.pkl'),
                       'file_list_sha256': list_bindings[root_id]},
                       'mtr': {'h5_path': str(h5_path), 'artifact_sha256': files['0.h5']['sha256'],
                               'file_list_path': str(current / 'lzf/file_list.pkl'),
                               'file_list_sha256': files['file_list.pkl']['sha256']},
                       'certificate': {'path': str(certificate), 'sha256': file_sha256(certificate)}})
    if sum(row['h_count'] for row in roots) != 486484 or total_mtr != 486991:
        raise ValueError('WOMD populations differ from the dispatch and completed build')
    return {'dataset': 'womd', 'roots': paired,
            'reference_orders': {str(config['seed']): {'data_order_seed': config['data_order_seed'],
                'config_sha256': config['config_sha256'],
                'reference_manifest_sha256': published.get(str(config['seed']))} for config in configs},
            'attribution_summary_sha256': file_sha256(ROOT / 'training_identity_disclosure/summary.json')}
