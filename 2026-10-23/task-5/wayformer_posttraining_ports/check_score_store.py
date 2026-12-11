"""Synthetic receipt and action-identity regression checks."""
import hashlib
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace

from score_store import ScoreStore


def check():
    action = dict(kind='S0', slot=-1, candidate=-1, object_id=None, candidate_id=None)
    meta = dict(window_id='synthetic', actions=[action], input_sha256=['a' * 64],
                vehicle_day='day', key={'recording_id': 'recording'})
    ledger = SimpleNamespace(sha256='b' * 64, windows=[meta])
    row = dict(window_id='synthetic', action=action, input_sha256='a' * 64,
               losses=dict(top1=0, top1_ade_mm=1, minade_mm=1, weighted_ade_mm=1))
    window = dict(window_id='synthetic', scorable=True, vehicle_day='day', recording_id='recording')
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)

        def publish(action_row):
            receipt = dict(status='passed', ledger_sha256=ledger.sha256)
            for name, value, key in (('ACTIONS.jsonl', action_row, 'actions_sha256'),
                                     ('WINDOWS.jsonl', window, 'windows_sha256')):
                payload = (json.dumps(value) + '\n').encode()
                (root / name).write_bytes(payload)
                receipt[key] = hashlib.sha256(payload).hexdigest()
            payload = json.dumps(receipt).encode()
            (root / 'RECEIPT.json').write_bytes(payload)
            return hashlib.sha256(payload).hexdigest()

        digest = publish(row)
        store = ScoreStore(root, digest, ledger)
        assert list(store.legacy_actions('synthetic'))[0]['J_top1_mm'] == 1
        assert len(list(store.iter_windows())) == 1
        bad = dict(row, input_sha256='c' * 64)
        digest = publish(bad)
        try:
            ScoreStore(root, digest, ledger)
        except ValueError as exc:
            assert 'input identities' in str(exc)
        else:
            raise AssertionError('changed input identity accepted')
        digest = publish(row)
        (root / 'ACTIONS.jsonl').write_text('{}\n')
        try:
            ScoreStore(root, digest, ledger)
        except ValueError as exc:
            assert 'SHA-256' in str(exc)
        else:
            raise AssertionError('changed score bytes accepted')
    print('PASS: synthetic read, input-identity mutation, score-byte mutation')


if __name__ == '__main__':
    check()
