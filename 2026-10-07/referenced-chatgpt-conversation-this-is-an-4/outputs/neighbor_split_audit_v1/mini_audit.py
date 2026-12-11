"""Item 2: nuPlan-mini vehicle-day composition and registered-rule anchor capacity (local WSL, CPU).
SQLite opened read-only + immutable. Reads only: lidar_pc.timestamp, whether the ego_pose row exists, log.location,
log.map_version. No position / velocity / label values are read."""
import os, sys
sys.dont_write_bytecode = True
assert os.environ.get('PYTHONDONTWRITEBYTECODE') == '1' and os.environ.get('CUDA_VISIBLE_DEVICES') == ''
import json, hashlib, csv, sqlite3
from pathlib import Path
from collections import defaultdict
import numpy as np

HERE = Path(__file__).resolve().parent; MINI = Path.home() / 'Wayformer-Nuplan-dataset/nuplan-v1.1/mini'; READ = {}
ids = json.loads((HERE / 'id_lists.json').read_text())
ALLOW = set(ids['official_mini52']); DENY = set(ids['sealed20']); DEV = set(ids['dev80'])
assert len(ALLOW) == 52 and len(DENY) == 20 and not ALLOW & DENY and not ALLOW & DEV
group_of = lambda name: '_'.join(name.split('_')[:2]); day = lambda g: g[:10] + '|' + g.split('_veh-')[1]
def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 22), b''): h.update(chunk)
    return h.hexdigest()
def open_ro(p):
    g = group_of(p.name)
    assert p.suffix == '.db' and p.parent == MINI and g in ALLOW, 'DB not in allow-list: ' + p.name
    assert g not in DENY and g not in DEV, 'DB in deny-list: ' + p.name
    return sqlite3.connect('file:' + str(p) + '?mode=ro&immutable=1', uri=True)
def qs(x): return {k: float(np.quantile(x, q)) for k, q in [('P50', .5), ('P90', .9), ('P99', .99), ('max', 1.)]} if len(x) else {}

def main():
    dbs = sorted(MINI.glob('*.db')); assert len(dbs) == 64
    shards = defaultdict(list); dbrows = []
    for p in dbs:
        g = group_of(p.name); con = open_ro(p)
        loc, mapv = con.execute('SELECT location, map_version FROM log').fetchone()
        rows = con.execute("SELECT lp.timestamp, ep.token IS NOT NULL FROM lidar_pc lp JOIN lidar l ON l.token=lp.lidar_token LEFT JOIN ego_pose ep ON ep.token=lp.ego_pose_token WHERE l.channel='MergedPointCloud' ORDER BY lp.timestamp").fetchall()
        con.close(); READ[str(p)] = sha_file(p)
        ts = np.array([r[0] for r in rows], np.int64); pose = np.array([bool(r[1]) for r in rows]); assert len(ts) and np.all(np.diff(ts) > 0)
        shards[g].append(dict(name=p.name, ts=ts, pose=pose, city=loc))
        dbrows.append(dict(db=p.name, recording=g, vehicle_day=day(g), city=loc, map_version=mapv, lidar_frames=len(ts), frames_without_ego_pose=int((~pose).sum()),
                           start_us=int(ts[0]), end_us=int(ts[-1]), duration_s=round((ts[-1] - ts[0]) / 1e6, 3), median_frame_interval_ms=round(float(np.median(np.diff(ts))) / 1e3, 3), max_frame_interval_ms=round(float(np.diff(ts).max()) / 1e3, 3)))
    assert set(shards) == ALLOW, 'recordings on disk differ from the official mini list'
    roles = {k: set(ids[k]) for k in ['SF_train', 'SF_dev', 'WF_train', 'WF_val']}
    OFF = np.arange(-20, 31, dtype=np.int64) * 100_000; recrows = []; anchors = []; devs = {1: [], 2: []}
    for g in sorted(shards):
        ss = sorted(shards[g], key=lambda s: s['ts'][0]); iv = [(int(s['ts'][0]), int(s['ts'][-1])) for s in ss]
        overlap_pairs = 0; overlap_us = 0
        for i in range(len(iv)):
            for j in range(i + 1, len(iv)):
                o = min(iv[i][1], iv[j][1]) - max(iv[i][0], iv[j][0])
                if o >= 0: overlap_pairs += 1; overlap_us += o
        merged = [];
        for a, b in sorted(iv):
            if merged and a <= merged[-1][1]: merged[-1][1] = max(merged[-1][1], b)
            else: merged.append([a, b])
        union_s = sum(b - a for a, b in merged) / 1e6; t0 = min(a for a, _ in iv) + 2_000_000; tmax = max(b for _, b in iv)
        cap = {}
        for step in (1, 2):
            grid = np.arange(t0, tmax + 1, step * 1_000_000, dtype=np.int64); valid = np.zeros(len(grid), bool)
            for s in ss:
                ts, pose = s['ts'], s['pose']; T = grid[:, None] + OFF[None, :]
                hi = np.searchsorted(ts, T, side='left'); lo = hi - 1
                dlo = np.where(lo >= 0, np.abs(T - ts[np.clip(lo, 0, len(ts) - 1)]), np.iinfo(np.int64).max)
                dhi = np.where(hi < len(ts), np.abs(ts[np.clip(hi, 0, len(ts) - 1)] - T), np.iinfo(np.int64).max)
                use_lo = dlo <= dhi                      # smaller deviation; equal -> the earlier frame
                dev = np.where(use_lo, dlo, dhi); idx = np.where(use_lo, np.clip(lo, 0, len(ts) - 1), np.clip(hi, 0, len(ts) - 1))
                ok = ((dev <= 30_000) & pose[idx]).all(1); new = ok & ~valid          # an identity (recording, grid time) is counted once
                if new.any(): devs[step].append(dev[new].ravel())
                valid |= ok
            cap[step] = (len(grid), int(valid.sum()))
            anchors.append(dict(recording=g, vehicle_day=day(g), city=ss[0]['city'], grid_step_s=step, grid_points=len(grid), anchors=int(valid.sum())))
        assert len({s['city'] for s in ss}) == 1
        recrows.append(dict(recording=g, vehicle_day=day(g), city=ss[0]['city'], db_shards=len(ss), sum_shard_duration_s=round(sum(b - a for a, b in iv) / 1e6, 3), dedup_duration_s=round(union_s, 3),
                            overlapping_shard_pairs=overlap_pairs, overlap_s=round(overlap_us / 1e6, 3), gaps_between_shards=len(merged) - 1,
                            SF_train=g in roles['SF_train'], SF_dev=g in roles['SF_dev'], WF_train=g in roles['WF_train'], WF_val=g in roles['WF_val'],
                            grid1s_points=cap[1][0], anchors_1s=cap[1][1], grid2s_points=cap[2][0], anchors_2s=cap[2][1]))
    vd = defaultdict(list)
    for r in recrows: vd[r['vehicle_day']].append(r)
    vdrows = []
    for d in sorted(vd):
        rr = vd[d]; assert len({r['city'] for r in rr}) == 1
        vdrows.append(dict(vehicle_day=d, city=rr[0]['city'], recordings=len(rr), db_shards=sum(r['db_shards'] for r in rr), dedup_duration_s=round(sum(r['dedup_duration_s'] for r in rr), 3),
                           recording_names=';'.join(r['recording'] for r in rr), SF_train_recordings=sum(r['SF_train'] for r in rr), SF_dev_recordings=sum(r['SF_dev'] for r in rr),
                           WF_train_recordings=sum(r['WF_train'] for r in rr), WF_val_recordings=sum(r['WF_val'] for r in rr), anchors_1s=sum(r['anchors_1s'] for r in rr), anchors_2s=sum(r['anchors_2s'] for r in rr)))
    def dump(name, rows):
        with (HERE / name).open('w', newline='', encoding='utf-8') as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    dump('item2_mini_db.csv', dbrows); dump('item2_mini_recordings.csv', recrows); dump('item2_mini_vehicle_days.csv', vdrows); dump('item2_anchor_capacity.csv', anchors)
    cities = sorted({r['city'] for r in recrows})
    def role_days(k): return sorted({r['vehicle_day'] for r in recrows if r[k]})
    res = dict(db_files=len(dbrows), recordings=len(recrows), vehicle_days=len(vdrows), recordings_per_vehicle_day={str(n): sum(v['recordings'] == n for v in vdrows) for n in sorted({v['recordings'] for v in vdrows})},
               total_shard_duration_s=round(sum(r['sum_shard_duration_s'] for r in recrows), 1), total_dedup_duration_s=round(sum(r['dedup_duration_s'] for r in recrows), 1),
               recordings_with_overlapping_shards=sum(r['overlapping_shard_pairs'] > 0 for r in recrows), overlapping_shard_pairs=sum(r['overlapping_shard_pairs'] for r in recrows), total_overlap_s=round(sum(r['overlap_s'] for r in recrows), 3),
               recordings_with_multiple_shards=sum(r['db_shards'] > 1 for r in recrows), frames_without_ego_pose=sum(d['frames_without_ego_pose'] for d in dbrows),
               by_city={c: dict(recordings=sum(r['city'] == c for r in recrows), vehicle_days=sum(v['city'] == c for v in vdrows), dedup_duration_s=round(sum(r['dedup_duration_s'] for r in recrows if r['city'] == c), 1),
                                anchors_1s=sum(r['anchors_1s'] for r in recrows if r['city'] == c), anchors_2s=sum(r['anchors_2s'] for r in recrows if r['city'] == c)) for c in cities},
               roles={k: dict(recordings=sum(r[k] for r in recrows), vehicle_days=len(role_days(k)), vehicle_day_list=role_days(k), anchors_1s=sum(r['anchors_1s'] for r in recrows if r[k]), anchors_2s=sum(r['anchors_2s'] for r in recrows if r[k])) for k in roles},
               role_vehicle_day_overlap=dict(SF_train_and_SF_dev=sorted(set(role_days('SF_train')) & set(role_days('SF_dev'))), WF_train_and_WF_val=len(set(role_days('WF_train')) & set(role_days('WF_val'))),
                                             vehicle_days_in_no_role=sorted({v['vehicle_day'] for v in vdrows} - set().union(*[set(role_days(k)) for k in roles]))),
               anchor_capacity={f'{s}s': dict(grid_points=sum(r[f'grid{s}s_points'] for r in recrows), anchors=sum(r[f'anchors_{s}s'] for r in recrows),
                                              match_deviation_ms={k: round(v / 1e3, 3) for k, v in qs(np.concatenate(devs[s]) if devs[s] else np.zeros(0)).items()},
                                              matches_with_zero_deviation_fraction=float((np.concatenate(devs[s]) == 0).mean()) if devs[s] else None) for s in (1, 2)},
               rule='grid start = earliest lidar timestamp of the recording + 2.0 s; 51 targets -2.0..+3.0 s step 0.1 s; same shard; |dev| <= 30 ms, nearest, earlier on equal; ego_pose row must exist; identity = recording + grid time')
    (HERE / 'item2_counts.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
    with (HERE / 'files_read_item2.csv').open('w', encoding='utf-8') as f:
        f.write('path,sha256\n'); [f.write(f'"{p}",{h}\n') for p, h in sorted(READ.items())]
    print(json.dumps({k: v for k, v in res.items() if k != 'roles'}, ensure_ascii=False)[:3000])
if __name__ == '__main__': main()
