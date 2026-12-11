"""Independently load every resume component from the actual copied training checkpoint."""

import hashlib
import json
import os
import re
import socket
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import torch


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'entry_r3'))
import mtr_runtime
import replica_protocol as protocol


def main():
    checkpoint = HERE / 'records/pc_real_checkpoint_118/checkpoint.ckpt'
    expected_sha = 'eaa3d9d08235bf2ca86a31bd18b0c222e2a9c56a4ab5229fecd47d0c1228a507'
    sender = HERE / 'records/pc_sender_tensor_receipt_118/tensor_digests.json'
    log = HERE / 'records/pc_sender_tensor_receipt_118/remote.txt'
    published = re.findall(r'^TENSOR_RECEIPT_SHA256 ([0-9a-f]{64})$', log.read_text(encoding='utf-8'), re.MULTILINE)
    if published != [protocol.sha_file(sender)]:
        raise ValueError('Sender tensor receipt received bytes differ from its server digest')
    if checkpoint.stat().st_size != 783998301 or protocol.sha_file(checkpoint) != expected_sha:
        raise ValueError('The complete PC checkpoint differs from the fixed source bytes')
    document = json.loads(sender.read_bytes())
    observed = mtr_runtime.component_digests(torch.load(checkpoint, map_location='cpu', weights_only=False), torch, np)
    expected = document['components']
    if protocol.canonical(observed) != protocol.canonical(expected):
        different = [key for key in sorted(observed.keys() | expected.keys()) if observed.get(key) != expected.get(key)]
        raise ValueError('PC per-tensor checkpoint state differs: ' + repr(different[:20]))
    archive = HERE / 'checkpoint_archive/smoke_compatibility'
    archive.mkdir(parents=True, exist_ok=True)
    target = archive / Path(document['checkpoint']).name
    os.link(checkpoint, target)
    if checkpoint.stat().st_ino != target.stat().st_ino or protocol.sha_file(target) != expected_sha:
        raise ValueError('Archive hard link is not the exact retained transfer inode')
    with target.open('r+b') as handle:
        handle.flush()
        os.fsync(handle.fileno())
    receipt = {'scope': 'smoke checkpoint CPU compatibility only', 'source_checkpoint': document['checkpoint'],
               'checkpoint_sha256': expected_sha, 'checkpoint_bytes': target.stat().st_size,
               'archive_host': socket.gethostname(), 'archive_checkpoint': str(target),
               'sender_tensor_receipt_sha256': protocol.sha_file(sender), 'typed_fields': len(observed),
               'components_sha256': hashlib.sha256(protocol.canonical(observed)).hexdigest(),
               'torch': torch.__version__, 'numpy': np.__version__, 'per_tensor_equal': True,
               'observed_utc': datetime.now(timezone.utc).isoformat()}
    protocol.write_new(archive / 'PC_READBACK_RECEIPT.json', receipt)
    print('REAL_SMOKE_PC_READBACK', json.dumps(receipt, sort_keys=True))


if __name__ == '__main__':
    main()
