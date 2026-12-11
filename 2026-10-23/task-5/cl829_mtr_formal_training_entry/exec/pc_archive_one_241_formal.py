"""Archive one bound 241 checkpoint, independently read all tensors, then acknowledge it."""

import argparse
import base64
import contextlib
import hashlib
import importlib.util
import json
import os
import re
import shutil
import socket
import sys
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

import numpy as np
import torch

from run_step1_readonly import HERE, HOSTS, T5, WRAPPERS

sys.path.insert(0, str(HERE / 'entry_womd_241_archive'))
import mtr_runtime
import replica_protocol as protocol


DOMAIN = '/home/thsxw/mtr_formal_241'
HEADER = r'''nvidia_smi_output=$(nvidia-smi 2>&1)
nvidia_smi_rc=$?
printf '%s\n' "$nvidia_smi_output" >&2
printf 'FIRST_NVIDIA_SMI_EXIT observed=%s\n' "$nvidia_smi_rc" >&2
if [ "$nvidia_smi_rc" -ne 0 ]; then
    if [ "$nvidia_smi_rc" -ne 14 ] ||
       [ "$(printf '%s\n' "$nvidia_smi_output" | awk '/^(WARNING|ERROR|Failed)/ { print }')" != 'WARNING: infoROM is corrupted at gpu 0000:01:00.0' ]; then
        exit "$nvidia_smi_rc"
    fi
fi
python3 -I -S -B - <<'CL829_ARCHIVE'
'''


class DiscardConsole:
    @property
    def buffer(self):
        return self
    def write(self, value):
        return len(value)
    def flush(self):
        pass


def remote_path(value):
    path = PurePosixPath(value)
    if not path.is_absolute() or '..' in path.parts or not path.is_relative_to(PurePosixPath(DOMAIN)):
        raise ValueError('Checkpoint archive request leaves the authorized 241 task root')
    return str(path)


def wrapper_at(records):
    relative, expected = WRAPPERS['241']
    path = T5 / relative
    if protocol.sha_file(path) != expected:
        raise ValueError('Bound 241 wrapper changed')
    spec = importlib.util.spec_from_file_location('cl829_archive_wrapper', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.LOG = records / 'ssh_log'
    return module


def rpc(wrapper, records, name, body, timeout):
    compile(body, name + '.py', 'exec')
    command = HEADER + body + '\nCL829_ARCHIVE\n'
    path = records / (name + '.sh')
    with path.open('x', encoding='utf-8', newline='\n') as handle:
        handle.write(command)
    sys.argv = [wrapper.__file__, HOSTS['241'], '--script', str(path), '--timeout', str(timeout)]
    with contextlib.redirect_stdout(DiscardConsole()), contextlib.redirect_stderr(DiscardConsole()):
        result = wrapper.main()
    number = len(list(wrapper.LOG.glob('????_' + HOSTS['241'])))
    root = wrapper.LOG / ('%04d_%s' % (number, HOSTS['241']))
    receipt = json.loads((root / 'meta.json').read_bytes())
    print('ARCHIVE_RPC', json.dumps({'name': name, 'metadata': receipt}, sort_keys=True), flush=True)
    if result != 0 or receipt['rc'] != 0:
        raise RuntimeError('Archive RPC refused; preserve the first raw receipt: ' + str(root))
    return root, receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source_request')
    parser.add_argument('source_request_sha256')
    parser.add_argument('--free-floor-bytes', type=int, default=20 * (1 << 30))
    args = parser.parse_args()
    source_request = remote_path(args.source_request)
    if not re.fullmatch('[0-9a-f]{64}', args.source_request_sha256) or args.free_floor_bytes <= 0:
        raise ValueError('Archive invocation lacks its exact request digest or positive free-space floor')
    record = HERE / 'records' / ('pc_archive_one_' + args.source_request_sha256)
    record.mkdir()
    wrapper = wrapper_at(record)
    body = f'''import base64, hashlib
from pathlib import Path
path = Path({source_request!r})
if path.resolve(strict=True) != path or not path.is_file():
    raise ValueError('Pending request is not a canonical regular file')
raw = path.read_bytes()
if hashlib.sha256(raw).hexdigest() != {args.source_request_sha256!r}:
    raise ValueError('Pending request digest changed')
print(base64.b64encode(raw).decode())
'''
    request_record, _ = rpc(wrapper, record, 'read_request', body, 120)
    request_raw = base64.b64decode((request_record / 'stdout.txt').read_bytes().strip(), validate=True)
    if hashlib.sha256(request_raw).hexdigest() != args.source_request_sha256:
        raise ValueError('Received pending request bytes differ')
    request = json.loads(request_raw)
    if (request['schema'] != protocol.SCHEMA or request['source_transport'] != '241'
            or request['archive_host'] != socket.gethostname() or request['source_machine'] == socket.gethostname()
            or request['receiver_code_sha256'] != protocol.sha_file(Path(__file__))
            or request['protocol_code_sha256'] != protocol.sha_file(Path(protocol.__file__))):
        raise ValueError('Pending request disagrees with the bound PC receiver identity or code')
    source = remote_path(request['checkpoint']['path'])
    archive = Path(request['archive_root'])
    admitted = HERE / 'checkpoint_archive' / 'womd_241'
    if archive.resolve(strict=True) != archive or not archive.is_dir() or not archive.is_relative_to(admitted):
        raise ValueError('PC archive destination leaves this task or was not prepared')
    target = archive / PurePosixPath(source).name
    if target.exists() or shutil.disk_usage(archive).free < request['checkpoint']['bytes'] + args.free_floor_bytes:
        raise ValueError('Archive target exists or its file reservation and free-space floor are unavailable')
    source_sha = request['checkpoint']['sha256']
    body = f'''import hashlib, sys
from pathlib import Path
path = Path({source!r})
def digest():
    value = hashlib.sha256()
    with path.open('rb') as handle:
        for block in iter(lambda: handle.read(2**20), b''):
            value.update(block)
    return value.hexdigest()
if path.resolve(strict=True) != path or not path.is_file() or path.stat().st_size != {request['checkpoint']['bytes']!r} or digest() != {source_sha!r}:
    raise ValueError('Source checkpoint bytes differ before transfer')
with path.open('rb') as handle:
    for block in iter(lambda: handle.read(2**20), b''):
        sys.stdout.buffer.write(block)
sys.stdout.buffer.flush()
if digest() != {source_sha!r}:
    raise ValueError('Source checkpoint changed during transfer')
'''
    binary_record, metadata = rpc(wrapper, record, 'checkpoint_binary', body, 12600)
    raw_checkpoint = binary_record / 'stdout.txt'
    if metadata['stdout_sha256'] != source_sha:
        raise ValueError('Binary transfer bytes differ from the pending source checkpoint')
    observed = protocol.verify_archive(request, raw_checkpoint, mtr_runtime.component_digests, torch, np)
    os.link(raw_checkpoint, target)
    if target.stat().st_ino != raw_checkpoint.stat().st_ino:
        raise ValueError('PC archive is not the retained raw transfer inode')
    with target.open('r+b') as handle:
        handle.flush()
        os.fsync(handle.fileno())
    ack = {key: request[key] for key in ('schema', 'identity', 'archive_host', 'archive_root',
                                       'components_sha256', 'receiver_code_sha256', 'protocol_code_sha256')}
    ack.update(request_sha256=args.source_request_sha256, checkpoint_sha256=source_sha,
               archive_checkpoint=str(target), per_tensor_equal=True,
               observed_utc=datetime.now(timezone.utc).isoformat(), torch=torch.__version__, numpy=np.__version__)
    protocol.write_new(Path(str(target) + '.tensor_digests.json'), dict(ack, components=observed))
    protocol.write_new(record / 'archive_acknowledgement.json', ack)
    ack_path = str(PurePosixPath(source_request).parent.parent / 'acks' / (PurePosixPath(source).name + '.archive_ack.json'))
    remote_path(ack_path)
    ack_raw = protocol.canonical(ack)
    body = f'''import base64, hashlib, os
from pathlib import Path
path = Path({ack_path!r})
if not path.parent.is_dir() or path.parent.resolve(strict=True) != path.parent:
    raise ValueError('Source acknowledgement directory is not canonical')
raw = base64.b64decode({base64.b64encode(ack_raw).decode()!r}, validate=True)
if hashlib.sha256(raw).hexdigest() != {hashlib.sha256(ack_raw).hexdigest()!r}:
    raise ValueError('Acknowledgement transfer digest differs')
part = Path(str(path) + '.part')
with part.open('xb') as handle:
    handle.write(raw)
    handle.flush()
    os.fsync(handle.fileno())
os.link(part, path)
print('ARCHIVE_ACKNOWLEDGEMENT_SHA256', hashlib.sha256(path.read_bytes()).hexdigest())
'''
    rpc(wrapper, record, 'acknowledge', body, 120)
    print('PC_CHECKPOINT_ARCHIVED', json.dumps(ack, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
