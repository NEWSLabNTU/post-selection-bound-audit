"""Read committed CL812 scores for the Wayformer CL169 consumers.

The caller supplies a validated wfledger Ledger and the independently delivered
score receipt digest. This module has no label-reader dependency.
"""
import hashlib
import json
from pathlib import Path


def verified_bytes(path, expected):
    payload = Path(path).read_bytes()
    if hashlib.sha256(payload).hexdigest() != expected:
        raise ValueError(f'SHA-256 mismatch for {path}')
    return payload


class ScoreStore:
    def __init__(self, directory, receipt_sha256, ledger):
        directory = Path(directory)
        self.receipt = json.loads(verified_bytes(directory / 'RECEIPT.json', receipt_sha256))
        if self.receipt['status'] != 'passed':
            raise ValueError('scoring receipt requires owner disposition')
        if self.receipt['ledger_sha256'] != ledger.sha256:
            raise ValueError('scores belong to a different ledger')
        self.ledger = ledger
        self.receipt_sha256 = receipt_sha256
        self.windows = {}
        self.actions = {}
        for filename, field, target in (
            ('WINDOWS.jsonl', 'windows_sha256', self.windows),
            ('ACTIONS.jsonl', 'actions_sha256', self.actions),
        ):
            path = directory / filename
            with path.open('rb') as f:
                if filename == 'WINDOWS.jsonl':
                    print('WF31_ACTUAL_SCORE_OPEN', directory, flush=True)
                payload=f.read()
            if hashlib.sha256(payload).hexdigest()!=self.receipt[field]:
                raise ValueError(f'SHA-256 mismatch for {path}')
            for line in payload.splitlines():
                row = json.loads(line)
                wid = row['window_id']
                if filename == 'WINDOWS.jsonl':
                    if wid in target:
                        raise ValueError('duplicate scoring window')
                    target[wid] = row
                else:
                    target.setdefault(wid, []).append(row)
        expected_ids = {meta['window_id'] for meta in ledger.windows}
        if set(self.windows) != expected_ids or not set(self.actions) <= expected_ids:
            raise ValueError('score support differs from ledger')
        for meta in ledger.windows:
            wid = meta['window_id']
            rows = self.actions.get(wid, [])
            window = self.windows[wid]
            if not isinstance(window['scorable'], bool):
                raise ValueError('scorable must be a boolean')
            expected_actions = meta['actions'] if window['scorable'] else []
            if [row['action'] for row in rows] != expected_actions:
                raise ValueError('score action identities or order differ from ledger')
            if rows and [row['input_sha256'] for row in rows] != meta['input_sha256']:
                raise ValueError('score input identities differ from ledger')
            if rows and (window['vehicle_day'] != meta['vehicle_day'] or
                         window['recording_id'] != meta['key']['recording_id']):
                raise ValueError('score aggregation identities differ from ledger')

    def iter_windows(self):
        """Retain unscorable windows and the original ledger ordering."""
        for meta in self.ledger.windows:
            wid = meta['window_id']
            yield meta, self.windows[wid], self.actions.get(wid, [])

    def legacy_actions(self, wid):
        """Project score columns used by CL152/155/158/160, in millimetres."""
        kinds = {'S0': 0, 'D': 1, 'R': 2}
        for row in self.actions.get(wid, []):
            action, losses = row['action'], row['losses']
            projected = dict(window_id=wid, a_type=kinds[action['kind']],
                       o_slot=action['slot'], i_id=action['candidate_id'] or '',
                       J_top1_mm=losses['top1_ade_mm'], minADE_mm=losses['minade_mm'],
                       top1_mode=losses['top1'],
                       weighted_ade_mm=losses['weighted_ade_mm'])
            for key in ('G_del_mm', 'G_fill_mm'):
                if key in row:
                    projected[key] = row[key]
            yield projected
