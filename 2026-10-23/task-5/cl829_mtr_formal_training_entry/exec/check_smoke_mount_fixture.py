"""Exercise the unchanged mount-refusal path using the completed smoke config."""

import json
import sys
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch


ROOT = Path('/home/thsxw/mtr_formal_118/smoke_v1')


def main():
    sys.path.insert(0, str(ROOT / 'entry'))
    import mtr_ordered_data
    import mtr_runtime
    import numpy as np

    document = json.loads((ROOT / 'configs/segment_a_supp05.json').read_bytes())
    values = {name: item['value'] for name, item in document['fields'].items()}
    values['mtr'] = deepcopy(document['mtr'])
    values['mtr']['mount_status_path'] = str(ROOT / 'control/mount_fixture_status.json')
    dataset = mtr_ordered_data.make_dataset(object, np, values)
    called = []

    def data_must_remain_unopened(*args):
        called.append(args)
        raise AssertionError('An absent mount must stop before opening any training sample')

    dataset._get_file = data_must_remain_unopened
    genuine = Path.read_text

    def no_lab_mount(path, *args, **kwargs):
        if str(path) == '/proc/self/mountinfo':
            return '1 0 0:1 / / rw - ext4 /dev/sda1 rw\n'
        return genuine(path, *args, **kwargs)

    with patch.object(Path, 'read_text', no_lab_mount):
        try:
            dataset[0]
        except mtr_runtime.MountLost as error:
            mtr_ordered_data.report_mount_error(values, error)
        else:
            raise AssertionError('Mount disappearance was not refused')
    state = json.loads(Path(values['mtr']['mount_status_path']).read_bytes())
    if called or state['identity'] != 'cl829-smoke-118' or state['status'] != 'lab drive 掛載斷了':
        raise AssertionError('Mount fixture did not preserve the registered sample and visible status')
    print(json.dumps({'result': 'PASS', 'data_open_calls': len(called), 'status': state,
                      'real_mount_identity': mtr_runtime.mount_identity(values['mtr']['mount'])}, sort_keys=True))


if __name__ == '__main__':
    main()
