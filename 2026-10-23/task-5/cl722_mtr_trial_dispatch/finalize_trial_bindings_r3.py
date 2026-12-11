"""Finalize the 142 plan after receiving the PC's verified transfer receipt."""
import argparse
import hashlib
import json
from pathlib import Path

from trial_formal_config import formal_fields
from trial_guard import (TASK, WF_CACHE, active_wayformer, confined, file_facts, file_sha,
                         read_bound, require_memory_envelope)
from trial_guard_r3 import require_idle_mig


def certificate(path, expected, check_bytes):
    facts = file_facts(path)
    if check_bytes and file_sha(path) != expected:
        raise ValueError(f'input SHA-256 changed: {path.name}')
    if facts != file_facts(path):
        raise ValueError(f'input identity changed during certification: {path.name}')
    return {'expected_sha256': expected, 'certificate': {'sha256': expected, 'facts': facts}}


def build_plan(preparation):
    runner = active_wayformer()
    config = Path(runner['config'])
    wf = formal_fields(config, runner['config_sha256'])
    product = next(row for row in wf['train_roots'] if row['h5_dir'] == str(WF_CACHE))
    roots_bind = wf['frozen_root_record']
    roots_path = confined(Path(roots_bind['path']), Path('/tmp3/thsxw_wf/formal_v3_2/frozen'))
    roots = read_bound(roots_path, roots_bind['sha256'])['roots']
    entry = next(row for row in roots if row['root_id'] == product['root_id'])
    if entry['artifact_sha256'] != product['artifact_sha256'] or entry['acceptance']['state'] != 'ACCEPTED':
        raise ValueError('Wayformer batch 0001 provenance differs between the formal config and root record')
    mtr_expected = preparation.pop('relay_confirmed')
    arguments = {
        'MTR': (TASK, {name: pointer['sha256'] for name, pointer in mtr_expected.items()}),
        'Wayformer': (WF_CACHE, {'0.h5': entry['artifact_sha256'], 'file_list.pkl': entry['file_list_sha256']}),
    }
    result = {}
    for model, (root, names) in arguments.items():
        result[model] = {}
        for name, expected in names.items():
            path = confined(root / name, root)
            result[model][name] = certificate(path, expected, check_bytes=name == 'file_list.pkl')
            if model == 'MTR' and path.stat().st_size != mtr_expected[name]['bytes']:
                raise ValueError(f'MTR transferred product did not retain its verified length: {name}')
            if model == 'Wayformer' and name == '0.h5' and file_facts(path)['ctime_ns'] > config.stat().st_mtime_ns:
                raise ValueError('Wayformer HDF5 content identity changed after its formal config was recorded')
    preparation['products'] = result
    for setting in preparation['memory'].values():
        require_memory_envelope(setting)
    mig = require_idle_mig(preparation['mig_uuid'])
    if mig['nvidia_smi_mig_total_mib'] != preparation['mig_total_mib']:
        raise ValueError(f'GPU 0 MIG capacity changed: {mig}')
    preparation['mig_total_mib'] = mig['nvidia_smi_mig_total_mib']
    preparation['gpu0_selected_smi'] = mig['gpu0_selected_smi']
    print(json.dumps({'wayformer_state': runner, 'mig': mig}, sort_keys=True))
    return preparation


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('metadata_sha256')
    args = parser.parse_args()
    if Path.cwd() != TASK:
        raise ValueError('binding setup must run from the task directory')
    plan = build_plan(read_bound(TASK / 'trial_prepare_metadata.json', args.metadata_sha256))
    output = TASK / 'trial_input_plan.json'
    raw = (json.dumps(plan, indent=2, sort_keys=True) + '\n').encode('utf-8')
    with output.open('xb') as target:
        target.write(raw)
    print(f'TRIAL_PLAN_SHA256 {hashlib.sha256(raw).hexdigest()}')


if __name__ == '__main__':
    main()
