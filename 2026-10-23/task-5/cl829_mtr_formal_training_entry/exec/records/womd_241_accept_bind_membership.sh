set -euo pipefail
umask 077
cd -- /home/thsxw/mtr_formal_241/womd_accept_20261202_01
/usr/bin/python3 -I -S -B - <<'CL829_BIND_MEMBERS'
import hashlib
import json
from pathlib import Path

root = Path.cwd()
source = Path('/home/thsxw/mtr_formal_241/membership_v1/membership.jsonl')
expected = '8312a6bd8bde59ea38fe1e0af7347cd0135e23fbe2dba45e08d7c5323300d49d'
fields = ('root_id', 'artifact_sha256', 'h5_name', 'record_key')
output = root / 'entry_frozen_membership.jsonl'
source_hash, output_hash = hashlib.sha256(), hashlib.sha256()
count = 0
with source.open('rb') as read, output.open('xb') as write:
    for line in read:
        source_hash.update(line)
        obj = json.loads(line)
        raw = (json.dumps({key: obj[key] for key in fields}, ensure_ascii=False, sort_keys=True) + '\n').encode()
        output_hash.update(raw)
        write.write(raw)
        count += 1
if source_hash.hexdigest() != expected or count != 486484:
    raise ValueError('Accepted physical membership differs')
binding = {'path': str(output), 'sha256': output_hash.hexdigest()}
configs = {}
for label, digest in (
    ('a', '6c8cecb808110d5e8c9a456d7e3bf9752b0cfac3e0e845938fdfc5eaaa16c4ed'),
    ('b', '8dc6a43a1a6e4bcdd24c619cfc7e9f140fab9d9591a3e184249fdd7e868a628e'),
):
    raw = (root / f'reference_{label}.json').read_bytes()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError('Previous unsent reference config differs')
    config = json.loads(raw)
    config['fields']['frozen_h_manifest']['value'] = binding
    dest = root / f'reference_{label}_bound.json'
    raw = (json.dumps(config, indent=2, sort_keys=True) + '\n').encode()
    with dest.open('xb') as handle:
        handle.write(raw)
    configs[label] = {'path': str(dest), 'sha256': hashlib.sha256(raw).hexdigest()}
print('CL829_REFERENCE_MEMBERSHIP_241', json.dumps({'configs': configs, 'membership': binding, 'rows': count}))
CL829_BIND_MEMBERS
