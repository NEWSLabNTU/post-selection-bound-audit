nvidia-smi -L
set -euo pipefail
date -Ins
/usr/bin/python3 -I -S -B - <<'PY'
import json
import os
import re
import subprocess
from pathlib import Path


root = Path('/tmp3/thsxw_cl722_supp06_20261129')
batch = 'train-s02-batch-0012'
folder = root / 'relay_supp08_v1' / (batch + '-a1')
assert folder.resolve(strict=True) == folder
assert (folder / 'receipts').resolve(strict=True) == folder / 'receipts'
assert (folder / 'streams').resolve(strict=True) == folder / 'streams'
binding = json.loads((folder / 'binding.json').read_bytes())
names = ('0.h5', 'file_list.pkl', 'record_digests.jsonl')
assert set(binding['files']) == set(names) and not binding['prefix']
receipts = []
for name in names:
    size = binding['files'][name]['bytes']
    for offset in range(0, size, 128 * 2**20):
        path = folder / 'receipts' / f'{name}.{offset}.json'
        assert path.resolve(strict=True) == path
        row = json.loads(path.read_bytes())
        length = min(128 * 2**20, size - offset)
        assert (row['name'], row['offset'], row['bytes']) == (name, offset, length)
        assert re.fullmatch(r'[a-f0-9]{64}', row['sha256'])
        assert re.fullmatch(rf'streams/{re.escape(name)}\.{offset}\.[0-9]+\.bin', row['physical'])
        stream = folder / row['physical']
        assert stream.resolve(strict=True) == stream and stream.is_file() and stream.stat().st_size == length
        receipts.append(row)
assert len(list((folder / 'receipts').glob('*.json'))) == len(receipts)
outputs = {}
for path in folder.iterdir():
    if re.fullmatch(r'(?:copy-[0-9]+-)?(?:0\.h5|file_list\.pkl|record_digests\.jsonl)', path.name):
        assert path.resolve(strict=True) == path and path.is_file()
        outputs[str(path)] = path.stat().st_size
args = subprocess.check_output(['ps', '-u', str(os.getuid()), '-o', 'pid=,args='], text=True)
active = [int(row.split()[0]) for row in args.splitlines()
          if str(root / 'relay_receipt_142_candidate.py') + ' verify ' + batch + ' ' in row]
result = {'batch': batch, 'folder': str(folder), 'certified': (folder / 'complete.json').is_file(),
          'binding': binding['files'], 'chunk_receipts': receipts, 'assembled_files': outputs,
          'active_verifiers': active}
print('SUPP10_BATCH12_GUARD_STOP', json.dumps(result, sort_keys=True))
PY
date -Ins
