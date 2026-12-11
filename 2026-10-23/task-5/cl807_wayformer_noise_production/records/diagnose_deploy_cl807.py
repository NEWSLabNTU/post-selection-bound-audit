"""Classify the original SSH wrapper refusal without connecting to a host."""

import ast
import base64
from hashlib import sha256
import json
from pathlib import Path
import re
import tarfile


TASK = Path(__file__).resolve().parents[1]
ROOT = TASK.parent
PACK = TASK / 'records/package_r4_a01'
WRAPPER = ROOT / 'cl471_wayformer_training/remote/ssh142.py'
INSTALLER = PACK / 'deploy_142.sh'


def sha(raw):
    return sha256(raw).hexdigest()


def main():
    raw = INSTALLER.read_bytes()
    text = raw.decode('utf-8')
    enc_line, = [line for line in text.splitlines() if line.startswith('data = b64decode(')]
    call = ast.parse(enc_line).body[0].value
    payload = ast.literal_eval(call.args[0])
    data = base64.b64decode(payload, validate=True)
    pattern = next(node.value.args[0].value for node in ast.parse(WRAPPER.read_bytes()).body
                   if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name)
                   and node.targets[0].id == 'DENY')
    denied = re.compile(pattern)
    start = text.index(enc_line) + enc_line.index(payload)
    end = start + len(payload)
    matches = [dict(token=m.group(), line=text.count('\n', 0, m.start()) + 1,
                    byte_offset=m.start(), in_opaque_payload=start <= m.start() < m.end() <= end)
               for m in denied.finditer(text)]
    if not matches:
        raise ValueError('no witness for the original deny match')
    print('CL807_WRAPPER_DIAGNOSTIC', json.dumps(dict(request_sha256=sha(raw), payload_sha256=sha(data),
          payload_matches_archive=data == (PACK / 'cl807.tar.gz').read_bytes(), hits=matches,
          executable_text_hits=sum(not v['in_opaque_payload'] for v in matches)), sort_keys=True), flush=True)
    if any(not v['in_opaque_payload'] for v in matches):
        return
    files = {}
    with tarfile.open(PACK / 'cl807.tar.gz', 'r:gz') as archive:
        for item in archive.getmembers():
            if not item.isfile() or item.name in files:
                raise ValueError('duplicate or nonregular bundle member')
            files[item.name] = archive.extractfile(item).read()
    for name in ('WAVE.json', 'B10_ORDERS.json', 'BUNDLE_SHA256.txt'):
        if files[name] != (PACK / name).read_bytes():
            raise ValueError('bundle metadata byte differs: ' + name)
    rows = dict(reversed(line.split('  ', 1)) for line in files['BUNDLE_SHA256.txt'].decode().splitlines())
    if set(files) != {'WAVE.json', 'B10_ORDERS.json', 'BUNDLE_SHA256.txt', *('bundle/' + name for name in rows)}:
        raise ValueError('set of bundle members differs')
    for name, expected in rows.items():
        content = files['bundle/' + name]
        if sha(content) != expected or content != (ROOT / name).read_bytes():
            raise ValueError('bundle member differs from pinned source: ' + name)
    print(f'CL807_LOCAL_PACKAGE_READBACK_PASS files={len(files)} sha_rows={len(rows)}', flush=True)


if __name__ == '__main__':
    main()
