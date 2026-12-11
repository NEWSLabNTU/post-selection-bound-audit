"""Step 2 (B): source conventions, synthetic transform tests (line-by-line replicas), identity check, geometry screening."""
import sys, re
sys.path.insert(0, '/root/autodl-tmp/matching_precount_v1/code')
from common import *
from collections import defaultdict

SRCS = {'SF_utils': BASE / 'confirmation_assets_v1/projects/skillformer/Wayformer/utils.py',
        'SF_wf_dataset': BASE / 'confirmation_assets_v1/projects/skillformer/Wayformer/wf_dataset.py',
        'SF_extract': BASE / 'confirmation_assets_v1/projects/skillformer/diagnostics/extract.py',
        'WF_utils': BASE / 'selector_selection_conditioned_v1/direct_wayformer/Wayformer/utils.py',
        'WF_wf_dataset': BASE / 'selector_selection_conditioned_v1/direct_wayformer/Wayformer/wf_dataset.py',
        'WF_extract': BASE / 'selector_selection_conditioned_v1/dev_vendor/cross_backbone/extract_wayformer.py'}
PATTERNS = ['VECTOR_PRE_X', 'VECTOR_PRE_Y', 'VECTOR_X =', 'VECTOR_Y =', 'vector[-1 - VECTOR', 'vector[-5]', 'vector[-6]', 'vector[-7]',
            'ego_rot = ', 'rot = -', 'rot=-', 'mat_rot = ', '[np.sin(rot), np.cos(rot)]', 'shifted = centerline', 'polygon = (mat_rot',
            'rot_mat = np.array', '[s, c]', 'dx, dy = row', 'dx,dy = row', 'row[0], row[1] = ', 'row[2] = wrap_angle', 'output_agents[agent_idx',
            'out[idx, t] = row', 'def wrap_angle', 'return (angle + np.pi)', 'output[idx,0]', 'output[idx,1]', 'output[idx,2]', 'output[idx,3]',
            'dx ,dy = ego_state', 'output[i,0], output[i,1]', 'output[i,2] = wrap_angle', "rearrange(vectors", 'matrix = matrix[:config.LANE_NUM]',
            'sample_discrete_path(     #[21,2]', 'lane_polygons = sorted', 'matrix @ np.array([row[0] - ego.x']

def source_evidence():
    ev = {}
    for k, p in SRCS.items():
        lines = rd(p, ['source text']).decode('utf-8').splitlines(); hits = []
        for i, l in enumerate(lines):
            if any(pt in l for pt in PATTERNS):
                hits.append(f'{i + 1}: {l.rstrip()}')
        ev[k] = dict(path=str(p), sha256=READ[str(p)]['sha256'], lines=hits)
    return ev

# ---------- line-by-line replicas (numbers refer to SF utils.py / wf_dataset.py; WF equivalents are listed in the evidence)
def rep_wrap_angle(a):                                   # utils.py:159-160
    return (a + np.pi) % (2 * np.pi) - np.pi

def rep_agent_row(gx, gy, gh, speed, ego_x, ego_y, anchor_heading):
    rot = -anchor_heading + np.pi / 2.0                  # wf_dataset.py:173 (SF collect_agents); extract.py:28; WF extract_wayformer.py:17
    c, s = np.cos(rot), np.sin(rot)                      # utils.py:242
    rot_mat = np.array([[c, -s], [s, c]])                # utils.py:243
    row = np.zeros(9, np.float32)                        # utils.py:171 torch.zeros(...,float32)
    row[0] = gx; row[1] = gy; row[2] = gh; row[3] = speed  # utils.py:178-181
    dx, dy = row[0] - ego_x, row[1] - ego_y              # utils.py:267
    row[0], row[1] = rot_mat @ np.array([dx, dy])        # utils.py:268
    row[2] = rep_wrap_angle(row[2] + rot)                # utils.py:269
    return row

def rep_ego_row(ex, ey, eh, ego_x, ego_y, anchor_heading):
    rot = -anchor_heading + np.pi / 2.0
    c, s = np.cos(rot), np.sin(rot)                      # utils.py:205
    rot_mat = np.array([[c, -s], [s, c]])                # utils.py:206-207
    out = np.zeros(9, np.float32)
    dx, dy = ex - ego_x, ey - ego_y                      # utils.py:209
    out[0], out[1] = rot_mat @ np.array([dx, dy])        # utils.py:210
    out[2] = rep_wrap_angle(eh + rot)                    # utils.py:211
    return out

def rep_matrix(centerlines_global, ego_x, ego_y, anchor_heading):
    rot = -anchor_heading + np.pi / 2.0                  # wf_dataset.py:95
    mat_rot = np.array([[np.cos(rot), -np.sin(rot)], [np.sin(rot), np.cos(rot)]])   # utils.py:80-81
    polys = []
    for cl in centerlines_global:                         # 21 points each (utils.py:96-98)
        shifted = cl - np.array([ego_x, ego_y], dtype=np.float32)                   # utils.py:105
        polys.append((mat_rot @ shifted.T).T)                                       # utils.py:108
    VECTOR_PRE_X, VECTOR_PRE_Y, VECTOR_X, VECTOR_Y = 0, 1, 2, 3                    # wf_dataset.py:25-28
    vectors = []
    for idx_polygon, polygon in enumerate(polys):        # wf_dataset.py:121
        for i in range(1, len(polygon)):                 # wf_dataset.py:124
            point_pre, point = polygon[i - 1], polygon[i]                           # :125
            vector = [0] * 32                                                       # :126
            vector[-1 - VECTOR_PRE_X], vector[-1 - VECTOR_PRE_Y] = point_pre[0], point_pre[1]   # :127
            vector[-1 - VECTOR_X], vector[-1 - VECTOR_Y] = point[0], point[1]                   # :128
            vector[-5] = 1.0; vector[-6] = i; vector[-7] = idx_polygon                          # :129-131
            vectors.append(vector)
    return np.array(vectors, dtype=np.float32).reshape(-1, 20, 32)                  # :152-154

def transform_tests():
    T = []
    def t(n, ok, d=''):
        T.append(dict(test=n, passed=bool(ok), detail=str(d)))
    # anchor facing global +X
    r = rep_agent_row(110.0, 200.0, 0.0, 5.0, 100.0, 200.0, 0.0)
    t('point 10 m ahead -> local (0,+10) [+Y forward]', np.allclose(r[:2], [0, 10], atol=1e-4), r[:3])
    r = rep_agent_row(100.0, 190.0, 0.0, 5.0, 100.0, 200.0, 0.0)
    t('point 10 m to the right -> local (+10,0) [+X right]', np.allclose(r[:2], [10, 0], atol=1e-4), r[:3])
    r = rep_agent_row(100.0, 210.0, 0.0, 5.0, 100.0, 200.0, 0.0)
    t('point 10 m to the left -> local (-10,0)', np.allclose(r[:2], [-10, 0], atol=1e-4), r[:3])
    # oblique anchor heading, realistic magnitudes
    h0 = 0.7; ex, ey = 664400.25, 3997500.5
    gx, gy = ex + 10 * np.cos(h0) + 3 * np.cos(h0 - np.pi / 2), ey + 10 * np.sin(h0) + 3 * np.sin(h0 - np.pi / 2)
    r = rep_agent_row(gx, gy, h0 + 0.2, 5.0, ex, ey, h0)
    t('oblique anchor: 10 ahead, 3 right -> (3,10) (float32 storage of global coords as in source)', np.allclose(r[:2], [3, 10], atol=0.2), r[:3])
    t('local heading = wrap(global + rot): anchor heading -> pi/2 (+0.2)', np.isclose(r[2], np.pi / 2 + 0.2, atol=1e-5), r[2])
    r = rep_agent_row(100.0, 200.0, -3.0, 0.0, 100.0, 200.0, 2.0)
    t('local heading wraps into [-pi,pi)', -np.pi <= r[2] < np.pi and np.isclose(np.cos(r[2]), np.cos(-3.0 - 2.0 + np.pi / 2), atol=1e-6), r[2])
    e = rep_ego_row(ex, ey, h0, ex, ey, h0)
    t('ego at anchor -> (0,0), heading pi/2', np.allclose(e[:2], [0, 0]) and np.isclose(e[2], np.pi / 2, atol=1e-6), e[:3])
    # map channels: a centreline along the anchor heading, starting 5 m behind
    s_ = np.linspace(-5, 15, 21)
    cl = np.stack([ex + s_ * np.cos(h0), ey + s_ * np.sin(h0)], 1)
    M = rep_matrix([cl], ex, ey, h0)
    S = seg_table(M)
    t('matrix shape (1,20,32)', M.shape == (1, 20, 32), M.shape)
    t('ch -1/-2 = previous point x/y; ch -3/-4 = current point x/y', np.allclose(M[0, 0, [-1, -2]], [0, -5], atol=0.15) and np.allclose(M[0, 0, [-3, -4]], [0, -4], atol=0.15)
      and np.allclose(M[0, 19, [-3, -4]], [0, 15], atol=0.15), (M[0, 0, -4:], M[0, 19, -4:]))
    t('segment along +Y -> alpha = pi/2', np.allclose(S['alpha'], np.pi / 2, atol=1e-3), S['alpha'][:3])
    a = rep_agent_row(cl[10, 0], cl[10, 1], h0, 5.0, ex, ey, h0)
    d_, i_ = nearest(a[:2].astype(np.float64)[None], S)
    ang = undirected_angle_deg(np.float64(a[2]), S['alpha'][i_[0]])
    t('agent heading pi/2 vs +Y segment -> 0 deg', np.isclose(ang, 0.0, atol=0.05) and d_[0] < 0.3, (ang, d_[0]))
    t('adjacent segments share endpoints in replica', np.array_equal(M[0, :-1, [-3, -4]], M[0, 1:, [-1, -2]]))
    return T

def main():
    disk_guard()
    ev = source_evidence()
    T = transform_tests()
    B = dict(source_evidence=ev, transform_tests=T, transform_tests_all_passed=all(x['passed'] for x in T), models={})
    for x in T:
        log('PASS' if x['passed'] else 'FAIL', x['test'], x['detail'][:160])
    G = load_groups()
    meta = {r['recording']: r['city'] for r in csv.DictReader(io.StringIO(rd(CL2 / 'extended_db_metadata.csv', ['recording', 'city']).decode('utf-8')))}
    for m in MODELS:
        plan, W = load_all(m)
        shapes = defaultdict(int); maxdev = 0.0; nonzero_dev = 0; ch_ok = 0; padding_lines = 0; L_max = 0; empty = 0
        ego_rows = []; hd_rows = []
        for w in W:
            M = w['matrix']; city = meta[w['rec']]
            check(M.ndim == 3 and M.shape[1:] == (20, 32), f'matrix shape {M.shape} {w["sid"]}')
            L = M.shape[0]; L_max = max(L_max, L); shapes[L] += 1
            allzero = np.all(M == 0, axis=(1, 2)); padding_lines += int(allzero.sum())
            if L:
                dev = np.abs(M[:, :-1, [-3, -4]].astype(np.float64) - M[:, 1:, [-1, -2]].astype(np.float64))
                maxdev = max(maxdev, float(dev.max())); nonzero_dev += int((dev > 0).sum())
                ch_ok += int(np.array_equal(M[:, :, -6], np.tile(np.arange(1, 21, dtype=np.float32), (L, 1)))
                             and np.array_equal(M[:, :, -7], np.repeat(np.arange(L, dtype=np.float32)[:, None], 20, 1))
                             and np.all(M[:, :, -5] == 1))
            S = seg_table(M)
            if S['n'] == 0:
                empty += 1
            e = w['ego'].astype(np.float64)
            if S['n']:
                d_, i_ = nearest(e[19, :2][None], S); ang = float(undirected_angle_deg(e[19, 2], S['alpha'][i_[0]]))
                ego_rows.append(dict(window_id=w['sid'], city=city, target=int(w['N'] > w['K']), dist_m=float(d_[0]), angle_deg=ang))
            else:
                ego_rows.append(dict(window_id=w['sid'], city=city, target=int(w['N'] > w['K']), dist_m=np.nan, angle_deg=np.nan))
            if w['N'] > w['K']:
                P = w['pool']; ty = agent_type(P); L20 = legal20(P)
                for i in range(w['K'], w['N']):
                    if not (L20[i] and ty[i] == 'vehicle'):
                        continue
                    r = P[i].astype(np.float64); vbar = r[:, 3].mean()
                    if vbar < 3.0:
                        continue
                    cm = np.arctan2(np.sin(r[:, 2]).mean(), np.cos(r[:, 2]).mean())
                    disp = np.arctan2(r[19, 1] - r[0, 1], r[19, 0] - r[0, 0])
                    hd_rows.append(dict(window_id=w['sid'], rank=i + 1, token=w['tokens'][i], city=city, vbar=vbar, diff_deg=float(np.degrees(cd(cm, disp)))))
        def dist(v):
            v = np.asarray([x for x in v if np.isfinite(x)])
            return dict(n=int(len(v)), median=float(np.median(v)) if len(v) else None, P90=float(np.quantile(v, 0.9, method='linear')) if len(v) else None,
                        max=float(v.max()) if len(v) else None)
        E = dict(all=dict(dist_m=dist([r['dist_m'] for r in ego_rows]), angle_deg=dist([r['angle_deg'] for r in ego_rows])),
                 by_city={c: dict(dist_m=dist([r['dist_m'] for r in ego_rows if r['city'] == c]), angle_deg=dist([r['angle_deg'] for r in ego_rows if r['city'] == c])) for c in CITIES})
        H = dict(all=dist([r['diff_deg'] for r in hd_rows]), by_city={c: dist([r['diff_deg'] for r in hd_rows if r['city'] == c]) for c in CITIES})
        flags = dict(ego_median_dist_gt_2m=bool(E['all']['dist_m']['median'] is not None and E['all']['dist_m']['median'] > 2.0),
                     ego_median_angle_gt_10deg=bool(E['all']['angle_deg']['median'] is not None and E['all']['angle_deg']['median'] > 10.0),
                     heading_disp_median_gt_10deg=bool(H['all']['median'] is not None and H['all']['median'] > 10.0))
        top_ego_d = sorted([r for r in ego_rows if np.isfinite(r['dist_m'])], key=lambda r: -r['dist_m'])[:10]
        top_ego_a = sorted([r for r in ego_rows if np.isfinite(r['angle_deg'])], key=lambda r: -r['angle_deg'])[:10]
        top_hd = sorted(hd_rows, key=lambda r: -r['diff_deg'])[:10]
        B['models'][m] = dict(matrix=dict(lines_histogram={str(k): v for k, v in sorted(shapes.items())}, L_max=L_max, all_zero_lines=padding_lines,
                                          windows_without_valid_segment=empty,
                                          channels_seg_line_flag_consistent_windows=ch_ok, windows=len(W),
                                          adjacent_endpoint_max_abs_dev_m=maxdev, adjacent_endpoint_nonzero_dev_count=nonzero_dev),
                              ego_alignment=E, heading_vs_displacement=H, flags=flags, screen_exceeded=any(flags.values()),
                              examples=dict(ego_distance_top10=top_ego_d, ego_angle_top10=top_ego_a, heading_disp_top10=top_hd))
        write_csv(WORK / f'B_ego_alignment_{m}.csv', ego_rows, ['window_id', 'city', 'target', 'dist_m', 'angle_deg'])
        write_csv(WORK / f'B_heading_disp_{m}.csv', hd_rows, ['window_id', 'rank', 'token', 'city', 'vbar', 'diff_deg'])
        log(m, json.dumps(B['models'][m]['matrix']), json.dumps(flags), 'ego', json.dumps(E['all']), 'hd', json.dumps(H['all']))
    ident_ok = all(B['models'][m]['matrix']['adjacent_endpoint_max_abs_dev_m'] == 0.0 for m in MODELS)
    B['identity_check_passed'] = ident_ok
    B['status'] = ('STOP' if not (B['transform_tests_all_passed'] and ident_ok) else
                   'PAUSE_BEFORE_D' if any(B['models'][m]['screen_exceeded'] for m in MODELS) else 'passed')
    write_json(WORK / 'stepB.json', B); dump_read('stepB')
    print('STEP_B', B['status'])

if __name__ == '__main__':
    try:
        main()
    except Stop as e:
        write_json(WORK / 'stepB_STOPPED.json', dict(stopped=str(e))); print('STOPPED', e); sys.exit(2)
