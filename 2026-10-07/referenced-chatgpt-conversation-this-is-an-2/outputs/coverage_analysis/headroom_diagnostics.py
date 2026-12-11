"""Additional descriptive headroom/decision comparisons; no fitting or gating policy."""
import argparse
import csv
import json
from pathlib import Path
import numpy as np
from analyze_coverage import table, dump, bootstrap


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--report',type=Path,required=True)
    p.add_argument('--draws',type=int,default=5000)
    args=p.parse_args()
    folder=args.report
    with (folder/'scene_metrics.csv').open(encoding='utf-8-sig',newline='') as f:
        metrics=list(csv.DictReader(f))
    with (folder/'paired_rows.csv').open(encoding='utf-8-sig',newline='') as f:
        rows=list(csv.DictReader(f))
    byscene={r['scene']:r for r in metrics}
    lookup={(int(r['seed']),r['scene'],r['variant']):r for r in rows}
    keys=sorted({(int(r['seed']),r['scene']) for r in rows})
    pairs=[]
    for seed,sid in keys:
        b,c=lookup[seed,sid,'BASE'],lookup[seed,sid,'COVERAGE']
        meta=byscene[sid]
        m=int(meta['incoming_count'])
        pair=dict(seed=seed,fold=int(b['fold']),scene=sid,group=meta.get('group'),
                  location=meta.get('location'),scenario_type=meta.get('scenario_type'),
                  BASE_U=float(b['U']),COVERAGE_U=float(c['U']),delta_U=float(c['U'])-float(b['U']),
                  J0=float(meta['baseline_ADE_J0']),oracle_G1=float(meta['oracle_G1']),
                  action_space_size=int(meta['action_space_size']))
        swapped={}
        for arm,row in [('BASE',b),('COVERAGE',c)]:
            flag=row['swapped'].lower()=='true'
            swapped[arm]=flag
            pair[arm+'_swapped']=flag
            ix=int(row['action_index']) if flag else None
            pair[arm+'_action_index']=ix
            pair[arm+'_outgoing_slot']=ix//m if flag else None
            pair[arm+'_incoming_pool_slot']=18+ix%m if flag else None
            pair[arm+'_score_max']=float(row['score_max'])
        if not swapped['BASE'] and not swapped['COVERAGE']:
            transition='both_noop'
        elif swapped['BASE'] and not swapped['COVERAGE']:
            transition='swap_to_noop'
        elif not swapped['BASE'] and swapped['COVERAGE']:
            transition='noop_to_swap'
        else:
            transition='same_swap' if pair['BASE_action_index']==pair['COVERAGE_action_index'] else 'different_swap'
        pair['decision_transition']=transition
        pairs.append(pair)
    table(folder/'scene_seed_pairs.csv',pairs)
    transition_rows=[]
    for population in ['all','other_folds']+[f'fold_{f}' for f in range(5)]:
        subset=[r for r in pairs if population=='all' or (population=='other_folds' and r['fold']!=2) or population==f"fold_{r['fold']}"]
        for transition in sorted({r['decision_transition'] for r in pairs}):
            part=[r for r in subset if r['decision_transition']==transition]
            if part:
                transition_rows.append(dict(population=population,transition=transition,n_scene_seed=len(part),
                    mean_delta_U=float(np.mean([r['delta_U'] for r in part])),
                    contribution_to_population_mean=float(sum(r['delta_U'] for r in part)/len(subset)),
                    BASE_harmful_count=sum(r['BASE_U'] < -1e-5 for r in part),
                    COVERAGE_harmful_count=sum(r['COVERAGE_U'] < -1e-5 for r in part)))
    table(folder/'decision_transitions.csv',transition_rows)
    # Oracle quartiles are descriptive, contain target information and are not online gates.
    headroom_rows=[]
    for label,population in [('all',metrics),('fold2',[r for r in metrics if int(r['fold'])==2]),
                             ('other_folds',[r for r in metrics if int(r['fold'])!=2])]:
        g=np.array([float(r['oracle_G1']) for r in population])
        d=np.array([float(r['delta_mean']) for r in population])
        boundaries=np.quantile(g,[.25,.5,.75])
        bins=np.searchsorted(boundaries,g,side='right')
        for quartile in range(4):
            ix=np.flatnonzero(bins==quartile)
            if not len(ix):
                continue
            ci=bootstrap(d[ix],args.draws,20261020)['mean']['ci95'] if len(ix)>1 else [None,None]
            headroom_rows.append(dict(population=label,oracle_quartile=quartile+1,n_scenes=len(ix),
                min_G1=float(g[ix].min()),max_G1=float(g[ix].max()),mean_G1=float(g[ix].mean()),
                mean_delta=float(d[ix].mean()),median_delta=float(np.median(d[ix])),
                scene_win_rate=float((d[ix]>0).mean()),ci_low=ci[0],ci_high=ci[1],
                note='Post-hoc descriptive bin; oracle G1 is unavailable online'))
    table(folder/'headroom_quartiles.csv',headroom_rows)
    focus=sorted([r for r in metrics if int(r['fold'])==2],key=lambda r:-float(r['delta_mean']))
    overall=sorted(metrics,key=lambda r:-float(r['delta_mean']))
    focus_oracle=sorted(focus,key=lambda r:-float(r['oracle_G1']))
    total=float(sum(float(r['delta_mean']) for r in focus))
    gross=float(sum(max(0,float(r['delta_mean'])) for r in focus))
    focus_ranks={r['scene']:i+1 for i,r in enumerate(focus)}
    audit=dict(n_scene_seed_pairs=len(pairs),focus_net_sum=total,focus_gross_positive_sum=gross,
       focus_top1_net_share=float(focus[0]['delta_mean'])/total if total else None,
       focus_top3_net_share=sum(float(r['delta_mean']) for r in focus[:3])/total if total else None,
       focus_top3_positive_share=sum(max(0,float(r['delta_mean'])) for r in focus[:3])/gross if gross else None,
       focus_top3_oracle_overlap_top3_delta=len({r['scene'] for r in focus[:3]}&{r['scene'] for r in focus_oracle[:3]}),
       focus_top_oracle_scenes=[dict(scene=r['scene'],G1=float(r['oracle_G1']),delta_mean=float(r['delta_mean']),
                                   focus_delta_rank=focus_ranks[r['scene']],positive_seeds=int(r['positive_seeds'])) for r in focus_oracle[:3]],
       top_positive=[dict(scene=r['scene'],fold=int(r['fold']),delta_mean=float(r['delta_mean']),
                          delta_std=float(r['delta_std']),positive_seeds=int(r['positive_seeds']),
                          negative_seeds=int(r['negative_seeds']),G1=float(r['oracle_G1'])) for r in overall[:5]],
       top_negative=[dict(scene=r['scene'],fold=int(r['fold']),delta_mean=float(r['delta_mean']),
                          delta_std=float(r['delta_std']),positive_seeds=int(r['positive_seeds']),
                          negative_seeds=int(r['negative_seeds']),G1=float(r['oracle_G1'])) for r in reversed(overall[-5:])],
       stable_positive_5_of_5=sum(int(r['positive_seeds'])==5 for r in metrics),
       stable_negative_5_of_5=sum(int(r['negative_seeds'])==5 for r in metrics),
       note='Oracle bins and observed scene rankings are exploratory, not an evaluated gated selector')
    dump(folder/'headroom_summary.json',audit)
    print(json.dumps(audit,indent=2))


if __name__=='__main__':
    main()
