"""Copy a local static checkpoint fixture to 142; start no simulated training/publisher process."""

import base64
import hashlib
import json
import socket
from pathlib import Path

import numpy as np
import torch

import pc_archive_one as archive


def main():
    here = archive.HERE
    receiver = Path(archive.__file__)
    if archive.protocol.sha_file(receiver) != '295d1f9befccf5aef1abf0d59523e62965407cdda4b0e4040b02c979b61026f2':
        raise ValueError('The PC receiver code changed')
    fixture = here / 'records/pc_replica_protocol_fixtures/matching_ack/source/epoch=001-bfixture.ckpt'
    raw = fixture.read_bytes()
    components = archive.mtr_runtime.component_digests(torch.load(fixture, map_location='cpu', weights_only=False), torch, np)
    destination = here / 'checkpoint_archive/rpc_fixture_142'
    destination.mkdir()
    records = here / 'records/stage_archive_static_fixture_142'
    records.mkdir()
    root = '/tmp3/thsxw_mtr_formal/archive_protocol_fixture'
    body = f'''import base64, hashlib, json, socket
from datetime import datetime, timezone
from pathlib import Path
root = Path({root!r})
root.parent.mkdir(exist_ok=True)
if root.parent.resolve(strict=True) != root.parent:
    raise ValueError('Static fixture parent is not canonical')
root.mkdir()
for name in ('requests', 'acks'):
    (root / name).mkdir()
raw = base64.b64decode({base64.b64encode(raw).decode()!r}, validate=True)
if hashlib.sha256(raw).hexdigest() != {hashlib.sha256(raw).hexdigest()!r}:
    raise ValueError('Static fixture transfer bytes differ')
checkpoint = root / 'epoch=001-bfixture.ckpt'
with checkpoint.open('xb') as handle:
    handle.write(raw)
components = json.loads({json.dumps(components)!r})
request = {{'schema': {archive.protocol.SCHEMA!r}, 'identity': 'cl829-archive-static-fixture',
           'source_transport': '142', 'source_machine': socket.gethostname(),
           'run_id': 'static-fixture', 'root_id': 'static-fixture', 'branch_id': 'static-fixture',
           'fixture_scope': 'file-copy protocol only; no training process',
           'created_utc': datetime.now(timezone.utc).isoformat(),
           'checkpoint': {{'path': str(checkpoint), 'sha256': hashlib.sha256(raw).hexdigest(), 'bytes': len(raw)}},
           'components': components, 'components_sha256': {hashlib.sha256(archive.protocol.canonical(components)).hexdigest()!r},
           'archive_host': {socket.gethostname()!r}, 'archive_root': {str(destination)!r},
           'receiver_code_sha256': {archive.protocol.sha_file(receiver)!r},
           'protocol_code_sha256': {archive.protocol.sha_file(Path(archive.protocol.__file__))!r}}}
request_path = root / 'requests' / (checkpoint.name + '.archive_request.json')
payload = (json.dumps(request, sort_keys=True, separators=(',', ':'), ensure_ascii=False) + chr(10)).encode()
with request_path.open('xb') as handle:
    handle.write(payload)
print('STATIC_ARCHIVE_FIXTURE_READY', json.dumps({{'request': str(request_path), 'sha256': hashlib.sha256(payload).hexdigest(),
      'source_checkpoint_sha256': hashlib.sha256(raw).hexdigest(), 'bytes': len(raw),
      'source_machine': socket.gethostname()}}, sort_keys=True))
'''
    wrapper = archive.wrapper_at(records)
    result, _ = archive.rpc(wrapper, records, 'stage_static_fixture', body, 120)
    print((result / 'stdout.txt').read_text(encoding='utf-8'), end='')


if __name__ == '__main__':
    main()
