"""Verification of F (added after the F run, see report): (1) cache + per-setting filters equal an independent per-pair
evaluation for sampled target candidates in ladder settings; (2) re-running the assignment from the saved cache reproduces
every ladder row. Reads inputs read-only; writes only work/stepF_verify.json. Does not modify the saved cache or ladder."""
import sys
sys.path.insert(0, '/root/autodl-tmp/matching_precount_v1/code')
from common import *
from sF_precount import read_cands, splits_for, candidate_lists, assign, metrics, direct_check, SPLITS, LS, US

def rebuild(m):
    plan, W = load_all(m)
    Wi = {w['sid']: w for w in W}
    C = read_cands(m)
    Dn = dict(np.load(WORK / f'donors_{m}.npz'))
    d_hash = np.array([sha_text(f'{Dn["wid"][j]}|{Dn["token"][j]}') for j in range(len(Dn['rec']))])
    ci = dict(wid=np.array([r['window_id'] for r in C]), pos=np.array([int(r['pool_pos']) for r in C]), rec=np.array([r['recording'] for r in C]),
              group=np.array([r['group_id'] for r in C]), city=np.array([r['city'] for r in C]), type=np.array([r['type'] for r in C]),
              token=np.array([r['token'] for r in C]), natural=np.array([int(r['natural']) for r in C]))
    rows = np.stack([Wi[w]['pool'][p] for w, p in zip(ci['wid'], ci['pos'])])
    key = native_key(rows); f = features(rows, key)
    AT = np.load(WORK / 'anchor_times.npz'); A = {str(s): a for s, a in zip(AT['sids'], AT['a'])}
    ci.update(rows=rows, key=key, raw=np.stack([f['sqrt_key'], f['r'], f['beta'], f['vbar'], f['h'], f['dh']], 1), comps=comps(f),
              g=rows[:, :, 8], a=np.stack([A[w] for w in ci['wid']]), keyK=np.array([np.float32(float(r['key_K'])) for r in C], np.float32),
              rank=ci['pos'] + 1, hash=np.array([sha_text(f'{w}|{p + 1}') for w, p in zip(ci['wid'], ci['pos'])]))
    P = dict(np.load(WORK / f'pairs_cache_{m}.npz'))
    return W, Wi, ci, Dn, d_hash, P

def main():
    SC = json.loads((TAB / 'scales_thresholds.json').read_text())
    V = dict(models={})
    for m in MODELS:
        sig = {t: np.array([SC['models'][m][t]['sigma'][k]['sigma'] if SC['models'][m][t]['sigma'][k]['available'] else np.nan for k in COMP], float) for t in TYPES}
        sig_ok = {t: np.isfinite(sig[t]) for t in TYPES}; thr = {t: SC['models'][m][t]['thresholds'] for t in TYPES}
        W, Wi, ci, Dn, d_hash, P = rebuild(m)
        lists = candidate_lists(ci, Dn, d_hash, P)
        with open(TAB / f'groups_{m}.csv', encoding='utf-8') as f:
            grows = list(csv.DictReader(f))
        g2recs = {r['group_id']: r['recordings'].split('|') for r in grows}; SP = splits_for(grows)
        with open(TAB / f'ladder_{m}.csv', encoding='utf-8') as f:
            lad = {(int(r['l_m']), r['s'], int(r['u'])): r for r in csv.DictReader(f)}
        tw_all = {w['sid']: w for w in W if w['N'] > w['K']}
        rep_bad = []
        for l in LS:
            for slab, s in SPLITS:
                sp = SP[slab]; lib = set(r for g in sp['D_target'] | sp['D_none'] for r in g2recs[g])
                Trecs = set(r for g in sp['T'] for r in g2recs[g])
                legal_T = np.isin(ci['group'], np.array(sorted(sp['T']))); tw_T = [sid for sid in tw_all if Wi[sid]['rec'] in Trecs]
                for u in US:
                    match, ub, tc, order = assign(ci, Dn, P, lists, sp['T'], lib, l, u)
                    r = metrics(ci, Dn, P, sig_ok, sig, match, sp['T'], legal_T, tw_T)
                    x = lad[(l, slab, u)]
                    if not (int(x['matched']) == r['matched'] and int(x['qualified_windows']) == r['qualified_windows'] and int(x['Gc']) == r['Gc']
                            and int(x['all_ok']) == int(r['all_ok']) and int(x['balance_ok']) == int(r['balance_ok'])):
                        rep_bad.append([l, slab, u])
        checks = {}
        for (l, slab) in [(2, '2/3'), (4, '1/2')]:
            sp = SP[slab]
            lib_main = set(r for g in sp['D_target'] | sp['D_none'] for r in g2recs[g])
            lib_swap = set(r for g in sp['T'] | sp['D_none'] for r in g2recs[g])
            checks[f'{l}|{slab}|main'] = direct_check(m, ci, Dn, d_hash, Wi, sig, thr, P, lists, sp['T'], lib_main, l, sample=200, seed=1)
            checks[f'{l}|{slab}|swap'] = direct_check(m, ci, Dn, d_hash, Wi, sig, thr, P, lists, sp['D_target'], lib_swap, l, sample=200, seed=2)
            log(m, l, slab, json.dumps(checks[f'{l}|{slab}|main']), json.dumps(checks[f'{l}|{slab}|swap']))
        V['models'][m] = dict(ladder_rows_not_reproduced=rep_bad, direct_checks=checks)
        log(m, 'ladder rows not reproduced', len(rep_bad))
    V['status'] = 'passed' if all(not V['models'][m]['ladder_rows_not_reproduced'] and all(c['mismatching_candidates'] == 0 for c in V['models'][m]['direct_checks'].values()) for m in MODELS) else 'FAILED'
    write_json(WORK / 'stepF_verify.json', V); dump_read('stepF_verify')
    print('STEP_F_VERIFY', V['status'])

if __name__ == '__main__':
    main()
