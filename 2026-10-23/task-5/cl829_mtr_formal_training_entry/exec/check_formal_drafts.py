"""Check the six held drafts against the dispatch's literal scientific settings."""

import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
EXPECTED = {'max_epochs': 40, 'train_batch_size': 64, 'accumulate_grad_batches': 4,
            'deterministic': True, 'benchmark': False, 'train_shuffle': False, 'drop_last': False,
            'precision': '32-true', 'float32_matmul_precision': 'medium', 'learning_rate': 0.0001,
            'lr_scale_with_batch': False, 'multistep_lr_adapter': 'drop_verbose_keyword_v1'}


def main():
    root = HERE / 'formal_drafts_v2'
    manifest = json.loads((root / 'DRAFT_MANIFEST.json').read_bytes())
    expected_pairs = {(dataset, seed) for dataset in ('womd', 'nuplan') for seed in (20261006, 20261007, 20261008)}
    if len(manifest) != 6 or {(row['dataset'], row['seed']) for row in manifest} != expected_pairs:
        raise ValueError('The six dataset/seed drafts are not complete and unique')
    exceptions = json.loads((HERE / 'ENV118_CANDIDATE_EXACT_EXCEPTIONS.json').read_bytes())
    card = json.loads((HERE / 'records/formal_card1_142/card.json').read_bytes())
    for row in manifest:
        path = root / row['file']
        if hashlib.sha256(path.read_bytes()).hexdigest() != row['sha256']:
            raise ValueError('A generated draft changed')
        document = json.loads(path.read_bytes())
        values = {name: item['value'] for name, item in document['fields'].items()}
        different = {name: {'observed': values[name], 'expected': value} for name, value in EXPECTED.items()
                     if type(values[name]) is not type(value) or values[name] != value}
        if different:
            raise ValueError('Scientific draft settings differ: ' + repr(different))
        seed = row['seed']
        if values['data_order_seed'] != seed or values['seed'] != seed or values['required_process_env']['PYTHONHASHSEED'] != str(seed):
            raise ValueError('Training and order/hash seeds disagree')
        if (document['mtr']['reference_backward'] is not False or document['mtr']['purpose'] != 'formal'
                or values['formal_run_application'] != '__PENDING_DECISION__'
                or document['status'] != 'CL829_FORMAL_DRAFT_HOLD_NOT_LAUNCHABLE'):
            raise ValueError('A draft is not explicitly held or selects the wrong backward')
        if row['dataset'] == 'womd' and values['approved_environment_exceptions'] != exceptions:
            raise ValueError('118 draft exception entries differ from the approved exact table')
        if row['dataset'] == 'nuplan' and (values['required_process_env']['CUDA_VISIBLE_DEVICES'] != card['uuid'] or values['gpu_bus_id'] != card['pci_bus_id']):
            raise ValueError('nuPlan draft is not bound to physical whole GPU 1')
        print('FORMAL_DRAFT_CHECK', json.dumps({'file': row['file'], 'settings': EXPECTED, 'seed': seed,
              'native_backward': True, 'launch_application_pending': True, 'result': 'PASS'}, sort_keys=True))


if __name__ == '__main__':
    main()
