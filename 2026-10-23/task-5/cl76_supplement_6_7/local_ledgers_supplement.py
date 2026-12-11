#!/usr/bin/env python3
"""Local (this machine), append-only register of CL v0.76.2 SUPPLEMENT records:
  cl74_contract_revision\\SUPPLEMENT_LEDGER.jsonl  one line per SUPPLEMENT_<token>.json (copied from the server record)
append_supplement reuses local_ledgers.append (cl75_driver_v4\\local_ledgers.py 5bbefd80..., imported read-only and
unchanged): existing bytes kept, one canonical JSON line appended (open 'ab'), previous content checked to be a byte
prefix afterwards, a duplicate token refused.  A record is registered whatever its result (CONSISTENT /
DIFFERENCES_REGISTERED / BLOCKED); a record without a result (the (c7)-failure case) is refused.  Not deployed.
argv: supplement <register.jsonl> <record.json>"""
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
V4 = Path(r'D:\Codex\2026-10-23\task-5\cl75_driver_v4')
LOCAL_LEDGERS_SHA256 = '5bbefd804630fb17317ac8af953d51f242658328df33f39a9a78a9e49fc2ed85'
SUPPLEMENT_KEYS = ('schema', 'result', 'token', 'batch_id', 'task_id', 'output_root', 'h5_sha256', 'provenance_sha256',
                   'tree_state_sha256', 'identity_before', 'identity_after', 'expected_set_sha256', 'checks', 'H_vs_A',
                   'H_vs_S', 'S_minus_H', 'counts', 'decided_at', 'rule_version', 'approved_contract_sha256')
RESULTS = ('CONSISTENT', 'DIFFERENCES_REGISTERED', 'BLOCKED')


def _local_ledgers():
    import hashlib
    if hashlib.sha256((V4 / 'local_ledgers.py').read_bytes()).hexdigest() != LOCAL_LEDGERS_SHA256:
        raise SystemExit('local_ledgers.py differs from the bound 5bbefd80')
    sys.path.insert(0, str(V4))
    import local_ledgers as L
    return L


def append_supplement(path, record):
    L = _local_ledgers()
    missing = [k for k in SUPPLEMENT_KEYS if k not in record]
    if missing or record['schema'] != 'cl76-supplement-v1' or record['result'] not in RESULTS:
        raise SystemExit('not a cl76-supplement-v1 record with a result (missing %s)' % missing)
    if record['rule_version'] != L.R.RULE_VERSION or record['approved_contract_sha256'] != L.R.APPROVED_CONTRACT_SHA256:
        raise SystemExit('record is bound to another rule version / contract revision')
    if record['identity_before'] != record['identity_after'] or not record['checks'].get('c7', {}).get('ok'):
        raise SystemExit('record without (c7): identity changed; not registrable')
    return L.append(path, record, 'token')


def main(argv):
    if len(argv) != 4 or argv[1] != 'supplement':
        raise SystemExit(__doc__)
    record = json.loads(Path(argv[3]).read_text(encoding='utf-8'))
    record = record.get('record', record)  # the tool prints {'event': 'supplement_written', 'record': {...}}
    print(json.dumps(append_supplement(argv[2], record), sort_keys=True))
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
