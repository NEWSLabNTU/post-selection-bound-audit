"""Close trace ambiguity using training data opens and the relative cleanup context."""

import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
DATA = '/home/thsxw/labdrive_home/cl820_sample1024/0.h5'
ROOT = '/home/thsxw/mtr_formal_118/smoke_v1'


def main():
    for name in ('trace_a_supp05.txt', 'trace_b_supp05.txt'):
        file = HERE / 'records/supplement05_decoded_traces' / name
        rows = file.read_text(encoding='utf-8').splitlines()
        data_paths = set()
        cleanup = []
        for number, row in enumerate(rows, 1):
            if re.search(r'\bopen(?:at|at2)?\(', row):
                data_paths.update(path for path in re.findall(r'"([^"\n]+)"', row) if path.endswith('.h5'))
            if re.search(r'unlinkat\(3, "probe-(?:source|link)"', row):
                context = rows[max(0, number - 10):number]
                reference = next((path for line in reversed(context)
                                  for path in re.findall(r'openat\(AT_FDCWD, "([^"]+)", O_RDONLY\|O_CLOEXEC\) = 3', line)), None)
                if reference is None or not reference.startswith(ROOT + '/tmp/'):
                    raise ValueError('Relative cleanup descriptor cannot be traced to the task temporary directory')
                cleanup.append({'line': number, 'resolved_parent': reference})
        if data_paths != {DATA} or len(cleanup) != 2:
            raise ValueError('H5 access inventory or cleanup context differs')
        print('SMOKE_DATA_SCOPE', json.dumps({'trace': name, 'training_h5_paths': sorted(data_paths),
                                            'relative_cleanup': cleanup, 'result': 'PASS'}, sort_keys=True))


if __name__ == '__main__':
    main()
