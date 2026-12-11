"""append_supplement: append-only, duplicate token refused, existing bytes stay a prefix, records without a result
(the (c7) case) or bound to another rule version refused.  Temp register only (never cl74_contract_revision).
Run with python -B."""
import copy
import json
import shutil
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import local_ledgers_supplement as LS  # noqa: E402


def record(token, result='CONSISTENT'):
    ident = {'tree_state': {'tree_state_sha256': 't' * 64}, 'h5_sha256': 'h' * 64, 'provenance_sha256': 'p' * 64}
    return {'schema': 'cl76-supplement-v1', 'result': result, 'token': token, 'batch_id': 'b', 'task_id': 't',
            'output_root': '/o', 'h5_sha256': 'h' * 64, 'provenance_sha256': 'p' * 64, 'tree_state_sha256': 't' * 64,
            'identity_before': ident, 'identity_after': copy.deepcopy(ident), 'expected_set_sha256': 'e' * 64,
            'checks': {k: {'ok': True} for k in ('c1', 'c2', 'c3', 'c4', 'c5', 'c6', 'c7')},
            'H_vs_A': {}, 'H_vs_S': {}, 'S_minus_H': [], 'counts': {}, 'decided_at': 'x',
            'rule_version': 'cl74-v0.74-rev1200-b1022060',
            'approved_contract_sha256': 'b1022060a1adb66e87be511e8bb704ac4bda384154d34aaae02ff974ccd0f005'}


def main():
    tmp = Path(tempfile.mkdtemp(prefix='cl76_reg_'))
    out = {}
    try:
        reg = tmp / 'SUPPLEMENT_LEDGER.jsonl'
        r1 = LS.append_supplement(reg, record('a' * 32))
        b1 = reg.read_bytes()
        r2 = LS.append_supplement(reg, record('b' * 32, 'DIFFERENCES_REGISTERED'))
        b2 = reg.read_bytes()
        assert b2[:len(b1)] == b1 and r2['lines'] == 2
        refusals = {}
        for label, rec in (('duplicate token', record('a' * 32, 'BLOCKED')),
                           ('no result (c7 case)', {k: v for k, v in record('c' * 32).items() if k != 'result'}),
                           ('identity changed', {**record('d' * 32), 'identity_after': {'h5_sha256': 'x'}}),
                           ('other rule version', {**record('e' * 32), 'rule_version': 'other'}),
                           ('unknown result', record('f' * 32, 'ACCEPTED'))):
            try:
                LS.append_supplement(reg, rec)
                raise AssertionError('accepted: ' + label)
            except SystemExit as exc:
                refusals[label] = str(exc)
            assert reg.read_bytes() == b2, label
        out = {'status': 'PASS', 'appends': [r1, r2], 'refusals': refusals, 'final_lines': len(b2.splitlines())}
    except Exception as exc:
        out = {'status': 'FAIL', 'error': repr(exc)}
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(json.dumps(out, indent=1, sort_keys=True))
    return 0 if out['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
