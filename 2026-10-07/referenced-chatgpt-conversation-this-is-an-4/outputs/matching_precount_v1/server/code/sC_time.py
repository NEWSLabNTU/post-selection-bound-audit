"""Step 3 (C): column-8 grid, anchor-relative history times a(t), internal consistency g(t) vs a(t)-a(1).
Timestamp evidence: column_list_v2 all_window_timestamps.json.gz (only scene_id and history_us are accessed) and
window_time_checks.csv (only scene_id and anchor_us; the JSON has no anchor field)."""
import sys
sys.path.insert(0, '/root/autodl-tmp/matching_precount_v1/code')
from common import *

def main():
    disk_guard()
    raw = json.loads(gzip.decompress(rd(CL2 / 'all_window_timestamps.json.gz', ['scene_id', 'history_us'])).decode('utf-8'))
    hist = {}
    for x in raw:
        hist[x['scene_id']] = list(x['history_us'])
    del raw
    anchors = {r['scene_id']: int(r['anchor_us']) for r in csv.DictReader(io.StringIO(rd(CL2 / 'window_time_checks.csv', ['scene_id', 'anchor_us']).decode('utf-8')))}
    plan = load_plan()
    check(len(hist) == 994 and len(anchors) == 994, 'timestamp evidence does not cover 994 windows')
    for q in plan['queue']:
        check(anchors[q['scene_id']] == int(q['timestamp_us']), 'anchor_us != plan timestamp_us ' + q['scene_id'])
        check(len(hist[q['scene_id']]) == 20 and all(t < anchors[q['scene_id']] for t in hist[q['scene_id']]), 'history timestamps ' + q['scene_id'])
    a_file = {sid: np.asarray([(t - anchors[sid]) / 1e6 for t in hist[sid]], dtype=np.float32) for sid in hist}
    C = dict(models={}); A_all = {}
    nominal_g = 0.1 * np.arange(20); nominal_a = -2.0 + 0.1 * np.arange(20)
    stop = []
    for m in MODELS:
        plan, W = load_all(m, want_matrix=False)
        grid_incons = []; gdev = []; adev = []; src_count = dict(native=0, file=0, both_equal=0, both_differ=0)
        internal_max = 0.0; internal_bad_rows = 0; internal_bad_windows = []; A = {}
        for w in W:
            P = w['pool']; v = frame_valid(P); sid = w['sid']
            # 1. grid
            g = P[:, :, 8]
            wdev = 0.0; incons = 0.0
            for t in range(20):
                vals = g[v[:, t], t]
                if len(vals):
                    if not np.all(vals == vals[0]):
                        incons = max(incons, float(vals.max()) - float(vals.min()))
                    wdev = max(wdev, float(np.max(np.abs(vals.astype(np.float64) - nominal_g[t]))))
            if incons > 0:
                grid_incons.append(dict(window_id=sid, max_diff_s=incons))
            gdev.append(wdev if v.any() else np.nan)
            # 2. a(t)
            af = a_file[sid]
            if w['ht'] is not None:
                an = w['ht']; check(an.shape == (20,) and an.dtype == np.float32, 'history_times shape ' + sid)
                if np.array_equal(an, af):
                    src_count['both_equal'] += 1
                else:
                    src_count['both_differ'] += 1; stop.append(f'{m} {sid} history_times differ from timestamp file')
                a = an; src_count['native'] += 1
            else:
                a = af; src_count['file'] += 1
            A[sid] = a
            adev.append(float(np.max(np.abs(a.astype(np.float64) - nominal_a))))
            # 3. internal consistency
            rel = a.astype(np.float64) - np.float64(a[0])
            diff = np.abs(g.astype(np.float64) - rel[None, :])
            diff = np.where(v, diff, 0.0)
            if diff.size:
                internal_max = max(internal_max, float(diff.max()))
                badr = int((diff > 1e-6).any(1).sum())
                if badr:
                    internal_bad_rows += badr; internal_bad_windows.append(dict(window_id=sid, rows=badr, max_s=float(diff.max())))
        def dist(x):
            x = np.asarray([y for y in x if np.isfinite(y)])
            return dict(n=int(len(x)), min=float(x.min()), median=float(np.median(x)), P99=float(np.quantile(x, 0.99, method='linear')), max=float(x.max()),
                        n_gt_2p5ms=int((x > 0.0025).sum()))
        C['models'][m] = dict(grid_inconsistent_windows=len(grid_incons), grid_inconsistent_list=grid_incons[:50],
                              grid_dev_from_0p1=dist(gdev), anchor_source=src_count,
                              windows_with_history_times=[w['sid'] for w in W if w['ht'] is not None].__len__(),
                              history_times_member_windows='target windows (N>K)' if all((w['ht'] is not None) == (w['N'] > w['K']) for w in W) else 'mixed',
                              anchor_dev_from_nominal=dist(adev), internal_max_abs_s=internal_max, internal_bad_rows=internal_bad_rows,
                              internal_bad_windows=internal_bad_windows[:50])
        A_all[m] = A
        if internal_bad_rows:
            stop.append(f'{m}: {internal_bad_rows} rows violate |g-(a-a1)|<=1e-6')
        log(m, json.dumps({k: v for k, v in C['models'][m].items() if k not in ('grid_inconsistent_list', 'internal_bad_windows')}))
    # cross-model: same anchor -> same a(t)
    cross = [sid for sid in A_all['SF'] if not np.array_equal(A_all['SF'][sid], A_all['WF'][sid])]
    C['cross_model_a_differs'] = cross
    if cross:
        stop.append(f'{len(cross)} windows with a(t) differing between models')
    np.savez_compressed(WORK / 'anchor_times.npz', sids=np.array(sorted(A_all['SF'])), a=np.stack([A_all['SF'][s] for s in sorted(A_all['SF'])]))
    C['stop_reasons'] = stop; C['status'] = 'STOP' if stop else 'passed'
    write_json(WORK / 'stepC.json', C); dump_read('stepC')
    print('STEP_C', C['status'], stop[:5])

if __name__ == '__main__':
    try:
        main()
    except Stop as e:
        write_json(WORK / 'stepC_STOPPED.json', dict(stopped=str(e))); print('STOPPED', e); sys.exit(2)
