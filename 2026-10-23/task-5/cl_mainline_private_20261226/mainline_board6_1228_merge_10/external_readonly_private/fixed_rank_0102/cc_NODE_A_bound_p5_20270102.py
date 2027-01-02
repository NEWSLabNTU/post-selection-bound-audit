"""P5 of the same dispatch, section 3: label-free bound on how far the two packings can move the primary and the key secondary point values.  Read-ahead supplement, not a registered reading.
usage: bound_p5.py CONFIG CONFIG_SHA256 DIR_WITH_ACTIONS_NPZ OUT.json
Weights: compare_n.days (window -> recording -> vehicle-day, days equal) and day_bands.shared_mean of the join code, unchanged."""
import hashlib, json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, '/REDACTED/local_v2_3a5d4cd5ff5eedaadcdc468f'); import join_mtr as J, compare_n as CN; from wfledger.ledger import Ledger
def window_bounds(a, e0, ea):
    """Every arm of a ledger is that ledger's own Top-1 minus the frozen formal shift (join3.py 68-101), so an arm moves by at most e0 (native input) or ea (S's action)."""
    first = np.where(a['N6_acted'], 2 * e0, 0.0); return first, np.where(a['S_acted'], e0 + ea, first)
def load(d, s, a):
    z = np.load(Path(d) / ('ACTIONS_%d.npz' % s), allow_pickle=False); o = z['offsets'][:-1]; best = np.where(a['S_acted'], a['S_best'], 0); return z, o, z['e_mm'][o], z['e_mm'][o + best]
def point(days): return J.mean([d.value for d in days]) if hasattr(J, 'mean') else float(sum(d.value for d in days) / len(days))
def main(cfg_path, cfg_sha, d, out):
    raw = Path(cfg_path).read_bytes(); assert hashlib.sha256(raw).hexdigest() == cfg_sha; cfg = json.loads(raw); man, windows, systems = J.load_package(cfg['package'], cfg['package_manifest_sha256']); delta = J.load_delta(cfg['delta_lock'])
    res, series = dict(label='读前补充，非登记读数', delta_mtr_mm=delta, seeds={}), {'N6-C-med': {}, 'S-N6': {}}
    for s in J.SYSTEMS:
        a = systems[s]; z, o, e0, ea = load(d, s, a); r = cfg['formal'][str(s)]; led = Ledger(r['index_dir'], r['index_sha256'], r.get('index_file')); assert [w['window_id'] for w in led.windows] == z['window_id'].tolist() == [w['window_id'] for w in windows]
        b = dict(zip(series, window_bounds(a, e0, ea))); q = res['seeds'][str(s)] = {}
        for k in series: series[k][s] = CN.days(windows, b[k].tolist()); q[k] = dict(bound_mm=point(series[k][s]), largest_window_mm=float(b[k].max()))
        on = np.flatnonzero(a['S_acted']); axis = [windows[i] for i in on]; q['S_acted_windows'] = len(on)
        for name in ('max_xy_mm', 'e_mm'):
            v = z[name]
            for mm in (0.1, 1.0):
                chosen = [float(v[o[i] + a['S_best'][i]] > mm) for i in on]; menu = [float(np.mean([v[o[i] + j] > mm for j, x in enumerate(led.windows[i]['actions']) if x['kind'] == 'R'])) for i in on]
                q['%s over %s' % (name, mm)] = dict(chosen_by_S=point(CN.days(axis, chosen)), all_legal_swaps_same_windows=point(CN.days(axis, menu)))
    for k in series: b = point(CN.DAY.shared_mean(list(series[k].values()))); res[k] = dict(bound_mm=b, bound_over_delta=b / delta)
    res['three_seed_mean_shares'] = {k: {x: float(np.mean([res['seeds'][str(s)][k][x] for s in J.SYSTEMS])) for x in ('chosen_by_S', 'all_legal_swaps_same_windows')} for k in res['seeds'][str(J.SYSTEMS[0])] if ' over ' in k}
    with open(out, 'x') as f: json.dump(res, f, indent=1, ensure_ascii=False)
    print(json.dumps(res, ensure_ascii=False, indent=1))
def after_join(root, d, package, package_sha, seeds, tolerance=1e-6):
    """Windows where |(C-med - N6) certificate minus formal| exceeds the bound; only kept per-window scalars are read."""
    _, _, systems = J.load_package(package, package_sha); out = {}
    for s in seeds:
        a = systems[s]; _, _, e0, ea = load(d, s, a); b, _ = window_bounds(a, e0, ea); g = []
        for p in ('formal', 'certificate'):
            z = np.load(Path(root) / ('scores/%s_%d.npz' % (p, s)), allow_pickle=False); n = z['arm_names'].tolist(); g.append(z['arms'][n.index('C-med')] - z['arms'][n.index('N6')])
        move = np.abs(g[1] - g[0]); seen = np.isfinite(move); out[s] = dict(windows=int(seen.sum()), violations=int((move[seen] > b[seen] + tolerance).sum()), largest_move_mm=float(move[seen].max()), largest_bound_mm=float(b.max()))
    return out
if __name__ == '__main__': main(*sys.argv[1:])
