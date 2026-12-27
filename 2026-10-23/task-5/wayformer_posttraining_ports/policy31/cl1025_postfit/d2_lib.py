"""CL966 D2 shared helpers (label-free except where a caller passes an opened label table).

- load_frozen(code_dir): import the frozen cl162 package (v1.2, the CL231 code) from code_dir; returns (core, labels, report)
  and the SHA-256 of each module file actually imported.
- rebuild_actions(...): rebuild a CL231 Actions object from its stored actions CSV, checking every row against the
  label-free Dev structure; digest() is compared with the run-time oof_actions_sha256 by the caller.
- indep_agg(...): an aggregation written here, independent of core.agg3: window -> recording mean, recording ->
  vehicle-day mean (recordings equal), vehicle-day equal mean.  weight_by_windows=True is the deliberate wrong variant
  (recordings weighted by their window count inside a day) used only by the self-test to show the check can fail.
"""
import csv
import hashlib
import importlib
import json
import math
import os
import sys

import numpy as np

SYS = (20261006, 20261007, 20261008)
SYS_S = tuple(str(s) for s in SYS)
# theta name -> (policy, family, report key)   (run_pipeline.py lines 239-240; report.py lines 114-115)
THETA = (('theta1', 'P_del', 'del', '4_theta1'), ('theta2', 'P_del', 'del', '4_theta2'),
         ('theta3', 'G_direct', 'swap', '4_F_excess'), ('theta4', 'G_direct', 'swap', '4_F'))
# component of core.components used by each report key
COMPONENT = {'4_theta1': 'U', '4_theta2': 'theta2_term', '4_F_excess': 'F_excess', '4_F': 'F'}
CSV_HEADER = ['window_id', 'fold', 'replaceable', 'act', 'o', 'i', 'score', 'tau', 'T', 'pred_mm']


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def load_frozen(code_dir):
    code_dir = os.path.abspath(code_dir)
    if code_dir not in sys.path:
        sys.path.insert(0, code_dir)
    C = importlib.import_module('policy31.variants_v12.core')
    LB = importlib.import_module('policy31.cl1012_r1.labels_r4')
    RP = importlib.import_module('policy31.cl1012_r1.report_r4')
    if C.K != 31 or RP.K != 31 or LB.K != 31:
        raise RuntimeError("expected the Wayformer 31-slot package")
    shas = {}
    for m in (C, LB, RP):
        f = os.path.abspath(m.__file__)
        if not f.startswith(code_dir + os.sep):
            raise RuntimeError('module %s imported from %s, not from %s' % (m.__name__, f, code_dir))
        shas[m.__name__] = sha256_file(f)
    return C, LB, RP, shas


class ActionsMismatch(RuntimeError):
    pass


def rebuild_actions(C, dev, csv_path, kind):
    """Actions(dev, kind) with g, row, o (the three digest fields) rebuilt from a CL231 actions CSV."""
    with open(csv_path, newline='', encoding='utf-8') as f:
        rd = csv.reader(f)
        hdr = next(rd)
        rows = list(rd)
    if hdr != CSV_HEADER:
        raise ActionsMismatch('%s: header %r' % (csv_path, hdr))
    if len(rows) != dev.n:
        raise ActionsMismatch('%s: %d rows, dev has %d evaluation windows' % (csv_path, len(rows), dev.n))
    a = C.Actions(dev, kind)
    lookup = None
    if kind == 'swap':
        lookup = {}
        for r in range(dev.n_oi):
            lookup[(int(dev.row_window[r]), int(dev.row_o[r]), int(dev.row_i[r]))] = r
    for e, r in enumerate(rows):
        if r[0] != dev.window_id[e] or int(r[1]) != int(dev.fold[e]) or int(r[2]) != int(dev.repl[e]):
            raise ActionsMismatch('%s row %d: window_id / fold / replaceable differ from Dev' % (csv_path, e))
        act = int(r[3])
        if act not in (0, 1):
            raise ActionsMismatch('%s row %d: act %r' % (csv_path, e, r[3]))
        if act == 0:
            if r[4] != '' or r[5] != '':
                raise ActionsMismatch('%s row %d: o/i set on an abstention' % (csv_path, e))
            continue
        if not dev.repl[e]:
            raise ActionsMismatch('%s row %d: action on a non-replaceable window' % (csv_path, e))
        a.g[e] = True
        a.o[e] = int(r[4])
        if kind == 'swap':
            key = (int(dev.widx[e]), int(r[4]), int(r[5]))
            if key not in lookup:
                raise ActionsMismatch('%s row %d: (widx, o, i) %r not in index_oi' % (csv_path, e, key))
            a.row[e] = lookup[key]
        else:
            if r[5] != '':
                raise ActionsMismatch('%s row %d: i set on a deletion' % (csv_path, e))
            if not 1 <= a.o[e] <= C.K:
                raise ActionsMismatch('%s row %d: slot %d' % (csv_path, e, a.o[e]))
    return a


def indep_agg(dev, values, weight_by_windows=False):
    """Day-equal mean of per-window values; returns (mean, {day index: day value})."""
    values = np.asarray(values, dtype=np.float64)
    n_rec = len(dev.rec_names)
    n_day = len(dev.day_names)
    rec_sum = np.zeros(n_rec)
    rec_cnt = np.zeros(n_rec)
    np.add.at(rec_sum, dev.rec, values)
    np.add.at(rec_cnt, dev.rec, 1.0)
    rec_mean = rec_sum / rec_cnt
    w = rec_cnt if weight_by_windows else np.ones(n_rec)
    day_num = np.zeros(n_day)
    day_den = np.zeros(n_day)
    np.add.at(day_num, dev.rec_day, w * rec_mean)
    np.add.at(day_den, dev.rec_day, w)
    day_val = day_num / day_den
    return float(np.mean(day_val)), {d: float(day_val[d]) for d in range(n_day)}


def load_json(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def finite(x):
    return isinstance(x, float) and math.isfinite(x)
