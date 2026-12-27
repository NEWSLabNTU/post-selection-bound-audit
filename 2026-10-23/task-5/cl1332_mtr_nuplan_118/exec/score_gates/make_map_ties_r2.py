from pathlib import Path
H = Path(__file__).resolve().parent
s = (H / 'map_ties.py').read_text(encoding='utf-8')


def rep(a, b):
    global s
    assert s.count(a) == 1, a[:80]
    s = s.replace(a, b)


rep('Rules M1-M5 of ACCEPTANCE_PLAN_MAP_TIES.md.', 'Rules M1-M5 of ACCEPTANCE_PLAN_MAP_TIES_r2.md.')
rep('A  rows of the stored map whose native selection key (mean point distance to (30, 0), base_dataset.py 784-788) is exactly equal; the Wayformer inventory counted these',
    'A  neighbouring rows of the stored map whose selection key is equal.  MTR takes get_manually_split_map_data (base_dataset.py 903-916): the key is the distance of the polyline centre to (30, 0),\n'
    '   computed before the move to the target frame, so the stored centres give it back up to rounding; equal and equal-within-1e-6 are both counted')
a, b = s.index('def map_keys('), s.index('def square_distances(')
s = s[:a] + '''def map_keys(center):
    d = center[:, :2].astype(np.float64) - np.array(OFFSET)
    return np.hypot(d[:, 0], d[:, 1])


def stored_groups(keys, polylines, mask, center, near):
    """runs of neighbouring stored rows with the same key: (size, True when the rows are the same bytes)"""
    out, start, n = [], 0, len(keys)
    for i in range(1, n + 1):
        if i == n or not (abs(keys[i] - keys[i - 1]) <= NEAR * keys[i] if near else keys[i] == keys[i - 1]):
            if i - start > 1:
                same = all(a[j].tobytes() == a[start].tobytes() for a in (polylines, mask, center) for j in range(start + 1, i))
                out.append((i - start, same))
            start = i
    return out


''' + s[b:]
rep(', BASE, OFFSET, INVALID = 7, 1e-6, 256, (30.0, 0.0), 1e10', ', BASE, OFFSET = 7, 1e-6, 256, (30.0, 0.0)')
rep('    keys = map_keys(pts, mask)\n    groups = stored_groups(keys, pts, mask, center)\n', '    need(ok.all() or not ok[int(ok.sum()):].any(), \'padding between the polylines\')\n    keys = map_keys(center[ok])\n    groups, close = (stored_groups(keys, pts[ok], mask[ok], center[ok], near) for near in (False, True))\n')
rep('ascending=bool((keys[1:] >= keys[:-1]).all()), groups=groups,', 'inversion_m=float(max(0.0, (keys[:-1] - keys[1:]).max())), groups=groups, close=close,')
rep("    size = Counter(n for r in res for n, same in r['groups'] if not same)\n", "    def runs(k):\n        size = Counter(n for r in res for n, same in r[k] if not same)\n        return dict(windows=sum(bool(r[k]) for r in res), groups=sum(len(r[k]) for r in res), windows_that_change_input=sum(any(not s for _, s in r[k]) for r in res), groups_that_change_input=sum(size.values()), sizes={str(n): v for n, v in sorted(size.items())})\n")
a, b = s.index("windows_not_ascending=len(res)"), s.index("                 B=dict(windows_exact_s0")
s = s[:a] + "largest_inversion_m=max(r['inversion_m'] for r in res), windows_with_inversion=sum(r['inversion_m'] > 0 for r in res),\n                 A=dict(exact=runs('groups'), near=runs('close')),\n" + s[b:]
rep("M4=facts['windows_not_ascending'] == 0", "M4=facts['largest_inversion_m'] <= 1e-3")
a, b = s.index("    pts = np.zeros((4, 20, 29), np.float32)\n"), s.index("    for name, v in ok.items():\n")
s = s[:a] + '''    pts, mask = np.zeros((5, 20, 29), np.float32), np.ones((5, 20), bool)
    c = np.array([[31, 0, 0], [29, 0, 0], [30, 1 + 1e-7, 0], [40, 0, 0], [30, 90, 0]], np.float32)
    pts[:, :, 0] = np.arange(5)[:, None]
    k = map_keys(c)
    ok['two polylines at the same distance form one group that changes the input'] = stored_groups(k, pts, mask, c, False) == [(2, False)]
    ok['a third one within single precision joins only the near group'] = stored_groups(k, pts, mask, c, True) == [(3, False)]
    pts[1], c[1] = pts[0], c[0]
    ok['identical rows are kept apart'] = stored_groups(map_keys(c), pts, mask, c, False) == [(2, True)]
    ok['a wrong offset would show as an inversion of metres'] = (lambda q: (q[:-1] - q[1:]).max())(np.hypot(*np.array([[30, 1.0], [30, 2], [5, 30], [70, 5]]).T)) > 1
''' + s[b:]
(H / 'map_ties_r2.py').open('x', encoding='utf-8', newline='\n').write(s)
t = (H / 'make_map_ties_start.py').read_text(encoding='utf-8')
for a, b in (("text('map_ties.py')", "text('map_ties_r2.py')"), ('W=$G/map_ties_r1', 'W=$G/map_ties_r2'), ('START_MAP_TIES_r1.sh', 'START_MAP_TIES_r2.sh'), ("print(d(body), 'map_ties.py')", "print(d(body), 'map_ties_r2.py')"), ("text('ACCEPTANCE_PLAN_MAP_TIES.md')), 'ACCEPTANCE_PLAN_MAP_TIES.md'", "text('ACCEPTANCE_PLAN_MAP_TIES_r2.md')), 'ACCEPTANCE_PLAN_MAP_TIES_r2.md'")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
(H / 'make_map_ties_start_r2.py').open('x', encoding='utf-8', newline='\n').write(t)
