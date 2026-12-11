"""CL v0.88 P1: derive SERIAL_CONFIG_C2R_v4_1_DRAFT.json from the C-2 v4.1 config b8515647 (read-only).

Changes (prompt §2, approval note decisions):
  1. sequence[train-s02-batch-0003]: task_id, output_root only
  2. resume.start = train-s02-batch-0003; execution_list = [0003, 0004, 0005, 0001]
  3. resume.prior_committed += batch 0002 (same format as the existing items)
  4. new block c2r (derived_from, superseded_0003, ruling); not read by the driver
  5. revision text; c2 block, status and every other key unchanged
Serialisation is the original one (json.dumps indent=1, sort_keys, ensure_ascii=False, no final newline), which
re-produces b8515647 byte for byte from its own parse; so key order is the original sorted order.

Run: python -B build_c2r_config.py  (writes the config exclusively next to this file; refuses if it exists)
"""
import copy
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TASK = HERE.parents[1]
BASE = TASK / 'cl83_driver_v4_1' / 'config' / 'SERIAL_CONFIG_C2_v4_1_DRAFT.json'
BASE_SHA = 'b8515647266b414ea9187e349760f9d7c1661baf90eb123cac81ebe6e58c451f'
OUT = HERE / 'SERIAL_CONFIG_C2R_v4_1_DRAFT.json'

H5 = '/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/'
CTRL = '/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/'
B3 = 'train-s02-batch-0003'
NEW_TASK_ID = 'cl88-train-s02-batch-0003-autobot-full-r2'
NEW_ROOT = H5 + 'train-s02-batch-0003-autobot-full-r2'
EXECUTION_LIST = ['train-s02-batch-0003', 'train-s02-batch-0004', 'train-s02-batch-0005', 'train-s02-batch-0001']

PRIOR_0002 = {
    'batch_id': 'train-s02-batch-0002',
    'output_root': H5 + 'train-s02-batch-0002-autobot-full',
    'receipt': {'path': CTRL + 'train-s02-batch-0002/run-1793324090858532204/BATCH_RECEIPT.json',
                'sha256': 'c00634d7fbbc63f2f3a421389f4fc10ae40bcb1ab4ad060b985be9d8faa96de2'},
    'task_id': 'cl63-train-s02-batch-0002-autobot-full',
    'token': '5e3dbde305b14ebca3652c817aadcb1c',
}

SUPERSEDED_0003 = {
    'batch_id': B3,
    'token': '611e9a08aea748da82d08b5ffd6a941d',
    'task_id': 'cl63-train-s02-batch-0003-autobot-full',
    'output_root': H5 + 'train-s02-batch-0003-autobot-full',
    'receipt': {'path': CTRL + 'train-s02-batch-0003/run-1793324090858532204/BATCH_RECEIPT.json',
                'sha256': '9af605d4580b977043d7dc200d2f4f20b50b3c68da20d610a1b36abc128c957f'},
    'run_tag': 'run-1793324090858532204',
    'status': 'FAILED_HELD_CLOSED',
    'ledger_state': 'CLOSED_RESIDUAL',
    'close_held': {
        'artifact_id': '7556a083028048c9a066986af7d16b82',
        'committed_residual_bytes': 25492054016,
        'residual': {'actual_allocated_bytes': 25492054016, 'entry_count': 8, 'file_count': 7,
                     'logical_file_bytes': 25492032726,
                     'tree_state_sha256': '9631bc5d3c3a90d87fea1ad34752fee4708d6cc6d5987c1c94a3979df3164ae7'},
    },
    'meaning': 'old batch-0003 identity: registered and checked only, never in the driver execution path; residual '
               'kept as is and billed; not accepted',
}

# names + SHAs only (no 'path' key): these are local CL v0.88 documents, not server files (approval note, note 6)
RULING = {
    'prompt': {'name': 'PROMPT_CL_v0_88_c2_recovery_local.md',
               'sha256': '4b5b00ed33873153a54c14dd710be8f23609f3b1259c2a78928b36ca6d5d9aa4'},
    'ruling_record': {'name': 'RULING_2026-10-30_1451_recovery_scope.md',
                      'sha256': 'af50be48017feba2e86bcf38c3d9f75a2ef2114a3d5c865d19f334df5e540666'},
    'approval_note': {'name': 'APPROVAL_NOTE_CL_v0_88.md',
                      'sha256': '787106a18777f29c20713c0fbe726bda45b3d1c8479cb7f6c5f2c4cbec47b621'},
    'location': 'local only: D:\\Codex\\2026-10-23\\task-5\\cl88_c2r_tools\\ (verified there by name and full SHA; '
                'never deployed, never looked up on the server)',
}

REVISION = ('CL v0.88 R1b recovery config derived from SERIAL_CONFIG_C2_v4_1_DRAFT.json ' + BASE_SHA + ': batch 0003 '
            'rewritten under a new identity (task_id ' + NEW_TASK_ID + ', output_root ' + NEW_ROOT + '); resume.start '
            '0003, execution_list 0003 -> 0004 -> 0005 -> 0001; batch 0002 added to resume.prior_committed; new c2r '
            'block (not read by the driver); every other key as in the base')


def dump(cfg):
    return json.dumps(cfg, indent=1, sort_keys=True, ensure_ascii=False).encode('utf-8')


def build(raw):
    if hashlib.sha256(raw).hexdigest() != BASE_SHA:
        raise SystemExit('base config SHA mismatch')
    base = json.loads(raw)
    if dump(base) != raw:
        raise SystemExit('base config does not re-serialise byte for byte; stop')
    cfg = copy.deepcopy(base)
    hits = [e for e in cfg['sequence'] if e['batch_id'] == B3]
    if len(hits) != 1:
        raise SystemExit('sequence must hold batch 0003 exactly once')
    if hits[0]['task_id'] != SUPERSEDED_0003['task_id'] or hits[0]['output_root'] != SUPERSEDED_0003['output_root']:
        raise SystemExit('base batch-0003 identity differs from the registered old identity')
    hits[0]['task_id'] = NEW_TASK_ID
    hits[0]['output_root'] = NEW_ROOT
    cfg['resume']['start'] = B3
    cfg['execution_list'] = list(EXECUTION_LIST)
    if any(p['batch_id'] == PRIOR_0002['batch_id'] for p in cfg['resume']['prior_committed']):
        raise SystemExit('batch 0002 already in prior_committed')
    if set(PRIOR_0002) != set(cfg['resume']['prior_committed'][-1]):
        raise SystemExit('prior_committed item format differs')
    cfg['resume']['prior_committed'].append(dict(PRIOR_0002))
    if 'c2r' in cfg:
        raise SystemExit('base already has c2r')
    cfg['c2r'] = {'derived_from': {'path': BASE.name, 'sha256': BASE_SHA},
                  'superseded_0003': SUPERSEDED_0003, 'ruling': RULING}
    cfg['revision'] = REVISION
    return base, cfg


def main():
    raw = BASE.read_bytes()
    _, cfg = build(raw)
    data = dump(cfg)
    with open(OUT, 'xb') as handle:
        handle.write(data)
    print(json.dumps({'out': str(OUT), 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}))


if __name__ == '__main__':
    sys.exit(main())
