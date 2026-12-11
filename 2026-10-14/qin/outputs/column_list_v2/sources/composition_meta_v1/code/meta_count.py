"""composition_meta_v1: dependency groups (A), counts (B) and provisional split counts (C).
CPU only, read-only on existing directories, writes only /root/autodl-tmp/composition_meta_v1/out.
Reads: plan.json, NEW_DATA_PARTITION.json (sealed ID list), new_data_manifest.csv, feature_index/<model>/<sid>.json
(N, K, group), data/<model>/<sid>/native.npz (array 'pool' only: type columns 5:8 and frame validity),
data/<model>/<sid>/complete.json (field 'tokens' only), SF data/SF/<sid>/pools/<sid>.json (field 'agent_tokens' only),
and for each development DB shard the log table (location, logfile, vehicle_name, map_version) and
MIN/MAX/COUNT of lidar_pc.timestamp (MergedPointCloud). Never opens gains.npz, features*.npz, h_run_v1, sealed DBs.
No positions, distances, speeds or headings are computed."""
import os, sys
sys.dont_write_bytecode = True
os.environ['CUDA_VISIBLE_DEVICES'] = ''
import io, json, csv, hashlib, sqlite3
from pathlib import Path
from fractions import Fraction
from collections import Counter, defaultdict
import numpy as np

BASE = Path('/root/autodl-tmp'); OUT = BASE / 'composition_meta_v1' / 'out'
SRC = BASE / 'data_size_learning_curve_v1'; EXP = BASE / 'data_expansion_audit_v1'
PART = EXP / 'NEW_DATA_PARTITION.json'; MANIFEST = EXP / 'new_data_manifest.csv'
CITIES = ['las_vegas', 'us-ma-boston', 'us-pa-pittsburgh-hazelwood', 'sg-one-north']
LOC2CITY = {c: c for c in CITIES}          # nuPlan log.location values are the four city labels themselves
PLANCITY = {'vegas_1': 'las_vegas', 'boston': 'us-ma-boston', 'pittsburgh': 'us-pa-pittsburgh-hazelwood', 'singapore': 'sg-one-north'}
TYPES = ['vehicle', 'pedestrian', 'bicycle']; COL = {'pedestrian': 0, 'vehicle': 1, 'bicycle': 2}   # pool[...,5:8] order
EXPECT = dict(SF=dict(windows=474, recordings=59, K=18, sum_c=9516), WF=dict(windows=459, recordings=58, K=19, sum_c=9025))
SPLITS = [('2/3', Fraction(2, 3)), ('3/5', Fraction(3, 5)), ('1/2', Fraction(1, 2))]
READ = {}

class Stop(Exception): pass
def check(c, m):
    if not c: raise Stop('CHECK FAILED: ' + m)
def guard(p):
    s = str(p); low = s.lower()
    check('sealed_confirmation' not in low and 'h_run_v1' not in low and not s.endswith('gains.npz')
          and '/features' not in s and '/evaluation/' not in s, 'forbidden path ' + s)
def rd(p):
    guard(p); b = Path(p).read_bytes(); READ[str(p)] = hashlib.sha256(b).hexdigest(); return b
def J(p): return json.loads(rd(p).decode('utf-8'))
def only(p, field):
    d = J(p); v = d[field]; del d; return v      # nothing else from the object is accessed, printed or saved
def sha_text(s): return hashlib.sha256(s.encode('utf-8')).hexdigest()
def vday(g): return g[:10] + '|' + g.split('_veh-')[1]
def wcsv(name, rows, fields):
    with (OUT / name).open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); [w.writerow(r) for r in rows]
def dist(x):
    x = np.asarray(x); return dict(n=int(len(x)), min=int(x.min()), median=float(np.median(x)), mean=round(float(x.mean()), 3),
                                   max=int(x.max()), histogram={str(k): int(v) for k, v in sorted(Counter(x.tolist()).items())})

def read_db(path):
    """log row + absolute span of MergedPointCloud lidar_pc timestamps (same SQL as neighbor_split_audit_v1/local_part/mini_audit.py:34-40)."""
    guard(path); check(Path(path).parent.name == 'ordinary_development', 'db not in ordinary_development: ' + str(path))
    READ[str(path)] = hashlib.sha256(Path(path).read_bytes()).hexdigest()
    con = sqlite3.connect(Path(path).as_uri() + '?mode=ro&immutable=1', uri=True)
    try:
        logs = con.execute('SELECT location, logfile, vehicle_name, map_version FROM log').fetchall()
        check(len(logs) == 1, 'log rows != 1 in ' + str(path))
        lo, hi, n = con.execute("SELECT MIN(lp.timestamp), MAX(lp.timestamp), COUNT(*) FROM lidar_pc lp JOIN lidar l ON l.token=lp.lidar_token WHERE l.channel='MergedPointCloud'").fetchone()
    finally: con.close()
    return dict(location=logs[0][0], logfile=logs[0][1], vehicle_name=logs[0][2], map_version=logs[0][3],
                start_us=None if lo is None else int(lo), end_us=None if hi is None else int(hi), lidar_frames=int(n))

class UF:
    def __init__(s, xs): s.p = {x: x for x in xs}
    def f(s, x):
        while s.p[x] != x: s.p[x] = s.p[s.p[x]]; x = s.p[x]
        return x
    def u(s, a, b): s.p[s.f(a)] = s.f(b)
    def comps(s):
        c = defaultdict(list)
        for x in s.p: c[s.f(x)].append(x)
        return [sorted(v) for v in c.values()]

def window_meta(name, k, x):
    sid = x['scene_id']; fi = J(SRC / 'feature_index' / name / (sid + '.json'))
    check(fi['group'] == x['group'] and fi['K'] == k, 'feature index ' + sid); n = int(fi['N'])
    if n <= k: return None
    with np.load(io.BytesIO(rd(SRC / 'data' / name / sid / 'native.npz')), allow_pickle=False) as f: pool = f['pool']
    check(pool.shape == (n, 20, 9), 'pool shape ' + sid)
    t = pool[:, :, 5:8]; valid = np.all((t == 0) | (t == 1), axis=2) & (t.sum(2) == 1)
    bad_missing = int((~valid & ~np.all(pool == 1, axis=2)).sum())       # invalid frames that are not all-ones rows
    check(valid.any(1).all(), 'agent with no valid frame ' + sid)
    last = np.array([row[v][-1] for row, v in zip(pool, valid)]); cls = last[:, 5:8].argmax(1)
    type_change = int(sum(len(set(row[v][:, 5:8].argmax(1).tolist())) > 1 for row, v in zip(pool, valid)))
    tokens = only(SRC / 'data' / name / sid / 'complete.json', 'tokens')
    check(isinstance(tokens, list) and len(tokens) == n and len(set(tokens)) == n, 'tokens ' + sid)
    if name == 'SF':
        check(only(SRC / 'data' / name / sid / 'pools' / (sid + '.json'), 'agent_tokens') == tokens, 'SF pools agent_tokens != complete tokens ' + sid)
    inv = {v: kk for kk, v in COL.items()}
    return dict(scene_id=sid, recording=x['group'], file=x['file'], timestamp_us=int(x['timestamp_us']), N=n, K=k, c=n - k,
                out_types=Counter(inv[int(c)] for c in cls[k:]),
                donors=[(tokens[i], inv[int(cls[i])]) for i in range(n) if valid[i].all()],
                tokens=set(tokens), bad_missing=bad_missing, type_change=type_change)

def tally(ws, key):
    out = {c: {t: 0 for t in TYPES} for c in CITIES}
    for w in ws:
        for t, v in w[key].items(): out[w['city']][t] += v
    return out

def donor_tally(ws):
    inst = {c: {t: 0 for t in TYPES} for c in CITIES}; uniq = {c: {t: set() for t in TYPES} for c in CITIES}
    for w in ws:
        for tok, t in w['donors']: inst[w['city']][t] += 1; uniq[w['city']][t].add((w['recording'], tok))
    return inst, {c: {t: len(uniq[c][t]) for t in TYPES} for c in CITIES}

def main():
    check((OUT).exists() and not any(OUT.iterdir()), 'out dir must exist and be empty')
    plan = J(SRC / 'plan.json'); part = J(PART)
    sealed = set(part['sealed_confirmation_groups']) | set(part['existing_sealed_confirmation_groups'])
    groups = set(plan['groups']); check(len(set(part['sealed_confirmation_groups'])) == 20 and len(groups) == 80, 'partition sizes')
    check(not (groups & sealed), 'development recordings overlap sealed IDs')
    check(set(plan['models']) == {'SF', 'WF'} and plan['K'] == {'SF': 18, 'WF': 19}, 'models/K')
    man = {r['group']: r for r in csv.DictReader(io.StringIO(rd(MANIFEST).decode('utf-8-sig')))}
    R = dict(sealed_check=dict(sealed_ids=len(part['sealed_confirmation_groups']), existing_sealed_ids=len(part['existing_sealed_confirmation_groups']),
                               development_recordings_in_plan=len(groups), overlap=0), models={}, status={})
    # ---------- windows ----------
    W = {}
    for name in ['SF', 'WF']:
        k = plan['K'][name]; ws = [m for m in (window_meta(name, k, x) for x in plan['queue']) if m]
        recs = sorted({w['recording'] for w in ws})
        check(len(ws) == EXPECT[name]['windows'] and len(recs) == EXPECT[name]['recordings'],
              f'{name}: windows {len(ws)} recordings {len(recs)} vs expected {EXPECT[name]}')
        check(not (set(recs) & sealed), name + ' recordings overlap sealed')
        W[name] = ws
    # ---------- recordings / DB metadata ----------
    allrecs = sorted({w['recording'] for ws in W.values() for w in ws}); D = {}
    for g in allrecs:
        files = {w['file'] for ws in W.values() for w in ws if w['recording'] == g}; check(len(files) == 1, 'multiple DBs for ' + g)
        f = files.pop(); m = read_db(f); check(m['location'] in LOC2CITY, f'unknown location {m["location"]!r} for {g}')
        check(m['logfile'] == Path(f).stem and m['logfile'].startswith(g + '_'), f'log.logfile {m["logfile"]} vs {g} / {f}')
        check(READ[f] == man[g]['sha256'], 'DB sha256 differs from new_data_manifest for ' + g)
        m.update(recording=g, vehicle_day=vday(g), date=g[:10], city=LOC2CITY[m['location']], db=f,
                 plan_city=plan['city_by_group'][g], plan_city_agrees=PLANCITY[plan['city_by_group'][g]] == LOC2CITY[m['location']])
        D[g] = m
    for ws in W.values():
        for w in ws:
            d = D[w['recording']]; w['city'] = d['city']
            w['anchor_in_span'] = d['start_us'] is not None and d['start_us'] <= w['timestamp_us'] <= d['end_us']
    R['db_metadata'] = dict(recordings=len(D), locations=dict(Counter(d['location'] for d in D.values())),
                            missing_time=sum(d['start_us'] is None for d in D.values()),
                            plan_city_disagreements=sum(not d['plan_city_agrees'] for d in D.values()),
                            vehicle_name_values=sorted({str(d['vehicle_name']) for d in D.values()}))
    # ---------- A: dependency groups ----------
    GROUP = {}; ALLROWS = []; ALLEDGES = []
    for name in ['SF', 'WF']:
        ws = W[name]; recs = sorted({w['recording'] for w in ws}); tok = defaultdict(set)
        for w in ws: tok[w['recording']] |= w['tokens']
        edges = []
        for i, a in enumerate(recs):
            for b in recs[i + 1:]:
                da, db = D[a], D[b]
                if da['vehicle_day'] == db['vehicle_day']: edges.append(dict(model=name, rec_a=a, rec_b=b, type='a', detail=da['vehicle_day']))
                sh = tok[a] & tok[b]
                if sh: edges.append(dict(model=name, rec_a=a, rec_b=b, type='b', detail=f'{len(sh)} shared tokens'))
                if da['city'] == db['city']:
                    if da['start_us'] is not None and db['start_us'] is not None:
                        if da['start_us'] <= db['end_us'] and db['start_us'] <= da['end_us']:
                            edges.append(dict(model=name, rec_a=a, rec_b=b, type='c', detail=f'overlap {min(da["end_us"], db["end_us"]) - max(da["start_us"], db["start_us"])} us'))
                    elif da['date'] == db['date']:
                        edges.append(dict(model=name, rec_a=a, rec_b=b, type='missing_time_fallback', detail=da['date']))
        uf = UF(recs); uf_noc = UF(recs)
        for e in edges:
            uf.u(e['rec_a'], e['rec_b'])
            if e['type'] != 'c': uf_noc.u(e['rec_a'], e['rec_b'])
        comps = uf.comps(); gid = {}
        for c in comps:
            h = sha_text('\n'.join(sorted(c)))
            for r in c: gid[r] = h
        merged_only_by_c = sum(len({uf_noc.f(r) for r in c}) > 1 for c in comps)
        GROUP[name] = gid; ALLEDGES += edges
        for r in recs:
            d = D[r]; ALLROWS.append(dict(model=name, recording=r, vehicle_day=d['vehicle_day'], location=d['location'], city=d['city'],
                                          start_us=d['start_us'], end_us=d['end_us'], group_id=gid[r]))
        R['models'][name] = dict(A=dict(recordings=len(recs), groups=len(comps), edges_by_type=dict(Counter(e['type'] for e in edges)),
                                        groups_merged_only_because_of_c=merged_only_by_c,
                                        groups_with_more_than_one_recording=sum(len(c) > 1 for c in comps),
                                        recordings_with_missing_time=sum(D[r]['start_us'] is None for r in recs),
                                        windows_anchor_outside_db_span=sum(not w['anchor_in_span'] for w in ws),
                                        token_total_distinct=len(set().union(*tok.values())),
                                        tokens_in_more_than_one_recording=sum(v > 1 for v in Counter(t for r in recs for t in tok[r]).values())))
        for w in ws: w['group'] = gid[w['recording']]
    shared = sorted(set(GROUP['SF']) & set(GROUP['WF']))
    def part_of(name): return {r: frozenset(x for x in shared if GROUP[name][x] == GROUP[name][r]) for r in shared}
    ps, pw = part_of('SF'), part_of('WF')
    R['shared'] = dict(recordings_in_both=len(shared), only_SF=sorted(set(GROUP['SF']) - set(GROUP['WF'])), only_WF=sorted(set(GROUP['WF']) - set(GROUP['SF'])),
                       grouping_identical_on_shared=all(ps[r] == pw[r] for r in shared), shared_recordings_with_different_grouping=sorted(r for r in shared if ps[r] != pw[r]),
                       group_id_identical_on_shared=sum(GROUP['SF'][r] == GROUP['WF'][r] for r in shared))
    wcsv('recordings.csv', ALLROWS, ['model', 'recording', 'vehicle_day', 'location', 'city', 'start_us', 'end_us', 'group_id'])
    wcsv('edges.csv', ALLEDGES, ['model', 'rec_a', 'rec_b', 'type', 'detail'])
    wcsv('db_metadata.csv', [dict((k, D[g][k]) for k in ['recording', 'vehicle_day', 'location', 'city', 'plan_city', 'plan_city_agrees', 'logfile', 'vehicle_name', 'map_version', 'start_us', 'end_us', 'lidar_frames', 'db']) for g in allrecs],
         ['recording', 'vehicle_day', 'location', 'city', 'plan_city', 'plan_city_agrees', 'logfile', 'vehicle_name', 'map_version', 'start_us', 'end_us', 'lidar_frames', 'db'])
    wrows = [dict(model=n, scene_id=w['scene_id'], recording=w['recording'], city=w['city'], group_id=w['group'], N=w['N'], K=w['K'], c_w=w['c'],
                  **{'c_' + t: w['out_types'].get(t, 0) for t in TYPES}, donor_instances=len(w['donors'])) for n in W for w in W[n]]
    wcsv('windows.csv', wrows, ['model', 'scene_id', 'recording', 'city', 'group_id', 'N', 'K', 'c_w'] + ['c_' + t for t in TYPES] + ['donor_instances'])
    # ---------- B: counts ----------
    for name in ['SF', 'WF']:
        ws = W[name]; M = R['models'][name]; B = {}
        try:
            recs_city = Counter(D[r]['city'] for r in set(w['recording'] for w in ws))
            grp = defaultdict(lambda: dict(recs=set(), windows=0, city=None))
            for w in ws: g = grp[w['group']]; g['recs'].add(w['recording']); g['windows'] += 1; g['city'] = w['city']
            B['totals'] = dict(recordings=sum(recs_city.values()), windows=len(ws), groups=len(grp),
                               by_city={c: dict(recordings=recs_city.get(c, 0), windows=sum(w['city'] == c for w in ws),
                                                groups=sum(g['city'] == c for g in grp.values())) for c in CITIES})
            B['group_cities_mixed'] = sum(len({D[r]['city'] for r in g['recs']}) > 1 for g in grp.values())
            B['group_size_recordings'] = dist([len(g['recs']) for g in grp.values()]); B['group_size_windows'] = dist([g['windows'] for g in grp.values()])
            B['largest_group_window_fraction'] = round(max(g['windows'] for g in grp.values()) / len(ws), 6)
            B['frame_checks'] = dict(invalid_frames_not_all_ones=sum(w['bad_missing'] for w in ws), agents_with_type_change=sum(w['type_change'] for w in ws))
            sc = sum(w['c'] for w in ws); B['sum_c_w'] = sc
            sct = tally(ws, 'out_types'); B['c_w_by_city_type'] = sct
            check(sc == EXPECT[name]['sum_c'] and sum(sum(v.values()) for v in sct.values()) == sc, f'{name} sum c_w {sc} != {EXPECT[name]["sum_c"]}')
            inst, uniq = donor_tally(ws); B['donor_instances_by_city_type'] = inst; B['donor_unique_tracks_by_city_type'] = uniq
            tt = defaultdict(set)
            for w in ws:
                for tok, t in w['donors']: tt[(w['recording'], tok)].add(t)
            B['donor_tracks_with_conflicting_type'] = sum(len(v) > 1 for v in tt.values()); B['donor_unique_tracks_total'] = len(tt)
            B['status'] = 'complete'
        except Stop as e: B['status'] = 'stopped: ' + str(e)
        M['B'] = B
    # ---------- C: provisional splits ----------
    def side(ws):
        recs = {w['recording'] for w in ws}; inst, uniq = donor_tally(ws)
        return dict(groups=len({w['group'] for w in ws}), recordings=len(recs), windows=len(ws),
                    by_city={c: dict(groups=len({w['group'] for w in ws if w['city'] == c}), recordings=len({w['recording'] for w in ws if w['city'] == c}),
                                     windows=sum(w['city'] == c for w in ws)) for c in CITIES},
                    sum_c_w=sum(w['c'] for w in ws), c_w_by_city_type=tally(ws, 'out_types'),
                    donor_instances_by_city_type=inst, donor_unique_tracks_by_city_type=uniq)
    def ratio(donor, target):
        return {c: {t: (None if target[c][t] == 0 else round(donor[c][t] / target[c][t], 4)) for t in TYPES} for c in CITIES}
    for name in ['SF', 'WF']:
        ws = W[name]; C = {}
        bycity = defaultdict(set)
        for w in ws: bycity[w['city']].add(w['group'])
        single = sorted(c for c in CITIES if len(bycity[c]) == 1); empty = sorted(c for c in CITIES if len(bycity[c]) == 0)
        for lab, s in SPLITS:
            Tg = set(); nt = {}
            for c in CITIES:
                g = sorted(bycity[c]); n = len(g)
                if n < 2: continue
                k = int(s * n + Fraction(1, 2)); k = min(max(k, 1), n - 1); nt[c] = dict(n=n, n_T=k); Tg |= set(g[:k])
            part_ws = [w for w in ws if w['city'] not in single and w['city'] not in empty]
            T = side([w for w in part_ws if w['group'] in Tg]); Dd = side([w for w in part_ws if w['group'] not in Tg])
            C[lab] = dict(per_city_n=nt, T=T, D=Dd,
                          ratio_D_unique_donors_over_T_c=ratio(Dd['donor_unique_tracks_by_city_type'], T['c_w_by_city_type']),
                          swapped=dict(target='D', donor='T', ratio_T_unique_donors_over_D_c=ratio(T['donor_unique_tracks_by_city_type'], Dd['c_w_by_city_type'])),
                          T_groups_lt_20=T['groups'] < 20, D_groups_lt_20=Dd['groups'] < 20,
                          cities_T_groups_lt_20=[c for c in nt if nt[c]['n_T'] < 20])
        C['single_group_cities'] = {c: dict(groups=1, windows=sum(w['city'] == c for w in ws)) for c in single}; C['empty_cities'] = empty
        R['models'][name]['C'] = C
    (OUT / 'counts.json').write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding='utf-8')
    with (OUT / 'files_read.csv').open('w', encoding='utf-8') as f:
        f.write('path,sha256\n'); [f.write(f'{p},{h}\n') for p, h in sorted(READ.items())]
    print('DONE files_read', len(READ))

if __name__ == '__main__':
    try: main()
    except Stop as e:
        (OUT / 'STOPPED.json').write_text(json.dumps(dict(stopped=str(e)), ensure_ascii=False), encoding='utf-8'); print('STOPPED', e); sys.exit(2)
