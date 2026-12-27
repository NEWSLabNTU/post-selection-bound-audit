"""MTR scoring adapter. The registered package is imported read-only."""
import hashlib
import io
import os

import numpy as np
from wfledger import scoring as registered
from wfledger.storage import canonical, json_new


def score_window(meta, prediction, gt):
    trajectory, probability, top1 = prediction
    scored = [registered.loss_row(t, p, gt, m, k) for t, p, m, k in zip(trajectory, probability, top1, prediction.kept)]
    losses, per_query = [s[0] for s in scored], [s[1] for s in scored]
    base = losses[0]
    base_mode = base['top1']
    deletions = {a['slot']: loss for a, loss in zip(meta['actions'], losses) if a['kind'] == 'D'}
    rows = []
    flags = []
    for action, input_sha, loss, query, t in zip(meta['actions'], meta['input_sha256'], losses, per_query, trajectory):
        gains = {metric: base[metric] - loss[metric] for metric in registered.METRICS}
        geometric = base['top1_ade_mm'] - query[base_mode]
        switch = query[base_mode] - loss['top1_ade_mm']
        decomposition = gains['top1_ade_mm'] - (geometric + switch)
        row = dict(window_id=meta['window_id'], action=action, input_sha256=input_sha,
                   losses=loss, gains=gains)
        row['descriptive'] = registered.descriptive_row(t, gt, loss['top1'])
        if action['kind'] == 'R' and loss['top1'] != base_mode:
            loss['native_winner_ade_mm'] = query[base_mode]
        t6 = None
        if action['kind'] == 'R':
            deletion = deletions[action['slot']]['top1_ade_mm']
            del_gain = base['top1_ade_mm'] - deletion
            fill_gain = deletion - loss['top1_ade_mm']
            t6 = gains['top1_ade_mm'] - (del_gain + fill_gain)
            row.update(G_del_mm=del_gain, G_fill_mm=fill_gain, T6_residual_mm=t6)
        flags.append((decomposition, t6))
        rows.append(row)
    tolerance = registered.T6_TOL_MM
    if any(abs(d) > tolerance or (t is not None and abs(t) > tolerance) for d, t in flags):
        for row, (d, t) in zip(rows, flags):
            row.update(window_residual_exceeded=True, decomposition_residual_mm=d,
                       decomposition_exceeded=abs(d) > tolerance,
                       T6_exceeded=t is not None and abs(t) > tolerance)
    best = registered.window_best(meta['actions'], [r['gains']['top1_ade_mm'] for r in rows])
    return rows, best


class Labels:
    def __init__(self, reader, keep_raw):
        self.reader = reader
        self.keep_raw = set(keep_raw)
        self.raw = {}
        self.projected = {}
        self.errors = {}
        self.seen = set()

    def read(self, wid):
        if wid in self.seen:
            raise ValueError('label window requested more than once')
        self.seen.add(wid)
        gt, mask = self.reader.get(wid)
        try:
            # Classify malformed coordinates even when validity also fails.
            g = np.asarray(gt)
            if g.ndim == 2 and not np.isfinite(g[:registered.FRAMES, :2]).all():
                raise ValueError('nonfinite scoring coordinates')
            raw_mask = np.asarray(mask)
            if raw_mask.ndim == 1 and raw_mask.size >= registered.FRAMES:
                prefix = raw_mask[:registered.FRAMES]
                if not np.isin(prefix, [0, 1]).all():
                    raise ValueError('nonbinary raw scoring mask in first 30 frames')
            self.projected[wid] = registered.read_label({wid: (gt, mask)}, wid)
        except ValueError as exc:
            self.errors[wid] = str(exc)
            self.projected[wid] = None
        if wid in self.keep_raw and wid not in self.errors:
            self.raw[wid] = (gt, mask)
        return self.projected[wid]


def commit_bytes(path, payload):
    with path.open('xb') as output:
        output.write(payload)
        output.flush()
        os.fsync(output.fileno())


class ScoreFiles:
    """Keep one serialized representation in memory until independent commits finish."""
    def __init__(self):
        self.actions = io.BytesIO()
        self.windows = io.BytesIO()
        self.invalid = []

    def collect(self, ledger, labels, *, first, prediction_reader=None):
        read = prediction_reader or ledger.read_predictions
        for meta in ledger.windows:
            wid = meta['window_id']
            gt = labels.read(wid) if first else labels.projected[wid]
            if wid in labels.errors:
                self.invalid.append(dict(window_id=wid, reason=labels.errors[wid]))
                continue
            if gt is None:
                window = dict(window_id=wid, scorable=False, reason='not all 30 scoring frames valid')
            else:
                rows, best = score_window(meta, read(meta), gt)
                for row in rows:
                    self.actions.write(canonical(row) + b'\n')
                window = dict(window_id=wid, scorable=True, best=best, vehicle_day=meta['vehicle_day'],
                              recording_id=meta['key']['recording_id'])
            self.windows.write(canonical(window) + b'\n')

    def commit(self, ledger, directories):
        files = {'ACTIONS.jsonl': self.actions.getbuffer(), 'WINDOWS.jsonl': self.windows.getbuffer()}
        receipt = dict(status='passed', descriptive_fields=registered.DESCRIPTIVE, ledger_sha256=ledger.sha256,
                       actions_sha256=hashlib.sha256(files['ACTIONS.jsonl']).hexdigest(),
                       windows_sha256=hashlib.sha256(files['WINDOWS.jsonl']).hexdigest())
        if self.invalid:
            files['INVALID_WINDOWS.json'] = canonical(self.invalid) + b'\n'
            receipt.update(status='owner_disposition_required', invalid_count=len(self.invalid),
                           invalid_sha256=hashlib.sha256(files['INVALID_WINDOWS.json']).hexdigest())
        good, failed = [], []
        for directory in directories:
            try:
                directory.mkdir()
                for name, payload in files.items():
                    commit_bytes(directory/name, payload)
                json_new(directory/'RECEIPT.json', receipt)
                good.append(directory)
            except OSError as exc:
                failed.append(dict(path=str(directory), reason=str(exc)))
        if not good:
            error = OSError('no scoring output destination could be committed')
            error.in_memory_scores = self
            raise error
        return good, failed
