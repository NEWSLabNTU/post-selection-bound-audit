"""CL173 converter, step 1: one seed's scoring output -> one system slice of the frozen CL162 label table.

Inputs (all read-only):
  actions.csv / windows.csv   cl131.scoring output of the seed (Top-1 ADE and minADE@6 source)
  store.npz                   CL169 per-action metric store of the same seed (probability-weighted ADE source)
  cache_dir                   cache_v2 (label-free): candidate ID order of each replaceable window, the order the
                              v1.0 features used (features_v1.run reads the same cache meta files)
  feat_dir                    the v1.0 feature table (row order of D / Gdel, evaluation-window order of JS0 / switch)

Output slice directory (frozen table arrays restricted to one system; mm, no scaling - the frozen code divides by
100 itself when it builds training targets, core.train: y / 100):
  D.npy      float64 (3 metrics, n_oi)   D(o, i) = J(S0) - J(R(o, i)); feature row order
  Gdel.npy   float64 (3, n_o)            G_del(o) = J(S0) - J(D(o)); row widx * 14 + o - 1
  JS0.npy    float64 (3, n_eval)         J(S0); eval_windows.csv order
  switch.npy int8    (n_eval,)           1/0 = the scorer's Top-1 argmax swap (windows.csv best_swap) switches /
                                         keeps the Top-1 mode; -1 when H_w = 0 (no positive argmax, incl. L_w = 0)
  HEADER.json                            format, kind, system, binding, source SHAs, array SHAs, converter SHA
metrics = (top1, pw, min6): top1 from D_mm / G_del_mm / J_S0_mm (scoring output), min6 = minADE(S0) - minADE(a)
(scoring output), pw = pw(S0) - pw(a) (store).  The store's Top-1 ADE, minADE and Top-1 mode must equal the scoring
output's for every action (cross-check), else the conversion stops.

Usage: python -B -m cl173.convert --system 20261007 --actions A --windows W --store S --cache C --features F --out O
       [--kind real|synthetic] [--expect-actions SHA --expect-windows SHA --expect-store SHA --expect-cache SHA]
"""
import argparse
import csv
import json
import math
import os
import sys

import numpy as np

from .common import (A_DEL, A_REP, A_S0, ARRAYS, K, METRICS, REAL_MARKER, SLICE_FORMAT, STORE_FORMAT, SYNTHETIC_MARKER,
                     SYSTEMS, ConvertError, dump_json, feature_binding, sha256_file)


def read_csv_dicts(path):
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def load_features(feat_dir):
    man = json.load(open(os.path.join(feat_dir, 'MANIFEST.json'), encoding='utf-8'))
    for name in ('eval_windows.csv', 'windows_index.csv', 'index_oi.npy'):
        if sha256_file(os.path.join(feat_dir, name)) != man[name]['sha256']:
            raise ConvertError('feature file %s differs from MANIFEST.json' % name)
    ev = read_csv_dicts(os.path.join(feat_dir, 'eval_windows.csv'))
    wi = read_csv_dicts(os.path.join(feat_dir, 'windows_index.csv'))
    idx = np.load(os.path.join(feat_dir, 'index_oi.npy'), allow_pickle=False)
    ids = [r['window_id'] for r in ev]
    if ids != sorted(ids, key=lambda s: s.encode('utf-8')) or len(set(ids)) != len(ids):
        raise ConvertError('eval_windows.csv not in unique window_id byte order')
    for j, r in enumerate(wi):
        if int(r['widx']) != j:
            raise ConvertError('windows_index.csv widx order')
    n_oi = int(sum(int(r['n_rows']) for r in wi))
    if idx.shape != (n_oi, 4):
        raise ConvertError('index_oi.npy shape')
    return ev, wi, idx


def read_jsonl(path):
    with open(path, encoding='utf-8') as f:
        return [json.loads(line) for line in f if line.strip()]


def cache_cand_ids(cache_dir, window_ids):
    """cand_ids / slot_ids of the given windows from the cache meta files (SHA-checked, as features_v1 does)."""
    rows = {r['window_id']: r for r in read_jsonl(os.path.join(cache_dir, 'WINDOWS.jsonl'))}
    out = {}
    for wid in window_ids:
        row = rows[wid]
        mp = os.path.join(cache_dir, row['meta_file'])
        if sha256_file(mp) != row['meta_sha256']:
            raise ConvertError('cache meta SHA mismatch %s' % mp)
        with open(mp, encoding='utf-8') as f:
            meta = json.load(f)
        out[wid] = (list(meta['cand_ids']), list(meta['slot_ids']))
    return out


def load_store(path):
    z = np.load(path, allow_pickle=False)
    hdr = json.loads(bytes(z['header_json']).decode('utf-8'))
    if hdr.get('format') != STORE_FORMAT:
        raise ConvertError('store format %r' % hdr.get('format'))
    wids = json.loads(bytes(z['window_ids_json']).decode('utf-8'))
    data = {k: np.asarray(z[k]) for k in ('offsets', 'top1_ade', 'min_ade', 'pw_ade', 'top1_mode')}
    if len(wids) != hdr['n_windows'] or int(data['offsets'][-1]) != hdr['n_actions']:
        raise ConvertError('store header and arrays disagree')
    return hdr, wids, data


def iter_action_windows(path):
    """Yield (window_id, [row dicts]) for contiguous window blocks of actions.csv, in file order."""
    with open(path, newline='', encoding='utf-8') as f:
        cur, rows = None, []
        for r in csv.DictReader(f):
            if r['window_id'] != cur:
                if cur is not None:
                    yield cur, rows
                cur, rows = r['window_id'], []
            rows.append(r)
        if cur is not None:
            yield cur, rows


def as_bool(s):
    if s == 'True':
        return True
    if s == 'False':
        return False
    raise ConvertError('not a boolean: %r' % s)


def build_slice(system, actions, windows, store, cache_dir, feat_dir):
    if system not in SYSTEMS:
        raise ConvertError('unknown system %r' % system)
    ev, wi, idx = load_features(feat_dir)
    n_eval, n_repl = len(ev), len(wi)
    n_oi, n_o = idx.shape[0], K * n_repl
    wrows = {r['window_id']: r for r in read_csv_dicts(windows)}
    if len(wrows) != n_eval or set(wrows) != {r['window_id'] for r in ev}:
        raise ConvertError('windows.csv window set differs from the evaluation windows')
    shdr, swids, st = load_store(store)
    if swids != [r['window_id'] for r in ev]:
        raise ConvertError('store window order differs from the evaluation-window order')
    cands = cache_cand_ids(cache_dir, [r['window_id'] for r in wi])
    D = np.full((3, n_oi), np.nan)
    G = np.full((3, n_o), np.nan)
    J = np.full((3, n_eval), np.nan)
    S = np.full(n_eval, -2, dtype=np.int8)
    filled_d = np.zeros(n_oi, dtype=bool)
    filled_g = np.zeros(n_o, dtype=bool)
    n_actions = 0
    seen = 0
    for e, (wid, rows) in enumerate(iter_action_windows(actions)):
        if e >= n_eval or wid != ev[e]['window_id']:
            raise ConvertError('actions.csv window order differs from the evaluation-window order at block %d' % e)
        seen += 1
        a0, a1 = int(st['offsets'][e]), int(st['offsets'][e + 1])
        if a1 - a0 != len(rows):
            raise ConvertError('%s: store has %d actions, actions.csv %d' % (wid, a1 - a0, len(rows)))
        t1 = np.array([float(r['J_top1_mm']) for r in rows])
        mn = np.array([float(r['minADE_mm']) for r in rows])
        tm = np.array([int(r['top1_mode']) for r in rows])
        if not (np.array_equal(t1, st['top1_ade'][a0:a1]) and np.array_equal(mn, st['min_ade'][a0:a1])
                and np.array_equal(tm, st['top1_mode'][a0:a1])):
            raise ConvertError('%s: store Top-1 ADE / minADE / Top-1 mode differ from actions.csv' % wid)
        pw = st['pw_ade'][a0:a1]
        at = [int(r['a_type']) for r in rows]
        if any(a not in (A_S0, A_DEL, A_REP) for a in at):
            raise ConvertError('%s: unknown a_type' % wid)
        s0 = [j for j, a in enumerate(at) if a == A_S0]
        if len(s0) != 1:
            raise ConvertError('%s: %d S0 actions' % (wid, len(s0)))
        s0 = s0[0]
        w = wrows[wid]
        if not as_bool(w['scorable']):
            raise ConvertError('%s: not scorable' % wid)
        J0, M0, P0 = float(w['J_S0_mm']), float(w['minADE_S0_mm']), float(pw[s0])
        if J0 != t1[s0] or M0 != mn[s0]:
            raise ConvertError('%s: windows.csv S0 values differ from the S0 action' % wid)
        J[:, e] = (J0, P0, M0)
        H, bs = float(w['H_w_mm']), int(w['best_swap'])
        rep_j = [j for j, a in enumerate(at) if a == A_REP]
        dmm = [float(rows[j]['D_mm']) for j in rep_j]
        m0 = int(w['m0'])
        for j in rep_j:
            if as_bool(rows[j]['mode_switch']) != (int(rows[j]['top1_mode']) != m0):
                raise ConvertError('%s: mode_switch differs from top1_mode != m0' % wid)
        if H != (max(0.0, max(dmm)) if dmm else 0.0):
            raise ConvertError('%s: H_w_mm differs from max(0, max D_mm over replacements)' % wid)
        if dmm and bs != rep_j[int(np.argmax(dmm))]:
            raise ConvertError('%s: best_swap is not the first maximal replacement' % wid)
        if H > 0.0:
            S[e] = 1 if as_bool(rows[bs]['mode_switch']) else 0
        else:
            S[e] = -1
        widx = int(ev[e]['widx'])
        L = int(w['L_w'])
        if L != int(ev[e]['L_w']):
            raise ConvertError('%s: L_w differs between windows.csv and the features' % wid)
        if widx < 0:
            if any(a == A_REP for a in at):
                raise ConvertError('%s: replacements in a non-replaceable window' % wid)
            n_actions += len(rows)
            continue
        f = wi[widx]
        if f['window_id'] != wid or int(f['L_w']) != L or int(f['n_rows']) != K * L:
            raise ConvertError('%s: windows_index.csv row differs' % wid)
        cand_ids, slot_ids = cands[wid]
        if len(cand_ids) != L or len(set(cand_ids)) != L:
            raise ConvertError('%s: cache cand_ids length %d != L_w %d' % (wid, len(cand_ids), L))
        cpos = {str(c): i for i, c in enumerate(cand_ids)}      # actions.csv holds ids as text
        if len(cpos) != L:
            raise ConvertError('%s: cache cand_ids not unique as text' % wid)
        off = int(f['row_offset'])
        dels = 0
        for j, r in enumerate(rows):
            a = at[j]
            if a == A_S0:
                continue
            o = int(r['o_slot'])
            if not 1 <= o <= K or r['o_id'] != str(slot_ids[o]):
                raise ConvertError('%s: slot %r / id %r outside the 14 S0 slots or differs from the cache' % (wid, o, r['o_id']))
            if a == A_DEL:
                g = widx * K + o - 1
                if filled_g[g]:
                    raise ConvertError('%s: slot %d deleted twice' % (wid, o))
                if float(r['G_del_mm']) != float(r['D_mm']):
                    raise ConvertError('%s: G_del_mm != D_mm on a deletion' % wid)
                G[:, g] = (float(r['G_del_mm']), P0 - pw[j], M0 - mn[j])
                filled_g[g] = True
                dels += 1
            else:
                i = cpos.get(r['i_id'])
                if i is None:
                    raise ConvertError('%s: candidate %r not in the cache cand_ids' % (wid, r['i_id']))
                row = off + (o - 1) * L + i
                if filled_d[row] or tuple(int(x) for x in idx[row, :3]) != (widx, o, i):
                    raise ConvertError('%s: (o=%d, i=%d) does not map to a unique feature row' % (wid, o, i))
                D[:, row] = (float(r['D_mm']), P0 - pw[j], M0 - mn[j])
                filled_d[row] = True
        if dels != K:
            raise ConvertError('%s: %d deletions in a replaceable window (need 14)' % (wid, dels))
        n_actions += len(rows)
    if seen != n_eval:
        raise ConvertError('actions.csv has %d window blocks, need %d' % (seen, n_eval))
    if not (filled_d.all() and filled_g.all()):
        raise ConvertError('unfilled rows: D %d, Gdel %d' % (int((~filled_d).sum()), int((~filled_g).sum())))
    if not (np.isfinite(D).all() and np.isfinite(G).all() and np.isfinite(J).all()) or (S == -2).any():
        raise ConvertError('non-finite or unset value')
    if n_actions != int(st['offsets'][-1]):
        raise ConvertError('action count')
    return {'D': D, 'Gdel': G, 'JS0': J, 'switch': S}, {'n_actions': n_actions, 'n_windows': n_eval,
                                                        'store_header': shdr}


def write_slice(out, system, kind, arrays, sources, feat_dir, info):
    if kind not in ('real', 'synthetic'):
        raise ConvertError('kind')
    # provenance: a synthetic-marked slice only from a synthetic store (reverse.py writes split 'synthetic'), so real
    # scoring output (store split 'dev') can never carry the synthetic marker that opens without the unlock.  A
    # real-marked slice may be built from synthetic content (tests of the locked path).
    split = info['store_header'].get('split')
    if kind == 'synthetic' and split != 'synthetic':
        raise ConvertError('a synthetic-marked slice needs a synthetic store (split %r)' % split)
    sources = dict(sources, store_header={k: info['store_header'].get(k) for k in (
        'ledger_header_sha256', 'store_script_sha256', 'n_actions', 'n_windows', 'split', 'purpose')})
    os.makedirs(out, exist_ok=False)
    header = {'format': SLICE_FORMAT, 'kind': kind, 'system': system, 'system_index': SYSTEMS.index(system),
              'metrics': list(METRICS), 'binding': feature_binding(feat_dir), 'sources': sources, 'arrays': {},
              'counts': {'actions': info['n_actions'], 'windows': info['n_windows']},
              'units': 'mm, unscaled (the frozen pipeline divides by 100 when it builds training targets)',
              'converter_sha256': sha256_file(os.path.abspath(__file__))}
    header['marker'] = REAL_MARKER if kind == 'real' else SYNTHETIC_MARKER
    for name in ARRAYS:
        p = os.path.join(out, name + '.npy')
        np.save(p, arrays[name], allow_pickle=False)
        header['arrays'][name] = {'sha256': sha256_file(p), 'shape': list(arrays[name].shape),
                                  'dtype': str(arrays[name].dtype)}
    dump_json(os.path.join(out, 'HEADER.json'), header)
    return header


def main(argv=None):
    ap = argparse.ArgumentParser(description='CL173: scoring output of one seed -> system slice')
    ap.add_argument('--system', type=int, required=True)
    for k in ('actions', 'windows', 'store', 'cache', 'features', 'out'):
        ap.add_argument('--' + k, required=True)
    ap.add_argument('--kind', default='real', choices=('real', 'synthetic'))
    for k in ('actions', 'windows', 'store', 'cache'):
        ap.add_argument('--expect-' + k, default=None, help='SHA-256 the input must have (stop otherwise)')
    a = ap.parse_args(argv)
    sources = {}
    for k, p in (('actions_csv', a.actions), ('windows_csv', a.windows), ('store', a.store),
                 ('cache_header', os.path.join(a.cache, 'HEADER.json'))):
        sources[k] = {'path': os.path.abspath(p), 'sha256': sha256_file(p)}
    for k, src in (('actions', 'actions_csv'), ('windows', 'windows_csv'), ('store', 'store'), ('cache', 'cache_header')):
        want = getattr(a, 'expect_' + k)
        if want is not None and sources[src]['sha256'] != want:
            raise ConvertError('%s SHA %s != expected %s' % (src, sources[src]['sha256'], want))
    arrays, info = build_slice(a.system, a.actions, a.windows, a.store, a.cache, a.features)
    if a.kind == 'real' and info['store_header'].get('split') != 'synthetic':
        missing = [k for k in ('actions', 'windows', 'store', 'cache') if getattr(a, 'expect_' + k) is None]
        if missing:
            raise ConvertError('real scoring output needs --expect-%s (registered input SHAs)' % ', --expect-'.join(missing))
    h = write_slice(a.out, a.system, a.kind, arrays, sources, a.features, info)
    print(json.dumps({'slice_header_sha256': sha256_file(os.path.join(a.out, 'HEADER.json')),
                      'arrays': {k: v['sha256'] for k, v in h['arrays'].items()}}, sort_keys=True))
    return 0


if __name__ == '__main__':
    sys.exit(main())
