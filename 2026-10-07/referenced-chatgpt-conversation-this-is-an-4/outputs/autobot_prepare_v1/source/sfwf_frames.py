"""autobot_cert_v1 step 3, part A (runs in the EXISTING env, nothing installed or changed there).
Uses the SF/WF pipeline's own nuPlan calls only to read frame tokens / timestamps / indices of the certification windows.
Also takes `tokens` (only) from SF/WF complete.json. No positions, no results."""
import os, sys
sys.dont_write_bytecode = True
assert os.environ.get('PYTHONDONTWRITEBYTECODE') == '1' and os.environ.get('CUDA_VISIBLE_DEVICES') == ''
import json, hashlib, sqlite3
from pathlib import Path

B = Path('/root/autodl-tmp'); OUT = B / 'autobot_cert_v1/cert'; SRC = B / 'data_size_learning_curve_v1'; READ = {}
def rd(p):
    b = Path(p).read_bytes(); READ[str(p)] = hashlib.sha256(b).hexdigest(); return b
def J(p): return json.loads(rd(p).decode('utf-8-sig'))
plan = J(SRC / 'plan.json'); part = J(B / 'data_expansion_audit_v1/NEW_DATA_PARTITION.json')
ALLOW = set(part['development_groups']); DENY = set(part['sealed_confirmation_groups']); assert len(ALLOW) == 80 and len(DENY) == 20 and not ALLOW & DENY
DEVDIR = (B / 'data_expansion_audit_v1/new_data/ordinary_development').resolve()
group_of = lambda p: '_'.join(Path(p).name.split('_')[:2]); OPENED = set(); _connect = sqlite3.connect
def guarded_connect(database, *a, **k):
    s = str(database); s = s[5:].split('?')[0] if s.startswith('file:') else s
    p = Path(s).resolve(); g = group_of(p)
    assert p.suffix == '.db' and p.parent == DEVDIR and g in ALLOW, 'DB not in allow-list: ' + str(p)
    assert g not in DENY, 'DB in deny-list: ' + g
    OPENED.add(str(p)); k.pop('uri', None); return _connect('file:' + str(p) + '?mode=ro', *a, uri=True, **k)
sqlite3.connect = guarded_connect

def main():
    OUT.mkdir(exist_ok=False)
    fixed = J(B / 'time_source_audit_v1/TIMESTAMP_SAMPLE_PLAN.json')['windows']; queue = plan['queue']; byid = {q['scene_id']: q for q in queue}
    chosen = []; why = {}
    for w in fixed: chosen.append(w['scene_id']); why[w['scene_id']] = ['time_source_audit_v1 fixed window']
    for city in sorted({q['city'] for q in queue}):
        first = next(q['group'] for q in queue if q['city'] == city)
        for q in queue:
            if q['group'] == first:
                if q['scene_id'] not in why: chosen.append(q['scene_id']); why[q['scene_id']] = []
                why[q['scene_id']].append(f'first recording of {city} in plan.json queue')
    from nuplan.database.nuplan_db.nuplan_scenario_queries import get_sampled_lidarpcs_from_db
    from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario_utils import get_lidarpc_sensor_data
    from nuplan.planning.scenario_builder.scenario_utils import sample_indices_with_time_horizon
    from nuplan.database.nuplan_db.lidar_pc import LidarPc
    fields = ['token', 'next_token', 'prev_token', 'ego_pose_token', 'lidar_token', 'scene_token']
    def nullsafe(cls, row):      # same adapter as data.py lines 54-57
        keys = set(row.keys()); d = {f: (row[f].hex() if f in keys and row[f] is not None else None) for f in fields}; d.update({f: row[f] if f in keys else None for f in ['filename', 'timestamp']}); return cls(**d)
    LidarPc.from_db_row = classmethod(nullsafe)
    src = get_lidarpc_sensor_data(); past_idx = sample_indices_with_time_horizon(20, 2, 0.05); fut_idx = sample_indices_with_time_horizon(30, 3, 0.05)
    rows = []
    for sid in chosen:
        q = byid[sid]; f = q['file']; assert q['group'] in ALLOW and q['group'] not in DENY and Path(f).resolve().parent == DEVDIR
        token = sid.split('__')[0]
        past = sorted([(p.timestamp, p.token) for p in get_sampled_lidarpcs_from_db(f, token, src, past_idx, future=False)])
        fut = sorted([(p.timestamp, p.token) for p in get_sampled_lidarpcs_from_db(f, token, src, fut_idx, future=True)])
        con = sqlite3.connect(f); lo, hi, n = con.execute('SELECT MIN(timestamp), MAX(timestamp), COUNT(*) FROM lidar_pc').fetchone(); con.close()
        rows.append(dict(scene_id=sid, group=q['group'], city=q['city'], file=f, selection=why[sid], anchor_token=token, anchor_timestamp_us=q['timestamp_us'],
                         sfwf_past_row_indices=list(past_idx), sfwf_future_row_indices=list(fut_idx),
                         past_tokens=[t for _, t in past], past_timestamps_us=[int(ts) for ts, _ in past], future_tokens=[t for _, t in fut], future_timestamps_us=[int(ts) for ts, _ in fut],
                         shard_first_timestamp_us=int(lo), shard_last_timestamp_us=int(hi), shard_lidar_frames=int(n),
                         SF_tokens=J(SRC / 'data/SF' / sid / 'complete.json')['tokens'], WF_tokens=J(SRC / 'data/WF' / sid / 'complete.json')['tokens']))
        assert len(past) == 20 and len(fut) == 30, sid
    (OUT / 'windows_sfwf_frames.json').write_text(json.dumps(dict(windows=rows, rule='5 fixed windows of time_source_audit_v1 + all windows of the first recording of each city in plan.json queue'), indent=1), encoding='utf-8')
    with (OUT / 'files_read_sfwf_frames.csv').open('w', encoding='utf-8') as fh:
        fh.write('path,sha256\n'); [fh.write(f'{p},{h}\n') for p, h in sorted(READ.items())]; [fh.write(f'{p},DB opened read-only (hash in files_read_dev_db.csv)\n') for p in sorted(OPENED)]
    print(len(rows), 'windows;', {c: sum(r['city'] == c for r in rows) for c in sorted({r['city'] for r in rows})}, 'DBs', len(OPENED))
    for r in rows: print(r['scene_id'], r['group'], r['city'], '|'.join(r['selection']))
if __name__ == '__main__': main()
