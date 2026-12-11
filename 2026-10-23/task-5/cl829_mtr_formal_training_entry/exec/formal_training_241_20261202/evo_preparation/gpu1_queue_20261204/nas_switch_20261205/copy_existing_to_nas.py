"""Reuse the existing mounted publisher for already published checkpoint copies."""
import hashlib
import json
import os
import sys
import time
from pathlib import Path
from types import SimpleNamespace

ROOT = Path('/home/thsxw/mtr_formal_241')
ENTRY = ROOT / 'evo_receipt_resume_20261205/entry_evo'
sys.path.insert(0, str(ENTRY))
import mtr_runtime
import numpy as np
import torch

NAS = Path('/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205')
MOUNT = {'path': '/home/thsxw/labdrive_home', 'fstype': 'fuse.sshfs',
         'source': 'thsxw@140.112.28.100:/home'}


def main():
    if os.environ.get('CUDA_VISIBLE_DEVICES') != '':
        raise ValueError('Existing-checkpoint NAS migration is CPU-only')
    assert mtr_runtime.file_sha256(ENTRY / 'mtr_runtime.py') == '6f550ac08d8dc92aaef7f86763424960ee832a2748fc81752c42fda669184553'
    mtr_runtime.mount_identity(MOUNT)
    NAS.mkdir(exist_ok=True)
    for seed in (20261006, 20261007, 20261008):
        (NAS / str(seed)).mkdir(exist_ok=True)
    copied = []
    for attempt in ('a0003', 'a0004'):
        output = ROOT / 'runs' / ('cl829-mtr-womd-s20261006-' + attempt)
        lineage = output / 'RUN_LINEAGE.jsonl'
        if not lineage.is_file():
            continue
        for raw in lineage.read_bytes().splitlines():
            row = json.loads(raw)
            if row['kind'] != 'checkpoint_complete':
                continue
            checkpoint = Path(row['checkpoint_path'])
            assert mtr_runtime.file_sha256(checkpoint) == row['checkpoint_sha256']
            report = Path(str(checkpoint) + '.nas_migration.tensor_digests.json')
            replica = NAS / '20261006' / (checkpoint.name + '.replica')
            if report.exists():
                previous = json.loads(report.read_bytes())
                assert previous['replica'] == str(replica)
                assert mtr_runtime.file_sha256(replica) == row['checkpoint_sha256']
                copied.append({'epoch': row['epoch'], 'source': str(checkpoint), 'replica': str(replica),
                               'checkpoint_sha256': row['checkpoint_sha256'], 'already_verified': True})
                continue

            class ExistingReceiptFiles:
                def write_new(self, path, data):
                    assert path == str(checkpoint) + '.tensor_digests.json'
                    with report.open('xb') as handle:
                        handle.write(data)
                        handle.flush()
                        os.fsync(handle.fileno())

            ctx = SimpleNamespace(torch=torch, np=np, files=ExistingReceiptFiles(),
                                  mtr={'registered_identity': 'cl829-mtr-womd-s20261006',
                                       'replica': {'mode': 'mounted', 'mount': MOUNT,
                                                   'path': str(NAS / '20261006')}})
            started = time.perf_counter()
            result = mtr_runtime.publish_replica(str(checkpoint), ctx)
            elapsed = time.perf_counter() - started
            assert mtr_runtime.file_sha256(replica) == row['checkpoint_sha256']
            remote_report = Path(str(replica) + '.tensor_digests.json')
            assert report.read_bytes() == remote_report.read_bytes()
            result['tensor_digest_receipt'] = str(report)
            copied.append({'epoch': row['epoch'], 'source': str(checkpoint), **result,
                           'checkpoint_sha256': row['checkpoint_sha256'], 'bytes': checkpoint.stat().st_size,
                           'copy_and_verify_seconds': elapsed})
    print('CL829_NAS_EXISTING_COPIES', json.dumps(copied, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
