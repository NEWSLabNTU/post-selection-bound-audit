"""Label-free integrity and registered differences between the two packings."""
from pathlib import Path

import numpy as np

from .ledger import Ledger
from .storage import file_sha, json_new, json_rows_new

FRAMES = 30
INVESTIGATE_MM, HOLD_MM = 0.1, 1.0


def coordinate_status(max_xy_mm):
    if max_xy_mm > HOLD_MM:
        return 'hold'
    if max_xy_mm > INVESTIGATE_MM:
        return 'investigate'
    return 'ready'


def flip_reachable(reference_margin, max_probability_difference):
    return reference_margin <= 2 * max_probability_difference


def compare_window(formal, certificate):
    ft, fp, fi = formal
    ct, cp, ci = certificate
    ft, ct = ft[:, :, :FRAMES, :2].astype(np.float64), ct[:, :, :FRAMES, :2].astype(np.float64)
    f = np.arange(len(fi))
    selected = ft[f, fi] - ct[f, ci]
    e = 1000 * np.hypot(selected[..., 0], selected[..., 1]).mean(axis=1)
    mode_delta = ft - ct
    distances = 1000 * np.hypot(mode_delta[..., 0], mode_delta[..., 1])
    e6 = distances.mean(axis=2).max(axis=1)
    coordinates = distances.max(axis=(1, 2))
    fp, cp = fp.astype(np.float64), cp.astype(np.float64)
    ordered_f, ordered_c = np.sort(fp, axis=1), np.sort(cp, axis=1)
    margin_f = ordered_f[:, -1] - ordered_f[:, -2]
    margin_c = ordered_c[:, -1] - ordered_c[:, -2]
    max_probability_difference = np.max(np.abs(fp - cp), axis=1)
    for i in range(len(e)):
        flipped = bool(fi[i] != ci[i])
        reachable = flip_reachable(margin_f[i], max_probability_difference[i])
        if flipped and not reachable:
            raise ValueError('Top-1 flip cannot be reached from the stored probabilities')
        yield dict(e_mm=float(e[i]), e6_mm=float(e6[i]), max_xy_mm=float(coordinates[i]),
                   formal_top1=int(fi[i]), certificate_top1=int(ci[i]), top1_flip=flipped,
                   formal_margin=float(margin_f[i]), certificate_margin=float(margin_c[i]),
                   max_probability_difference=float(max_probability_difference[i]),
                   flip_reachable=bool(reachable))


def compare_ledgers(formal_dir, formal_hash, certificate_dir, certificate_hash, destination):
    if Path(formal_dir).resolve() == Path(certificate_dir).resolve():
        raise ValueError('formal and certificate must use distinct ledger roots')
    formal, certificate = Ledger(formal_dir, formal_hash), Ledger(certificate_dir, certificate_hash)
    common = ('model', 'cache_sha256', 'code_sha256', 'K', 'slots', 'store')
    if (formal.header['packing'] != 'formal' or certificate.header['packing'] != 'certificate'
            or any(formal.header[x] != certificate.header[x] for x in common)):
        raise ValueError('paired ledger identities or roles differ')
    identity_fields = ('window_id', 'key', 'vehicle_day', 'slot_ids', 'candidate_ids', 'actions', 'input_sha256')
    if len(formal.windows) != len(certificate.windows):
        raise ValueError('paired window counts differ')
    destination = Path(destination)
    destination.mkdir()
    path = destination / 'DIFFERENCES.jsonl'
    flips = count = 0
    maximum = 0.0
    with json_rows_new(path) as write:
        for left, right in zip(formal.windows, certificate.windows):
            if any(left[k] != right[k] for k in identity_fields):
                raise ValueError('paired window or action identity differs')
            compared = compare_window(formal.read_predictions(left), certificate.read_predictions(right))
            for identity, input_hash, row in zip(left['actions'], left['input_sha256'], compared):
                write(dict(window_id=left['window_id'], action=identity, input_sha256=input_hash, **row))
                flips += row['top1_flip']
                count += 1
                maximum = max(row['max_xy_mm'], maximum)
    receipt = dict(schema='cl787-packing-v1', formal_sha256=formal_hash,
                   certificate_sha256=certificate_hash, differences_sha256=file_sha(path),
                   status=coordinate_status(maximum), max_xy_mm=maximum, top1_flips=flips, actions=count)
    json_new(destination / 'RECEIPT.json', receipt)
    return receipt
