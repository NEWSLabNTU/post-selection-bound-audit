"""CL429 main implementation: C-train bias tables (addendum 04 frozen, section 5) and the item-12b training-split
tables (section 4; CL254 spec v1.1 sections 2-3, same code) from the sealed CL268 RECORDS.npz, one per seed.

usage: python cl429_tables.py --input RECORDS.npz --input-sha256 HEX --out DIR [--expect-n N --expect-fast N]

Sealing (brief, constraint 4): bias and displacement values flow only 'computed -> saved'.  Every printed line is a
JSON object with counts, cut points (history-only), booleans, fixed codes or SHA-256; failures print a fixed code only.

Output (per seed s):  C_TRAIN_<s>.npz      arrays exactly {'cuts' (9,), 'values' (10, 30, 2)} float64, so that
                                           analysis_core.CorrectionTable(**np.load(path)) loads it (minimum_speed 0.5)
                      C_TRAIN_<s>_META.json counts per layer, cut points, rules, input SHA (no bias value)
                      TABLE_12B_<s>.json   item-12b training-split table (bias / displacement values)
"""
import argparse
import hashlib
import io
import json
import os
import sys
import zipfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl243_core as P   # noqa: E402  decile_cuts, stratum_p10, stratum_p3
import cl244_core as Q   # noqa: E402  stratum_median
import cl254_core as K   # noqa: E402  cells, mean_median, hsm, T_IDX, T_NAMES, P3_NAMES, A0_NAMES

SEEDS = (20261006, 20261007, 20261008)
MIN_SPEED = 0.5
MIN_LAYER = 5
SMALL_CELL = 4          # section 7: cells with <= 4 units report the count (and mean) only, no median / HSM
BOUND = {'cl240_core.py': '00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40',
         'cl243_core.py': '5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8',
         'cl244_core.py': '97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c',
         'cl247_core.py': '4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db',
         'cl254_core.py': 'e1457b229ba90e058362e79421c04207270e4c36fcec9d8fe7c874f270171ec0'}


class Stop(Exception):
    def __init__(self, code, **ctx):
        super().__init__(code)
        self.code, self.ctx = code, {k: int(v) for k, v in ctx.items()}


def emit(ev, **kv):
    print(json.dumps(dict(ev=ev, **kv), sort_keys=True), flush=True)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def write_private(path, data):
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, 'wb') as f:
        f.write(data)


def npz_bytes(arrays):
    """Byte-deterministic .npz (stored, fixed timestamps), readable by numpy.load."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w', compression=zipfile.ZIP_STORED) as zf:
        for k in sorted(arrays):
            b = io.BytesIO()
            np.lib.format.write_array(b, np.ascontiguousarray(arrays[k]), allow_pickle=False)
            zi = zipfile.ZipInfo(k + '.npy', date_time=(1980, 1, 1, 0, 0, 0))
            zi.create_system = 3
            zi.external_attr = 0o600 << 16
            zf.writestr(zi, b.getvalue())
    return buf.getvalue()


def json_bytes(obj):
    return (json.dumps(obj, indent=1, sort_keys=True, allow_nan=True) + '\n').encode()


def load_records(path, seeds):
    with np.load(path, allow_pickle=False) as z:
        need = ['v0', 'a0_tier', 'tier_p3', 'u'] + ['%s_%d' % (k, s) for s in seeds for k in ('e', 'e_mix')]
        if any(k not in z.files for k in need):
            raise Stop('E402')
        return {k: np.array(z[k]) for k in need}


# ------------------------------------------------------------------------------------------------ C-train (section 5)
def fit_c_train(E, v0):
    """Records with v0 >= 0.5; cuts = cl243_core.decile_cuts on them; layer = stratum_p10; per-layer per-time
    per-component median (cl244_core.stratum_median = numpy.median, record-equal).  Stops on a layer < 5 records or
    any non-finite value; never fills a zero correction."""
    E = np.asarray(E, dtype=np.float64)
    v0 = np.asarray(v0, dtype=np.float64)
    if not np.isfinite(v0).all():
        raise Stop('E410')
    fast = np.flatnonzero(v0 >= MIN_SPEED)
    cuts = np.asarray(P.decile_cuts(v0[fast]), dtype=np.float64)
    layer = P.stratum_p10(v0[fast], cuts)
    counts = [int(np.sum(layer == s)) for s in range(10)]
    if min(counts) < MIN_LAYER:
        raise Stop('E411', layer=int(np.argmin(counts)))
    values = np.empty((10, 30, 2), dtype=np.float64)
    for s in range(10):
        values[s] = Q.stratum_median(E[fast], np.flatnonzero(layer == s))
    if values.shape != (10, 30, 2) or not np.isfinite(values).all() or not np.isfinite(cuts).all():
        raise Stop('E412')
    return {'cuts': cuts, 'values': values, 'counts': counts, 'n_fast': int(len(fast))}


# ------------------------------------------------------------------------------------------------ item 12b
def cell_stats(v, with_hsm):
    """K.mean_median (record-equal), plus K.hsm for u; small-cell rule of section 7 drops median / HSM at n <= 4."""
    out = K.mean_median(v)
    if out['n'] and with_hsm:
        out['hsm'] = K.hsm(v)
    if 0 < out['n'] <= SMALL_CELL:
        out.pop('median', None)
        out.pop('hsm', None)
        out['small_cell'] = True
    return out


def table_12b(src, cells, with_hsm):
    """x component at output frames 10, 20, 30 (1, 2, 3 s) for every P3 and P3 x a0 cell."""
    out = {}
    for cname, m in cells:
        out[cname] = {tn: cell_stats(src[m, ti, 0], with_hsm) for ti, tn in zip(K.T_IDX, K.T_NAMES)}
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--input', required=True)
    ap.add_argument('--input-sha256', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--expect-n', type=int)
    ap.add_argument('--expect-fast', type=int)
    a = ap.parse_args(argv)
    try:
        for nm, d in BOUND.items():
            if sha256_file(os.path.join(HERE, nm)) != d:
                raise Stop('E401')
        before = sha256_file(a.input)
        if before != a.input_sha256:
            raise Stop('E403')
        emit('input', sha256_before=before)
        R = load_records(a.input, SEEDS)
        v0, n = R['v0'], len(R['v0'])
        st3 = P.stratum_p3(v0)
        if not np.array_equal(st3, R['tier_p3']):
            raise Stop('E404')
        n_fast = int(np.sum(v0 >= MIN_SPEED))
        emit('records', n=n, n_fast=n_fast, n_slow=n - n_fast)
        if (a.expect_n is not None and n != a.expect_n) or (a.expect_fast is not None and n_fast != a.expect_fast):
            raise Stop('E405')
        if os.path.exists(a.out):
            raise Stop('E406')
        os.makedirs(a.out, mode=0o700)
        cells = K.cells(st3, R['a0_tier'])
        cell_counts = {nm: int(m.sum()) for nm, m in cells}
        written = []
        for s in SEEDS:
            ct = fit_c_train(R['e_%d' % s], v0)
            if ct['n_fast'] != n_fast:
                raise Stop('E413')
            f_npz = 'C_TRAIN_%d.npz' % s
            write_private(os.path.join(a.out, f_npz), npz_bytes({'cuts': ct['cuts'], 'values': ct['values']}))
            meta = {'seed': s, 'input_sha256': before, 'n_records': n, 'n_fast': ct['n_fast'], 'minimum_speed': MIN_SPEED,
                    'cuts': [float(c) for c in ct['cuts']], 'cuts_repr': [repr(float(c)) for c in ct['cuts']],
                    'layer_counts': ct['counts'], 'error_field': 'e_%d' % s,
                    'rule': 'addendum 04 frozen section 5: v0 >= 0.5 m/s; cuts = cl243_core.decile_cuts; layer = '
                            'cl243_core.stratum_p10; value = cl244_core.stratum_median (numpy.median, record-equal)',
                    'load': 'analysis_core.CorrectionTable(**numpy.load(C_TRAIN_<seed>.npz)); minimum_speed default 0.5',
                    'file': f_npz}
            write_private(os.path.join(a.out, 'C_TRAIN_%d_META.json' % s), json_bytes(meta))
            emit('c_train', seed=s, n_fast=ct['n_fast'], layer_counts=ct['counts'], cuts=meta['cuts_repr'],
                 shape_ok=True, finite=True)
            t = {'seed': s, 'input_sha256': before, 'n_records': n, 'weighting': 'record-equal',
                 'component': 'x', 'times': {'t10': '1 s', 't20': '2 s', 't30': '3 s'},
                 'small_cell_rule': 'n <= 4: count and mean only (no median, no HSM), addendum 04 section 7',
                 'cells_count': cell_counts,
                 'top1_e': table_12b(R['e_%d' % s], cells, False),
                 'mix_e': table_12b(R['e_mix_%d' % s], cells, False),
                 'cv_e': table_12b(-R['u'], cells, False),
                 'u': table_12b(R['u'], cells, True)}
            write_private(os.path.join(a.out, 'TABLE_12B_%d.json' % s), json_bytes(t))
            written += [f_npz, 'C_TRAIN_%d_META.json' % s, 'TABLE_12B_%d.json' % s]
        emit('cells', counts=cell_counts, small_cells=sorted(k for k, v in cell_counts.items() if 0 < v <= SMALL_CELL),
             empty_cells=sorted(k for k, v in cell_counts.items() if v == 0))
        after = sha256_file(a.input)
        emit('input', sha256_after=after, unchanged=(after == before))
        if after != before:
            raise Stop('E407')
        emit('done', files=written)
        return 0
    except Stop as e:
        emit('stop', code=e.code, **e.ctx)
        return 3
    except BaseException:  # noqa: BLE001 - fixed code only, nothing of the exception is printed
        emit('stop', code='E499')
        return 4


if __name__ == '__main__':
    sys.exit(main())
