"""Local CPU fixtures for publication withholding, exact PC readback and acknowledgement binding."""

import hashlib
import json
import random
import shutil
import socket
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np
import torch


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'entry_r3'))
import mtr_runtime
import replica_protocol as protocol


def fixture(case):
    root = HERE / 'records/pc_replica_protocol_fixtures' / case
    root.mkdir()
    source, archive = root / 'source', root / 'archive'
    source.mkdir()
    archive.mkdir()
    for name in ('requests', 'acks'):
        (source / name).mkdir()
    checkpoint = source / 'epoch=001-bfixture.ckpt'
    state = {'state_dict': {'weight': torch.arange(6, dtype=torch.float32).reshape(2, 3)},
             'optimizer_states': [{'step': torch.tensor(2.)}], 'lr_schedulers': [{'last_epoch': 1}],
             'cl89_rng': {'python': random.getstate(), 'numpy': np.random.get_state(), 'torch': torch.get_rng_state()},
             'epoch': 1, 'global_step': 2}
    torch.save(state, checkpoint)
    receiver_sha = protocol.sha_file(Path(__file__))
    ready_path = source / 'receiver_ready.json'
    ready = {'schema': protocol.SCHEMA, 'identity': 'synthetic-only', 'source_transport': '142',
             'archive_host': socket.gethostname(), 'archive_root': str(archive), 'receiver_code_sha256': receiver_sha,
             'protocol_code_sha256': protocol.sha_file(Path(protocol.__file__)), 'per_tensor_readback': True}
    protocol.write_new(ready_path, ready)
    options = {'dataset': 'nuplan', 'registered_identity': 'synthetic-only', 'replica': {
        'mode': 'attached_pc_archive', 'source_transport': '142', 'archive_host': ready['archive_host'],
        'archive_root': str(archive), 'receiver_code_sha256': receiver_sha,
        'request_dir': str(source / 'requests'), 'ack_dir': str(source / 'acks'),
        'receiver_ready': {'path': str(ready_path), 'sha256': protocol.sha_file(ready_path)},
        'timeout_seconds': 2 if case == 'absent_ack' else 8, 'poll_seconds': 1}}
    values = {'write_domain': str(root), 'entry_code_sha256': {'replica_protocol.py': ready['protocol_code_sha256']}}
    with patch.object(protocol.socket, 'gethostname', return_value='synthetic-source-machine'):
        protocol.validate(values, options)
    context = SimpleNamespace(mtr=options, torch=torch, np=np, run_id='fixture-run', root_id='fixture-root', branch_id='bfixture')
    return root, checkpoint, archive, context


def main():
    parent = HERE / 'records/pc_replica_protocol_fixtures'
    parent.mkdir()
    for case in ('matching_ack', 'wrong_request_ack', 'absent_ack'):
        root, checkpoint, archive, context = fixture(case)
        with ThreadPoolExecutor(max_workers=1) as worker:
            future = worker.submit(protocol.publish, str(checkpoint), context, mtr_runtime.component_digests)
            request_path = Path(context.mtr['replica']['request_dir']) / (checkpoint.name + '.archive_request.json')
            limit = time.monotonic() + 5
            while not Path(str(request_path) + '.ready').is_file():
                if time.monotonic() > limit:
                    raise RuntimeError('Fixture publication did not create its ready marker')
                time.sleep(0.01)
            request = json.loads(request_path.read_bytes())
            if case != 'absent_ack':
                target = archive / checkpoint.name
                shutil.copyfile(checkpoint, target)
                protocol.verify_archive(request, target, mtr_runtime.component_digests, torch, np)
                ack = {key: request[key] for key in ('schema', 'identity', 'archive_host', 'archive_root',
                                                    'receiver_code_sha256', 'protocol_code_sha256', 'components_sha256')}
                ack.update(request_sha256=protocol.sha_file(request_path), checkpoint_sha256=request['checkpoint']['sha256'],
                           archive_checkpoint=str(target), per_tensor_equal=True)
                if case == 'wrong_request_ack':
                    ack['request_sha256'] = '0' * 64
                protocol.write_new(Path(context.mtr['replica']['ack_dir']) / (checkpoint.name + '.archive_ack.json'), ack)
            error = None
            try:
                result = future.result(timeout=12)
            except OSError as problem:
                error = str(problem)
            receipt_exists = Path(str(checkpoint) + '.tensor_digests.json').is_file()
            expected = case == 'matching_ack'
            print('PC_PROTOCOL_FIXTURE', json.dumps({'case': case, 'published_receipt': receipt_exists,
                   'expected_published_receipt': expected, 'observed_error': error}, sort_keys=True))
            if receipt_exists != expected or (expected and error is not None) or (not expected and error is None):
                raise ValueError('Publication withholding fixture differs')
        if case == 'matching_ack':
            corrupted = torch.load(target, map_location='cpu', weights_only=False)
            corrupted['state_dict']['weight'][0, 0] += 1
            torch.save(corrupted, target)
            for outer_rebound in (False, True):
                challenge = json.loads(protocol.canonical(request))
                if outer_rebound:
                    challenge['checkpoint'].update(sha256=protocol.sha_file(target), bytes=target.stat().st_size)
                observed = None
                try:
                    protocol.verify_archive(challenge, target, mtr_runtime.component_digests, torch, np)
                except ValueError as problem:
                    observed = str(problem)
                print('PC_ARCHIVE_CORRUPTION_FIXTURE', json.dumps({'outer_binding_recomputed': outer_rebound,
                       'observed_refusal': observed, 'expected_refusal': True}, sort_keys=True))
                if observed is None:
                    raise ValueError('A corrupted checkpoint tensor was accepted')
    print('PC_PROTOCOL_FIXTURES_RESULT PASS local_cpu_only')


if __name__ == '__main__':
    main()
