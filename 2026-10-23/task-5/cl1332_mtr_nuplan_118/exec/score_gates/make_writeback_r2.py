from pathlib import Path
H = Path(__file__).resolve().parent
s = (H / 'writeback_mtr.py').read_text(encoding='utf-8')


def rep(a, b):
    global s
    assert s.count(a) == 1, a[:90]
    s = s.replace(a, b)


rep('Compared with the stored formal ledger: 64 trajectories x 30 frames, Top-1, kept six.',
    'Second version: the readings of section 3 of CORRECTION_01_ORDER_READING_20261225.md are kept per action: distance between the two scored first choices, also when they are different candidates, and whether the choice changed.\n'
    'Compared with the stored formal ledger: 64 trajectories x 30 frames, Top-1, kept six.')
rep('def summary(rows):\n', '''def scored(new, new_top, old, old_top):
    """per action: 30 distances in mm between the trajectory scored after and the one scored before; the two may be different candidates"""
    r = np.arange(len(new))
    d = new[r, new_top].astype(np.float64) - old[r, old_top].astype(np.float64)
    return 1000 * np.hypot(d[..., 0], d[..., 1])


def spread(v):
    v = np.asarray(v, float)
    return dict(n=len(v), **({q: float(np.quantile(v, p)) for q, p in (('median', .5), ('p90', .9), ('p99', .99), ('max', 1.0))} if len(v) else {}), over_1mm=int((v > 1).sum()), over_10mm=int((v > 10).sum()), over_100mm=int((v > 100).sum()))


def order_reading(rows, windows):
    """section 3 of the correction: shares, distances by class, per-window maxima with and without the changed choices"""
    r = [x for x in rows if x['kind'] == 2]
    sw, still = [x for x in r if not x['top1_same']], [x for x in r if x['top1_same']]
    per = {w: ([], []) for w in windows}
    for x in r:
        per[x['window']][0].append(x['scored_mean_mm'])
        if x['top1_same']:
            per[x['window']][1].append(x['scored_mean_mm'])
    have = [w for w in windows if per[w][0]]
    return dict(replacements=len(r), switched=len(sw), switched_share=len(sw) / max(len(r), 1), windows=len(windows), windows_with_replacements=len(have), windows_with_switch=len({x['window'] for x in sw}), windows_with_switch_share=len({x['window'] for x in sw}) / max(len(have), 1),
                switched_mm=spread([x['scored_mean_mm'] for x in sw]), not_switched_mm=spread([x['scored_mean_mm'] for x in still]), switched_end_mm=spread([x['scored_end_mm'] for x in sw]), not_switched_end_mm=spread([x['scored_end_mm'] for x in still]),
                window_max_all_mm=spread([max(per[w][0]) for w in have]), window_max_without_switched_mm=spread([max(per[w][1], default=0.0) for w in have]))


def summary(rows):
''')
rep("            for r, (kind, slot, i) in enumerate(part):\n                rows.append(dict(window=wid,", "            top_new, top_old = np.asarray(o['top1']).reshape(-1).astype(int), stored['top1'].reshape(-1)[at:at + 128].astype(int)\n            sd = scored(np.asarray(o['traj']), top_new, stored['traj'][at:at + 128], top_old)\n"
    "            for r, (kind, slot, i) in enumerate(part):\n                rows.append(dict(scored_mean_mm=float(sd[r].mean()), scored_max_mm=float(sd[r].max()), scored_end_mm=float(sd[r][-1]), first_choice=[int(top_old[r]), int(top_new[r])], window=wid,")
rep("**summary(rows), flags=flags,", "**summary(rows), order_reading=order_reading(rows, lst), flags=flags,")
rep("    for k, v in ok.items():\n", '''    a = np.cumsum(rng.normal(size=(2, 64, 30, 2)), axis=2).astype(np.float32)
    d = scored(a, np.array([4, 7]), a, np.array([4, 9]))
    ok['a changed choice is measured between two candidates'] = d[0].max() == 0 and abs(d[1].mean() - 1000 * np.linalg.norm(a[1, 7].astype(float) - a[1, 9].astype(float), axis=-1).mean()) < 1e-9
    x = lambda w, m, top=True, kind=2: dict(window=w, kind=kind, scored_mean_mm=m, scored_end_mm=m, top1_same=top)
    q = order_reading([x('a', 5.0), x('a', 300.0, False), x('b', 0.5), x('b', 9.0, True, 1)], ['a', 'b', 'c'])
    ok['the reading keeps the two classes apart'] = (q['switched'], q['replacements'], q['windows_with_replacements'], q['windows_with_switch'], q['window_max_all_mm']['max'], q['window_max_without_switched_mm']['max'], q['not_switched_mm']['n'], q['switched_mm']['over_100mm']) == (1, 3, 2, 1, 300.0, 5.0, 2, 1)
    for k, v in ok.items():
''')
(H / 'writeback_mtr_r2.py').open('x', encoding='utf-8', newline='\n').write(s)
