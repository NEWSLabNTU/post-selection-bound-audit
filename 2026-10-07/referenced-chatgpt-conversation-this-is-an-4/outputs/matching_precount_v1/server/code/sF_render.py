"""After F stopped (no setting passed): render the full ladder values (balance components, per-city splits) and
descriptive counts from the F caches. No G tables are generated. Ends with tables_sha256.txt."""
import sys
sys.path.insert(0, '/root/autodl-tmp/matching_precount_v1/code')
from common import *
from collections import defaultdict

def main():
    st = json.loads((WORK / 'stepF.json').read_text())
    check(all(st['selected'][m] is None for m in MODELS), 'render script is only for the no-setting-passed stop')
    DIAG = {}
    for m in MODELS:
        F = json.loads((WORK / f'stepF_{m}.json').read_text())
        # ---- balance components of every setting
        rows = []
        for key, r in F['ladder_details'].items():
            l, s, u = key.split('|')
            def add(crit, stratum, vals, n_note=''):
                rows.append(dict(model=m, l_m=l, s=s, u=u, criterion=crit, stratum=stratum,
                                 **{c: ('' if vals is None or vals[k] is None or not np.isfinite(vals[k]) else repr(float(vals[k]))) for k, c in enumerate(COMP)},
                                 max_abs=('' if vals is None else repr(float(np.nanmax(np.abs(np.array(vals, float)))))),
                                 exceeds_0p1=('' if vals is None else int(np.nanmax(np.abs(np.array(vals, float))) > 0.1))))
            add('a_all_pairs_equal', 'all', r['balance_a']); add('b_primary_weighted', 'all', r['balance_b'])
            for k_, v_ in sorted(r['balance_c'].items()):
                add('c_stratum_ge30', k_, v_)
        write_csv(TAB / f'ladder_balance_{m}.csv', rows, list(rows[0].keys()))
        # ---- per-city split counts
        srows = []
        for s, sp in F['splits'].items():
            for c, v in sp['per_city'].items():
                srows.append(dict(model=m, s=s, city=c, groups_with_target=v['n'], T=v['n_T'], D_with_target=v['n_D_target'], D_without_target=v['n_D_none']))
            srows.append(dict(model=m, s=s, city='ALL', groups_with_target=sum(v['n'] for v in sp['per_city'].values()), T=len(sp['T']),
                              D_with_target=len(sp['D_target']), D_without_target=len(sp['D_none'])))
        write_csv(TAB / f'ladder_splits_{m}.csv', srows, list(srows[0].keys()))
        # ---- descriptive counts from the caches
        with gzip.open(WORK / f'cands_{m}.csv.gz', 'rt', encoding='utf-8') as f:
            C = list(csv.DictReader(f))
        cg = np.array([r['group_id'] for r in C]); nat = np.array([int(r['natural']) for r in C]); cty = np.array([r['type'] for r in C])
        Dn = np.load(WORK / f'donors_{m}.npz'); drec = Dn['rec']
        P = dict(np.load(WORK / f'pairs_cache_{m}.npz'))
        with open(TAB / f'groups_{m}.csv', encoding='utf-8') as f:
            g2recs = {r['group_id']: r['recordings'].split('|') for r in csv.DictReader(f)}
        fail = dict(pairs_within_calipers_except_E=int(len(P['cand'])),
                    grid_fail=int((~P['grid_ok']).sum()), anchor_fail=int((~P['anchor_ok']).sum()), rank_fail=int((~P['rank_ok']).sum()),
                    lane_D_fail=int((~P['laneD_ok']).sum()), lane_Phi_fail=int((~P['laneP_ok']).sum()), overlap_fail=int((~P['ovl_ok']).sum()),
                    fixed_eligible=int(P['fixed_ok'].sum()),
                    E_le_2=int((P['fixed_ok'] & (P['E'] <= 2)).sum()), E_le_3=int((P['fixed_ok'] & (P['E'] <= 3)).sum()), E_le_4=int((P['fixed_ok'] & (P['E'] <= 4)).sum()),
                    note='all target windows, all donors of other recordings (before any split); counts overlap')
        reach = []
        for s, sp in F['splits'].items():
            T = set(sp['T']); lib = np.isin(drec, np.array(sorted(r for g in set(sp['D_target']) | set(sp['D_none']) for r in g2recs[g])))
            inT = np.isin(cg, np.array(sorted(T))); n_legal = int(inT.sum()); n_nat = int((inT & (nat == 1)).sum())
            inlib = lib[P['donor']]; pc = P['cand']
            caliper_any = set(pc[inlib & inT[pc]].tolist())
            for l in [2, 3, 4]:
                ok = P['fixed_ok'] & inlib & (P['E'] <= l) & inT[pc]
                reachable = set(pc[ok].tolist())
                byt = {t: int(sum(1 for i in reachable if cty[i] == t)) for t in TYPES}
                reach.append(dict(model=m, s=s, l_m=l, T_legal=n_legal, T_natural=n_nat,
                                  T_natural_with_caliper_pair_in_library=len(caliper_any),
                                  T_natural_with_fixed_eligible_donor_E_le_l=len(reachable),
                                  upper_bound_coverage=round(len(reachable) / n_legal, 6) if n_legal else None,
                                  matched_u3=F['ladder_details'][f'{l}|{s}|3']['matched'],
                                  reachable_vehicle=byt['vehicle'], reachable_pedestrian=byt['pedestrian'], reachable_bicycle=byt['bicycle'],
                                  T_legal_vehicle=int((inT & (cty == 'vehicle')).sum()), T_legal_pedestrian=int((inT & (cty == 'pedestrian')).sum()),
                                  T_legal_bicycle=int((inT & (cty == 'bicycle')).sum())))
        write_csv(TAB / f'ladder_reach_{m}.csv', reach, list(reach[0].keys()))
        DIAG[m] = dict(pair_exclusions=fail)
        log(m, json.dumps(fail))
    write_json(WORK / 'stepF_render.json', DIAG)
    # ---- tables_sha256.txt
    files = sorted(p for p in TAB.iterdir() if p.is_file() and p.name != 'tables_sha256.txt')
    files += [OUT / 'input_manifest.csv.gz']
    with (TAB / 'tables_sha256.txt').open('w', encoding='utf-8', newline='\n') as f:
        for p in files:
            f.write(f'{sha_file(p)}  {p.relative_to(OUT).as_posix()}\n')
    print('RENDER_DONE', len(files))

if __name__ == '__main__':
    try:
        main()
    except Stop as e:
        print('STOPPED', e); sys.exit(2)
