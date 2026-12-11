"""CL167 supplement 01, test 2: a wrong reconciliation target makes the wrapper + cl152_desc.py exit with an error
and write no tables.  Synthetic data only, split 'synthetic' (no unlock, no dev truth, no seed result read).

cl152_desc.run() checks the registered city table and the registered CL133 783 list, so the synthetic ledger uses the
783 window ids of that list (vehicle_day from the registered city table); every number in it is synthetic:
one S0 action per window (no other slots, L_w = 0), constant per-mode offsets, truth = 0 in a synthetic H5.
Scoring by cl131.scoring.score_ledger gives actions.csv / windows.csv / SUMMARY.json.  Then:
  positive control: wrapper with the true SUMMARY.json   -> rc 0, reconcile ok, tables written;
  test 2          : wrapper with a SUMMARY.json copy whose J_S0_mm total is +1.0 mm -> rc != 0, reconcile not ok,
                    no table file written.
usage: python -B test2_synth.py --wrap W --cl152 C --scorer-dir S --stat-inference SI --city-csv CC --list783 L --tmp DIR
"""
import argparse
import csv
import json
import os
import subprocess
import sys

import h5py
import numpy as np

from cl131 import scoring as SC
from cl131 import semantics as S
from cl131.common import A, A_S0, sha256_file

P0 = [0.5, 0.25, 0.125, 0.0625, 0.03125, 0.03125]
TABLES = ('T1_B1.csv', 'T2_B2.csv', 'T3_B4.csv', 'T4_B5.csv', 'T5_B9.csv', 'BANDS.json')


def build(tmp, city_csv, list783):
    rec2day = {}
    with open(city_csv, newline='', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            rec2day[r['recording_id']] = r['vehicle_day']
    with open(list783, newline='', encoding='utf-8') as f:
        wins = [(r['recording_id'], int(r['actual_anchor_timestamp_us'])) for r in csv.DictReader(f)]
    led, cache = os.path.join(tmp, 'ledger'), os.path.join(tmp, 'cache')
    os.makedirs(os.path.join(led, 'w'))
    os.makedirs(os.path.join(cache, 'w'))
    for d in (led, cache):
        json.dump({'split': 'synthetic'}, open(os.path.join(d, 'HEADER.json'), 'w'))
    h5 = h5py.File(os.path.join(tmp, 'truth.h5'), 'w')
    lj, cj = open(os.path.join(led, 'LEDGER.jsonl'), 'w'), open(os.path.join(cache, 'WINDOWS.jsonl'), 'w')
    for n, (rec, ts) in enumerate(sorted(wins)):
        wid = '%s|%d|ego' % (rec, ts)
        slot_ids, cand_ids = ['ego'] + [None] * (A - 1), []
        acts = S.enumerate_actions(slot_ids, cand_ids)
        k = len(acts)
        probs = np.tile(np.array(P0, dtype=np.float32), (k, 1))
        traj = np.zeros((k, 6, 60, 2), dtype=np.float32)
        for m in range(6):
            traj[:, m, :, 0] = 0.25 * (1 + n % 7) + 0.125 * m
        side = {'window_id': wid, 'slot_ids': slot_ids, 'cand_ids': cand_ids, 'n_actions': k}
        sp = os.path.join(led, 'w', '%d.npz' % n)
        np.savez(sp, side_json=np.frombuffer(json.dumps(side).encode('utf-8'), dtype=np.uint8),
                 a_type=np.array([a[0] for a in acts], dtype=np.int8), o_slot=np.array([a[1] for a in acts], dtype=np.int16),
                 i_index=np.array([a[2] for a in acts], dtype=np.int32), probs=probs, traj=traj,
                 top1=np.argmax(probs, axis=1).astype(np.int8))
        lj.write(json.dumps({'window_id': wid, 'file': 'w/%d.npz' % n, 'sha256': sha256_file(sp), 'n_actions': k}) + '\n')
        meta = {'window_id': wid, 'vehicle_day': rec2day[rec], 'recording_id': rec, 'N_w': 0, 'L_w': 0, 'n_occ': 0,
                'slot_ids': slot_ids, 'cand_ids': cand_ids, 'feat_ids': [], 'ego_speed_t0_mps': 0.5 * (n % 30),
                'status': 'cached', 'h5_group': 'g%d' % n}
        mp, cp = os.path.join(cache, 'w', '%d.json' % n), os.path.join(cache, 'w', '%d.npz' % n)
        json.dump(meta, open(mp, 'w'))
        np.savez(cp, feat_dist_t0_m=np.zeros(0, dtype=np.float64), feat_cur_valid=np.zeros(0, dtype=bool))
        cj.write(json.dumps({'window_id': wid, 'meta_file': 'w/%d.json' % n, 'meta_sha256': sha256_file(mp),
                             'npz_file': 'w/%d.npz' % n, 'npz_sha256': sha256_file(cp)}) + '\n')
        g = h5.create_group('g%d' % n)
        g['center_gt_trajs'] = np.zeros((60, 2), dtype=np.float32)
        g['center_gt_trajs_mask'] = np.ones(60, dtype=np.float32)
    lj.close(), cj.close(), h5.close()
    return led, cache, os.path.join(tmp, 'truth.h5'), len(wins)


def run_wrap(a, led, cache, h5, out, sc_out, summary=None):
    cmd = [sys.executable, '-B', a.wrap, '--cl152', a.cl152] + (['--summary', summary] if summary else []) + [
        'run', '--ledger', led, '--cache', cache, '--windows', os.path.join(sc_out, 'windows.csv'),
        '--actions', os.path.join(sc_out, 'actions.csv'), '--city-csv', a.city_csv, '--list783', a.list783,
        '--stat-inference', a.stat_inference, '--h5', h5, '--scorer-dir', a.scorer_dir, '--out', out]
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
    rc_path = os.path.join(out, 'RUN_CHECKS.json')
    rec = json.load(open(rc_path))['reconcile'] if os.path.exists(rc_path) else None
    return {'rc': p.returncode, 'reconcile_ok': rec['ok'] if rec else None,
            'reconcile_S0_top1': rec['S0_top1'] if rec else None,
            'tables_written': sorted(t for t in TABLES if os.path.exists(os.path.join(out, t))),
            'stderr_tail': p.stderr.strip().splitlines()[-2:]}


def main():
    ap = argparse.ArgumentParser()
    for k in ('wrap', 'cl152', 'scorer-dir', 'stat-inference', 'city-csv', 'list783', 'tmp'):
        ap.add_argument('--' + k, required=True)
    a = ap.parse_args()
    os.makedirs(a.tmp)
    led, cache, h5, n = build(a.tmp, a.city_csv, a.list783)
    sc_out = os.path.join(a.tmp, 'scoring')
    summ = SC.score_ledger(led, cache, SC.H5Truth('synthetic', h5, cache, 'scoring', None), a.scorer_dir, sc_out)
    bad = json.load(open(os.path.join(sc_out, 'SUMMARY.json')))
    bad['aggregate']['J_S0_mm']['total'] += 1.0
    bad_path = os.path.join(a.tmp, 'SUMMARY_wrong_target.json')
    json.dump(bad, open(bad_path, 'w'), indent=1, sort_keys=True)
    pos = run_wrap(a, led, cache, h5, os.path.join(a.tmp, 'out_positive'), sc_out)
    neg = run_wrap(a, led, cache, h5, os.path.join(a.tmp, 'out_wrong_target'), sc_out, bad_path)
    res = {'synthetic_windows': n, 'scoring_summary': summ, 'positive_control': pos, 'test2_wrong_target': neg}
    res['positive_control_pass'] = pos['rc'] == 0 and pos['reconcile_ok'] is True and len(pos['tables_written']) == 6
    res['test2_pass'] = neg['rc'] != 0 and neg['reconcile_ok'] is False and neg['tables_written'] == []
    print(json.dumps(res, indent=1, sort_keys=True))
    return 0 if res['test2_pass'] else 1


if __name__ == '__main__':
    sys.exit(main())
