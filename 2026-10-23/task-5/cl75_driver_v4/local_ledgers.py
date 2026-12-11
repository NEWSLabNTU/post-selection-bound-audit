#!/usr/bin/env python3
"""Local (this machine), append-only registers of contract revision v0.74 §3.4(iv) and §4.2:
  cl74_contract_revision\\ACCEPTANCE_LEDGER.jsonl  one line per ACCEPTANCE record (copied from the server record)
  cl74_contract_revision\\REVIEW_RULINGS.jsonl     one line per human ruling
Never rewrites or truncates a register: existing bytes are kept, one canonical JSON line is appended (open 'ab'),
the previous content is checked to be a byte prefix afterwards.  A duplicate key (token / ruling_id) is refused.
Not deployed to the server.
argv: acceptance <register.jsonl> <record.json> | ruling <register.jsonl> <ruling.json>"""
import hashlib
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import v4_rules as R  # noqa: E402

ACCEPTANCE_KEYS = ('schema', 'result', 'token', 'batch_id', 'task_id', 'output_root', 'artifact_id', 'close_held',
                   'h5_sha256', 'provenance_sha256', 'tree_state_sha256', 'expected_set_sha256',
                   'verification_report_sha256', 'counts', 'decided_at', 'rule_version', 'approved_contract_sha256')


def canonical(record):
    return json.dumps(record, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def existing(path):
    p = Path(path)
    if not p.exists():
        return b'', []
    raw = p.read_bytes()
    if raw and not raw.endswith(b'\n'):
        raise SystemExit('register does not end with a newline; refusing to append')
    return raw, [json.loads(l) for l in raw.decode('utf-8').splitlines() if l.strip()]


def append(path, record, key):
    before, rows = existing(path)
    if any(r.get(key) == record[key] for r in rows):
        raise SystemExit('%s %s already registered; append-only, no second entry' % (key, record[key]))
    line = (canonical(record) + '\n').encode('utf-8')
    with open(path, 'ab') as handle:
        handle.write(line)
        handle.flush()
        os.fsync(handle.fileno())
    after = Path(path).read_bytes()
    if after[:len(before)] != before or after[len(before):] != line:
        raise SystemExit('register changed outside this append')
    return {'register': str(path), 'line_sha256': hashlib.sha256(line).hexdigest(), 'lines': len(rows) + 1}


def append_acceptance(path, record):
    missing = [k for k in ACCEPTANCE_KEYS if k not in record]
    if missing or record['schema'] != 'cl75-acceptance-v1' or record['result'] != 'PASS':
        raise SystemExit('not a PASS cl75-acceptance-v1 record (missing %s)' % missing)
    if record['rule_version'] != R.RULE_VERSION or record['approved_contract_sha256'] != R.APPROVED_CONTRACT_SHA256:
        raise SystemExit('record is bound to another rule version / contract revision')
    return append(path, record, 'token')


def append_ruling(path, ruling):
    missing = [k for k in R.RULING_KEYS if k not in ruling]
    if missing:
        raise SystemExit('ruling missing keys: %s' % missing)
    problems = R.validate_ruling(ruling, {k: ruling[k] for k in ('token', 'h5_sha256', 'provenance_sha256',
                                                                 'tree_state_sha256', 'scene_manifest_sha256')})
    if problems:
        raise SystemExit('ruling invalid: %s' % problems)
    return append(path, ruling, 'ruling_id')


def main(argv):
    if len(argv) != 4 or argv[1] not in ('acceptance', 'ruling'):
        raise SystemExit(__doc__)
    record = json.loads(Path(argv[3]).read_text(encoding='utf-8'))
    if argv[1] == 'acceptance':
        record = record.get('record', record)  # the driver prints {'event': ..., 'record': {...}}
        out = append_acceptance(argv[2], record)
    else:
        out = append_ruling(argv[2], record)
    print(json.dumps(out, sort_keys=True))
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
