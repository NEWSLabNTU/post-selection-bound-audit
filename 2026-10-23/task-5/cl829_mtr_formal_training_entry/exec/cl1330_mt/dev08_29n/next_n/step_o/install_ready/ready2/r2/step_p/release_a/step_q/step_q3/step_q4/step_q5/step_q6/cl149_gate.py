"""CL149 interface, Q6 review candidate. No issuer, launcher, output or access grant.

The original CL812 caller validates source bindings, formal ledger and A1, opens the
authorized reader and owns all outputs. CL100 alone implements the decision. This
version accepts explicit timestamps and explicit recording/day pairs only.
"""
import csv
import gzip
import hashlib
import io
import re
import sys
from numbers import Integral
from pathlib import Path

import numpy as np
from cl131 import cache_build as CB, native_rows as NR, scoring
from cl131.common import canonical_json, guard_path, window_id

VERSION = 'cl149-f3-q6-review-1'
SCORER = '2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5'
REFERENCE = 'c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb'
ELIGIBILITY = '0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945'
PURPOSE = 'minimum_usability_gate'


def _require(ok, reason):
    if not ok:
        raise ValueError(reason)


def _hash(data):
    return hashlib.sha256(data).hexdigest()


def _text(value):
    _require(isinstance(value, str) and value and value == value.strip(), 'identifier')
    return value


def _digest(value):
    _require(re.fullmatch('[0-9a-f]{64}', _text(value)), 'digest')
    return value


def _bound(path, expected):
    real = Path(guard_path(path)).resolve(strict=True)
    raw = Path(guard_path(real)).read_bytes()
    _require(_hash(raw) == _digest(expected), 'file version')
    return raw


def _load_pair(directory):
    """Follow the released CL131 A loader and verify the actual RP origin."""
    base = Path(guard_path(directory)).resolve(strict=True)
    target = base / 'ego_scorer.py'
    reference = base / 'reference_predictors.py'
    _require((scoring.EGO_SCORER_SHA256, scoring.REFERENCE_PREDICTORS_SHA256) ==
             (SCORER, REFERENCE), 'CL131 pins')
    _require(target.resolve() == target and reference.resolve() == reference, 'source alias')
    _bound(target, SCORER)
    _bound(reference, REFERENCE)
    if 'reference_predictors' in sys.modules:
        _require(Path(sys.modules['reference_predictors'].__file__).resolve() == reference,
                 'reference origin')
    module = scoring.load_ego_scorer(str(base))
    _require(Path(module.__file__).resolve() == target and
             Path(module.RP.__file__).resolve() == reference and
             module.ELIG_SHA == ELIGIBILITY, 'scorer origin')
    _bound(target, SCORER)
    _bound(reference, REFERENCE)
    return module


def load_ego_scorer(directory, eligibility):
    path = Path(guard_path(eligibility)).resolve(strict=True)
    _bound(path, ELIGIBILITY)
    scorer = _load_pair(directory)
    authority = scorer.load_eligibility(path)
    _require(authority is scorer.E and Path(authority.__file__).resolve() == path, 'eligibility origin')
    _bound(path, ELIGIBILITY)
    return scorer, authority


def _table(path, expected, columns):
    raw = _bound(path, expected)
    if str(path).endswith('.gz'):
        raw = gzip.decompress(raw)
    rows = csv.DictReader(io.StringIO(raw.decode('utf-8-sig'), newline=''), strict=True)
    header = rows.fieldnames or []
    _require(len(header) == len(set(header)) and set(columns) <= set(header), 'table header')
    values = list(rows)
    _require(values and all(None not in row and None not in row.values() for row in values),
             'table shape')
    return values


def split_vehicle_day(day):
    date, sep, vehicle = _text(day).partition('_')
    _require(sep == '_', 'vehicle day')
    return _text(vehicle), _text(date)


def identity(row):
    rec = _text(row['recording_id'])
    anchor = row['actual_anchor_timestamp_us']
    _require((isinstance(anchor, Integral) and not isinstance(anchor, bool)) or
             (isinstance(anchor, str) and re.fullmatch('[0-9]+', anchor)), 'anchor units')
    return rec, int(anchor), _digest(row['model_timestamps_sha256'])


def wid_of(row):
    rec, anchor, _ = identity(row)
    return window_id(rec, anchor)


def read_window_list(path, expected):
    rows = _table(path, expected, ('recording_id', 'actual_anchor_timestamp_us',
                                   'model_timestamps_sha256', 'vehicle_day'))
    seen = set()
    for row in rows:
        split_vehicle_day(row['vehicle_day'])
        wid = wid_of(row)
        _require(wid not in seen, 'repeated window')
        seen.add(wid)
    return rows


def read_matched(path, expected):
    """Explicit CSV or CSV.gz of matched recording_id,vehicle_day only."""
    rows = _table(path, expected, ('recording_id', 'vehicle_day'))
    result = {}
    for row in rows:
        rec = _text(row['recording_id'])
        _require(set(row) == {'recording_id', 'vehicle_day'}, 'matched projection')
        _require(rec not in result, 'repeated recording')
        split_vehicle_day(row['vehicle_day'])
        result[rec] = row['vehicle_day']
    return result


def authority_from_scene(scene, anchor):
    """Read only an explicit absolute 81-time vector and ego eligibility fields.
    No interpolation, relative time conversion, or inferred sampling clock.
    """
    meta = scene['metadata']
    sid = meta['sdc_id']
    track = scene['tracks'][sid]
    times = meta['timestamps_us']
    _require(len(times) == 81 and all(isinstance(t, Integral) and
             not isinstance(t, bool) for t in times), 'absolute timestamps')
    times = [int(t) for t in times]
    _require(times[20] == anchor and all(a < b for a,b in zip(times, times[1:])), 'scene anchor')
    valid = np.asarray(track['state']['valid'][:51]).copy()
    _require(valid.shape == (51,) and np.isin(valid, (0, 1)).all(), 'validity vector')
    ego = dict(type=track['type'], state=dict(valid=valid))
    return dict(timestamps_us=times[:51],
                model_timestamps_sha256=_hash(canonical_json(times).encode('utf-8')),
                scenario=dict(metadata=dict(sdc_id=sid), tracks={sid: ego}))


def _check_assembly(es, asm):
    rows = asm['eval_list']
    keys = [identity(row) for row in rows]
    wids = [wid_of(row) for row in rows]
    _require(keys and len(set(keys)) == len(keys) == len(set(wids)), 'window uniqueness')
    _require(_hash(canonical_json([list(k) for k in keys]).encode('utf-8')) ==
             asm['identities_sha256'], 'identity order')
    for name in ('hist', 'authority', 'model_outputs'):
        _require(set(asm[name]) == set(keys), 'assembly keys')
    days = {}
    for row, key in zip(rows, keys):
        _require(es.identity(row) == key, 'scorer identity')
        day = row['vehicle_day']
        _require(days.setdefault(key[0], day) == day and split_vehicle_day(day) ==
                 (row['vehicle_id'], row['date']), 'day binding')
        auth = asm['authority'][key]
        _require(auth['model_timestamps_sha256'] == key[2] and
                 auth['timestamps_us'][20] == key[1], 'authority identity')
    return list(zip(keys, wids))


def rehearse(es, elig, asm):
    """A1 identity and eligibility checks only. No truth reader or scoring."""
    _require(elig is es.E and elig is not None, 'eligibility binding')
    pairs = _check_assembly(es, asm)
    for key, _ in pairs:
        _require(np.all(es.authority_mask(asm['authority'][key], key)), 'authority completeness')
    return dict(identities_sha256=asm['identities_sha256'], windows=len(pairs))


def run_gate(es, asm, reader):
    """Consume only the CL812 caller's already checked reader. No grant here."""
    gate = reader.gate
    _require(gate['purpose'] == PURPOSE, 'reader purpose')
    if gate['split'] == 'synthetic':
        _require(gate['unlocked'] is False, 'synthetic gate')
    else:
        _require(gate['split'] == 'dev' and gate['unlocked'] is True, 'reader split')
        _digest(gate['registration_sha256'])
    _require(es.E is not None and es.ELIG_SHA == ELIGIBILITY, 'eligibility binding')
    pairs = _check_assembly(es, asm)
    records = {}
    for key, wid in pairs:
        gt, mask = reader.get(wid)
        records[key] = dict(asm['hist'][key], center_gt_trajs=gt, center_gt_trajs_mask=mask)
    return es.score(asm['eval_list'], records, asm['authority'], asm['model_outputs']), len(records)
