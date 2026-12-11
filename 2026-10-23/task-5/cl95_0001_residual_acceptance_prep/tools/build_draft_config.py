#!/usr/bin/env python3
"""CL v0.95 §2.2 / approval note point 1: the candidate config = base 0dc9a652 with ONE acceptance entry appended (0008
kept), inserted at byte level so every other byte stays.  Writes only inside the cl95 directory.  Not deployed."""
import difflib
import hashlib
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(r'D:\Codex\2026-10-23\task-5')
CL95 = ROOT / 'cl95_0001_residual_acceptance_prep'
BASE = ROOT / r'cl88_1_c2r_tools\config\SERIAL_CONFIG_C2R_v4_1_B.json'
BASE_SHA = '0dc9a6528161def3216bc3e011b4660b24007f50f4ace45e236d458fcfe0b9e2'
DRAFT = CL95 / 'SERIAL_CONFIG_C2R_v4_1_ACCEPT_0001_DRAFT.json'
RECEIPT_SHA = 'c8a2e2e08e4bf44a468ed1373bce69beb8943194e3dbad649d78ace16e6af8f1'
TREE = '25a1e50d071e7ad4f3c81e647ca3f5eca0f082b21ccb257f83a98dd5708ae6a0'
TOKEN = '675f6a5dba724b13a7c382cb01884083'
OUT = '/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-full'
RECEIPT = '/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0001/run-1793357096154027779/BATCH_RECEIPT.json'


def walk_diff(a, b, where='$'):
    """Every structural difference between two JSON values."""
    if type(a) is not type(b):
        return [{'path': where, 'kind': 'type', 'base': repr(a)[:80], 'draft': repr(b)[:80]}]
    if isinstance(a, dict):
        out = []
        if list(a) != list(b) and set(a) == set(b):
            out.append({'path': where, 'kind': 'key_order'})
        for k in sorted(set(a) | set(b)):
            if k not in a:
                out.append({'path': '%s.%s' % (where, k), 'kind': 'added'})
            elif k not in b:
                out.append({'path': '%s.%s' % (where, k), 'kind': 'removed'})
            else:
                out += walk_diff(a[k], b[k], '%s.%s' % (where, k))
        return out
    if isinstance(a, list):
        out = [x for i in range(min(len(a), len(b))) for x in walk_diff(a[i], b[i], '%s[%d]' % (where, i))]
        out += [{'path': '%s[%d]' % (where, i), 'kind': 'added', 'value': b[i]} for i in range(len(a), len(b))]
        out += [{'path': '%s[%d]' % (where, i), 'kind': 'removed'} for i in range(len(b), len(a))]
        return out
    return [] if a == b else [{'path': where, 'kind': 'value', 'base': repr(a)[:80], 'draft': repr(b)[:80]}]


def main():
    raw = BASE.read_bytes()
    if hashlib.sha256(raw).hexdigest() != BASE_SHA:
        raise SystemExit('base SHA mismatch')
    # the acceptance array as serialized in the base: indent 1, one object, closing "  }\n ],\n" before "approved_contract_sha256"
    old_tail = b'  }\n ],\n "approved_contract_sha256"'
    if raw.count(old_tail) != 1:
        raise SystemExit('acceptance array end not found exactly once')
    entry = ('  },\n  {\n'
             '   "batch_id": "train-s02-batch-0001",\n'
             '   "close_receipt": {\n'
             '    "path": "%s",\n'
             '    "sha256": "%s"\n'
             '   },\n'
             '   "expected_tree_state_sha256": "%s",\n'
             '   "output_root": "%s",\n'
             '   "token": "%s"\n'
             '  }\n ],\n "approved_contract_sha256"' % (RECEIPT, RECEIPT_SHA, TREE, OUT, TOKEN)).encode('utf-8')
    new = raw.replace(old_tail, entry)
    DRAFT.write_bytes(new)

    a, b = json.loads(raw), json.loads(new)
    ids = [x['batch_id'] for x in b['acceptance']]
    pos = raw.index(old_tail)
    tail_len = len(raw) - pos - len(old_tail)
    report = {
        'base': {'path': str(BASE), 'bytes': len(raw), 'sha256': BASE_SHA},
        'draft': {'path': str(DRAFT), 'bytes': len(new), 'sha256': hashlib.sha256(new).hexdigest()},
        'bytes_added': len(new) - len(raw),
        'byte_prefix_identical_len': pos,
        'byte_prefix_identical': raw[:pos] == new[:pos],
        'byte_suffix_identical_len': tail_len,
        'byte_suffix_identical': tail_len == 0 or raw[-tail_len:] == new[-tail_len:],
        'pure_format_change': False,
        'structural_differences': walk_diff(a, b),
        'top_level_keys_same_order': list(a) == list(b),
        'acceptance_batch_ids': ids,
        'acceptance_batch_ids_unique': len(ids) == len(set(ids)),
        'acceptance_0_identical_to_base': a['acceptance'][0] == b['acceptance'][0],
        'batch_ids_in_sequence': all(i in {e['batch_id'] for e in b['sequence']} for i in ids),
        'new_entry_output_root_equals_sequence': next(e for e in b['sequence'] if e['batch_id'] == ids[-1])['output_root'] == OUT,
    }
    (CL95 / 'CONFIG_DRAFT_STRUCTURAL_COMPARE.json').write_bytes(json.dumps(report, ensure_ascii=False, indent=1).encode('utf-8'))
    diff = difflib.unified_diff(raw.decode('utf-8').splitlines(True), new.decode('utf-8').splitlines(True),
                                'SERIAL_CONFIG_C2R_v4_1_B.json (0dc9a652)', 'SERIAL_CONFIG_C2R_v4_1_ACCEPT_0001_DRAFT.json', n=3)
    (CL95 / 'DIFF_config_0dc9a652_to_ACCEPT_0001_DRAFT.diff').write_bytes(''.join(diff).encode('utf-8'))
    print(json.dumps({k: report[k] for k in ('draft', 'bytes_added', 'byte_prefix_identical', 'byte_suffix_identical',
                                             'structural_differences', 'acceptance_batch_ids_unique')}, ensure_ascii=False)[:1500])


if __name__ == '__main__':
    main()
