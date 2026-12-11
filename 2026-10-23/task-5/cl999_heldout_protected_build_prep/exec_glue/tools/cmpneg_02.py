"""CL999A supplement 01, row R refusal case, version 02 (supersedes the 'cmpneg' check in acceptance_checks_02.py,
which is kept with its failed run: compare_packages_02.main calls sys.stdout.reconfigure, which a StringIO redirect
does not have).  Same plant, same expected outcome; the comparator now runs as its own process and its standard
output is parsed.  Writes only under RUN/checks/cmp_plant_02.
usage: python -I -B RUN/tools/cmpneg_02.py RUN
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np

RUN = Path(sys.argv[1]).resolve()
OLD = '/home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry/private'
SYSTEMS = ('20261006', '20261007', '20261008')


def main():
    sys.stdout.reconfigure(errors='backslashreplace')
    plant = RUN / 'checks/cmp_plant_02'
    (plant / 'displacement').mkdir(parents=True)
    rels = ['common.npz', *(f'system_{s}.npz' for s in SYSTEMS), *(f'displacement/{s}.json' for s in SYSTEMS),
            'displacement/sha256.json', 'package.json']
    for rel in rels:
        shutil.copyfile(RUN / 'private' / rel, plant / rel)
    with np.load(plant / 'system_20261006.npz', allow_pickle=False) as package:
        arrays = {k: package[k] for k in package.files}
    target = next(k for k in sorted(arrays) if k != 'metadata' and arrays[k].size > 0 and arrays[k].dtype.kind == 'f')
    changed = arrays[target].copy()
    changed.reshape(-1).view(np.uint8)[0] ^= 1
    arrays[target] = changed
    with (plant / 'system_20261006.npz').open('wb') as handle:
        np.savez(handle, **arrays)
    body = json.loads((plant / 'displacement/20261007.json').read_bytes())
    body['system'] = 0  # a top-level value outside the expected-difference table
    (plant / 'displacement/20261007.json').write_bytes(json.dumps(body, sort_keys=True).encode('utf-8'))
    done = subprocess.run([sys.executable, '-I', '-B', str(RUN / 'tools/compare_packages_02.py'), OLD, str(plant)],
                          stdin=subprocess.DEVNULL, capture_output=True, timeout=900)
    text = done.stdout.decode('utf-8', errors='backslashreplace')
    rows = [json.loads(line) for line in text.splitlines() if line.startswith('{"file"')]
    npz_row = next(r for r in rows if r['file'] == 'system_20261006.npz')
    json_row = next(r for r in rows if r['file'] == 'displacement/20261007.json')
    flagged = [d['name'] for d in npz_row['array_differences'] if d['kind'] == 'array' and d['name'] == target]
    verdict = text.strip().splitlines()[-1]
    other_files_unexpected = {r['file']: r['unexpected'] + r.get('array_unexpected', 0) for r in rows
                              if r['file'] not in ('system_20261006.npz', 'displacement/20261007.json')}
    ok = (done.returncode == 1 and flagged == [target] and ['system'] in json_row['unexpected_paths']
          and not any(other_files_unexpected.values()))
    print(json.dumps({'planted_array': target, 'array_flagged': flagged, 'npz_array_unexpected': npz_row['array_unexpected'],
                      'json_unexpected_paths': json_row['unexpected_paths'], 'comparator_verdict': verdict,
                      'comparator_rc': done.returncode, 'other_files_unexpected': other_files_unexpected,
                      'comparator_stderr_tail': done.stderr.decode('utf-8', errors='backslashreplace')[-300:]},
                     sort_keys=True))
    print('CHECK cmpneg_02', 'PASS' if ok else 'FAIL')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
