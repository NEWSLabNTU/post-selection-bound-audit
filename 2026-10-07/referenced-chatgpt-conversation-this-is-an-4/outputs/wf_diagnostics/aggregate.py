"""Descriptive mode groups and OOF score x native margin; no decision modification."""
import argparse
from collections import defaultdict
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,'/root/autodl-tmp/cross_backbone_validation_v2')
from cross_backbone.common import read,write,write_csv,load_npz,sha
from cross_backbone.panel import panel
from cross_backbone.common import config

EPS=1e-5
MARGIN_EDGES=[.05,.1,.25,.5]

def grouped(rows):
    if not rows:return dict(observations=0,unique_scenes=0)
    d=np.array([r['D'] for r in rows]);s=np.array([r['mode_switched'] for r in rows],bool)
    byscene=defaultdict(list)
    for r in rows:byscene[r['scene_id']].append(r)
    return dict(observations=len(rows),unique_scenes=len(byscene),mean_D=float(d.mean()),median_D=float(np.median(d)),
        p05_D=float(np.quantile(d,.05)),min_D=float(d.min()),beneficial_rate=float((d>EPS).mean()),
        harmful_rate=float((d<-EPS).mean()),large_negative_rate=float((d<-.1).mean()),mode_switch_rate=float(s.mean()),
        mean_top1_ADE=float(np.mean([r['top1_ADE'] for r in rows])),
        mean_minADE_all=float(np.mean([r['minADE_all'] for r in rows])),
        mean_D_minADE_all=float(np.mean([r['D_minADE_all'] for r in rows])),
        mean_rerank_component=float(np.mean([r['D_rerank_component'] for r in rows])),
        scene_equal_mean_D=float(np.mean([np.mean([x['D'] for x in rr]) for rr in byscene.values()])),
        scene_equal_large_negative_rate=float(np.mean([np.mean([x['D']<-.1 for x in rr]) for rr in byscene.values()])))

def main():
    a=argparse.ArgumentParser();a.add_argument('--out',required=True);args=a.parse_args();root=Path(args.out)
    c=config('/root/autodl-tmp/cross_backbone_validation_v2/config.server.json');p=panel(c)
    assert read(root/'mode_progress.json')['status']=='complete'
    all_rows=[];base_rows=[];per_scene=[];lookup={}
    mode_keys=['top_mode','top1_ADE','minADE_all','minADE_top6','top1_top2_logit_margin','top1_probability','delta_margin','mode_switched','D_minADE_all','D_minADE_top6','fixed_baseline_query_ADE','D_fixed_baseline_query','D_rerank_component']
    for sid in p['scene_order']:
        path=root/'modes'/(sid+'.npz');assert sha(path)==read(path.with_suffix('.json'))['sha256'];v=load_npz(path);lookup[sid]=v
        baseline=dict(scene_id=sid,top_mode=int(v['baseline_top_mode']),top1_ADE=float(v['baseline_top1_ADE']),
            minADE_all=float(v['baseline_minADE_all']),minADE_top6=float(v['baseline_minADE_top6']),
            top1_top2_logit_margin=float(v['baseline_top1_top2_logit_margin']),top1_probability=float(v['baseline_top1_probability']),
            query_modes=len(v['baseline_logits']),swaps=len(v['D']))
        base_rows.append(baseline);scene_rows=[]
        for ix,d in enumerate(v['D']):
            r=dict(scene_id=sid,action_index=ix,out_rank=int(v['out_rank'][ix]),in_rank=int(v['in_rank'][ix]),
                out_token=str(v['out_tokens'][v['out_rank'][ix]]),in_token=str(v['in_tokens'][v['in_rank'][ix]-19]),D=float(d),
                baseline_top_mode=baseline['top_mode'],baseline_top1_ADE=baseline['top1_ADE'],
                baseline_minADE_all=baseline['minADE_all'],baseline_margin=baseline['top1_top2_logit_margin'],
                baseline_top1_probability=baseline['top1_probability'])
            for key in mode_keys:r[key]=v[key][ix].item()
            scene_rows.append(r);all_rows.append(r)
        if scene_rows:
            sr=grouped(scene_rows);sr.update(G1_top1=max(0.,float(v['D'].max())),
                G1_minADE_all=max(0.,float(v['D_minADE_all'].max())),G1_minADE_top6=max(0.,float(v['D_minADE_top6'].max())))
        else:sr=dict(observations=0,unique_scenes=1,G1_top1=0.,G1_minADE_all=0.,G1_minADE_top6=0.)
        per_scene.append(dict(scene_id=sid,baseline_margin=baseline['top1_top2_logit_margin'],**sr))
    assert len(all_rows)==33497 and len(base_rows)==100
    groups=[]
    for label,predicate in [
        ('all',lambda r:True),('mode_switch',lambda r:r['mode_switched']),('no_switch',lambda r:not r['mode_switched']),
        ('harmful',lambda r:r['D']<-EPS),('large_negative_D_lt_minus0.1',lambda r:r['D']<-.1),
        ('beneficial',lambda r:r['D']>EPS),('baseline_margin_le_0.1',lambda r:r['baseline_margin']<=.1),
        ('baseline_margin_gt_0.1',lambda r:r['baseline_margin']>.1),
        ('large_negative_minADE_not_worse_0.02',lambda r:r['D']<-.1 and r['D_minADE_all']>=-.02),
        ('large_negative_minADE_le_0.5',lambda r:r['D']<-.1 and r['minADE_all']<=.5)]:
        groups.append(dict(group=label,**grouped([r for r in all_rows if predicate(r)])))
    selected=[];joint=defaultdict(list);deciles=defaultdict(list);margin_groups=defaultdict(list)
    decile_pools=defaultdict(list)
    for seed in c['training']['seeds']:
        for fold in range(5):
            cuts=np.array(read(root/'bins/WF'/str(seed)/(str(fold)+'.json'))['cuts'])
            decisions=read(Path(c['run_root'])/'training/WF'/str(seed)/str(fold)/'decisions.json')['rows']
            for action in decisions:
                sid=action['scene_id'];v=lookup[sid];s=load_npz(root/'scores/WF'/str(seed)/str(fold)/'test'/(sid+'.npz'))['scores']
                b=np.searchsorted(cuts,s,side='right');margin=float(v['baseline_top1_top2_logit_margin']);mb=int(np.searchsorted(MARGIN_EDGES,margin,side='left'))
                sr=[r for r in all_rows if r['scene_id']==sid]
                for j,r in enumerate(sr):
                    rr=dict(r,seed=seed,fold=fold,score=float(s[j]),score_bin=int(b[j]),margin_bin=mb)
                    joint[(int(b[j]),mb)].append(rr);deciles[int(b[j])].append(rr);margin_groups[mb].append(rr)
                ix=action['action_index']
                if ix is None:
                    rr=dict(scene_id=sid,seed=seed,fold=fold,action_index=None,score=action['max_score'],D=0.,
                        mode_switched=False,top1_ADE=float(v['baseline_top1_ADE']),minADE_all=float(v['baseline_minADE_all']),
                        minADE_top6=float(v['baseline_minADE_top6']),baseline_margin=margin,margin_bin=mb,
                        top_mode=int(v['baseline_top_mode']),baseline_top_mode=int(v['baseline_top_mode']),
                        baseline_top1_ADE=float(v['baseline_top1_ADE']),baseline_minADE_all=float(v['baseline_minADE_all']),
                        top1_top2_logit_margin=margin,top1_probability=float(v['baseline_top1_probability']),delta_margin=0.,
                        D_minADE_all=0.,D_minADE_top6=0.,D_rerank_component=0.,D_fixed_baseline_query=0.,
                        fixed_baseline_query_ADE=float(v['baseline_top1_ADE']),no_op=True,score_bin=None)
                else:rr=dict(sr[ix],seed=seed,fold=fold,score=float(s[ix]),score_bin=int(b[ix]),margin_bin=mb,no_op=False)
                selected.append(rr)
    assert len(selected)==300
    joint_rows=[dict(score_bin=sb,margin_bin=mb,**grouped(joint[(sb,mb)])) for sb in range(10) for mb in range(5)]
    selected_groups=[]
    predicates=[('all_selected',lambda r:True),('executed_swaps',lambda r:not r['no_op']),
        ('selected_mode_switch',lambda r:not r['no_op'] and r['mode_switched']),
        ('selected_no_switch',lambda r:not r['no_op'] and not r['mode_switched']),
        ('selected_harmful',lambda r:r['D']<-EPS),('selected_large_negative',lambda r:r['D']<-.1),
        ('selected_low_margin',lambda r:r['baseline_margin']<=.1),('selected_high_margin',lambda r:r['baseline_margin']>.1),
        ('score_ge_1_low_margin',lambda r:r['score'] is not None and r['score']>=1 and r['baseline_margin']<=.1),
        ('score_ge_1_high_margin',lambda r:r['score'] is not None and r['score']>=1 and r['baseline_margin']>.1)]
    for label,pr in predicates:selected_groups.append(dict(group=label,**grouped([r for r in selected if pr(r)])))
    write_csv(root/'mode_baselines.csv',base_rows);write_csv(root/'mode_all_swaps.csv',all_rows)
    write_csv(root/'mode_per_scene.csv',per_scene);write_csv(root/'mode_groups.csv',groups)
    write_csv(root/'mode_selected300.csv',selected);write_csv(root/'mode_selected_groups.csv',selected_groups)
    write_csv(root/'joint_OOF_score_decile_margin.csv',joint_rows)
    selected_joint=defaultdict(list)
    for r in selected:
        if not r['no_op']:selected_joint[(r['score_bin'],r['margin_bin'])].append(r)
    write_csv(root/'joint_selected_score_decile_margin.csv',[dict(score_bin=sb,margin_bin=mb,**grouped(selected_joint[(sb,mb)])) for sb in range(10) for mb in range(5)])
    write_csv(root/'OOF_score_deciles_mode.csv',[dict(score_bin=k,**grouped(deciles[k])) for k in sorted(deciles)])
    write_csv(root/'OOF_margin_bins_mode.csv',[dict(margin_bin=k,**grouped(margin_groups[k])) for k in sorted(margin_groups)])
    signed_selected=np.array([r['D'] for r in selected]);assert abs(signed_selected.mean()+.017655936937864394)<1e-12
    # A descriptive leave-one-scene influence probe is supplementary, never replaces all100.
    worst=min(p['scene_order'],key=lambda sid:np.mean([r['D'] for r in selected if r['scene_id']==sid]))
    summary=dict(swaps=33497,scenes=100,seeds=c['training']['seeds'],selected_decisions=300,formal_results_unchanged=True,
        all_swap_groups=groups,selected_groups=selected_groups,
        primary_low_margin='logit margin <=0.1; fixed before aggregate',margin_edges=MARGIN_EDGES,
        joint_score_bins='fold/seed TRAIN-derived deciles, unchanged OOF scores',
        mode_semantics='same learned query index in same frozen decoder; query ID not a semantic behavior label',
        minADE='GT diagnostic only, all native query modes and native top6 by logits; never used for selection or relabeling',
        probability='softmax over native logits, not a calibrated forecast correctness probability',
        label_stability='numerical repeat/parity checked separately; different-subset mode changes are sensitivity, not stochastic label noise',
        worst_scene=worst,WF_selected_U=float(signed_selected.mean()),
        supplementary_U_without_worst=float(np.mean([r['D'] for r in selected if r['scene_id']!=worst])),
        per_scene_headroom_minADE_mean=float(np.mean([r['G1_minADE_all'] for r in per_scene])),
        unit_limit='All-swaps frequencies are action-weighted; also scene-equal statistics. OOF repeats3seeds are not independent scenes; descriptive associations do not establish causality.')
    write(root/'mode_summary.json',summary)
    print('AGGREGATION_COMPLETE',flush=True)

if __name__=='__main__':main()
