"""CL v0.80 P4 hand-calculation tests: reference_predictors.py and ego_scorer.py (small fixtures; no model, no GPU,
no real H5).  The authoritative mask comes from the REAL eligibility_v1_0_1.ego_evaluation_eligibility (Task A,
SHA 0de57301..., imported read-only) on synthetic 51-frame ego tracks.  Run with python -B."""
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
ELIG_DIR = Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_A\code')
ELIG_SHA = '0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945'
import reference_predictors as RP  # noqa: E402
import ego_scorer as ES  # noqa: E402

RESULTS, DETAILS = {}, {}


def case(fn):
    try:
        DETAILS[fn.__name__] = fn()
        RESULTS[fn.__name__] = 'PASS'
    except Exception as exc:
        import traceback
        RESULTS[fn.__name__] = 'FAIL: %r %s' % (exc, traceback.format_exc()[-800:])


def straight_history(speed, heading=0.0, valid=None):
    t = (np.arange(21) - 20) * 0.1
    p = np.stack([speed * t * math.cos(heading), speed * t * math.sin(heading)], axis=1)
    return p, (np.ones(21, dtype=int) if valid is None else np.asarray(valid))


def close(a, b, tol=1e-9):
    return abs(float(a) - float(b)) <= tol


# ---------------- reference_predictors ----------------
def test_units_and_constants():
    assert RP.DT == 0.1 and RP.ANCHOR_INDEX == 20 and RP.SCORING_FRAMES == 30 and RP.OMEGAS == (0.1, -0.1, 0.3, -0.3)
    assert RP.DECEL == -2.0 and close(RP.scoring_times()[-1], 3.0) and close(RP.scoring_times()[0], 0.1)
    return {'dt_s': RP.DT, 'last_scoring_time_s': float(RP.scoring_times()[-1]), 'units': 'metres, 0.1 s per frame'}


def test_cv_straight_line():
    # 10 m/s along +x: frames 0.1 s apart are 1.0 m apart -> v0 = (10, 0) m/s; at +3.0 s x = 30 m (hand).
    p, v = straight_history(10.0)
    st = RP.cv_state(p, v)
    assert st['available'] and st['lag_frames'] == 0 and st['pair_frames'] == (19, 20)
    assert close(st['v0'][0], 10.0) and close(st['v0'][1], 0.0)
    cv = RP.predict_cv(st)
    assert cv.shape == (30, 2) and close(cv[0, 0], 1.0) and close(cv[29, 0], 30.0) and close(cv[29, 1], 0.0)
    return {'v0': st['v0'].tolist(), 'x_at_3s': float(cv[29, 0])}


def test_arc_endpoint_w_plus_0_3():
    # s0 = 5 m/s, psi0 = 0, omega = +0.3 rad/s, t = 3 s.  Hand (chord form, independent of the implementation):
    # R = s0/w = 16.6667 m; turned angle 0.9 rad; chord = 2R sin(0.45) = 14.498851 m at angle 0.45 rad
    # -> x = 13.055448, y = 6.306501 (left turn for positive omega).
    p, v = straight_history(5.0)
    k6 = RP.predict_k6(RP.cv_state(p, v))
    end = k6['trajectories'][3][29]   # mode index 3 = omega +0.3 (modes: CV, +0.1, -0.1, +0.3, -0.3, decel)
    assert close(end[0], 13.05544849379139, 1e-9) and close(end[1], 6.3065005288222595, 1e-9), end
    end_m = k6['trajectories'][2][29]  # omega -0.1: chord 2*50*sin(0.15) at -0.15 rad
    assert close(end_m[0], 14.776010333066978, 1e-9) and close(end_m[1], -2.2331755437196987, 1e-9), end_m
    # speed is kept: arc length over 3 s = 15 m for every turning mode
    for m in (1, 2, 3, 4):
        seg = np.diff(np.vstack([[0, 0], k6['trajectories'][m]]), axis=0)
        assert abs(np.linalg.norm(seg, axis=1).sum() - 15.0) < 1e-2
    assert np.allclose(k6['probabilities'], 1 / 6)
    return {'omega_+0.3_end': end.tolist(), 'omega_-0.1_end': end_m.tolist()}


def test_decel_stop_time_and_hold():
    # s0 = 5, a = -2: stop at s0/2 = 2.5 s, d(2.5) = 5*2.5 - 6.25 = 6.25 = s0^2/4; d(1.0) = 5 - 1 = 4; held after.
    p, v = straight_history(5.0)
    tr = RP.predict_k6(RP.cv_state(p, v))['trajectories'][5]
    assert close(tr[9, 0], 4.0) and close(tr[24, 0], 6.25) and all(close(tr[k, 0], 6.25) for k in range(24, 30))
    assert np.allclose(tr[:, 1], 0.0) and close(RP.decel_distance(5.0, 2.5), 6.25)
    return {'d_1s': float(tr[9, 0]), 'd_2.5s': float(tr[24, 0]), 'd_3s': float(tr[29, 0])}


def test_zero_speed_all_modes_p0():
    p = np.tile(np.array([[3.0, -4.0]]), (21, 1))
    ref = RP.references(p, np.ones(21, dtype=int))
    assert ref['available'] and ref['zero_speed'] and ref['s0'] == 0.0
    assert np.allclose(ref['k6'], np.array([3.0, -4.0])) and np.allclose(ref['cv'], np.array([3.0, -4.0]))
    c = RP.Counter()
    c.add(ref)
    assert c.counts['zero_speed'] == 1
    return {'zero_speed_counted': c.counts['zero_speed']}


def test_previous_frame_invalid_nearest_pair_and_lag():
    # frame 19 invalid -> pairs ending at 20 or 19 unusable; nearest is (17, 18): lag t0 - t_18 = 2 frames = 0.2 s.
    p, v = straight_history(8.0)
    v = v.copy()
    v[19] = 0
    p = p.copy()
    p[18] += np.array([0.0, 0.05])        # make the (17,18) pair distinguishable: v0 = (8, 0.5) m/s
    st = RP.cv_state(p, v)
    assert st['available'] and st['pair_frames'] == (17, 18) and st['lag_frames'] == 2 and close(st['lag_seconds'], 0.2)
    assert close(st['v0'][0], 8.0) and close(st['v0'][1], 0.5)
    cv = RP.predict_cv(st)
    assert close(cv[29, 0], 0.0 + 8.0 * 3.0) and close(cv[29, 1], 0.0 + 0.5 * 3.0)   # p0 = p(t0) = (0, 0)
    c = RP.Counter()
    c.add(RP.references(p, v))
    assert c.counts['lag_nonzero'] == 1 and c.lags == {2: 1}
    return {'pair': st['pair_frames'], 'lag_s': st['lag_seconds'], 'v0': st['v0'].tolist()}


def test_no_pair_unavailable_and_counted():
    p, _ = straight_history(5.0)
    alt = np.array([1 if j % 2 == 0 else 0 for j in range(21)])   # no two consecutive valid frames
    ref = RP.references(p, alt)
    assert not ref['available'] and ref['reason'] == 'no_consecutive_valid_pair'
    anchor_bad = np.ones(21, dtype=int)
    anchor_bad[20] = 0
    ref2 = RP.references(p, anchor_bad)
    assert not ref2['available'] and ref2['reason'] == 'anchor_invalid'
    c = RP.Counter()
    c.add(ref)
    c.add(ref2)
    assert c.counts['unavailable_no_consecutive_valid_pair'] == 1 and c.counts['unavailable_anchor_invalid'] == 1
    return c.counts


# ---------------- ego_scorer ----------------
def eligibility():
    import hashlib
    assert hashlib.sha256((ELIG_DIR / 'eligibility_v1_0_1.py').read_bytes()).hexdigest() == ELIG_SHA
    sys.path.insert(0, str(ELIG_DIR))
    import eligibility_v1_0_1 as E
    return E


def ego_scenario(valid51):
    return {'metadata': {'sdc_id': 'ego'}, 'tracks': {'ego': {'type': 'VEHICLE', 'state': {'valid': np.asarray(valid51)}}}}


def test_metrics_hand_values():
    gt = np.zeros((30, 2))
    gt[:, 0] = np.arange(1, 31)
    traj = gt.copy()
    traj[:, 1] = 2.0                                  # constant 2 m lateral offset
    full = np.ones(30, dtype=int)
    assert close(ES.ade(traj, gt, full), 2.0) and close(ES.fde_last_valid(traj, gt, full), 2.0)
    part = np.zeros(30, dtype=int)
    part[[0, 1, 2]] = 1                               # first three frames only
    traj2 = gt.copy()
    traj2[:3, 1] = [3.0, 4.0, 5.0]
    assert close(ES.ade(traj2, gt, part), 4.0) and close(ES.fde_last_valid(traj2, gt, part), 5.0)
    last_invalid = np.ones(30, dtype=int)
    last_invalid[29] = 0                              # FDE at frame 28 (last valid)
    traj3 = gt.copy()
    traj3[28, 1] = 7.0
    traj3[29, 1] = 100.0
    assert close(ES.fde_last_valid(traj3, gt, last_invalid), 7.0)
    assert close(ES.ade(traj3, gt, last_invalid), 7.0 / 29)
    assert ES.top1_index([0.2, 0.3, 0.3, 0.2, 0.0, 0.0]) == 1   # tie between modes 1 and 2 -> smallest
    modes = np.stack([traj + [0, k] for k in range(6)])         # mode k: lateral offset 2 + k
    m = ES.multimodal_metrics(modes, [0, 0, 1, 0, 0, 0], gt, full)
    assert m['top1_mode'] == 2 and close(m['top1_ade'], 4.0) and close(m['min_ade'], 2.0) and close(m['fde_top1_last_valid'], 4.0)
    return {'top1_ade': m['top1_ade'], 'min_ade6': m['min_ade'], 'fde_last_valid_frame28': 7.0}


def fixture(E, n_recordings_by_day):
    """Straight-line ego windows; model trajectory = GT + lateral offset (per window)."""
    eval_list, h5, masks, outputs = [], {}, {}, {}
    k = 0
    for day, recs in n_recordings_by_day.items():
        for rec, offsets in recs.items():
            for off in offsets:
                ident = (rec, 1600000000000000 + k * 2000000, 'tsha%d' % k)
                k += 1
                eval_list.append({'recording_id': rec, 'actual_anchor_timestamp_us': ident[1],
                                  'model_timestamps_sha256': ident[2], 'vehicle_day': day})
                hist, hv = straight_history(10.0)
                gt = np.zeros((60, 2))
                gt[:, 0] = 10.0 * 0.1 * np.arange(1, 61)        # exactly the CV continuation -> CV ADE 0
                valid51 = np.ones(51, dtype=int)
                masks[ident] = ES.authority_mask(E.ego_evaluation_eligibility(ego_scenario(valid51), list(range(51))))
                h5[ident] = {'center_gt_trajs': gt, 'center_gt_trajs_mask': np.ones(60, dtype=int),
                             'history_xy': hist, 'history_valid': hv}
                modes = np.stack([gt + [0.0, off + m] for m in range(6)])
                outputs[ident] = {'trajectories': modes, 'probabilities': np.full(6, 1 / 6)}
    return eval_list, h5, masks, outputs


def test_authority_mask_from_real_eligibility_and_stop():
    E = eligibility()
    valid51 = np.ones(51, dtype=int)
    valid51[50] = 0                                   # last scoring frame (+3.0 s) invalid
    res = E.ego_evaluation_eligibility(ego_scenario(valid51), list(range(51)))
    auth = ES.authority_mask(res)
    assert len(auth) == 30 and auth[-1] == 0 and sum(auth) == 29 and res['eligible']
    ok = ES.mask_check(auth, np.concatenate([auth, np.ones(30, dtype=int)]))   # H5 mask frames 30..59 do not matter
    assert ok['equal']
    eval_list, h5, masks, outputs = fixture(E, {'d1': {'r1': [1.0]}})
    ident = ES.identity(eval_list[0])
    h5[ident]['center_gt_trajs_mask'] = np.concatenate([np.ones(29, dtype=int), [0], np.ones(30, dtype=int)])
    try:
        ES.score(eval_list, h5, masks, outputs)
        raise AssertionError('mask mismatch did not stop')
    except ES.ScoringStopped as stop:
        rep = stop.report
    assert rep['check']['differing_frames'] == [29] and 'aggregate' not in rep
    return {'authority_sum': sum(auth), 'stop_reason': rep['stop_reason'], 'differing_frames': rep['check']['differing_frames']}


def test_coverage_gap_reported_list_unchanged():
    E = eligibility()
    eval_list, h5, masks, outputs = fixture(E, {'d1': {'r1': [1.0, 1.0], 'r2': [1.0]}})
    gap = ES.identity(eval_list[1])
    del h5[gap]
    rep = ES.score(eval_list, h5, masks, outputs)
    cov = rep['coverage']
    assert cov['listed'] == 3 and cov['with_record'] == 2 and cov['coverage_gaps'] == [list(gap)] and len(cov['rows']) == 3
    assert len(rep['windows']) == 2
    return {'listed': cov['listed'], 'with_record': cov['with_record'], 'gaps': cov['coverage_gaps']}


def test_reference_unavailable_pairs_subset_only():
    E = eligibility()
    eval_list, h5, masks, outputs = fixture(E, {'d1': {'r1': [1.0, 1.0]}, 'd2': {'r9': [3.0]}})
    bad = ES.identity(eval_list[2])
    h5[bad]['history_valid'] = np.array([1 if j % 2 == 0 else 0 for j in range(21)])
    rep = ES.score(eval_list, h5, masks, outputs)
    ps = rep['paired_subset']
    assert ps['windows'] == 2 and ps['excluded'] == 1 and ps['excluded_recordings'] == ['r9'] and ps['excluded_vehicle_days'] == ['d2']
    assert rep['coverage']['listed'] == 3 and len(rep['windows']) == 3          # nothing removed from the list
    assert rep['aggregate']['model_top1_ade_all_scored']['n_windows'] == 3
    # model top-1 = mode 0 (tie -> smallest) with offset 1 m -> ADE 1; CV ADE 0 -> d = 1 on both paired windows
    assert close(rep['aggregate']['d_top1_vs_cv']['total'], 1.0)
    # K6 minADE@6: CV mode equals GT -> 0; model min over offsets 1..6 -> 1
    assert close(rep['aggregate']['d_minade6_vs_k6']['total'], 1.0)
    assert rep['reference_counts']['unavailable_no_consecutive_valid_pair'] == 1
    return {'paired': ps['windows'], 'excluded': ps['excluded_rows'], 'd_top1_total': rep['aggregate']['d_top1_vs_cv']['total']}


def test_aggregation_protocol_vs_unequal_weighting():
    # Two days.  Day A: recording A1 windows d = 1, 3 (mean 2); recording A2 window d = 10 (mean 10) -> day A = 6.
    # Day B: one recording, windows 0, 0, 0 -> day B = 0.  Protocol total = (6 + 0) / 2 = 3.
    # Contrast: pooled window mean = 14/6 = 2.3333; recording-equal mean = (2 + 10 + 0)/3 = 4.
    rows = ([{'vehicle_day': 'A', 'recording_id': 'A1', 'd': x} for x in (1.0, 3.0)]
            + [{'vehicle_day': 'A', 'recording_id': 'A2', 'd': 10.0}]
            + [{'vehicle_day': 'B', 'recording_id': 'B1', 'd': 0.0} for _ in range(3)])
    agg = ES.aggregate(rows, 'd')
    assert close(agg['total'], 3.0) and close(agg['days']['A'], 6.0) and close(agg['days']['B'], 0.0)
    assert close(agg['recordings']['A|A1'], 2.0) and close(agg['recordings']['A|A2'], 10.0)
    assert close(agg['contrast_pooled_window_mean'], 14.0 / 6) and close(agg['contrast_recording_equal_mean'], 4.0)
    assert ES.day_rows(rows, 'd') == [{'vehicle_day': 'A', 'D': 6.0}, {'vehicle_day': 'B', 'D': 0.0}]
    # end-to-end on the scorer: day d1 with two recordings (offsets 1,1 and 3) and day d2 with one (offset 0.5)
    E = eligibility()
    eval_list, h5, masks, outputs = fixture(E, {'d1': {'r1': [1.0, 1.0], 'r2': [3.0]}, 'd2': {'r3': [0.5]}})
    rep = ES.score(eval_list, h5, masks, outputs)
    a = rep['aggregate']['d_top1_vs_cv']
    # d1 = mean(mean(1,1), 3) = 2; d2 = 0.5 -> total 1.25; pooled = (1+1+3+0.5)/4 = 1.375
    assert close(a['days']['d1'], 2.0) and close(a['days']['d2'], 0.5) and close(a['total'], 1.25)
    assert close(a['contrast_pooled_window_mean'], 1.375)
    return {'synthetic_total': agg['total'], 'pooled': agg['contrast_pooled_window_mean'],
            'recording_equal': agg['contrast_recording_equal_mean'], 'scorer_total': a['total']}


def main():
    for fn in [v for k, v in sorted(globals().items()) if k.startswith('test_')]:
        case(fn)
    out = {'cases': RESULTS, 'details': DETAILS, 'status': 'PASS' if all(v == 'PASS' for v in RESULTS.values()) else 'FAIL'}
    print(json.dumps(out, indent=1, sort_keys=True, default=str, ensure_ascii=False))
    return 0 if out['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
