"""Print the raw stable-binding difference behind the reference-smoke resume refusal."""

import json
import sys
from pathlib import Path


ROOT = Path('/home/thsxw/mtr_formal_118/smoke_v1')
sys.path.insert(0, str(ROOT / 'entry'))
import entry_checkpoint
import entry_config


def read(label, mode):
    value = json.loads((ROOT / ('reference_smoke_' + label + '.json')).read_bytes())
    resolved = entry_config.resolve({key: item for key, item in value.items() if key != 'mtr'}, mode)
    resolved['mtr'] = value['mtr']
    return resolved


def kept(values):
    result = {key: item for key, item in values.items() if key not in entry_checkpoint.BINDING_OUT}
    result['mtr'] = {key: item for key, item in result['mtr'].items() if key not in ('restart', 'mount_status_path')}
    result['segment'] = {'sample_indices_file': result['segment']['sample_indices_file']}
    return result


def differences(a, b, path=''):
    if isinstance(a, dict) and isinstance(b, dict):
        for key in sorted(a.keys() | b.keys()):
            yield from differences(a.get(key), b.get(key), path + '/' + key)
    elif a != b:
        yield {'path': path, 'parent': a, 'resume': b}


a, c = read('a', 'segment'), read('c', 'resume')
print('STABLE_BINDING_DIGESTS', json.dumps({'parent': entry_checkpoint.binding_config_sha256(a),
                                          'resume': entry_checkpoint.binding_config_sha256(c)}))
print('STABLE_BINDING_DIFFERENCES', json.dumps(list(differences(kept(a), kept(c))), sort_keys=True))
