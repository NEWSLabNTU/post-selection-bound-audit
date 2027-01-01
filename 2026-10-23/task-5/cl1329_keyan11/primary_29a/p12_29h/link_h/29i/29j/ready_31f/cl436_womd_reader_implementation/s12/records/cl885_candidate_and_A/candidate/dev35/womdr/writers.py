"""Closed-list serializers (spec "Files written and who may read them", lines 435-456; W:111-115; X A6c).

Every write goes through `Writer`: the relative path must match one allowlisted pattern, the declared content classes must
be a subset of that pattern's classes, field names must avoid the forbidden vocabulary, and distribution summaries are
passed through `suppress` (<= 4 distinct units: count + suppression marker only) before any bytes are produced.
Exception records carry a bounded category label only; no message text derived from data is ever written.
"""
import csv
import io
import json
import math
import os
import re

import numpy as np

from .common import SUPPRESS_AT, Stop, sha256_bytes
from . import endpoints as EP

SEED = r'2026100[678]'
LEDGER = r'(original|eps0|eps1)'
ROLES = r'[A-Za-z0-9_\-]+'
_AUTOBOT_MECHANISM_SUMMARY = 'mechanism/AutoBot/SECOND_USE_31F_SUMMARY.json'
ALLOW = [
    (r'run/RELEASE\.json', 'KL'), (r'run/ACCESS_%s\.jsonl' % SEED, 'KL'), (r'run/STATUS\.json', 'KL'),
    (r'run/STATUS\.json\.tmp', 'KL'), (r'run/STOP\.json', 'KL'),
    (r'seed/%s/CENSUS\.jsonl' % SEED, 'KL'), (r'seed/%s/MAPPING\.jsonl' % SEED, 'KL'),
    (r'seed/%s/FINAL_IDS\.json' % SEED, 'KL'),
    (r'shared/SCENE_INDICES\.i64', 'K'), (r'shared/INDEX_RECEIPT\.json', 'K'), (r'shared/PREFIX_RECEIPT\.json', 'K'),
    (r'seed/%s/%s/(actions|windows)\.csv' % (SEED, LEDGER), 'KJL'), (r'seed/%s/%s/T1_B1\.csv' % (SEED, LEDGER), 'G'),
    (r'seed/%s/WINNERS\.jsonl' % SEED, 'KL'), (r'seed/%s/INPUT_STATUS\.json' % SEED, 'KL'),
    (r'seed/%s/SHA256SUMS\.txt' % SEED, 'K'),
    (r'seed/%s/store_%s\.npz' % (SEED, SEED), 'KJ'), (r'seed/%s/window_quantities\.csv' % SEED, 'KJ'),
    (r'seed/%s/(ARM_GAINS|NOISE_SCORES)\.csv' % SEED, 'KJ'),
    (r'seed/%s/(SEED_AGGREGATES\.json|PROFILE_AGGREGATES\.csv)' % SEED, 'GLK'),
    (r'seed/%s/ENDPOINT_AGGREGATES\.json' % SEED, 'G'), (r'joint/ENDPOINT_AGGREGATES\.json', 'G'),
    (r'seed/%s/RATIO_COMPONENTS\.csv' % SEED, 'DK'),
    (r'joint/(THRESHOLDS|INTEGRITY)\.json', 'GLK'), (r'joint/STEP1A_COMPONENTS\.csv', 'DK'),
    (r'pair/%s/(T1_H_consistency|T2_D_within|T3_oracle_transfer|T4_supplement_posthoc)\.csv' % ROLES, 'GK'),
    (r'pair/%s/(T1_effect_agreement|T2_transfer_split|T3_checks)\.csv' % ROLES, 'GK'),
    (r'pair/%s/(BANDS|RUN_CHECKS|WRAPPER_VALUES)\.json' % ROLES, 'GKL'), (r'pair/%s/(SHA256SUMS\.txt|DONE)' % ROLES, 'K'),
    (r'joint/(RESULTS|FORECASTS)\.csv', 'GKL'), (r'joint/READINGS\.json', 'GKL'),
    (r'joint/(SHA256SUMS\.txt|DONE)', 'K'),
    (r'seed/%s/PROJECTION_SIGN(_FAILURE)?\.json' % SEED, 'GK'),      # spec v0.3 amendment 01, rows 273-281, 285, 286
    (r'joint/PROJECTION_SIGN\.json', 'GKL'),                        # rows 282-286
    (r'joint/PROJECTION_SIGN_FAILURE\.json', 'GK'),                 # rows 285, 286
    (r'mechanism/AutoBot/seed/%s/SECOND_USE_31F\.npz' % SEED, 'KJL'),
    (re.escape(_AUTOBOT_MECHANISM_SUMMARY), 'G'),
]
FORBIDDEN_FIELD = re.compile(r'(^|_)(gt|truth|fde|mask|masks|traj|trajs|xy|residual|residuals|frame|frames|future|'
                             r'center_gt|coordinates?|signed_error_series|per_frame)(_|$)', re.I)
QUANTILE_FIELDS = ('median', 'q25', 'q75', 'ci95', 'median_ci95', 'min', 'max', 'q1', 'q3', 'hsm', 'low', 'high',
                   'primary95_low', 'primary95_high', 'nominal9875_low', 'nominal9875_high', 'band', 'five_number')


def suppress(stat, units):
    """Small-cell rule: keep identity, count and a suppression marker only when units <= 4 (A:409; W:113)."""
    if units is None or units > SUPPRESS_AT:
        return stat
    keep = {k: v for k, v in stat.items() if k not in QUANTILE_FIELDS}
    keep['suppressed_small_cell'] = True
    keep['units'] = int(units)
    return keep


def addendum_cell(stat, units):
    """Addendum report cell (spec 439; supplement 02 finding 9): at <= 4 distinct supporting scenes only identity labels,
    support counts and the suppression marker survive (no point, band, quantile or draw count)."""
    if units is None or units > SUPPRESS_AT:
        return stat
    keep = {k: v for k, v in stat.items()
            if isinstance(v, str) or k in ('n', 'units', 'level') or k.endswith('support') or k.startswith('support')}
    keep['suppressed_small_cell'] = True
    keep['units'] = int(units)
    return keep


def _clean(v):
    if isinstance(v, dict):
        return {str(k): _clean(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [_clean(x) for x in v]
    if isinstance(v, (np.floating, float)):
        f = float(v)
        return f if math.isfinite(f) else None
    if isinstance(v, (np.integer,)):
        return int(v)
    if isinstance(v, (np.bool_,)):
        return bool(v)
    if isinstance(v, set):
        return sorted(_clean(x) for x in v)
    return v


def _check_fields(obj, path=''):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if FORBIDDEN_FIELD.search(str(k)):
                raise Stop('forbidden_field', '%s%s' % (path, k))
            _check_fields(v, path + str(k) + '/')
    elif isinstance(obj, list):
        for v in obj[:50]:
            _check_fields(v, path)


class Writer:
    def __init__(self, root):
        self.root = os.path.realpath(root)
        self.written = {}
        from .environment import reserve_for
        self.reserve = reserve_for(self.root) if hasattr(os, 'statvfs') else 0

    def _capacity(self, nbytes):
        """Free space checked before every allocation (W:130): the write must leave the reserve intact."""
        if hasattr(os, 'statvfs'):
            st = os.statvfs(self.root)
            if st.f_bavail * st.f_frsize - nbytes < self.reserve:
                raise Stop('capacity', 'free disk would fall below the reserve')

    def _target(self, rel, classes):
        rel = rel.replace('\\', '/')
        for pat, allowed in ALLOW:
            if re.fullmatch(pat, rel):
                if not set(classes) <= set(allowed):
                    raise Stop('writer_class', rel)
                p = os.path.realpath(os.path.join(self.root, rel))
                if not p.startswith(self.root + os.sep):
                    raise Stop('writer_confinement', rel)
                os.makedirs(os.path.dirname(p), exist_ok=True)
                return p, rel
        raise Stop('writer_unlisted', rel)

    def _put(self, rel, classes, data, mode='xb'):
        p, rel = self._target(rel, classes)
        self._capacity(len(data))
        try:
            f = open(p, mode)
        except FileExistsError:
            raise Stop('writer_exists', 'target already written')
        try:
            with f:
                f.write(data)
                f.flush()
                os.fsync(f.fileno())
        except OSError:
            try:                                              # never leave a partial product of this process
                os.unlink(p)
            except OSError:
                pass
            raise Stop('write_failed', 'product not written')
        self.written[rel] = sha256_bytes(data) if mode == 'xb' else None
        return p

    def replace_json(self, rel, obj, classes):
        """Atomic replace of an administrative record (run/STATUS.json) through its listed staging name."""
        obj = _clean(obj)
        _check_fields(obj)
        data = (json.dumps(obj, sort_keys=True, indent=1, ensure_ascii=False, allow_nan=False) + '\n').encode('utf-8')
        p, rel = self._target(rel, classes)
        tmp, _ = self._target(rel + '.tmp', classes)
        self._capacity(len(data))
        try:
            with open(tmp, 'wb') as f:
                f.write(data)
                f.flush()
                os.fsync(f.fileno())
            os.replace(tmp, p)
        except OSError:
            raise Stop('write_failed', 'status record not replaced')
        return p

    def seed_state(self, seed, state, **extra):
        """run/STATUS.json: per-seed state and time (spec 441: attempts and state before lookup)."""
        from .common import now
        p = os.path.join(self.root, 'run', 'STATUS.json')
        cur = {'seeds': {}}
        if os.path.exists(p):
            with open(p, encoding='utf-8') as f:
                cur = json.load(f)
        cur.setdefault('seeds', {})[str(seed)] = dict(extra, state=state, time=now())
        return self.replace_json('run/STATUS.json', cur, 'KL')

    def json(self, rel, obj, classes):
        obj = _clean(obj)
        _check_fields(obj)
        data = (json.dumps(obj, sort_keys=True, indent=1, ensure_ascii=False, allow_nan=False) + '\n').encode('utf-8')
        return self._put(rel, classes, data)

    def autobot_mechanism_summary(self, projection):
        """Write the shared report projection after cellwise suppression on distinct scene support."""
        if type(projection) is not dict:
            raise Stop('mechanism_summary_projection', 'expected the projected aggregate report')
        return self.json(_AUTOBOT_MECHANISM_SUMMARY, projection, 'G')

    def endpoint_json(self, rel, obj, n, passer=None):
        if re.fullmatch(r'seed/%s/ENDPOINT_AGGREGATES\.json' % SEED, rel) and type(passer) is bool:
            EP.check_seed(obj, n, passer)
        elif rel == 'joint/ENDPOINT_AGGREGATES.json' and passer is None:
            if not isinstance(obj, dict) or (obj and obj.keys() != set(EP.PAIRS)):
                raise Stop('fde_product', 'joint endpoint field set')
            for cell in obj.values():
                EP.check_cell(cell, se=False, support=n)
        else:
            raise Stop('fde_product', 'endpoint write scope')
        data = (json.dumps(obj, sort_keys=True, allow_nan=False) + '\n').encode('utf-8')
        return self._put(rel, 'G', data)

    def jsonl(self, rel, rows, classes):
        out = []
        for r in rows:
            r = _clean(r)
            _check_fields(r)
            out.append(json.dumps(r, sort_keys=True, ensure_ascii=False, allow_nan=False))
        return self._put(rel, classes, ('\n'.join(out) + '\n').encode('utf-8'))

    def csv(self, rel, columns, rows, classes):
        for c in columns:
            if FORBIDDEN_FIELD.search(c):
                raise Stop('forbidden_field', c)
        buf = io.StringIO(newline='')
        w = csv.writer(buf, lineterminator='\n')
        w.writerow(columns)
        for r in rows:
            w.writerow(['' if x is None else (repr(float(x)) if isinstance(x, (float, np.floating)) else x) for x in r])
        return self._put(rel, classes, buf.getvalue().encode('utf-8'))

    def raw_int64(self, rel, array, classes):
        a = np.ascontiguousarray(array, dtype='<i8')
        return self._put(rel, classes, a.tobytes())

    def npz(self, rel, arrays, classes):
        for k in arrays:
            if FORBIDDEN_FIELD.search(k):
                raise Stop('forbidden_field', k)
        buf = io.BytesIO()
        np.savez(buf, **arrays)
        return self._put(rel, classes, buf.getvalue())

    def manifest(self, rel):
        lines = ['%s  %s' % (h, k) for k, h in sorted(self.written.items()) if h]
        return self._put(rel, 'K', ('\n'.join(lines) + '\n').encode('utf-8'))


_LABEL = re.compile(r'[a-z][a-z0-9_:]{0,63}')


def stop_label(stage, exc):
    """Bounded category and stage labels of a stop. Writes nothing."""
    if isinstance(exc, Stop) and _LABEL.fullmatch(exc.category):
        cat = exc.category
    else:
        name = type(exc).__name__
        cat = 'unexpected_' + name if re.fullmatch(r'[A-Za-z][A-Za-z0-9_]{0,39}', name) else 'unexpected_failure'
    return {'stage': stage if _LABEL.fullmatch(str(stage)) else 'unlabelled', 'category': cat}


def stop_record(writer, stage, exc):
    """Safe failure report (spec 503; supplement 02 finding 10): bounded category and stage labels only. No exception
    message or detail text is ever written or printed."""
    rec = stop_label(stage, exc)
    try:
        writer.json('run/STOP.json', rec, 'KL')
    except BaseException:
        rec['stop_record_written'] = False
    return rec
