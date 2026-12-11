"""Checks of the DenseTNT 20261007 completion receipt against its weight (property 1), shared by transfer07.py and
its test. The order digest is read from the bound entry (predict_ledger_133.py line 53), not typed; the other
values are those the dispatch lists for 07 'as for 06' (exit 0, epoch 30, 387,903 members, batch 16,
24,244 updates per epoch, 727,320 updates).
"""
import json
import re
from pathlib import Path

ENTRY = Path(__file__).resolve().parents[3] / \
    'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/prep133/predict_ledger_133.py'


def order_digest(seed):
    text = ENTRY.read_text(encoding='utf-8')
    m = re.search(r"%d:'([0-9a-f]{64})'" % seed, text)
    return m.group(1)


def check_receipt(receipt_bytes, weight_len, weight_sha, seed=20261007):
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
