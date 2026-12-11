"""Step 5 (E): donor pool = all non-ego, 20-frame-valid, legal one-hot agents of all 994 windows (plan.queue whitelist)."""
import sys
sys.path.insert(0, '/root/autodl-tmp/matching_precount_v1/code')
from common import *

def main():
    disk_guard()
    G = load_groups()
    meta = {r['recording']: r['city'] for r in csv.DictReader(io.StringIO(rd(CL2 / 'extended_db_metadata.csv', ['recording', 'city']).decode('utf-8')))}
    AT = np.load(WORK / 'anchor_times.npz'); A = {str(s): a for s, a in zip(AT['sids'], AT['a'])}
    exp = json.loads((WORK / 'step0.json').read_text())['summary']
    RES = dict(models={})
    for m in MODELS:
        plan, W = load_all(m, want_matrix=False)
        D = {k: [] for k in ['rec', 'wid', 'group', 'city', 'type', 'pos', 'token', 'key', 'g', 'a', 'col4', 'rows', 'target_window', 'in_topK']}
        for w in W:
            P = w['pool']; L20 = legal20(P); ty = agent_type(P)
            idx = np.flatnonzero(L20)
            if not len(idx):
                continue
            check(np.isfinite(P[idx]).all(), f'non-finite donor rows {m} {w["sid"]}')
            key = native_key(P[idx])
            for j, i in enumerate(idx):
                c4 = P[i, :, 4]; check(np.all(c4 == c4[0]), f'column 4 not constant {m} {w["sid"]} {i}')
                D['rec'].append(w['rec']); D['wid'].append(w['sid']); D['group'].append(G[m]['rec2group'][w['rec']]); D['city'].append(meta[w['rec']])
                D['type'].append(ty[i]); D['pos'].append(int(i)); D['token'].append(w['tokens'][i]); D['key'].append(key[j])
                D['g'].append(P[i, :, 8]); D['a'].append(A[w['sid']]); D['col4'].append(c4[0]); D['rows'].append(P[i, :, :4])
                D['target_window'].append(int(w['N'] > w['K'])); D['in_topK'].append(int(i < w['K']))
        arr = dict(rec=np.array(D['rec']), wid=np.array(D['wid']), group=np.array(D['group']), city=np.array(D['city']), type=np.array(D['type']),
                   pos=np.array(D['pos'], np.int64), token=np.array(D['token']), key=np.array(D['key'], np.float32), g=np.stack(D['g']).astype(np.float32),
                   a=np.stack(D['a']).astype(np.float32), col4=np.array(D['col4'], np.float32), rows=np.stack(D['rows']).astype(np.float32),
                   target_window=np.array(D['target_window'], np.int8), in_topK=np.array(D['in_topK'], np.int8))
        R4 = np.concatenate([arr['rows'], np.zeros(arr['rows'].shape[:2] + (5,), np.float32)], -1)
        f = features(R4, arr['key']); C = comps(f)
        arr['comps'] = C; arr['raw'] = np.stack([f['sqrt_key'], f['r'], f['beta'], f['vbar'], f['h'], f['dh']], 1)
        check(np.isfinite(C).all(), f'{m} non-finite donor features')
        np.savez_compressed(WORK / f'donors_{m}.npz', **arr)
        # count check vs step 0 (= column_list_v2 report F tables)
        cnt = {part: {c: {t: 0 for t in TYPES} for c in CITIES} for part in ['target', 'non_target']}
        for tw, c, t in zip(arr['target_window'], arr['city'], arr['type']):
            cnt['target' if tw else 'non_target'][c][t] += 1
        check(cnt == exp[m]['donor_instances'], f'{m} donor instances differ from step 0 / column_list_v2')
        rows = []
        for i in range(len(arr['rec'])):
            r = dict(model=m, recording=arr['rec'][i], group_id=arr['group'][i], city=arr['city'][i], type=arr['type'][i], window_id=arr['wid'][i],
                     pool_pos=int(arr['pos'][i]), token=arr['token'][i], target_window=int(arr['target_window'][i]), in_topK=int(arr['in_topK'][i]),
                     key=repr(float(arr['key'][i])), col4=repr(float(arr['col4'][i])),
                     **{COMP[k]: repr(float(C[i, k])) for k in range(9)}, beta=repr(float(arr['raw'][i, 2])), h=repr(float(arr['raw'][i, 4])), dh=repr(float(arr['raw'][i, 5])),
                     g='|'.join(repr(float(x)) for x in arr['g'][i]), a='|'.join(repr(float(x)) for x in arr['a'][i]),
                     x='|'.join(repr(float(x)) for x in arr['rows'][i, :, 0]), y='|'.join(repr(float(x)) for x in arr['rows'][i, :, 1]),
                     theta='|'.join(repr(float(x)) for x in arr['rows'][i, :, 2]))
            rows.append(r)
        write_csv(WORK / f'donor_pool_{m}.csv.gz', rows, list(rows[0].keys()), gz=True)
        RES['models'][m] = dict(instances=int(len(arr['rec'])), by_part_city_type=cnt, count_check='equal to column_list_v2 report F tables (N>K and N<=K)')
        log(m, 'donor instances', len(arr['rec']))
    RES['status'] = 'passed'
    write_json(WORK / 'stepE.json', RES); dump_read('stepE')
    print('STEP_E passed')

if __name__ == '__main__':
    try:
        main()
    except Stop as e:
        write_json(WORK / 'stepE_STOPPED.json', dict(stopped=str(e))); print('STOPPED', e); sys.exit(2)
