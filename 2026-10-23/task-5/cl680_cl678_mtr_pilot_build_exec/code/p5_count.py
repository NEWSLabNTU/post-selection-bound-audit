#!/usr/bin/env python3
"""CL680 P5: candidate map-segment count per training sample before the max_num_roads cap (ruling CL679 item 3).

Count definition = len(batch_polylines) in BaseDataset.get_manually_split_map_data (deployed c190bd89 lines 855-892,
identical to upstream): polylines = map_infos['all_polylines'] from the native preprocess (empty map -> zeros((2,7)) as
in native process() lines 405-406); take every point_sampled_interval-th point; break where the distance to the previous
point exceeds vector_break_dist_thresh (first point never breaks); each piece contributes ceil(len/num_points_each_polyline).
All targets of a scene share the value.  Rows: weighted by sample key (H5 groups), and deduplicated by scene.
Cross-check against the native product: for every sample, rows of map_polylines_mask with any valid point must equal
min(count, max_num_roads).  Prints counts and quantiles only; no trajectory values.
usage: python -B p5_count.py selftest PLAN_JSON PLAN_SHA
       python -B p5_count.py count PLAN_JSON PLAN_SHA OUT_DIR
"""
import collections
import contextlib
import csv
import hashlib
import io
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import mtr_build as B  # noqa: E402  (same allow-list, guarded reader and package stubs as the build)


def segment_count(polylines, interval, thresh, npts):
    if len(polylines) == 0:
        polylines = np.zeros((2, 7), dtype=np.float32)
    pts = polylines[::interval]
    shift = np.roll(pts, shift=1, axis=0)
    buf = np.concatenate((pts[:, 0:2], shift[:, 0:2]), axis=-1)
    buf[0, 2:4] = buf[0, 0:2]
    breaks = (np.linalg.norm(buf[:, 0:2] - buf[:, 2:4], axis=-1) > thresh).nonzero()[0]
    return sum(math.ceil(len(p) / npts) for p in np.array_split(pts, breaks, axis=0) if len(p) > 0)


def synthetic():
    """Three pieces separated by >1 m jumps: 45 points (3 segments of 20), 20 points (1), 1 point (1) -> 5."""
    pieces = []
    for n, x0 in ((45, 0.0), (20, 500.0), (1, 900.0)):
        p = np.zeros((n, 7), dtype=np.float32)
        p[:, 0] = x0 + 0.5 * np.arange(n)
        p[:, 3] = 1.0
        p[:, 6] = 1
        pieces.append(p)
    return np.concatenate(pieces, axis=0), 5


def setup(plan_path, plan_sha):
    if B.sha_file(plan_path) != plan_sha:
        raise ValueError('plan SHA mismatch')
    plan = json.loads(Path(plan_path).read_text(encoding='utf-8'))
    root = B.link_free(plan['unitraj_root'])
    for rel, digest in plan['unitraj_source_sha256'].items():
        if B.sha_file(root / rel) != digest:
            raise ValueError('UniTraj source SHA mismatch: ' + rel)
    cfg = json.loads(B.bound(plan['read_config'], 'read config').read_text(encoding='utf-8'))
    base, MTRDataset = B.stub_and_import(root)
    from omegaconf import OmegaConf
    ds = MTRDataset.__new__(MTRDataset)
    ds.config, ds.is_validation, ds.starting_frame = OmegaConf.create(cfg), False, 0
    ds.cache_path, ds.data_loaded_memory, ds.file_cache = '/nonexistent', [], {}
    return plan, cfg, base, ds


def selftest(plan_path, plan_sha):
    plan, cfg, base, ds = setup(plan_path, plan_sha)
    poly, known = synthetic()
    got = segment_count(poly, cfg['point_sampled_interval'], cfg['vector_break_dist_thresh'], cfg['num_points_each_polyline'])
    from omegaconf import OmegaConf
    small = dict(cfg)
    small['max_num_roads'] = 50
    ds.config = OmegaConf.create(small)
    center = np.zeros((1, 10), dtype=np.float32)
    _, mask, _ = ds.get_manually_split_map_data(center_objects=center, map_infos={'all_polylines': poly.copy()})
    native_rows = int(mask[0].any(axis=-1).sum())
    ok_pass = got == known == native_rows
    wrong_expected = known + 1
    ok_fail = got != wrong_expected
    print('P5_SELFTEST synthetic counter=%d native_rows=%d known=%d -> %s' % (got, native_rows, known, 'OK' if ok_pass else 'BAD'))
    print('P5_SELFTEST must-fail: counter=%d vs altered expectation %d -> reported %s' % (got, wrong_expected, 'MISMATCH' if ok_fail else 'NO-MISMATCH (BAD)'))
    return 0 if ok_pass and ok_fail else 1


def quantiles(values):
    a = np.asarray(values)
    qs = [0, 1, 5, 10, 25, 50, 75, 90, 95, 99, 100]
    return {('p%d' % q): float(np.percentile(a, q, method='lower')) for q in qs}


def count(plan_path, plan_sha, out_dir):
    import h5py
    plan, cfg, base, ds = setup(plan_path, plan_sha)
    out_dir = Path(out_dir)
    out_dir.mkdir()
    scenario_root, mapping, rows = B.allowlist(plan)
    names = list(rows)
    if plan.get('smoke_scene_count'):
        names = names[:int(plan['smoke_scene_count'])]
    counters = collections.Counter()
    read = B.guarded_reader(base.read_scenario, rows, counters)
    per_scene = {}
    log = io.StringIO()
    with contextlib.redirect_stdout(log):
        for i, name in enumerate(names):
            try:
                info = ds.preprocess(read(str(scenario_root), mapping, name))
                per_scene[i] = segment_count(info['map_infos']['all_polylines'], cfg['point_sampled_interval'],
                                             cfg['vector_break_dist_thresh'], cfg['num_points_each_polyline'])
            except Exception as exc:
                per_scene[i] = None
                counters['preprocess_error'] += 1
                print('P5 preprocess error', name, type(exc).__name__, exc)
    product = Path(plan['output_root'])
    cap = cfg['max_num_roads']
    samples, cross_bad, groups_by_scene = [], 0, collections.Counter()
    with h5py.File(product / '0.h5', 'r') as h:
        for g in h.keys():
            prefix, worker, cnt, idx = g.rsplit('-', 3)
            if prefix != plan['batch_id'] + '_sample' or worker != '0':
                raise ValueError('unexpected group name ' + g)
            c = per_scene.get(int(cnt))
            if c is None:
                raise ValueError('sample from a scene without a count: ' + g)
            m = h[g]['map_polylines_mask'][()]
            if int(m.any(axis=-1).sum()) != min(c, cap):
                cross_bad += 1
            samples.append(c)
            groups_by_scene[int(cnt)] += 1
    scene_vals = [per_scene[k] for k in sorted(groups_by_scene)]
    res = {'samples': len(samples), 'scenes_with_samples': len(scene_vals), 'scenes_listed': len(names),
           'scenes_without_samples': sum(1 for k in per_scene if k not in groups_by_scene),
           'preprocess_errors': counters['preprocess_error'], 'scene_reads_verified': counters['sha_and_scenario_id_verified'],
           'cap_max_num_roads': cap, 'cross_check_mismatch_samples': cross_bad,
           'by_sample': {'share_gt_256': sum(v > 256 for v in samples) / len(samples),
                         'share_gt_768': sum(v > cap for v in samples) / len(samples), 'quantiles': quantiles(samples)},
           'by_scene': {'share_gt_256': sum(v > 256 for v in scene_vals) / len(scene_vals),
                        'share_gt_768': sum(v > cap for v in scene_vals) / len(scene_vals), 'quantiles': quantiles(scene_vals)}}
    with open(out_dir / 'p5_result.json', 'x', encoding='utf-8') as f:
        json.dump(res, f, indent=1, sort_keys=True)
    with open(out_dir / 'p5_per_scene.csv', 'x', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['scene_index', 'export_name', 'candidate_segments', 'samples'])
        for i, name in enumerate(names):
            w.writerow([i, name, per_scene[i], groups_by_scene.get(i, 0)])
    with open(out_dir / 'p5_log.txt', 'x', encoding='utf-8') as f:
        f.write(log.getvalue())
    print('P5_RESULT', json.dumps(res, sort_keys=True))
    print('P5_CROSS_CHECK', 'PASS' if cross_bad == 0 else 'FAIL', 'mismatch_samples', cross_bad, 'of', len(samples))
    return 0 if cross_bad == 0 and counters['preprocess_error'] == 0 else 1


if __name__ == '__main__':
    a = sys.argv
    if a[1] == 'selftest':
        sys.exit(selftest(a[2], a[3]))
    sys.exit(count(a[2], a[3], a[4]))
