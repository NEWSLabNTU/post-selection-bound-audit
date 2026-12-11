"""Repair the diagnosed smoke-only replica destination while retaining the resume guard."""

import hashlib
import json
import sys
from pathlib import Path


ROOT = Path('/home/thsxw/mtr_formal_118/smoke_v1')
OLD_SHA = 'b5bab2af65eca56ca3c8d19c7732e9de8ef6fc9d7e67d362b9edcc9a13d3d615'
sys.path.insert(0, str(ROOT / 'entry'))
import entry_checkpoint
import entry_config


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path, value):
    with path.open('x', encoding='utf-8') as handle:
        json.dump(value, handle, sort_keys=True, indent=2)
        handle.write('\n')
    return {'path': str(path), 'sha256': sha(path)}


def resolve(document, mode):
    values = entry_config.resolve({key: value for key, value in document.items() if key != 'mtr'}, mode)
    values['mtr'] = document['mtr']
    return values


def main():
    receipt = json.loads((ROOT / 'control/reference_smoke_resume.json').read_bytes())
    original = ROOT / 'reference_smoke_c.json'
    if sha(original) != OLD_SHA:
        raise ValueError('Refused C config bytes changed')
    document = json.loads(original.read_bytes())
    parent_binding = receipt['configs']['a']
    parent_path = Path(parent_binding['path'])
    if sha(parent_path) != parent_binding['sha256']:
        raise ValueError('Parent A config changed')
    parent = json.loads(parent_path.read_bytes())
    document['mtr']['replica'] = parent['mtr']['replica']
    document['fields']['output_dir']['value'] = str(ROOT / 'runs/cl829-reference-smoke-c-repair')
    document['mtr']['mount_status_path'] = str(ROOT / 'control/reference_mount_c_repair.json')
    before = entry_checkpoint.binding_config_sha256(resolve(parent, 'segment'))
    after = entry_checkpoint.binding_config_sha256(resolve(document, 'resume'))
    print('REPAIRED_STABLE_BINDING', json.dumps({'parent': before, 'resume': after, 'expected_equal': True}), flush=True)
    if before != after:
        raise ValueError('Repair did not retain the full parent stable binding')
    receipt['configs']['c'] = write(ROOT / 'reference_smoke_c_r2.json', document)
    write(ROOT / 'control/reference_smoke_resume_r2.json', receipt)
    print('REFERENCE_RESUME_REPAIRED', json.dumps(receipt, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
