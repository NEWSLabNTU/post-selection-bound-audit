#!/usr/bin/env python3
"""CL711: four label-free map quantities on the CL680 A-segment MTR product (nuPlan train batch 0001, 243).

Line numbers below refer to the deployed base_dataset.py c190bd89 (the copy imported on 243).
Q1  per training sample: distance of the 256th and 768th nearest candidate segment, with the build's own distance and order:
    segment centre = sum of xy over the 20 rows / clip(valid count, 1) (901-902); reference = object position +
    center_offset_of_map rotated by +heading (904-911); Euclidean distance (913); np.argsort (916).
    Rows: by sample key, and per scene the median over its samples.  Cross-check (U4): the top max_num_roads segments in
    that order equal the product's kept segments, position by position: centre xy in the agent frame within
    tol = max(1e-3 m, 4 x float32 spacing at the scene's largest coordinate), and the valid-point count of each row
    (exact).  Also reported: largest centre difference, rows off by more than 0.5 m, largest tol used.
Q2  per sample: share of the kept segments' valid points inside the Wayformer box of get_map_data (750-752):
    |x - off_x| < map_range and |y - off_y| < map_range in the agent frame, off and map_range read from the Wayformer read
    config.  Cap 768 = all kept rows; cap 256 = the first 256 rows (the product keeps the argsort order).
Q3  valid points per segment (1..num_points_each_polyline) by map type: all candidate segments (each scene once), and
    the kept segments (each sample).  Segment type = type column (index 6, 270) of its first point; segments whose valid
    points carry more than one type are counted as mixed under their first type.
Q4  converted scenes, before preprocess: per raw map feature, the array the native preprocess takes (238-264): point count
    and adjacent-point xy spacing, by mapped type id; lanes also: count with points >= max_points_per_lane (not resampled,
    239) and, among those, gaps > vector_break_dist_thresh.
Centre objects: the native get_interested_agents (652-674) on the native preprocess output, matched to product groups by
center_objects_id (the within-scene index i is not assumed to match: preprocess 334-335 uses list(set(...))).  The pose used
is the native one (the exact input of the build); the product's center_objects_world (float32 cast, 437-439) is compared
and its largest difference reported.  The product is read only through map_polylines, map_polylines_mask,
map_polylines_center, center_objects_world, center_objects_id.  Output: statistics only; no coordinates, no trajectories.
SIGTERM: stop after the current scene, write what was counted, mark PARTIAL.
usage: python -B -u cl711_map_counts.py selftest CODE_DIR PLAN PLAN_SHA WF_CFG WF_CFG_SHA
       python -B -u cl711_map_counts.py count CODE_DIR PLAN PLAN_SHA WF_CFG WF_CFG_SHA OUT_DIR [--limit-scenes N]
"""
import collections
import contextlib
import csv
import hashlib
import io
import json
import signal
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
MTR_BUILD_SHA = '88bea1269e51b378a5b682eee1ac7d8e31f49080ec1523d693baa826356f86f6'
QS = [0, 5, 25, 50, 75, 95, 100]
TOL = 1e-3
STOP = {'flag': False}


def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def load_build_module(code_dir):
    got = sha_file(Path(code_dir) / 'mtr_build.py')
    print('MTR_BUILD_SHA observed %s expected %s %s' % (got, MTR_BUILD_SHA, 'MATCH' if got == MTR_BUILD_SHA else 'MISMATCH'))
    if got != MTR_BUILD_SHA:
        raise SystemExit(3)
    sys.path.insert(0, str(code_dir))
    import mtr_build as B
    return B


def setup(B, plan_path, plan_sha, wf_path, wf_sha):
    for p, want, label in ((plan_path, plan_sha, 'PLAN'), (wf_path, wf_sha, 'WF_CFG')):
        got = sha_file(p)
        print('%s_SHA observed %s expected %s %s' % (label, got, want, 'MATCH' if got == want else 'MISMATCH'))
        if got != want:
            raise SystemExit(3)
    plan = json.loads(Path(plan_path).read_text(encoding='utf-8'))
    root = B.link_free(plan['unitraj_root'])
    for rel, digest in plan['unitraj_source_sha256'].items():
        if B.sha_file(root / rel) != digest:
            raise ValueError('UniTraj source SHA mismatch: ' + rel)
    print('UNITRAJ_SOURCES verified', len(plan['unitraj_source_sha256']))
    cfg = json.loads(B.bound(plan['read_config'], 'read config').read_text(encoding='utf-8'))
    wf = json.loads(Path(wf_path).read_text(encoding='utf-8'))
    base, MTRDataset = B.stub_and_import(root)
    from omegaconf import OmegaConf
    ds = MTRDataset.__new__(MTRDataset)
    ds.config, ds.is_validation, ds.starting_frame = OmegaConf.create(cfg), False, 0
    ds.cache_path, ds.data_loaded_memory, ds.file_cache = '/nonexistent', [], {}
    import unitraj.datasets.types as T
    params = {'interval': cfg['point_sampled_interval'], 'thresh': cfg['vector_break_dist_thresh'],
              'npts': cfg['num_points_each_polyline'], 'cap': cfg['max_num_roads'],
              'offset': [float(x) for x in cfg['center_offset_of_map']],
              'lane_limit': cfg['max_points_per_lane'],
              'wf_offset': [float(x) for x in wf['center_offset_of_map']], 'wf_range': float(wf['map_range'])}
    print('PARAMS', json.dumps(params, sort_keys=True))
    return plan, cfg, base, ds, T, params


# ---------- the build's own split, distance and order (mirrors 862-916) ----------
def split_segments(polylines, interval, thresh, npts):
    if len(polylines) == 0:
        polylines = np.zeros((2, 7), dtype=np.float32)  # process() 407-408
    pts = polylines[::interval]
    shift = np.roll(pts, shift=1, axis=0)
    buf = np.concatenate((pts[:, 0:2], shift[:, 0:2]), axis=-1)
    buf[0, 2:4] = buf[0, 0:2]
    breaks = (np.linalg.norm(buf[:, 0:2] - buf[:, 2:4], axis=-1) > thresh).nonzero()[0]
    segs, masks = [], []
    for piece in np.array_split(pts, breaks, axis=0):
        if len(piece) <= 0:
            continue
        for idx in range(0, len(piece), npts):
            s = np.zeros((npts, pts.shape[-1]), dtype=np.float32)
            m = np.zeros((npts,), dtype=np.int32)
            chunk = piece[idx: idx + npts]
            s[:len(chunk)] = chunk
            m[:len(chunk)] = 1
            segs.append(s)
            masks.append(m)
    return np.stack(segs, 0), np.stack(masks, 0)


def seg_centres(batch, mask):
    return np.sum(batch[:, :, 0:2], axis=1) / np.clip(np.sum(mask, axis=1)[:, None].astype(float), a_min=1.0, a_max=None)


def ref_points(cu, centers, offset):
    off = np.tile(np.array(offset, dtype=np.float32)[None, :], (centers.shape[0], 1))
    off = cu.rotate_points_along_z(points=off[:, None, :], angle=centers[:, 6])
    return centers[:, 0:2] + off[:, 0]


def to_agent_frame(cu, xy, center):
    d = (xy - center[None, 0:2])[None, :, :]
    return cu.rotate_points_along_z(points=d, angle=-center[None, 6])[0]


def q4_feature_array(v, tid):
    """The array the native preprocess takes for one map feature (238-264); None when skipped (type 0)."""
    if tid in (1, 2, 3):
        return v['polyline']
    if tid in (6, 7, 8, 9, 10, 11, 12, 13):
        try:
            return v['polyline']
        except Exception:
            return v['polygon']
    if tid in (15, 16):
        return v['polyline']
    if tid == 17:
        return np.asarray(v['position'])[np.newaxis]
    if tid in (18, 19):
        return v['polygon']
    return None


def tally(hist, mixed_counter, types, vcounts, mixed):
    pairs, n = np.unique(np.stack([np.asarray(types, dtype=np.int64), np.asarray(vcounts, dtype=np.int64)], -1),
                         axis=0, return_counts=True)
    for (t, vc), k in zip(pairs.tolist(), n.tolist()):
        hist[t][vc] += k
    tm, nm = np.unique(np.asarray(types, dtype=np.int64)[np.asarray(mixed, dtype=bool)], return_counts=True)
    for t, k in zip(tm.tolist(), nm.tolist()):
        mixed_counter[t] += k


def quant(values):
    a = np.asarray(values, dtype=float)
    if a.size == 0:
        return {'n': 0}
    out = {('p%d' % q): float(np.percentile(a, q, method='lower')) for q in QS}
    out['n'] = int(a.size)
    return out


def box_share(xy, valid, off, rng):
    inside = (np.abs(xy[..., 0] - off[0]) < rng) & (np.abs(xy[..., 1] - off[1]) < rng)
    v = valid.astype(bool)
    n = int(v.sum())
    return (int((inside & v).sum()) / n) if n else float('nan'), n


# ---------- self-tests ----------
def selftest(B, plan_path, plan_sha, wf_path, wf_sha):
    plan, cfg, base, ds, T, P = setup(B, plan_path, plan_sha, wf_path, wf_sha)
    cu = base.common_utils
    from omegaconf import OmegaConf
    ok = True
    # Q1: 1000 isolated one-point segments at distances 2k+1 beyond the reference point, two poses
    for pose in ((0.0, 0.0, 0.0), (5.0, -7.0, np.pi / 2)):
        c = np.zeros((1, 10), dtype=np.float64)
        c[0, 0], c[0, 1], c[0, 6] = pose
        ref = ref_points(cu, c, P['offset'])[0]
        r = 2.0 * np.arange(1000) + 1.0
        ang = pose[2]
        pts = np.zeros((1000, 7), dtype=np.float32)
        pts[:, 0] = ref[0] + r * np.cos(ang)
        pts[:, 1] = ref[1] + r * np.sin(ang)
        pts[:, 6] = 2
        batch, mask = split_segments(pts, P['interval'], P['thresh'], P['npts'])
        d = np.linalg.norm(ref[None, :] - seg_centres(batch, mask), axis=-1)
        order = np.argsort(d)
        d256, d768 = float(d[order[255]]), float(d[order[767]])
        good = abs(d256 - 511.0) < 1e-2 and abs(d768 - 1535.0) < 1e-2 and len(batch) == 1000
        print('Q1_SELFTEST pose=%s segments=%d d256=%.3f (known 511) d768=%.3f (known 1535) -> %s' % (
            pose, len(batch), d256, d768, 'OK' if good else 'BAD'))
        ok &= good
        ds.config = OmegaConf.create(dict(cfg))
        _, nmask, ncentre = ds.get_manually_split_map_data(center_objects=c.astype(np.float32), map_infos={'all_polylines': pts.copy()})
        mine = to_agent_frame(cu, seg_centres(batch, mask)[order[:P['cap']]], c[0])
        diff = np.abs(mine - ncentre[0, :, 0:2]).max()
        same_counts = bool((nmask[0].sum(-1) == mask[order[:P['cap']]].sum(-1)).all())
        good = diff < TOL and same_counts
        print('Q1_SELFTEST native top-%d order vs mine: max centre diff %.2e, counts equal %s -> %s' % (
            P['cap'], diff, same_counts, 'OK' if good else 'BAD'))
        ok &= good
        d_no = np.linalg.norm(c[0, None, 0:2] - seg_centres(batch, mask), axis=-1)
        o_no = np.argsort(d_no)
        differs = abs(float(d_no[o_no[255]]) - d256) > 1.0
        print('Q1_SELFTEST must-fail: reference = object position gives d256=%.3f vs %.3f -> %s' % (
            float(d_no[o_no[255]]), d256, 'DIFFERENT (OK)' if differs else 'SAME (BAD)'))
        ok &= differs
    # Q2: 10 agent-frame points, 7 inside the Wayformer box; cross-check with native get_map_data in-range points
    off, rng = P['wf_offset'], P['wf_range']
    xs = np.array([off[0] + v for v in (0, 10, -50, 90, -99, 50, 20, 150, -200, 101)], dtype=float)
    ys = np.array([0, 5, -5, 0, 0, 99, -99, 0, 0, 0], dtype=float)
    xy = np.stack([xs, ys], -1)
    share, n = box_share(xy, np.ones(10), off, rng)
    good = abs(share - 0.7) < 1e-9 and n == 10
    print('Q2_SELFTEST share=%.3f (known 0.7) -> %s' % (share, 'OK' if good else 'BAD'))
    ok &= good
    wcfg = dict(cfg)
    wcfg.update({'manually_split_lane': False, 'map_range': rng, 'center_offset_of_map': off, 'max_points_per_lane': 50,
                 'max_num_roads': 50})
    ds.config = OmegaConf.create(wcfg)
    poly = np.zeros((10, 7), dtype=np.float32)
    poly[:, 0:2] = xy
    poly[:, 6] = 2
    minfo = {'all_polylines': poly.copy(), 'lane': [{'polyline_index': (0, 10)}]}
    _, wmask, _ = ds.get_map_data(center_objects=np.zeros((1, 10), dtype=np.float32), map_infos=minfo)
    native_in = int(np.asarray(wmask).sum())
    good = native_in == 7
    print('Q2_SELFTEST native get_map_data in-range points=%d (known 7) -> %s' % (native_in, 'OK' if good else 'BAD'))
    ok &= good
    share2, _ = box_share(xy, np.ones(10), off, rng / 2)
    differs = abs(share2 - share) > 1e-9
    print('Q2_SELFTEST must-fail: half side %.1f gives share %.3f vs %.3f -> %s' % (
        rng / 2, share2, share, 'DIFFERENT (OK)' if differs else 'SAME (BAD)'))
    ok &= differs
    # Q3: pieces of 45, 20, 1 points (0.5 m spacing, >1 m jumps) -> valid counts 20,20,5,20,1
    pieces = []
    for nn, x0 in ((45, 0.0), (20, 500.0), (1, 900.0)):
        p = np.zeros((nn, 7), dtype=np.float32)
        p[:, 0] = x0 + 0.5 * np.arange(nn)
        p[:, 6] = 2
        pieces.append(p)
    pp = np.concatenate(pieces, 0)
    _, m3 = split_segments(pp, P['interval'], P['thresh'], P['npts'])
    hist = dict(collections.Counter(m3.sum(-1).tolist()))
    good = hist == {20: 3, 5: 1, 1: 1}
    print('Q3_SELFTEST valid-count histogram %s (known {20: 3, 5: 1, 1: 1}) -> %s' % (sorted(hist.items()), 'OK' if good else 'BAD'))
    ok &= good
    _, m3b = split_segments(pp, P['interval'], 0.1, P['npts'])
    allone = bool((m3b.sum(-1) == 1).all()) and len(m3b) == 66
    print('Q3_SELFTEST must-fail: thresh 0.1 gives %d segments, all one point %s -> %s' % (
        len(m3b), allone, 'DIFFERENT (OK)' if allone else 'BAD'))
    ok &= allone
    # Q4: 30 points spaced 0.5 m -> 29 gaps of 0.5, none > thresh; spacing 1.5 -> 29 gaps > thresh
    for sp, known in ((0.5, 0), (1.5, 29)):
        line = np.zeros((30, 3))
        line[:, 0] = sp * np.arange(30)
        g = np.linalg.norm(np.diff(line[:, 0:2], axis=0), axis=-1)
        big = int((g > P['thresh']).sum())
        good = big == known and abs(float(np.median(g)) - sp) < 1e-9
        tag = 'Q4_SELFTEST' if sp == 0.5 else 'Q4_SELFTEST must-fail-direction'
        print('%s spacing=%.1f gaps=%d median=%.3f gaps>thresh=%d (known %d) -> %s' % (
            tag, sp, len(g), float(np.median(g)), big, known, 'OK' if good else 'BAD'))
        ok &= good
    print('SELFTEST_ALL', 'OK' if ok else 'BAD')
    return 0 if ok else 1


# ---------- the count ----------
def count(B, plan_path, plan_sha, wf_path, wf_sha, out_dir, limit_scenes=None):
    import h5py
    plan, cfg, base, ds, T, P = setup(B, plan_path, plan_sha, wf_path, wf_sha)
    cu = base.common_utils
    out_dir = Path(out_dir)
    out_dir.mkdir()
    signal.signal(signal.SIGTERM, lambda *_: STOP.__setitem__('flag', True))
    scenario_root, mapping, rows = B.allowlist(plan)
    names = list(rows)
    if limit_scenes:
        names = names[:limit_scenes]
    counters = collections.Counter()
    read = B.guarded_reader(base.read_scenario, rows, counters)
    product = Path(plan['output_root'])
    log = io.StringIO()
    cap, npts = P['cap'], P['npts']
    q1_256, q1_768, scene_med_256, scene_med_768 = [], [], [], []
    q2 = {768: [], 256: []}
    q3_cand = collections.defaultdict(collections.Counter)
    q3_cand_mixed = collections.Counter()
    q3_kept = collections.defaultdict(collections.Counter)
    q3_kept_mixed = collections.Counter()
    q4_npts = collections.defaultdict(list)
    q4_gaps = collections.defaultdict(list)
    q4_raw_types = collections.Counter()
    q4_lane = {'lanes': 0, 'lanes_ge_limit': 0, 'gaps_in_ge_limit': 0, 'gaps_gt_thresh_in_ge_limit': 0}
    u4 = {'samples': 0, 'samples_order_mismatch': 0, 'rows_order_mismatch': 0, 'samples_count_mismatch': 0,
          'max_centre_diff_matched': 0.0, 'pose_max_abs_xy_diff': 0.0, 'pose_max_abs_heading_diff': 0.0,
          'id_unmatched': 0, 'segments_le_cap_samples': 0}
    per_scene = []
    with h5py.File(product / '0.h5', 'r') as h:
        groups = collections.defaultdict(list)
        for g in h.keys():
            prefix, worker, cnt, idx = g.rsplit('-', 3)
            if prefix != plan['batch_id'] + '_sample' or worker != '0':
                raise ValueError('unexpected group name ' + g)
            groups[int(cnt)].append(g)
        for i, name in enumerate(names):
            if STOP['flag']:
                break
            scen = read(str(scenario_root), mapping, name)
            # Q4 on the converted scene, before preprocess
            for k, v in scen['map_features'].items():
                tstr = str(v['type'])
                tid = int(base.polyline_type[v['type']])  # the native module's defaultdict (21-23), default 0
                q4_raw_types[(tstr, tid)] += 1
                arr = q4_feature_array(v, tid)
                if arr is None:
                    continue
                arr = np.asarray(arr)
                q4_npts[tid].append(len(arr))
                if len(arr) > 1:
                    gaps = np.linalg.norm(np.diff(arr[:, 0:2].astype(float), axis=0), axis=-1)
                    q4_gaps[tid].append(gaps.astype(np.float32))
                else:
                    gaps = np.zeros(0)
                if tid in (1, 2, 3):
                    q4_lane['lanes'] += 1
                    if len(arr) >= P['lane_limit']:
                        q4_lane['lanes_ge_limit'] += 1
                        q4_lane['gaps_in_ge_limit'] += int(gaps.size)
                        q4_lane['gaps_gt_thresh_in_ge_limit'] += int((gaps > P['thresh']).sum())
            with contextlib.redirect_stdout(log):
                info = ds.preprocess(scen)
                tip = np.array(info['tracks_to_predict']['track_index'])
                centers, tsel = ds.get_interested_agents(
                    track_index_to_predict=tip, obj_trajs_full=info['track_infos']['trajs'],
                    current_time_index=info['current_time_index'],
                    obj_types=np.array(info['track_infos']['object_type']), scene_id=info['scenario_id'])
            batch, mask = split_segments(info['map_infos']['all_polylines'], P['interval'], P['thresh'], npts)
            vcount = mask.sum(-1)
            ptype = batch[:, :, 6].astype(int)
            mixed = ((ptype != ptype[:, 0:1]) & mask.astype(bool)).any(axis=1)
            tally(q3_cand, q3_cand_mixed, ptype[:, 0], vcount, mixed)
            if centers is None:
                ids = []
            else:
                ids = [str(x) for x in np.array(info['track_infos']['object_id'])[tsel]]
            centres_world = seg_centres(batch, mask)
            s256, s768 = [], []
            for g in groups.get(i, []):
                G = h[g]
                pid = G['center_objects_id'][()]
                pid = pid.decode() if isinstance(pid, bytes) else str(pid)
                if pid not in ids or ids.count(pid) != 1:
                    u4['id_unmatched'] += 1
                    continue
                c = centers[ids.index(pid)]  # native dtype, exactly what the build passed to 821
                c64 = c.astype(np.float64)
                pw = np.asarray(G['center_objects_world'][()], dtype=np.float64)
                u4['pose_max_abs_xy_diff'] = max(u4['pose_max_abs_xy_diff'], float(np.abs(pw[0:2] - c64[0:2]).max()))
                u4['pose_max_abs_heading_diff'] = max(u4['pose_max_abs_heading_diff'], float(abs(pw[6] - c64[6])))
                u4['center_dtype'] = str(centers.dtype)
                ref = ref_points(cu, c[None, :], P['offset'])[0]
                d = np.linalg.norm(ref[None, :] - centres_world, axis=-1)
                order = np.argsort(d)
                if len(batch) <= cap:
                    u4['segments_le_cap_samples'] += 1
                    continue
                q1_256.append(float(d[order[255]]))
                q1_768.append(float(d[order[cap - 1]]))
                s256.append(q1_256[-1])
                s768.append(q1_768[-1])
                pm = np.asarray(G['map_polylines_mask'][()]).astype(np.int32)
                pc = np.asarray(G['map_polylines_center'][()], dtype=np.float64)
                mp = np.asarray(G['map_polylines'][()])
                if mp.shape != (cap, npts, 29) or pm.shape != (cap, npts):
                    raise ValueError('unexpected product shape %s %s in %s' % (mp.shape, pm.shape, g))
                mine = to_agent_frame(cu, centres_world[order[:cap]], c)
                dd = np.abs(mine - pc[:, 0:2]).max(axis=-1)
                scale = max(float(np.abs(centres_world).max()), float(np.abs(c64[0:2]).max()))
                tol = max(TOL, 4.0 * float(np.spacing(np.float32(scale))))  # float32 rounding at this scene's scale
                u4['max_tol_used'] = max(u4.get('max_tol_used', 0.0), tol)
                u4['max_centre_diff_all'] = max(u4.get('max_centre_diff_all', 0.0), float(dd.max()))
                u4['rows_gt_0p5m'] = u4.get('rows_gt_0p5m', 0) + int((dd > 0.5).sum())
                bad_rows = int((dd > tol).sum())
                u4['samples'] += 1
                u4['rows_order_mismatch'] += bad_rows
                u4['samples_order_mismatch'] += int(bad_rows > 0)
                if bad_rows == 0:
                    u4['max_centre_diff_matched'] = max(u4['max_centre_diff_matched'], float(dd.max()))
                if not (pm.sum(-1) == mask[order[:cap]].sum(-1)).all():
                    u4['samples_count_mismatch'] += 1
                for c_ in (768, 256):
                    sh, _ = box_share(mp[:c_, :, 0:2].astype(float), pm[:c_], P['wf_offset'], P['wf_range'])
                    q2[c_].append(sh)
                kv = pm.sum(-1)
                ktype = np.argmax(mp[:, :, 9:29], axis=-1)  # one-hot of the type column (941-947)
                kmixed = ((ktype != ktype[:, 0:1]) & pm.astype(bool)).any(axis=1)
                rows_ = kv > 0
                tally(q3_kept, q3_kept_mixed, ktype[rows_, 0], kv[rows_], kmixed[rows_])
            if s256:
                scene_med_256.append(float(np.median(s256)))
                scene_med_768.append(float(np.median(s768)))
            per_scene.append([i, name, len(batch), len(groups.get(i, [])), len(s256),
                              round(float(np.median(s256)), 3) if s256 else '', round(float(np.median(s768)), 3) if s768 else ''])
            if i % 100 == 0:
                print('PROGRESS scene %d/%d samples_so_far %d' % (i, len(names), len(q1_256)), flush=True)

    def q3_table(hist, mixed):
        out = {}
        for t in sorted(hist):
            c = hist[t]
            tot = sum(c.values())
            le2 = sum(v for k, v in c.items() if k <= 2)
            out[str(t)] = {'segments': tot, 'valid_points_hist': {str(k): c[k] for k in sorted(c)},
                           'le2_count': le2, 'le2_share': le2 / tot if tot else None, 'mixed_type_segments': mixed[t]}
        return out

    q4 = {}
    for t in sorted(q4_npts):
        gaps = np.concatenate(q4_gaps[t]) if q4_gaps[t] else np.zeros(0)
        q4[str(t)] = {'features': len(q4_npts[t]), 'points_per_feature': quant(q4_npts[t]), 'gap_m': quant(gaps),
                      'gaps_gt_thresh': int((gaps > P['thresh']).sum()), 'gaps_total': int(gaps.size)}
    q4_lane['share_lanes_ge_limit'] = q4_lane['lanes_ge_limit'] / q4_lane['lanes'] if q4_lane['lanes'] else None
    q4_lane['share_gaps_gt_thresh_in_ge_limit'] = (q4_lane['gaps_gt_thresh_in_ge_limit'] / q4_lane['gaps_in_ge_limit']
                                                   if q4_lane['gaps_in_ge_limit'] else None)
    res = {'status': 'PARTIAL' if STOP['flag'] else ('SMOKE' if limit_scenes else 'COMPLETE'),
           'scenes_listed': len(names), 'scenes_counted': len(per_scene),
           'scene_reads_verified': counters['sha_and_scenario_id_verified'], 'params': P,
           'Q1': {'by_sample': {'d256': quant(q1_256), 'd768': quant(q1_768)},
                  'by_scene_median': {'d256': quant(scene_med_256), 'd768': quant(scene_med_768)}},
           'Q2': {'cap768': quant(q2[768]), 'cap256': quant(q2[256])},
           'Q3': {'candidates_by_scene': q3_table(q3_cand, q3_cand_mixed), 'kept_by_sample': q3_table(q3_kept, q3_kept_mixed)},
           'Q4': {'by_type_id': q4, 'lanes': q4_lane,
                  'raw_types': [[a, b, n] for (a, b), n in sorted(q4_raw_types.items())]},
           'U4_cross_check': u4}
    with open(out_dir / 'cl711_result.json', 'x', encoding='utf-8') as f:
        json.dump(res, f, indent=1, sort_keys=True)
    with open(out_dir / 'cl711_per_scene.csv', 'x', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['scene_index', 'export_name', 'candidate_segments', 'product_groups', 'samples_counted',
                    'median_d256_m', 'median_d768_m'])
        w.writerows(per_scene)
    with open(out_dir / 'cl711_native_log.txt', 'x', encoding='utf-8') as f:
        f.write(log.getvalue())
    print('RESULT_STATUS', res['status'], 'scenes', len(per_scene), 'samples', len(q1_256))
    print('U4', json.dumps(u4, sort_keys=True))
    return 0


def main(a):
    B = load_build_module(a[2])
    if a[1] == 'selftest':
        return selftest(B, a[3], a[4], a[5], a[6])
    if a[1] == 'count':
        lim = int(a[a.index('--limit-scenes') + 1]) if '--limit-scenes' in a else None
        return count(B, a[3], a[4], a[5], a[6], a[7], lim)
    raise SystemExit('usage')


if __name__ == '__main__':
    sys.exit(main(sys.argv))
