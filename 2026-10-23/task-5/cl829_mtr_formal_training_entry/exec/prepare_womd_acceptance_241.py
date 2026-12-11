"""Bind existing CL829 evidence for the bounded 241 WOMD segment."""
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
TASK = ROOT.parent
SOURCE = '/home/thsxw/cl870_mtr_5090_short/src'
PRODUCT = Path('/home/thsxw/cl722_supp06_20261129/products')


def sha(path):
    digest = hashlib.sha256()
    with path.open('rb') as handle:
        for block in iter(lambda: handle.read(2**20), b''):
            digest.update(block)
    return digest.hexdigest()


def encode(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()


def write(path, data):
    with path.open('xb') as handle:
        handle.write(data)
    return {'path': str(path), 'sha256': sha(path)}


def main():
    packet = json.loads((ROOT / 'staged_inputs.json').read_bytes())
    document, options = packet['config'], packet['config']['mtr']
    fields = document['fields']
    roots, frozen = [], []
    for pair in packet['membership_spec']['roots']:
        ref, mtr, cert = (pair[key] for key in ('reference', 'mtr', 'certificate'))
        path = Path(mtr['h5_path']).parent
        if not path.is_relative_to(PRODUCT) or sha(Path(cert['path'])) != cert['sha256']:
            raise ValueError(f'Product certificate differs: {path}')
        root_id, digest = ref['root_id'], mtr['artifact_sha256']
        roots.append({'root_id': root_id, 'artifact_sha256': digest, 'h5_dir': str(path),
                      'h_count': ref['h_count'], 'train_data_path': str(path),
                      'max_data_num': ref['h_count'], 'starting_frame': ref['starting_frame']})
        frozen.append({'root_id': root_id, 'artifact_sha256': digest, 'h5_name': '0.h5',
                       'file_list_sha256': mtr['file_list_sha256'], 'acceptance': {'state': 'ACCEPTED', 'basis': cert}})
    order = packet['order']
    keys = ('root_id', 'artifact_sha256', 'h5_name', 'record_key')
    digest = hashlib.sha256()
    seen = 0
    membership = ROOT / 'entry_membership.jsonl'
    with Path(order['path']).open('rb') as source, membership.open('xb') as out:
        for line in source:
            digest.update(line)
            row = json.loads(line)
            out.write((json.dumps({k: row[k] for k in keys}, ensure_ascii=False, sort_keys=True) + '\n').encode())
            seen += 1
    if digest.hexdigest() != order['sha256'] or seen != sum(row['h_count'] for row in roots):
        raise ValueError('The accepted WOMD order differs')
    membership_row = {'path': str(membership), 'sha256': sha(membership)}
    root_row = write(ROOT / 'frozen_roots.json', encode({'roots': frozen}))
    indices = write(ROOT / 'segment_indices.json', encode(list(range(512))))
    attempt = 'cl829-womd-241-segment-a'
    registration = write(ROOT / 'registration.json', encode({
        'identity': 'cl829-womd-241-segment', 'dataset': 'womd', 'seed': 20261006,
        'purpose': 'acceptance', 'attempt_ids': [attempt], 'approved_restart_bases': [],
    }))
    observed = packet['observed']
    python = observed['PYTHON_241']
    for name, digest in packet['source_overrides'].items():
        fields['bound_source_sha256']['value'][name] = digest
    entry_hashes = {path.name: sha(path) for path in sorted((ROOT / 'entry').glob('*.py'))}
    env = fields['required_process_env']['value']
    env['CUDA_VISIBLE_DEVICES'] = 'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
    exceptions = ROOT / 'ENV241_CANDIDATE_EXACT_EXCEPTIONS.json'
    if sha(exceptions) != 'fe32c86efa815d4ee6d98da1c28bcd114f6a511cd2cc40fe7a2923ca8c80923b':
        raise ValueError('Accepted environment table differs')
    values = {'approved_environment_exceptions': json.loads(exceptions.read_bytes()),
              'interpreter_path': python['executable'], 'site_pth_bindings': {
                  'purelib': python['purelib'], 'files': {k: v['sha256'] for k, v in python['pth'].items()}},
              'entry_code_sha256': entry_hashes, 'unitraj_root': SOURCE, 'train_roots': roots,
              'cache_path': str(PRODUCT), 'run_identity': attempt, 'write_domain': str(ROOT),
              'output_dir': str(ROOT / 'segment_a'), 'gpu_bus_id': '00000000:02:00.0',
              'load_num_workers': 8, 'frozen_h_manifest': membership_row, 'frozen_root_record': root_row,
              'segment': {'max_epochs': 2, 'compare_checkpoint_epochs': [1, 2], 'sample_indices_file': indices}}
    for name, old in (('upstream_config_yaml', 'config.yaml'), ('method_yaml', 'method/MTR.yaml')):
        rel = 'unitraj/configs/' + old
        values[name] = {'path': f'{SOURCE}/{rel}', 'sha256': fields['bound_source_sha256']['value'][rel]}
    for name, value in values.items():
        fields[name]['value'] = value
    options.update(purpose='acceptance', dataset='womd', registered_identity='cl829-womd-241-segment',
                   registration=registration, anchors=packet['anchors'], order=order,
                   mount=None, extra_purelib=python['read_only_roots'], replica=None, reference_backward=True,
                   mount_status_path=str(ROOT / 'mount_status.json'))
    document['status'] = 'CL829_WOMD_241_ACCEPTANCE_SEGMENT'
    print(json.dumps({'config': write(ROOT / 'segment_a.json', encode(document)),
                      'frozen_projected_membership': membership_row, 'roots': root_row, 'rows': seen}, sort_keys=True))


if __name__ == '__main__':
    main()
