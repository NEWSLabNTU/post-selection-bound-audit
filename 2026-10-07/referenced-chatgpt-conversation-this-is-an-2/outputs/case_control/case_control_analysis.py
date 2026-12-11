#!/usr/bin/env python3
"""One fixed case plus five matched high-headroom nonbenefit controls. Offline only."""
import argparse,csv,json,hashlib
from collections import Counter
from pathlib import Path
import numpy as np

CASE='0473517ac5465df7__0'
BLOCKS=['add_distance','remove_distance_loss','net_distance',
        'add_distance_reduction','remove_reduction_loss','net_distance_reduction']
TIMES=[.5,1.,1.5,2.,2.5,3.]


def dump(p,v):
    p.write_text(json.dumps(v,indent=2,ensure_ascii=False,allow_nan=False),encoding='utf-8')


def table(p,rows):
    if not rows:return
    with p.open('w',newline='',encoding='utf-8-sig') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)))
        w.writeheader();w.writerows(rows)


def read_csv(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))


def sha(p):return dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest())


def coverage(X):
    assert X.ndim==2 and X.shape[1]==184 and len(X)>0 and len(X)%18==0
    R=X.reshape(18,len(X)//18,184)
    fs,fi=R[:,0,120:136],R[0,:,136:152]
    np.testing.assert_allclose(R[:,:,120:136],np.broadcast_to(fs[:,None],R[:,:,120:136].shape),atol=1e-5,rtol=0)
    np.testing.assert_allclose(R[:,:,136:152],np.broadcast_to(fi[None],R[:,:,136:152].shape),atol=1e-5,rtol=0)
    ds,rs,di,ri=fs[:,:6],fs[:,6:12],fi[:,:6],fi[:,6:12]
    oldd,oldr=ds.min(0),rs.max(0);rows=[]
    for o in range(18):
        keep=np.arange(18)!=o;rd,rr=ds[keep].min(0),rs[keep].max(0)
        nd,nr=np.minimum(rd,di),np.maximum(rr,ri)
        rows.append(np.concatenate([rd-nd,np.broadcast_to(rd-oldd,nd.shape),oldd-nd,
                    nr-rr,np.broadcast_to(oldr-rr,nr.shape),nr-oldr],axis=1))
    return np.concatenate(rows).astype(np.float32),fs,fi


def pick_controls(metrics,case=CASE,near_zero=.001):
    # Choices fixed before feature inspection. Use the other99 upper G1 quartile.
    keys=['baseline_ADE_J0','oracle_G1','action_space_size']
    matrix=np.array([[float(r[k]) for k in keys] for r in metrics])
    assert (matrix>0).all() and np.isfinite(matrix).all()
    log=np.log(matrix)
    scale=np.quantile(log,.75,axis=0)-np.quantile(log,.25,axis=0)
    assert (scale>0).all()
    ci=next(i for i,r in enumerate(metrics) if r['scene']==case)
    cutoff=float(np.quantile(np.delete(matrix[:,1],ci),.75))
    distance=np.linalg.norm((log-log[ci])/scale,axis=1)
    eligible=[i for i,r in enumerate(metrics) if i!=ci and matrix[i,1]>=cutoff and
              (float(r['delta_mean'])<=0 or abs(float(r['delta_mean']))<=near_zero)]
    eligible.sort(key=lambda i:(distance[i],metrics[i]['scene']))
    assert len(eligible)>=5,'Fewer than5 eligible controls; do not relax silently'
    selected=[ci]+eligible[:5]
    pool=[dict(scene=metrics[i]['scene'],eligible=True,distance=float(distance[i]),
               J0=matrix[i,0],G1=matrix[i,1],action_space_size=int(matrix[i,2]),
               delta_mean=float(metrics[i]['delta_mean']),selected=i in selected) for i in eligible]
    specification=dict(case=case,n_controls=5,near_zero_m=near_zero,
        high_G1_cutoff_m=cutoff,eligible_count=len(eligible),
        distance='Euclidean distance of log(J0,G1,action_space_size), scaled by panel IQR',
        log_IQR_scale=scale.tolist(),matching_keys=keys,
        maximum_eligible_control_J0=max(matrix[i,0] for i in eligible),case_J0=matrix[ci,0],
        common_support_warning='Case J0 is above every eligible control; nearest available matches are imperfect',
        selected_scenes=[metrics[i]['scene'] for i in selected],
        note='G1/J0/observed delta are offline matching labels, never proposed online gate inputs')
    return [metrics[i] for i in selected],pool,specification,distance[ci:ci+1]


def rank(d,u):return 1+int((d>u).sum())


def profile_nn(A,B):
    # RMS ego-distance-profile similarity, NOT spatial trajectory overlap.
    rms=np.sqrt(np.mean((A[:,None,:]-B[None,:,:])**2,axis=2))
    return dict(min=float(rms.min()),median_nearest=float(np.median(rms.min(1))))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=Path('/root/autodl-tmp/skill_context_selector_workspace_v2'))
    p.add_argument('--capture',type=Path,default=Path('/root/autodl-tmp/coverage_multiseed_v3_recovery_v1'))
    p.add_argument('--report',type=Path,default=Path('/root/autodl-tmp/coverage_diagnostics_v1/full_report_v1'))
    p.add_argument('--out',type=Path,default=Path('/root/autodl-tmp/coverage_diagnostics_v1/case_control_v1'))
    p.add_argument('--near-zero',type=float,default=.001)
    args=p.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    metrics=read_csv(args.report/'scene_metrics.csv')
    selected,pool,spec,_=pick_controls(metrics,near_zero=args.near_zero)
    assert len(selected)==6
    dump(args.out/'matching_specification.json',spec);table(args.out/'eligible_controls.csv',pool)
    raw=json.loads((args.capture/'rows.json').read_text())['rows']
    lookup={(r['scene'],r['seed'],r['variant']):r for r in raw}
    seeds=sorted({r['seed'] for r in raw});assert len(seeds)==5
    provenance=[sha(args.report/'scene_metrics.csv'),sha(args.capture/'rows.json'),sha(Path(__file__))]
    summary,decisions,features,interactions,graphs,dimension_means,action_gains=[],[],[],[],[],{},[]
    import torch # weights_only loading of normalization; no model/optimizer construction
    for n,meta in enumerate(selected):
        sid,fold=meta['scene'],int(meta['fold']);label='CASE' if n==0 else f'C{n}'
        gf=args.root/'prepared'/sid/'gains.npz'
        xf=args.root/'folds'/str(fold)/'features'/'test'/(sid+'.npz')
        provenance.extend([sha(gf),sha(xf)])
        with np.load(gf,allow_pickle=False) as z: exact_d=z['D'].copy();d=exact_d.astype(np.float32);j0=float(z['J0'])
        with np.load(xf,allow_pickle=False) as z: X=z['X'].astype(np.float32)
        C,fs,fi=coverage(X);assert d.size==len(X)
        flat=d.ravel();oracle=max(0.,float(exact_d.max()));m=d.shape[1]
        for ix,value in enumerate(flat):
            action_gains.append(dict(label=label,scene=sid,action_index=ix,outgoing_slot=ix//m,
                                incoming_pool_slot=18+ix%m,D_cached=float(exact_d.ravel()[ix]),U_v3_float32=float(value)))
        sd,si=fs[:,:6],fi[:,:6];sr=fs[:,6:12]
        old=sd.min(0);removal=np.array([sd[np.arange(18)!=o].min(0)-old for o in range(18)])
        redloss=np.array([sr.max(0)-sr[np.arange(18)!=o].max(0) for o in range(18)])
        dominants=sd.argmin(0);dominant=Counter(dominants.tolist()).most_common(1)[0]
        similar=profile_nn(si,sd)
        unique_loss_mean=removal.mean(1)
        best_out=d.max(1);order=np.argsort(-best_out,kind='stable')
        interaction=dict(label=label,scene=sid,fold=fold,
            max_distance_removal_loss=float(removal.max()),
            max_mean_distance_removal_loss=float(unique_loss_mean.max()),
            dominant_closest_outgoing_slot=int(dominant[0]),dominant_closest_horizons=int(dominant[1]),
            max_reduction_removal_loss=float(redloss.max()),
            incoming_selected_distance_profile_min_RMS_m=similar['min'],
            incoming_selected_distance_profile_median_nearest_RMS_m=similar['median_nearest'],
            best_outgoing_slot=int(order[0]),best_outgoing_max_gain=float(best_out[order[0]]),
            second_outgoing_max_gain=float(best_out[order[1]]),
            oracle_best_outgoing_gap=float(best_out[order[0]]-best_out[order[1]]),
            best_outgoing_mean_gain=float(d[order[0]].mean()),
            best_outgoing_incoming_gain_std=float(d[order[0]].std()),
            note='Distance-profile RMS is an observable summary, not full2D overlap; gain columns are offline labels')
        interactions.append(interaction)
        chosen_by_arm={'BASE':[],'COVERAGE':[]};z_by_arm={'BASE':[],'COVERAGE':[]};local_decisions=[]
        for seed in seeds:
            checkpoint=args.capture/f'seed{seed}_fold{fold}_COVERAGE.pt'
            ckpt=torch.load(checkpoint,map_location='cpu',weights_only=True)
            assert (ckpt['seed'],ckpt['fold'],ckpt['variant'])==(seed,fold,'COVERAGE')
            mu,sigma=ckpt['coverage_mu'].numpy(),ckpt['coverage_sd'].numpy()
            provenance.append(sha(checkpoint))
            for arm in ['BASE','COVERAGE']:
                r=lookup[sid,seed,arm];swapped=r['swapped'];ix=r['action_index']
                sf=args.capture/'scores'/f'seed{seed}_fold{fold}_{arm}_{sid}.npz'
                provenance.append(sha(sf))
                with np.load(sf,allow_pickle=False) as z:
                    score=z['score'];proposed=int(score.argmax());assert proposed==r['proposed_action_index']
                    assert swapped==bool(score[proposed]>0)
                assert len(score)==len(flat) and (ix==proposed if swapped else ix is None)
                u=float(flat[ix]) if swapped else 0.;assert u==r['U']
                action_rank=rank(flat,u) if swapped else None
                with_noop_rank=rank(np.r_[flat,0.],u)
                row=dict(label=label,scene=sid,fold=fold,seed=seed,variant=arm,
                    swapped=swapped,U=u,D_cached=float(exact_d.ravel()[ix]) if swapped else None,action_index=ix,
                    outgoing_slot=ix//m if swapped else None,incoming_pool_slot=18+ix%m if swapped else None,
                    true_gain_rank_action_only=action_rank,true_gain_rank_with_noop=with_noop_rank,
                    gain_rank_percentile_with_noop=(with_noop_rank-1)/len(flat),
                    oracle_regret=oracle-u,oracle_capture=u/oracle,score_max=float(score[proposed]),
                    proposed_action_index=proposed,proposed_swap_true_gain=float(flat[proposed]))
                decisions.append(row);local_decisions.append(row)
                if swapped:
                    rawC=C[ix];zc=(rawC-mu)/sigma
                    chosen_by_arm[arm].append(rawC);z_by_arm[arm].append(zc)
                    for k in range(36):
                        name=f'{BLOCKS[k//6]}_t{TIMES[k%6]:g}s'
                        features.append(dict(label=label,scene=sid,seed=seed,variant=arm,
                            dimension=k,name=name,raw_value=float(rawC[k]),
                            outer_train_z=float(zc[k]),
                            percentile_among_scene_actions=float((C[:,k]<=rawC[k]).mean())))
        means={a:np.mean(chosen_by_arm[a],axis=0) for a in ['BASE','COVERAGE'] if chosen_by_arm[a]}
        zmeans={a:np.mean(z_by_arm[a],axis=0) for a in ['BASE','COVERAGE'] if z_by_arm[a]}
        for k in range(36):
            dimension_means[(label,k)]={a:float(zmeans[a][k]) for a in zmeans}
        for arm in ['BASE','COVERAGE']:
            zarr=z_by_arm[arm]
            interaction[arm+'_selected_mean_distance_removal_loss']=float(np.mean([c[6:12].mean() for c in chosen_by_arm[arm]])) if zarr else None
            interaction[arm+'_selected_max_abs_training_z']=float(max(np.abs(z).max() for z in zarr)) if zarr else None
        us={a:[r['U'] for r in local_decisions if r['variant']==a] for a in ['BASE','COVERAGE']}
        ds=np.array(us['COVERAGE'])-np.array(us['BASE'])
        assert np.isclose(ds.mean(),float(meta['delta_mean']),atol=1e-12,rtol=0)
        match=next((x for x in pool if x['scene']==sid),None)
        small=dict(label=label,scene=sid,fold=fold,scenario_type=meta.get('scenario_type'),
            J0=j0,G1=oracle,action_space_size=d.size,incoming_count=m,
            match_distance=0. if n==0 else match['distance'],
            J0_ratio_to_case=j0/float(selected[0]['baseline_ADE_J0']),
            G1_ratio_to_case=oracle/float(selected[0]['oracle_G1']),
            action_size_ratio_to_case=d.size/int(selected[0]['action_space_size']),
            BASE_U_mean=float(np.mean(us['BASE'])),COVERAGE_U_mean=float(np.mean(us['COVERAGE'])),
            delta_mean=float(ds.mean()),delta_std=float(ds.std(ddof=1)),
            positive_seeds=int((ds>0).sum()),negative_seeds=int((ds<0).sum()),
            gain_min=float(flat.min()),gain_q10=float(np.quantile(flat,.1)),
            gain_median=float(np.median(flat)),gain_q90=float(np.quantile(flat,.9)),
            all_action_beneficial_rate=float((flat>0).mean()))
        for arm in ['BASE','COVERAGE']:
            armrows=[r for r in local_decisions if r['variant']==arm]
            small[arm+'_median_rank_with_noop']=float(np.median([r['true_gain_rank_with_noop'] for r in armrows]))
            small[arm+'_noop_count']=sum(not r['swapped'] for r in armrows)
            small[arm+'_outgoing_slots']=';'.join('noop' if not r['swapped'] else str(r['outgoing_slot']) for r in armrows)
        summary.append(small)
        graphs.append(dict(label=label,scene=sid,fold=fold,J0=j0,G1=oracle,delta_mean=float(ds.mean()),
                            sorted_gain_including_noop=sorted(np.r_[flat,0.].tolist(),reverse=True),decisions=local_decisions))
    # Six-scene table;36D comparison is post-hoc descriptive only.
    feature_table=[]
    case_delta=np.array([dimension_means['CASE',k].get('COVERAGE',0)-dimension_means['CASE',k].get('BASE',0) for k in range(36)])
    order=np.argsort(-abs(case_delta),kind='stable')
    for label in ['CASE','C1','C2','C3','C4','C5']:
        for k in range(36):
            v=dimension_means[label,k]
            feature_table.append(dict(label=label,dimension=k,name=f'{BLOCKS[k//6]}_t{TIMES[k%6]:g}s',
                BASE_mean_train_z=v.get('BASE'),COVERAGE_mean_train_z=v.get('COVERAGE'),
                difference_train_z=v.get('COVERAGE',0)-v.get('BASE',0),
                case_contrast_rank=int(np.flatnonzero(order==k)[0]+1)))
    table(args.out/'six_scene_summary.csv',summary)
    table(args.out/'selected_actions.csv',decisions)
    table(args.out/'action_space_gains.csv',action_gains)
    table(args.out/'selected_coverage_36d.csv',features)
    table(args.out/'coverage_36d_comparison.csv',feature_table)
    table(args.out/'set_interaction_comparison.csv',interactions)
    dump(args.out/'plot_data.json',dict(gain_panels=graphs,coverage_contrast_dimensions=order[:12].tolist()))
    dump(args.out/'provenance.json',dict(sources=provenance,source_type='Verified original-configuration rerun',
        online_observables=['X184 predicted future distance/reduction profiles','36D set coverage summaries'],
        forbidden_online_inputs=['J0','oracle_G1','D','true U','oracle ranks','outcome-based control selection'],
        no_model_training=True,no_gate_fitting_or_validation=True))
    print(json.dumps(summary,indent=2))


if __name__=='__main__':main()
