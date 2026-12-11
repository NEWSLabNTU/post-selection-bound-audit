"""Build the 243 membership input from CL722 certificates and reference configs."""

import json
from pathlib import Path

from reference_order import file_sha256


ROOT = Path('/mnt/disk1/thsxw/cl722_supp06_20261129')
FIRST = Path('/mnt/disk1/thsxw/cl722_supp04_20261129')
REFERENCE = Path('/mnt/disk1/thsxw/cl447_wayformer_h5/h5')


def build(configs):
    binding = ROOT / 'build_bindings.json'
    if file_sha256(binding) != '12070f48c2f491a09eca143988b9e982b89838c9b5dd3839a78854098158f036':
        raise ValueError('CL722 nuPlan build binding differs')
    build_config = json.loads(binding.read_bytes())
    references = {row['batch']: row['wayformer'] for row in build_config['work']}
    roots = configs[0]['roots']
    if any(config['roots'] != roots or config['data_order_seed'] != config['seed']
           or config['train_shuffle'] is not False for config in configs):
        raise ValueError('Reference configs disagree on roots or the registered order policy')
    paired = []
    for index, root in enumerate(roots, 1):
        label = f'train-s02-batch-{index:04d}'
        reference = REFERENCE / root['root_id']
        if index == 1:
            certificate = FIRST / 'repack_result.json'
            receipt = json.loads(certificate.read_bytes())
            files = receipt['files']['lzf768']
            current = FIRST / 'lzf768'
            expected_list = 'c19fa662cefd2d767f234c490a85bcac413a222a2cf2f0438816a12a48de6e4c'
        else:
            certificate = ROOT / 'products' / label / 'complete.json'
            receipt = json.loads(certificate.read_bytes())
            if receipt['scope_sha256'] != file_sha256(binding) or receipt['label'] != label:
                raise ValueError('Unexpected CL722 nuPlan completion certificate')
            files = receipt['pack']['files']
            current = ROOT / 'products' / label / 'lzf'
            expected = references[label]
            if Path(expected['path']) != reference / 'file_list.pkl':
                raise ValueError('Reference list path differs from the accepted build binding')
            expected_list = expected['sha256']
        if (current / '0.h5').stat().st_size != files['0.h5']['bytes']:
            raise ValueError('MTR input file size differs from its CL722 certificate')
        paired.append({'reference': {**root, 'h5_path': str(reference / '0.h5'),
                       'file_list_path': str(reference / 'file_list.pkl'), 'file_list_sha256': expected_list},
                       'mtr': {'h5_path': str(current / '0.h5'), 'artifact_sha256': files['0.h5']['sha256'],
                       'file_list_path': str(current / 'file_list.pkl'), 'file_list_sha256': files['file_list.pkl']['sha256']},
                       'certificate': {'path': str(certificate), 'sha256': file_sha256(certificate)}})
    if len(paired) != 20 or sum(pair['reference']['h_count'] for pair in paired) != 705832:
        raise ValueError('Reference population differs from the dispatch')
    return {'dataset': 'nuplan', 'roots': paired,
            'reference_orders': {str(config['seed']): {'data_order_seed': config['data_order_seed'],
                'config_sha256': config['config_sha256']} for config in configs}}
