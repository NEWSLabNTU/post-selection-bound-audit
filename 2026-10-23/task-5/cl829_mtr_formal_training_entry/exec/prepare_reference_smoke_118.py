"""Prepare new deterministic-backward smoke starts without changing the native smoke."""

import hashlib
import json
import os
import sys
from pathlib import Path


ROOT = Path('/home/thsxw/mtr_formal_118/smoke_v1')
SHARE = Path('/home/thsxw/labdrive_home/mtr_formal')
BASE_SHA = 'c3446f602e9bf60c59b6a87d76c544b23380a9ec2c89116c0b3da724c84fc21c'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path, value):
    with path.open('x', encoding='utf-8') as handle:
        json.dump(value, handle, sort_keys=True, indent=2)
        handle.write('\n')
    return {'path': str(path), 'sha256': sha(path)}


def main():
    plan_sha, = sys.argv[1:]
    base = ROOT / 'configs/segment_a_supp05.json'
    if os.uname().nodename != 'newslab-118-server' or sha(base) != BASE_SHA:
        raise ValueError('Host or source smoke config differs')
    if len(plan_sha) != 64 or any(c not in '0123456789abcdef' for c in plan_sha):
        raise ValueError('Missing prior plan binding')
    for label in 'abc':
        if (ROOT / ('reference_smoke_' + label + '.json')).exists() or (SHARE / ('reference_smoke_' + label)).exists():
            raise ValueError('Fresh reference smoke output already exists')
    registration = write(ROOT / 'control/reference_smoke_registration.json', {
        'identity': 'cl829-reference-smoke-118', 'dataset': 'nuplan', 'seed': 20261006,
        'purpose': 'smoke', 'attempt_ids': ['cl829-reference-smoke-' + x for x in 'abc'],
        'approved_restart_bases': ['planned_smoke_boundary']})
    facts = {}
    for label in 'ab':
        document = json.loads(base.read_bytes())
        values = document['fields']
        attempt = 'cl829-reference-smoke-' + label
        values['run_identity']['value'] = attempt
        values['output_dir']['value'] = str(ROOT / 'runs' / attempt)
        values['segment']['value']['max_epochs'] = 2
        values['segment']['value']['compare_checkpoint_epochs'] = [1, 2]
        options = document['mtr']
        options.update(registered_identity='cl829-reference-smoke-118', registration=registration,
                       reference_backward=True, mount_status_path=str(ROOT / 'control' / ('reference_mount_' + label + '.json')))
        replica = SHARE / ('reference_smoke_' + label)
        replica.mkdir()
        options['replica']['path'] = str(replica)
        target = ROOT / ('reference_smoke_' + label + '.json')
        facts[label] = write(target, document)
    receipt = {'plan_sha256': plan_sha, 'configs': facts, 'base_config_sha256': BASE_SHA,
               'card': json.loads((ROOT / 'prepare_receipt_supp05.json').read_bytes())['card']}
    write(ROOT / 'control/reference_smoke_prepare.json', receipt)
    print('REFERENCE_SMOKE_PREPARED', json.dumps(receipt, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
