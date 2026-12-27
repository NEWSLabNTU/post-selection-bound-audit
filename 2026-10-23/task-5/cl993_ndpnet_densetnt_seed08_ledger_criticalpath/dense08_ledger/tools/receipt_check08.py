"""Checks of the DenseTNT 20261008 completion receipt against its weight, as receipt_check.py does for 07.

The order digest is read from the seed-08 entry copy (entry_s08/predict_ledger_133.py, expected_order), which
make_entry_s08.py filled from census/coverage_total.json; the other values are those of 06 and 07 (exit 0, epoch 30,
387,903 members, batch 16, 24,244 updates per epoch, 727,320 updates).
"""
import json
import re
from pathlib import Path

ENTRY = Path(__file__).resolve().parents[1] / 'entry_s08/predict_ledger_133.py'


def order_digest(seed):
    m = re.search(r"%d:'([0-9a-f]{64})'" % seed, ENTRY.read_text(encoding='utf-8'))
    return m.group(1)


def check_receipt(receipt_bytes, weight_len, weight_sha, seed=20261008):
    r = json.loads(receipt_bytes)
    wanted = [
        ('exit_code', r.get('exit_code'), 0),
        ('epoch', r.get('epoch'), 30),
        ('adam_max_step', r.get('adam_max_step'), 727320),
        ('run', r.get('run'), dict(seed=seed, order_sha256=order_digest(seed), members=387903, batch_size=16,
                                   updates_per_epoch=24244)),
        ('checkpoint_sha256 equals weight digest', r.get('checkpoint_sha256'), weight_sha),
        ('bytes equals weight length', r.get('bytes'), weight_len),
    ]
    return [dict(name=n, observed=o, expected=e, ok=o == e) for n, o, e in wanted]
