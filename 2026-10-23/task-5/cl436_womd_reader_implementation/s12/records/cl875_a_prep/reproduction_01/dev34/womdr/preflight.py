"""Label-free superset preflight, completed before the provider exists (supplement 02 findings 4 and 17; spec 24-30,
38-43; W:38-42).

Every check runs on the complete cached superset, not on survivors:
  cache       every WINDOWS.jsonl row and meta (CL308 roster rules, cl308_common.py:330-376) and every NPZ (exact key set,
              predicted-track index 0, slot/candidate leading dimensions, binary masks, finite floats)
  ledger      DONE_ledger_<seed> marker (seed, store, windows, actions, artifact digests), HEADER (own seed, xy30, cache
              digest, registered checkpoint, batch 128), ACTION_IDENTITIES.jsonl reconciled with the cache maps and with
              every shard's integer action arrays; per shard dtypes, shapes, finite values, probability sums (CL152:53,
              211-216), stored Top-1 = first argmax for actions and order controls (forward_cl250_r3.py:166-176)
  features    history and S0 feature rows: one per cached ID, finite registered columns, L_w equal to the cache
  CL429       C-train meta and TABLE_12B: own seed, upstream RECORDS digest, record and high-speed counts, cell counts,
              every 12b leaf's schema and small-cell form (cl429_tables.py:116-130,172-194)
Nothing here opens a label, annotation or converted source.
"""
import json
import math
import os

import numpy as np

from .common import Stop, check_sha, sha256_file
from .inputs import confined, read_jsonl

TOL_PSUM = 1e-6                                    # CL152 cl152_desc.py:53
AGENT_FIELDS = ('obj_trajs', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos')
NPZ_KEYS = frozenset(['s0_' + f for f in AGENT_FIELDS] + ['cand_' + f for f in AGENT_FIELDS] +
                     ['w_map_polylines', 'w_map_polylines_mask', 'w_map_polylines_center', 'w_track_index_to_predict',
                      'w_center_objects_world', 'w_map_center', 'w_center_objects_type'])
CELLS = ['P3=%s' % p for p in ('static', 'mid', 'high')] + \
    ['P3=%s|a0=%s' % (p, a) for p in ('static', 'mid', 'high') for a in ('dec', 'flat', 'acc')]
TIMES = ('t10', 't20', 't30')
SOURCES_12B = ('top1_e', 'mix_e', 'cv_e', 'u')


def enumerate_actions(slot_ids, cand_ids):
    """cl131 semantics.enumerate_actions (lines 28-37): S0, deletions, then the full replacement grid."""
    nv = 0
    while nv < len(slot_ids) and slot_ids[nv] is not None:
        nv += 1
    acts = [[0, -1, -1]] + [[1, o, -1] for o in range(1, nv)]
    if cand_ids:
        acts += [[2, o, i] for o in range(1, nv) for i in range(len(cand_ids))]
    return acts


def _finite_floats(arrs):
    return all(np.isfinite(a).all() for a in arrs if a.dtype.kind == 'f')


def check_cache_superset(cache, metas):
    for i, w in enumerate(cache.ids):
        r, m = cache.rows[i], metas[w]
        sl = list(m['slot_ids'])
        nv = 0
        while nv < len(sl) and sl[nv] is not None:
            nv += 1
        k, L = nv - 1, len(m['cand_ids'])
        if r.get('status') != 'cached' or len(sl) != 15 or any(x is not None for x in sl[nv:]):
            raise Stop('cache_identity', 'row status or slot map')
        if not (m.get('window_id') == m.get('scenario_id') == w and m.get('status') == 'cached' and
                isinstance(m.get('t1'), dict) and m['t1'] and all(v is True for v in m['t1'].values())):
            raise Stop('cache_identity', 'meta identity or native comparison flags')
        if int(m['n_occ']) != k or int(m['L_w']) != L or k > 14 or (L > 0 and k != 14):
            raise Stop('cache_identity', 'occupancy or candidate count')
        if (r.get('native'), r.get('deletion'), r.get('replacement'), r.get('order')) != (1, k, 14 * L, k):
            raise Stop('cache_identity', 'index action counts')
        ids = sl[:nv] + list(m['cand_ids'])
        if len(set(ids)) != len(ids):
            raise Stop('cache_identity', 'duplicate track id across slots and candidates')
        ap = confined(cache.dir, r['npz_file'])
        check_sha(ap, r['npz_sha256'], 'cache shard')
        with np.load(ap, allow_pickle=False) as z:
            a = {x: z[x] for x in z.files}
        if set(a) != NPZ_KEYS or int(np.asarray(a['w_track_index_to_predict']).reshape(())) != 0:
            raise Stop('cache_identity', 'cache NPZ keys or predicted track')
        for pre, n in (('s0_', 15), ('cand_', L)):
            t, mk = a[pre + 'obj_trajs'], a[pre + 'obj_trajs_mask']
            if t.shape[0] != n or mk.shape != t.shape[:2] or a[pre + 'obj_trajs_pos'].shape[:2] != t.shape[:2] or \
                    a[pre + 'obj_trajs_last_pos'].shape[0] != n or not np.isin(mk, (0, 1)).all():
                raise Stop('cache_identity', 'agent array shapes or masks')
        if not _finite_floats(a.values()) or not np.isin(a['w_map_polylines_mask'], (0, 1)).all():
            raise Stop('cache_identity', 'non-finite cache values or map mask')


def check_ledger_superset(spec, ledger, cache, metas, seed, registered_checkpoint):
    """Original ledger leaf authentication and reconciliation on every cached window."""
    root = os.path.dirname(os.path.realpath(ledger.dir))
    dp = os.path.join(root, 'DONE_ledger_%d' % seed)
    if not spec.get('done_sha256'):
        raise Stop('ledger_provenance', 'DONE_ledger marker not bound')
    check_sha(dp, spec['done_sha256'], 'DONE_ledger marker')
    with open(dp, encoding='utf-8') as f:
        done = json.load(f)
    total = sum(int(r['actions']) for r in ledger.rows)
    if int(done.get('seed', -1)) != seed or done.get('store') != 'xy30' or int(done.get('windows', -1)) != len(cache.ids) \
            or int(done.get('actions', -1)) != total or done.get('artifacts') != {
                'HEADER.json': spec['header_sha256'], 'INDEX.json': spec['index_sha256'],
                'ACTION_IDENTITIES.jsonl': spec['identities_sha256']}:
        raise Stop('ledger_provenance', 'DONE_ledger marker contents')
    h = ledger.header
    if int(h.get('seed', -1)) != seed or h.get('store') != 'xy30' or int(h.get('batch_size', -1)) != 128 or \
            registered_checkpoint not in json.dumps(h.get('checkpoint'), sort_keys=True):
        raise Stop('ledger_provenance', 'header seed, store, batch or checkpoint')
    idp = os.path.join(ledger.dir, 'ACTION_IDENTITIES.jsonl')
    ident = read_jsonl(idp)
    if [x.get('scenario_id') for x in ident] != [r['scenario_id'] for r in ledger.rows]:
        raise Stop('ledger_identity', 'action identity rows differ from the index order')
    for x, r in zip(ident, ledger.rows):
        w = r['scenario_id']
        m = metas[w]
        k, L = int(m['n_occ']), int(m['L_w'])
        acts = enumerate_actions(m['slot_ids'], m['cand_ids'])
        if int(x['superset_index']) != int(r['superset_index']) or list(x['slot_ids']) != list(m['slot_ids']) or \
                list(x['candidate_ids']) != list(m['cand_ids']) or [list(a) for a in x['action_ids']] != acts or \
                list(x['order_slots']) != list(range(1, k + 1)) or int(r['actions']) != len(acts) + k:
            raise Stop('ledger_identity', 'action identities differ from the cache maps')
        arrays, n_actions = ledger.load(w)
        n = len(acts)
        if [arrays['a_type'].dtype.kind, arrays['o_slot'].dtype.kind, arrays['i_index'].dtype.kind] != ['i', 'i', 'i'] or \
                np.stack([arrays['a_type'], arrays['o_slot'], arrays['i_index']], 1).tolist() != acts:
            raise Stop('ledger_identity', 'shard integer actions differ from the identity file')
        if arrays['traj'].shape != (n, 6, 30, 2) or arrays['probs'].shape != (n, 6) or arrays['top1'].shape != (n,) or \
                arrays['order_traj'].shape != (k, 6, 30, 2) or arrays['order_probs'].shape != (k, 6) or \
                arrays['order_top1'].shape != (k,):
            raise Stop('ledger_values', 'shard shapes')
        for t, p, t1 in ((arrays['traj'], arrays['probs'], arrays['top1']),
                         (arrays['order_traj'], arrays['order_probs'], arrays['order_top1'])):
            if not (np.isfinite(t).all() and np.isfinite(p).all()):
                raise Stop('ledger_values', 'non-finite stored prediction')
            if t1.dtype.kind != 'i' or not np.array_equal(t1.astype(np.int64), np.argmax(p, axis=-1)):
                raise Stop('ledger_top1', 'stored Top-1 is not the first argmax')
            for row in np.asarray(p, dtype=np.float64):
                if abs(math.fsum(row.tolist()) - 1.0) > TOL_PSUM:
                    raise Stop('ledger_values', 'stored probabilities do not sum to one')


def check_features(cfg, seed, cache, metas, hist_rows, s0_rows):
    import adapters as AD
    from features import ALL_NAMES, S0_NAMES
    ids = set(cache.ids)
    for rows, label in ((hist_rows, 'history'), (s0_rows, 's0')):
        got = [r['scenario_id'] for r in rows]
        if len(got) != len(set(got)) or not ids <= set(got):
            raise Stop('f0_identity', '%s feature rows do not cover the superset once' % label)
    hb = {r['scenario_id']: r for r in hist_rows}
    sb = {r['scenario_id']: r for r in s0_rows}

    def fin(row, cols):
        try:
            return all(math.isfinite(float(row[c])) for c in cols)
        except (KeyError, TypeError, ValueError):
            return False
    for w in cache.ids:
        h = hb[w]
        try:
            lw = int(h['L_w'])
        except (KeyError, TypeError, ValueError):
            raise Stop('f0_identity', 'history L_w')
        if lw != int(metas[w]['L_w']) or not fin(h, tuple(ALL_NAMES[:5]) + ('v0',)) or \
                (lw >= 1 and not fin(h, AD.CTX_CSV_NAMES)) or not fin(sb[w], S0_NAMES):
            raise Stop('f0_identity', 'feature row schema or values')


def check_cl429(spec, seed, tables):
    """CL429 provenance and counts (spec input row 30, row 203; cl429_tables.py:172-194). Returns the counts that row 269
    reconciles with the registered population."""
    arr, meta = tables.c_train(seed)
    t = tables.table_12b(seed)
    up = spec.get('records_sha256')
    if not up:
        raise Stop('cl429_binding', 'upstream RECORDS digest not bound')
    for d in (meta, t):
        if int(d.get('seed', -1)) != seed or d.get('input_sha256') != up or not isinstance(d.get('n_records'), int):
            raise Stop('cl429_binding', 'table seed, upstream digest or record count')
    if meta['n_records'] != t['n_records'] or meta.get('error_field') != 'e_%d' % seed or \
            not isinstance(meta.get('n_fast'), int) or sum(meta.get('layer_counts') or []) != meta['n_fast']:
        raise Stop('cl429_binding', 'C-train meta counts')
    if [float(c) for c in arr['cuts']] != [float(c) for c in meta.get('cuts') or []]:
        raise Stop('cl429_binding', 'C-train cuts differ from the meta record')
    cc = t.get('cells_count') or {}
    if sorted(cc) != sorted(CELLS) or sum(int(cc['P3=%s' % p]) for p in ('static', 'mid', 'high')) != t['n_records']:
        raise Stop('table_12b', 'cell counts')
    if meta['n_fast'] != int(cc['P3=mid']) + int(cc['P3=high']):          # moving records: v0 >= 0.5 m/s
        raise Stop('cl429_binding', 'C-train layer total differs from the moving (mid + high) records')
    for src in SOURCES_12B:
        for c in CELLS:
            for tk in TIMES:
                leaf = ((t.get(src) or {}).get(c) or {}).get(tk)
                if not isinstance(leaf, dict) or not isinstance(leaf.get('n'), int) or not 0 <= leaf['n'] <= int(cc[c]):
                    raise Stop('table_12b', 'cell missing or count')
                nn = leaf['n']
                if nn > 0 and not (isinstance(leaf.get('mean'), (int, float)) and math.isfinite(leaf['mean'])):
                    raise Stop('table_12b', 'cell mean')
                big = nn > 4
                want_med = big
                want_hsm = big and src == 'u'
                if ('median' in leaf) != want_med or ('hsm' in leaf) != want_hsm or \
                        (0 < nn <= 4) != bool(leaf.get('small_cell', False)):
                    raise Stop('table_12b', 'small-cell form')
                for st in ('median', 'hsm'):
                    if st in leaf and not (isinstance(leaf[st], (int, float)) and math.isfinite(leaf[st])):
                        raise Stop('table_12b', 'cell quantile')
    return {'records': t['n_records'], 'fast_records': meta['n_fast'],
            'high_speed_records': int(t['top1_e']['P3=high']['t30']['n']), 'records_sha256': up}


STAGE_A_MARKERS = ('DONE_conversion', 'DONE_windows', 'DONE_inputs_shared', 'STORAGE_POLICY.json', 'CONFIG_DIFF_CL250.json')


def check_stage_a(cfg):
    """Stage-A markers named by spec input row 25, each bound by digest; DONE_inputs_shared's artifact map re-verified
    leaf by leaf under the formal root (as forward_cl250_r3.py:214-215 does) and tied to the bound cache index and input
    summary."""
    sa = cfg.get('stage_a') or {}
    if sorted(sa) != sorted(STAGE_A_MARKERS):
        raise Stop('stage_a_marker', 'Stage-A markers not all bound')
    for nm in STAGE_A_MARKERS:
        check_sha(sa[nm][0], sa[nm][1], nm)
    with open(sa['DONE_inputs_shared'][0], encoding='utf-8') as f:
        art = json.load(f).get('artifacts')
    if not isinstance(art, dict) or art.get('cache/WINDOWS.jsonl') != cfg['cache']['index_sha256'] or \
            art.get('INPUT_SUMMARY.json') != cfg['population']['eval_input'][1]:
        raise Stop('stage_a_marker', 'shared-input marker does not bind the cache index and input summary')
    for name, digest in art.items():
        check_sha(confined(cfg['formal_root'], name), digest, 'Stage-A artifact')
