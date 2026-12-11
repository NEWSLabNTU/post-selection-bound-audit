"""Must-pass and must-fail cases of the 07 receipt check, on stand-in receipts built from the real 06 receipt.

Pass: the 06 receipt with seed and order digest set to the 07 values and the weight digest/length it names.
Fail (one field each): the unchanged 06 receipt checked as 07 (seed and order); exit_code 1; epoch 29;
checkpoint digest one character off.
Usage: python -B test_receipt_check.py
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from receipt_check import check_receipt, order_digest  # noqa: E402

src = HERE.parents[2] / ('cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/'
                         'dense06_terminal_sample/formal_20261006.complete.json')
r06 = json.loads(src.read_bytes())
w_len, w_sha = r06['bytes'], r06['checkpoint_sha256']


def case(name, receipt, want_pass):
    checks = check_receipt(json.dumps(receipt).encode(), w_len, w_sha)
    ok = all(c['ok'] for c in checks)
    failed = [c['name'] for c in checks if not c['ok']]
    verdict = 'AS EXPECTED' if ok == want_pass else 'UNEXPECTED'
    print(f'{verdict}: {name}: checks pass={ok} expected pass={want_pass} failed={failed}')
    return ok == want_pass


r07 = json.loads(json.dumps(r06))
r07['run']['seed'] = 20261007
r07['run']['order_sha256'] = order_digest(20261007)
results = [case('07 stand-in receipt', r07, True), case('06 receipt checked as 07', r06, False)]
for field, value in (('exit_code', 1), ('epoch', 29), ('checkpoint_sha256', w_sha[:-1] + ('0' if w_sha[-1] != '0' else '1'))):
    bad = json.loads(json.dumps(r07))
    bad[field] = value
    results.append(case(f'{field} = {value}', bad, False))
print('order digest read from the entry for 07:', order_digest(20261007))
print('RESULT', 'PASS' if all(results) else 'FAIL')
raise SystemExit(0 if all(results) else 1)
