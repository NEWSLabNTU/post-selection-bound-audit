"""Step 0 (2-6): locate inputs, SHA256, count checks, group tables, native.npz member listing. Any failure -> STOP."""
import sys
sys.path.insert(0, '/root/autodl-tmp/matching_precount_v1/code')
from common import *
from collections import Counter, defaultdict

def main():
    disk_guard()
    R = dict(status='running', inputs={}, checks={})
    # ---- fixed inputs
    plan = load_plan()
    for p, exp in [(CL2 / 'column_list.json', CL_JSON_SHA), (CL2 / 'column_list.md', CL_MD_SHA)]:
        h = hashlib.sha256(rd(p, ['sha256 only']) ).hexdigest(); R['inputs'][str(p)] = h
        check(h == exp, f'{p.name} SHA256 {h} != {exp}')
    R['inputs'][str(SRC / 'plan.json')] = PLAN_SHA
    others = [CL2 / 'dependencies.json', CL2 / 'window_classification.json.gz', CL2 / 'extended_db_metadata.csv',
              CL2 / 'all_window_timestamps.json.gz', CL2 / 'window_time_checks.csv', CL2 / 'report.md',
              CMV / 'out' / 'counts.json', CMV / 'out' / 'recordings.csv', CMV / 'out' / 'windows.csv', CMV / 'out' / 'db_metadata.csv',
              CMV / 'out' / 'edges.csv', CMV / 'out' / 'tables.md', CMV / 'out' / 'files_read.csv',
              CMV / 'code' / 'meta_count.py',
              BASE / 'confirmation_assets_v1/projects/skillformer/Wayformer/utils.py',
              BASE / 'confirmation_assets_v1/projects/skillformer/Wayformer/wf_dataset.py',
              BASE / 'selector_selection_conditioned_v1/direct_wayformer/Wayformer/utils.py',
              BASE / 'selector_selection_conditioned_v1/direct_wayformer/Wayformer/wf_dataset.py',
              BASE / 'selector_selection_conditioned_v1/dev_acquisition.py',
              BASE / 'selector_selection_conditioned_v1/dev_vendor/cross_backbone/extract_wayformer.py',
              BASE / 'confirmation_assets_v1/projects/skillformer/diagnostics/extract.py',
              SRC / 'data.py']
    for p in others:
        R['inputs'][str(p)] = sha_file(p); guard(p)
    # ---- classification & groups from column_list_v2
    WC = json.loads(gzip.decompress(rd(CL2 / 'window_classification.json.gz', ['model', 'scene_id', 'recording', 'N', 'K', 'target'])).decode('utf-8'))
    G = load_groups()
    meta = {r['recording']: r for r in csv.DictReader(io.StringIO(rd(CL2 / 'extended_db_metadata.csv', ['recording', 'city']).decode('utf-8')))}
    check(len(meta) == 80, 'extended_db_metadata rows != 80')
    exp_city = {'SF': {'las_vegas': (20, 0), 'sg-one-north': (9, 11), 'us-ma-boston': (16, 4), 'us-pa-pittsburgh-hazelwood': (14, 6)},
                'WF': {'las_vegas': (20, 0), 'sg-one-north': (9, 11), 'us-ma-boston': (16, 4), 'us-pa-pittsburgh-hazelwood': (13, 7)}}
    exp_t = {'SF': 474, 'WF': 459}
    exp_c = {'SF': (9516, 5323, 4163, 30), 'WF': (9025, 4534, 4463, 28)}
    members = {}; summary = {}
    for m in MODELS:
        check(plan['K'][m] == KEXP[m], f'K {m}')
        plan_, W = load_all(m, want_matrix=False)
        check(len(W) == 994, f'{m} windows {len(W)}')
        recs = sorted({w['rec'] for w in W}); check(len(recs) == 80, f'{m} recordings {len(recs)}')
        check(all(w['K'] == KEXP[m] for w in W), f'{m} K per window')
        tw = [w for w in W if w['N'] > w['K']]; check(len(tw) == exp_t[m], f'{m} target windows {len(tw)}')
        wc = {x['scene_id']: x for x in WC[m]}
        check(all(wc[w['sid']]['N'] == w['N'] and wc[w['sid']]['target'] == (w['N'] > w['K']) and wc[w['sid']]['recording'] == w['rec'] for w in W),
              f'{m} window_classification differs')
        g = G[m]; check(g['n_groups'] == 80 and len(g['components']) == 80 and len(g['edges']) == 0, f'{m} groups/edges')
        check(set(g['rec2group']) == set(recs), f'{m} group recordings')
        trec = {w['rec'] for w in tw}
        has_t = {c['group_id']: bool(set(c['recordings']) & trec) for c in g['components']}
        check(all(has_t[c['group_id']] == c['has_target'] for c in g['components']), f'{m} has_target flags')
        check(sum(has_t.values()) == {'SF': 59, 'WF': 58}[m] and sum(not v for v in has_t.values()) == {'SF': 21, 'WF': 22}[m], f'{m} groups with/without targets')
        for c in CITIES:
            n1 = sum(has_t[x] and g['city'][x] == c for x in has_t); n0 = sum((not has_t[x]) and g['city'][x] == c for x in has_t)
            check((n1, n0) == exp_city[m][c], f'{m} {c} groups {n1}/{n0} vs {exp_city[m][c]}')
        for c in g['components']:
            check(all(meta[r]['city'] == c['city'] for r in c['recordings']), f'{m} city mismatch group {c["group_id"]}')
        # legal outside candidates & donors
        cand = Counter(); donors = {part: {c: {t: 0 for t in TYPES} for c in CITIES} for part in ['target', 'non_target']}
        per_window = {}
        mem_sets = Counter()
        for w in W:
            P = w['pool']; L20 = legal20(P); ty = agent_type(P); city = meta[w['rec']]['city']
            mem_sets[(w['N'] > w['K'], tuple(sorted(w['members'])))] += 1
            n_c = 0; byt = Counter()
            if w['N'] > w['K']:
                for i in range(w['K'], w['N']):
                    if L20[i]:
                        cand[ty[i]] += 1; n_c += 1; byt[ty[i]] += 1
            per_window[w['sid']] = (n_c, byt)
            part = 'target' if w['N'] > w['K'] else 'non_target'
            for i in range(w['N']):
                if L20[i]:
                    donors[part][city][ty[i]] += 1
        tot = sum(cand.values())
        check((tot, cand['vehicle'], cand['pedestrian'], cand['bicycle']) == exp_c[m], f'{m} legal candidates {tot} {dict(cand)} vs {exp_c[m]}')
        exp_d = G[m]['donors']['instances']
        for part in ['target', 'non_target']:
            for c in CITIES:
                for t in TYPES:
                    check(donors[part][c][t] == exp_d[part][c][t], f'{m} donor instances {part} {c} {t}: {donors[part][c][t]} vs {exp_d[part][c][t]}')
        # group table
        rows = []
        for c in sorted(g['components'], key=lambda x: (x['city'], x['group_id'])):
            gw = [w for w in tw if w['rec'] in c['recordings']]
            rows.append(dict(group_id=c['group_id'], recordings='|'.join(sorted(c['recordings'])), city=c['city'], has_target=int(has_t[c['group_id']]),
                             target_windows=len(gw), legal_candidates=sum(per_window[w['sid']][0] for w in gw)))
        write_csv(TAB / f'groups_{m}.csv', rows, ['group_id', 'recordings', 'city', 'has_target', 'target_windows', 'legal_candidates'])
        members[m] = [dict(target=k[0], members=list(k[1]), windows=v) for k, v in sorted(mem_sets.items())]
        shapes = defaultdict(set)
        for w in W:
            for n_, s_ in w['members'].items():
                shapes[n_].add((len(s_['shape']), s_['dtype']))
        summary[m] = dict(windows=len(W), recordings=len(recs), target_windows=len(tw), K=KEXP[m], groups=80, edges=0,
                          legal_candidates=dict(total=tot, **{t: cand[t] for t in TYPES}), donor_instances=donors,
                          member_sets=members[m], member_rank_dtype={k: sorted(map(list, v)) for k, v in shapes.items()},
                          dist2_source=dict(Counter(str(w['dist2_src']) for w in W)),
                          history_times_present=dict(target=sum(w['ht'] is not None for w in tw), non_target=sum(w['ht'] is not None for w in W if w['N'] <= w['K'])))
        log(m, 'step0 counts OK', json.dumps(summary[m]['legal_candidates']))
    # ---- window-level manifest
    rows = [dict(path=p, sha256=v['sha256'], fields='|'.join(v['fields'])) for p, v in sorted(READ.items())]
    write_csv(OUT / 'input_manifest.csv.gz', rows, ['path', 'sha256', 'fields'], gz=True)
    R['summary'] = summary; R['status'] = 'passed'; R['manifest_files'] = len(rows)
    write_json(WORK / 'step0.json', R); dump_read('step0')
    print('STEP0_PASSED', len(rows))

if __name__ == '__main__':
    try:
        main()
    except Stop as e:
        write_json(WORK / 'step0_STOPPED.json', dict(stopped=str(e))); dump_read('step0_stopped'); print('STOPPED', e); sys.exit(2)
