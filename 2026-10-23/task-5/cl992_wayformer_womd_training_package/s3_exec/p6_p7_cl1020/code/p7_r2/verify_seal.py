"""Check a sealed folder: verify_seal.py FOLDER SEAL_SHA256.  The set must be exactly the sealed files plus SEAL.json."""
import hashlib
import json
import sys
from pathlib import Path


def verify(folder, want):
    folder = Path(folder)
    raw = (folder / 'SEAL.json').read_bytes()
    if hashlib.sha256(raw).hexdigest() != want:
        return 'SEAL.json digest differs'
    rows = json.loads(raw)['files']
    found = {f.relative_to(folder).as_posix() for f in folder.rglob('*')}
    if found != set(rows) | {'SEAL.json'}:
        return 'file set differs: %s' % sorted(found ^ (set(rows) | {'SEAL.json'}))
    for name, row in sorted(rows.items()):
        data = (folder / name).read_bytes()
        if len(data) != row['bytes'] or hashlib.sha256(data).hexdigest() != row['sha256']:
            return 'bytes differ: ' + name
    return None


if __name__ == '__main__':
    why = verify(sys.argv[1], sys.argv[2])
    print('SEAL_OK' if why is None else 'SEAL_BAD ' + why)
    sys.exit(0 if why is None else 3)
