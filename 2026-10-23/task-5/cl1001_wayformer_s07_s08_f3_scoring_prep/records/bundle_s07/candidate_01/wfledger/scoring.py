"""One-open synthetic access and independently receipted scoring stages."""
from contextlib import contextmanager
import json
from math import fsum
from pathlib import Path

import numpy as np

from .ledger import Ledger
from .radii import action_radii
from .storage import file_sha, json_new, json_read, json_rows_new, json_verified

FRAMES = 30
METRICS = ('top1_ade_mm', 'minade_mm', 'weighted_ade_mm')
T6_TOL_MM = 1e-6


class SyntheticLabels:
    """Stage A carries no live label reader or option to unlock dev."""
    def __init__(self, access_id, source):
        if not access_id:
            raise ValueError('a synthetic access needs an identity')
        self.access_id = access_id
        self.source = source
        self.opened = False

    @contextmanager
    def open(self):
        if self.opened:
            raise ValueError('synthetic access has already been opened')
        self.opened = True
        yield self.source


def read_label(source, wid):
    gt, mask = source[wid]
    gt, mask = np.asarray(gt), np.asarray(mask)
    if gt.ndim != 2 or gt.shape[0] < FRAMES or gt.shape[1] < 2 or mask.ndim != 1 or len(mask) < FRAMES:
        raise ValueError('scoring requires the registered 30-frame coordinate and mask shapes')
    if not mask[:FRAMES].astype(bool).all():
        return None
    gt = np.array(gt[:FRAMES, :2], dtype=np.float64, copy=True)
    if not np.isfinite(gt).all():
        raise ValueError('nonfinite scoring coordinates')
    return gt


def loss_row(trajectory, probability, gt, top1):
    trajectory = np.asarray(trajectory[:, :FRAMES, :2], dtype=np.float64)
    probability = np.asarray(probability, dtype=np.float64)
    # CL100 ego_scorer.py:95–120, followed by the CL169 weighted loss.
    per_mode = [
        1000.0 * fsum(np.linalg.norm(mode - gt, axis=1).tolist()) / FRAMES
        for mode in trajectory
    ]
    return dict(top1=int(top1), top1_ade_mm=per_mode[top1], minade_mm=min(per_mode),
                weighted_ade_mm=fsum(float(p) * mode_ade for p, mode_ade in zip(probability, per_mode)),
                per_mode_ade_mm=per_mode)


def window_best(actions, gains):
    best = None
    value = 0.0
    for action, gain in zip(actions, gains):
        if action['kind'] == 'R' and gain > value:
            best, value = action, float(gain)
    return dict(choice='replace' if best is not None else 'abstain', action=best, gain_mm=value)


def score_window(meta, prediction, gt):
    trajectory, probability, top1 = prediction
    losses = [loss_row(t, p, gt, m) for t, p, m in zip(trajectory, probability, top1)]
    base = losses[0]
    base_mode = base['top1']
    deletions = {a['slot']: loss for a, loss in zip(meta['actions'], losses) if a['kind'] == 'D'}
    result = []
    for action, input_sha, loss in zip(meta['actions'], meta['input_sha256'], losses):
        gains = {metric: base[metric] - loss[metric] for metric in METRICS}
        geometric = base['top1_ade_mm'] - loss['per_mode_ade_mm'][base_mode]
        switch = loss['per_mode_ade_mm'][base_mode] - loss['top1_ade_mm']
        if abs(gains['top1_ade_mm'] - (geometric + switch)) > T6_TOL_MM:
            raise ValueError('registered decomposition residual exceeds tolerance')
        row = dict(window_id=meta['window_id'], action=action, input_sha256=input_sha, losses=loss,
                   gains=gains, R_geom_mm=geometric, R_switch_mm=switch)
        if action['kind'] == 'R':
            deletion = deletions[action['slot']]['top1_ade_mm']
            del_gain = base['top1_ade_mm'] - deletion
            fill_gain = deletion - loss['top1_ade_mm']
            t6 = gains['top1_ade_mm'] - (del_gain + fill_gain)
            if abs(t6) > T6_TOL_MM:
                raise ValueError('registered T6 residual exceeds tolerance')
            row.update(G_del_mm=del_gain, G_fill_mm=fill_gain, T6_residual_mm=t6)
        result.append(row)
    best = window_best(meta['actions'], [r['gains']['top1_ade_mm'] for r in result])
    return result, best


def score_ledger(ledger, directory, labels):
    """Iterate one ledger. labels yields pre-approved per-window projected labels."""
    directory.mkdir()
    actions, windows = directory / 'ACTIONS.jsonl', directory / 'WINDOWS.jsonl'
    with json_rows_new(actions) as write_action, json_rows_new(windows) as write_window:
        for meta in ledger.windows:
            wid = meta['window_id']
            gt = labels(wid)
            if gt is None:
                write_window(dict(window_id=wid, scorable=False, reason='not all 30 scoring frames valid'))
                continue
            rows, best = score_window(meta, ledger.read_predictions(meta), gt)
            for row in rows:
                write_action(row)
            write_window(dict(window_id=wid, scorable=True, best=best, vehicle_day=meta['vehicle_day'],
                              recording_id=meta['key']['recording_id']))
    receipt = dict(status='passed', ledger_sha256=ledger.sha256, actions_sha256=file_sha(actions),
                   windows_sha256=file_sha(windows))
    json_new(directory / 'RECEIPT.json', receipt)
    return receipt


def write_radii(ledger, scores, path, saved_labels):
    scores = Path(scores)
    receipt = json_read(scores / 'RECEIPT.json')
    if file_sha(scores / 'ACTIONS.jsonl') != receipt['actions_sha256'] or receipt['ledger_sha256'] != ledger.sha256:
        raise ValueError('radius source does not match its scoring receipt')
    with (scores / 'ACTIONS.jsonl').open(encoding='utf-8') as source, json_rows_new(path) as write:
        for meta in ledger.windows:
            gt = saved_labels[meta['window_id']]
            if gt is None:
                continue
            t, p, _ = ledger.read_predictions(meta)
            for trajectory, probability, action, digest in zip(t, p, meta['actions'], meta['input_sha256']):
                row = json.loads(next(source))
                if (row['window_id'] != meta['window_id'] or row['action'] != action
                        or row['input_sha256'] != digest):
                    raise ValueError('radius action identities disagree with the stored scores')
                radii = action_radii(trajectory[:, :FRAMES, :2], probability, gt, row['losses'])
                write(dict(window_id=row['window_id'], action=action, input_sha256=digest,
                           losses=row['losses'], radii_mm=radii))
        if next(source, None) is not None:
            raise ValueError('radius source has excess action rows')


def radius_stage(directory, name, ledger, scores, saved_labels):
    output = directory / (name + '.jsonl')
    try:
        write_radii(ledger, scores, output, saved_labels)
        result = dict(status='passed', ledger_sha256=ledger.sha256,
                      scoring_receipt_sha256=file_sha(scores / 'RECEIPT.json'), radii_sha256=file_sha(output))
    except Exception as exc:
        result = dict(status='failed', error=f'{type(exc).__name__}: {exc}', ledger_sha256=ledger.sha256,
                      rigorous_enclosures='undetermined')
    try:
        json_new(directory / (name + '_RECEIPT.json'), result)
    except OSError as exc:
        result = dict(status='failed', ledger_sha256=ledger.sha256, rigorous_enclosures='undetermined',
                      error=f'{type(exc).__name__}: could not commit radius receipt: {exc}')
    return result


def run_dual_scoring(formal_dir, formal_sha, certificate_dir, certificate_sha, *,
                     packing_receipt, packing_receipt_sha256, access, destination):
    if type(access) is not SyntheticLabels:
        raise ValueError('Stage A scoring supports synthetic label access only')
    packing_receipt = Path(packing_receipt)
    packing = json_verified(packing_receipt, packing_receipt_sha256)
    if (packing['schema'] != 'cl787-packing-v1' or packing['status'] != 'ready'
            or packing['formal_sha256'] != formal_sha or packing['certificate_sha256'] != certificate_sha
            or file_sha(packing_receipt.parent / 'DIFFERENCES.jsonl') != packing['differences_sha256']):
        raise ValueError('registered access requires settled and bound label-free packing checks')
    formal = Ledger(formal_dir, formal_sha)
    if formal.header['packing'] != 'formal':
        raise ValueError('the first ledger must be formal')
    for row in formal.windows:
        formal.read_predictions(row)
    destination = Path(destination)
    destination.mkdir()
    json_new(destination / 'ACCESS.json', dict(access_id=access.access_id, split='synthetic',
                                              formal_sha256=formal_sha, certificate_sha256=certificate_sha,
                                              packing_receipt_sha256=packing_receipt_sha256))
    saved = {}
    with access.open() as source:
        def once(wid):
            if wid in saved:
                raise ValueError('label window requested more than once')
            saved[wid] = read_label(source, wid)
            return saved[wid]

        formal_out = destination / 'formal'
        formal_result = score_ledger(formal, formal_out, once)
        formal_radii = radius_stage(destination, 'FORMAL_RADII', formal, formal_out, saved)
        certificate_out = destination / 'certificate'
        try:
            certificate = Ledger(certificate_dir, certificate_sha)
            if certificate.header['packing'] != 'certificate' or [r['window_id'] for r in certificate.windows] != list(saved):
                raise ValueError('certificate window support or role differs from the formal access')
            certificate_result = score_ledger(certificate, certificate_out, saved.__getitem__)
        except Exception as exc:
            certificate_result = dict(status='failed', ledger_sha256=certificate_sha, error=f'{type(exc).__name__}: {exc}')
            json_new(destination / 'CERTIFICATE_FAILURE.json', certificate_result)
            return dict(formal=formal_result, formal_radii=formal_radii, certificate=certificate_result)
        cert_radii = radius_stage(destination, 'CERTIFICATE_RADII', certificate, certificate_out, saved)
    return dict(formal=formal_result, formal_radii=formal_radii, certificate=certificate_result,
                certificate_radii=cert_radii)
