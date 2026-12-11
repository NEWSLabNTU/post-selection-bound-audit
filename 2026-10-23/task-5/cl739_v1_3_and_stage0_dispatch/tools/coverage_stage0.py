"""CL739 supplement 04 r2: label-free coverage bounds, equivalent samples, gaps and the dev evaluation data structure.

Reads only the feature table (structure; no x arrays) and the object-ID table.  No gain, no label table.
usage (on 241):  python -I -B coverage_stage0.py CODE_DIR FEATURES OBJECT_IDS  > stdout (one JSON document)

Populations and levels (supplement 04 s1; derivation v1.2 s2 items 1-2): replaceable windows (they have derived
tables).  Entries: slot (window, slot object), candidate (window, candidate object), action (window, slot object,
candidate object).  Identity: (recording, object, role) / (recording, slot object, candidate object).
Training weight of an entry (core.TrainTable, core.py:460-462: the window share win_share split over the window's
training rows): slot entry share/14 (P_del rows; also the 14 rows of a G_direct window grouped by slot get L x
share/(14 L)), candidate entry share/L_w (its 14 G_direct rows), action entry share/(14 L_w) (one G_direct row).
Adjacent version: entries linked when the same identity is in the adjacent window (pairs of stage0.adjacent_pairs with
both windows replaceable); an adjacent chain is one identity.  Any-two version: all replaceable windows of the recording.
"""
import json
import math
import sys
from collections import Counter, defaultdict

code, feat, ids = sys.argv[1:4]
sys.path.insert(0, code)
import numpy as np                    # noqa: E402
from cl162 import core as C           # noqa: E402
from cl162 import planted as P        # noqa: E402
from cl162 import stage0 as S0        # noqa: E402

dev = C.Dev(feat, verify=True, load_x=False)
ob = P.ObjectTable(ids, dev)
K = 14


def q(v):
    v = np.asarray(sorted(v), dtype=np.float64)
    if len(v) == 0:
        return {'n': 0}
    f = lambda p: float(np.quantile(v, p, method='linear'))
    return {'n': int(len(v)), 'min': f(0), 'q25': f(.25), 'median': f(.5), 'q75': f(.75), 'max': f(1), 'mean': float(v.mean())}


def start(e):
    return ob.windows[dev.window_id[e]]['start_time']


share = {w: float(dev.win_share[dev.repl_eval[w]]) for w in range(dev.n_repl)}
Lw = {w: int(dev.n_rows[w] // K) for w in range(dev.n_repl)}
rec_of = {w: int(dev.rec[dev.repl_eval[w]]) for w in range(dev.n_repl)}


def entries(level):
    """yield (entry key, identity key, weight) for every entry of the level."""
    for w in range(dev.n_repl):
        r, sids, cids, L = rec_of[w], ob.slot[w], ob.cand[w], Lw[w]
        if level == 'slot':
            for o in sids:
                yield (w, o), (r, o), share[w] / K
        elif level == 'cand':
            for i in cids:
                yield (w, i), (r, i), share[w] / L
        else:
            wt = share[w] / (K * L)
            for o in sids:
                for i in cids:
                    yield (w, o, i), (r, o, i), wt


pairs, stop = S0.adjacent_pairs(dev, ob)
assert stop is None
rp = [(int(dev.widx[e]), int(dev.widx[e2]), e, e2) for e, e2 in pairs if dev.repl[e] and dev.repl[e2]]


class UF:
    def __init__(self):
        self.p = {}

    def find(self, x):
        p = self.p
        p.setdefault(x, x)
        while p[x] != x:
            p[x] = p[p[x]]
            x = p[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.p[ra] = rb


out = {'inputs': {'features_manifest_sha256': C.sha256_file(feat + '/MANIFEST.json'), 'object_ids_sha256': ob.sha256,
                  'object_ids_source': ob.source}, 'levels': {}}
for level in ('slot', 'cand', 'action'):
    uf = UF()
    n_links = 0
    for w, w2, _, _ in rp:
        cs = set(ob.slot[w]) & set(ob.slot[w2])
        cc = set(ob.cand[w]) & set(ob.cand[w2])
        if level == 'slot':
            links = [((w, o), (w2, o)) for o in cs]
        elif level == 'cand':
            links = [((w, i), (w2, i)) for i in cc]
        else:
            links = [((w, o, i), (w2, o, i)) for o in cs for i in cc]
        for a, b in links:
            uf.union(a, b)
        n_links += len(links)
    N = 0
    sw = sw2 = 0.0
    sw_cov_adj = sw_cov_any = 0.0
    n_cov_adj = 0
    comp_w = defaultdict(float)
    comp_n = Counter()
    id_w = defaultdict(float)
    id_n = Counter()
    ent_w = {}
    for ent, ident, wt in entries(level):
        N += 1
        sw += wt
        sw2 += wt * wt
        linked = ent in uf.p
        if linked:
            n_cov_adj += 1
            sw_cov_adj += wt
            root = ('c', uf.find(ent))
        else:
            root = ('s', ent)
        comp_w[root] += wt
        comp_n[root] += 1
        id_w[ident] += wt
        id_n[ident] += 1
        if level != 'action':
            ent_w[ent] = (ident, wt)
    # any-two coverage: entries whose identity has >= 2 entries (second pass over identities)
    n_cov_any = sum(c for c in id_n.values() if c >= 2)
    sw_cov_any = sum(id_w[k] for k, c in id_n.items() if c >= 2)
    s_comp = math.fsum(v * v for v in comp_w.values())
    s_id = math.fsum(v * v for v in id_w.values())
    c_comp = sum(c * c for c in comp_n.values())
    c_id = sum(c * c for c in id_n.values())
    rec = {
        'entries': N, 'adjacent_links': n_links, 'upper_bound_2xlinks_over_entries': 2 * n_links / N,
        'adjacent': {'covered_entries': n_cov_adj, 'share': n_cov_adj / N, 'share_weighted': sw_cov_adj / sw,
                     'identities': len(comp_n),
                     'n_corr_weighted': sw * sw / s_comp, 'n_ind_weighted': sw * sw / sw2,
                     'ratio_weighted': (sw * sw / s_comp) / (sw * sw / sw2),
                     'n_corr_equal': N * N / c_comp, 'n_ind_equal': N, 'ratio_equal': (N * N / c_comp) / N,
                     'entries_per_identity': dict(sorted(Counter(comp_n.values()).items()))},
        'any_two': {'covered_entries': n_cov_any, 'share': n_cov_any / N, 'share_weighted': sw_cov_any / sw,
                    'identities': len(id_n),
                    'n_corr_weighted': sw * sw / s_id, 'n_ind_weighted': sw * sw / sw2,
                    'ratio_weighted': (sw * sw / s_id) / (sw * sw / sw2),
                    'n_corr_equal': N * N / c_id, 'n_ind_equal': N, 'ratio_equal': (N * N / c_id) / N,
                    'entries_per_identity': dict(sorted(Counter(id_n.values()).items()))}}
    rec['adjacent']['entries_per_identity'] = {str(k): v for k, v in rec['adjacent']['entries_per_identity'].items()}
    rec['any_two']['entries_per_identity'] = {str(k): v for k, v in rec['any_two']['entries_per_identity'].items()}
    out['levels'][level] = rec

# gaps (seconds) -----------------------------------------------------------------------------------------------
g_all = [(start(e2) - start(e)) / 1e6 for e, e2 in pairs]
g_both = [(start(e2) - start(e)) / 1e6 for _, _, e, e2 in rp]
g_cs = [(start(e2) - start(e)) / 1e6 for w, w2, e, e2 in rp if set(ob.slot[w]) & set(ob.slot[w2])]
g_cc = [(start(e2) - start(e)) / 1e6 for w, w2, e, e2 in rp if set(ob.cand[w]) & set(ob.cand[w2])]
anys, anyc = [], []
byrec = defaultdict(list)
for w in range(dev.n_repl):
    byrec[rec_of[w]].append(w)
for r, ws in byrec.items():
    for a in range(len(ws)):
        for b in range(a + 1, len(ws)):
            w, w2 = ws[a], ws[b]
            gap = abs(start(dev.repl_eval[w2]) - start(dev.repl_eval[w])) / 1e6
            if set(ob.slot[w]) & set(ob.slot[w2]):
                anys.append(gap)
            if set(ob.cand[w]) & set(ob.cand[w2]):
                anyc.append(gap)
out['gaps_s'] = {'adjacent_all_eval_pairs': q(g_all), 'adjacent_both_derived': q(g_both),
                 'adjacent_common_slot_object': q(g_cs), 'adjacent_common_cand_object': q(g_cc),
                 'any_two_same_recording_common_slot_object': q(anys), 'any_two_same_recording_common_cand_object': q(anyc),
                 'definition': 'difference of anchor_us (= start time + 2 s, fixed history) in seconds'}

# persistence of IDs (item 6) ------------------------------------------------------------------------------------
for role, lists in (('slot', ob.slot), ('cand', ob.cand)):
    c = Counter()
    for w in range(dev.n_repl):
        for x in lists[w]:
            c[(rec_of[w], x)] += 1
    out.setdefault('persistence', {})[role] = {'identities': len(c), 'in_2_or_more_windows': sum(1 for v in c.values() if v >= 2),
                                               'max_windows_of_one_identity': max(c.values())}
cross = 0
allids = defaultdict(set)
for w in range(dev.n_repl):
    for x in ob.slot[w] + ob.cand[w]:
        allids[x].add(rec_of[w])
out['persistence']['object_ids_in_more_than_one_recording'] = sum(1 for v in allids.values() if len(v) > 1)

# data structure (item 7) ----------------------------------------------------------------------------------------
import csv                            # noqa: E402
with open(feat + '/eval_windows.csv', newline='', encoding='utf-8') as f:
    NW_NONREPL = [int(r['N_w']) for r in csv.DictReader(f) if r['replaceable'] == '0']
n_rec_day = Counter(int(dev.rec_day[r]) for r in range(len(dev.rec_names)))
n_win_rec = [len(m) for m in dev.rec_members]
n_repl_rec = Counter(rec_of.values())
out['structure'] = {'cities': sorted(set(dev.day_city.values())), 'n_cities': len(set(dev.day_city.values())),
                    'vehicle_days': len(dev.day_names), 'recordings': len(dev.rec_names), 'evaluation_windows': dev.n,
                    'replaceable_windows': dev.n_repl, 'non_replaceable_windows': int(dev.n - dev.n_repl),
                    'days_per_city': dict(sorted(Counter(dev.day_city.values()).items())),
                    'recordings_per_day': q(list(n_rec_day.values())), 'windows_per_recording': q(n_win_rec),
                    'replaceable_windows_per_recording': q([n_repl_rec.get(r, 0) for r in range(len(dev.rec_names))]),
                    'L_w_replaceable': q(list(Lw.values())), 'L_w_all_eval': q(dev.L.tolist()),
                    'N_w_non_replaceable': q(NW_NONREPL),
                    'slots_per_replaceable_window': 14}
print(json.dumps(out, indent=1, sort_keys=True))
