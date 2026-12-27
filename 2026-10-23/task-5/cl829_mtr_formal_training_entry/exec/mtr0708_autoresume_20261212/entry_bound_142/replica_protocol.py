"""Checkpoint publication waits for an independently read-back PC archive receipt."""

import hashlib
import json
import os
import socket
import time
from datetime import datetime, timezone
from pathlib import Path, PureWindowsPath


SCHEMA = 'cl829-attached-replica-v1'


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False) + '\n').encode()


def sha_file(path):
    result = hashlib.sha256()
    with Path(path).open('rb') as handle:
        for block in iter(lambda: handle.read(2**20), b''):
            result.update(block)
    return result.hexdigest()


def write_new(path, payload):
    with Path(path).open('xb') as handle:
        handle.write(canonical(payload))
        handle.flush()
        os.fsync(handle.fileno())


def validate(values, options):
    replica = options['replica']
    if replica['mode'] != 'attached_pc_archive' or replica['source_transport'] != '142':
        raise ValueError('Attached archive source must be the registered 142 route')
    if options['dataset'] != 'nuplan' or not replica['archive_host'] or not replica['archive_root']:
        raise ValueError('Attached PC archive is reserved for the nuPlan route')
    if (type(replica['timeout_seconds']) is not int or replica['timeout_seconds'] <= 0
            or type(replica['poll_seconds']) is not int or replica['poll_seconds'] <= 0):
        raise ValueError('Attached replica deadlines must be positive integers')
    domain = Path(values['write_domain']).resolve(strict=True)
    for name in ('request_dir', 'ack_dir'):
        path = Path(replica[name])
        if path.resolve(strict=True) != path or not path.is_dir() or not path.is_relative_to(domain):
            raise ValueError('Attached replica control path leaves the admitted write domain')
    binding = replica['receiver_ready']
    path = Path(binding['path'])
    if path.resolve(strict=True) != path or not path.is_relative_to(domain) or sha_file(path) != binding['sha256']:
        raise ValueError('Attached archive readiness receipt differs')
    ready = json.loads(path.read_bytes())
    for name, expected in [('schema', SCHEMA), ('identity', options['registered_identity']),
                           ('source_transport', '142'), ('archive_host', replica['archive_host']),
                           ('archive_root', replica['archive_root']),
                           ('receiver_code_sha256', replica['receiver_code_sha256']),
                           ('protocol_code_sha256', values['entry_code_sha256']['replica_protocol.py'])]:
        if ready.get(name) != expected:
            raise ValueError('Attached archive readiness disagrees on ' + name)
    if ready.get('per_tensor_readback') is not True or ready['archive_host'] == socket.gethostname():
        raise ValueError('Attached archive must independently read tensors on a second machine')
    return replica


def publish(checkpoint, ctx, component_digests):
    replica = ctx.mtr['replica']
    checkpoint = Path(checkpoint)
    first = component_digests(ctx.torch.load(checkpoint, map_location='cpu', weights_only=False), ctx.torch, ctx.np)
    components_sha = hashlib.sha256(canonical(first)).hexdigest()
    checkpoint_sha = sha_file(checkpoint)
    request = {'schema': SCHEMA, 'identity': ctx.mtr['registered_identity'],
               'source_transport': replica['source_transport'], 'source_machine': socket.gethostname(),
               'run_id': ctx.run_id, 'root_id': ctx.root_id, 'branch_id': ctx.branch_id,
               'created_utc': datetime.now(timezone.utc).isoformat(),
               'checkpoint': {'path': str(checkpoint), 'sha256': checkpoint_sha, 'bytes': checkpoint.stat().st_size},
               'components': first, 'components_sha256': components_sha,
               'archive_host': replica['archive_host'], 'archive_root': replica['archive_root'],
               'receiver_code_sha256': replica['receiver_code_sha256'],
               'protocol_code_sha256': sha_file(Path(__file__))}
    name = checkpoint.name + '.archive_request.json'
    request_path = Path(replica['request_dir']) / name
    acknowledgement = Path(replica['ack_dir']) / (checkpoint.name + '.archive_ack.json')
    write_new(request_path, request)
    request_sha = sha_file(request_path)
    write_new(Path(str(request_path) + '.ready'), {'request_sha256': request_sha})
    deadline = time.monotonic() + replica['timeout_seconds']
    while not acknowledgement.exists():
        if time.monotonic() >= deadline:
            raise OSError('Checkpoint awaits its second-machine archive; publication remains incomplete')
        time.sleep(replica['poll_seconds'])
    if acknowledgement.resolve(strict=True) != acknowledgement:
        raise OSError('Archive acknowledgement is not a canonical task-owned file')
    ack = json.loads(acknowledgement.read_bytes())
    expected = {'schema': SCHEMA, 'identity': request['identity'], 'request_sha256': request_sha,
                'checkpoint_sha256': checkpoint_sha, 'components_sha256': components_sha,
                'archive_host': replica['archive_host'], 'archive_root': replica['archive_root'],
                'receiver_code_sha256': replica['receiver_code_sha256'],
                'protocol_code_sha256': request['protocol_code_sha256'], 'per_tensor_equal': True}
    if any(ack.get(key) != value for key, value in expected.items()):
        raise OSError('Second-machine checkpoint archive receipt differs from the pending request')
    if PureWindowsPath(ack['archive_checkpoint']) != PureWindowsPath(replica['archive_root']) / checkpoint.name:
        raise OSError('PC archive receipt names a different destination checkpoint')
    if sha_file(checkpoint) != checkpoint_sha:
        raise OSError('Source checkpoint changed during the archive transfer')
    report = dict(request, acknowledgement=ack, observed_utc=datetime.now(timezone.utc).isoformat())
    local_report = str(checkpoint) + '.tensor_digests.json'
    write_new(local_report, report)
    return {'checkpoint_replica': ack['archive_checkpoint'], 'tensor_digest_receipt': local_report,
            'archive_acknowledgement': str(acknowledgement)}


def verify_archive(request, checkpoint, component_digests, torch, np):
    checkpoint = Path(checkpoint)
    if checkpoint.stat().st_size != request['checkpoint']['bytes'] or sha_file(checkpoint) != request['checkpoint']['sha256']:
        raise ValueError('PC checkpoint bytes differ from the source publication request')
    observed = component_digests(torch.load(checkpoint, map_location='cpu', weights_only=False), torch, np)
    if (canonical(observed) != canonical(request['components'])
            or hashlib.sha256(canonical(observed)).hexdigest() != request['components_sha256']):
        raise ValueError('PC checkpoint model, optimizer, scheduler or RNG tensor state differs')
    return observed
