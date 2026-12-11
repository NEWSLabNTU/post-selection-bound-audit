"""Grouped training, locked decisions, native replay and complete-pipeline timing."""
import csv
import tarfile
import time
from pathlib import Path
import numpy as np
from .core import *
from .data import verified, scene_inputs, scene_targets, scene_gains
from skill_future_selector_v1_1.learning import (
    runtime, vae_and_stats, selector_fit, selector_predict, load_selector, tensor,
)

def progress(root,stage,**details):
    write(Path(root)/'progress.json',dict(stage=stage,**details))

def deploy(motion,selector,inputs):
    from .motion import predict
    # Observation-only function: neither scene IDs nor files/gains/GT are arguments.
    live=dict(inputs)
    live['shared']=shared_features(inputs['pool'],inputs['ego'],inputs['present'])
    future=predict(motion,inputs)
    pred=selector_predict(selector,selection_features(live,future))
    chosen,subset=action(pred,len(inputs['pool']))
    return chosen,subset,pred

def smoke(args):
    from .motion import fit as motion_fit, load as load_motion, predict
    root=Path(args.output);c=verified(root,True);torch,env=runtime(args.device)
    require(env==c['original_runtime'],'Runtime differs from corrected controls; use the existing environment/device')
    progress(root,'smoke')
    from val_r2_three_seed_v1.workflow import verify as ov, adapter, old_replay, r1, load_pool
    oc,op,models=ov(c['reference']);native=adapter(oc,models,MODEL)
    vae,_,_=vae_and_stats(c,args.device)
    z=torch.arange(32,dtype=torch.float32,device=args.device).reshape(4,8)/20
    with torch.inference_mode():
        native_y=native.pl.model.decoder.vae.decode(z);copied=vae.decode(z)
    err=float((native_y-copied).abs().max());require(err<=1e-6,'Frozen decoder/native mismatch')
    for e in sorted(op['entries'],key=lambda x:x['scene_id'])[:3]:
        a,m=load_pool(Path(oc['pools'])/(e['scene_id']+'.npz'))
        d,j,_=r1(Path(c['reference']),oc,op,MODEL,e,m)
        old_replay(native.bind(a,m),d,j)
    zg=z.clone().detach().requires_grad_(True);vae.decode(zg).square().mean().backward()
    require(zg.grad is not None and torch.isfinite(zg.grad).all() and zg.grad.abs().sum()>0,
            'Frozen decoder blocks predictor gradients')
    require(all(p.grad is None for p in vae.parameters()),'Frozen VAE acquired a gradient')
    del native
    ids=sorted(e['scene_id'] for e in c['entries'] if c['folds'][e['scene_id']]!=0)[:12]
    started=time.perf_counter()
    m=motion_fit(root,c,ids,root/'smoke/motion.pt',args.device,smoke_updates=3)
    fmap={}
    for sid in ids:
        inp=scene_inputs(root,sid);path=root/'smoke/features'/(sid+'.npz')
        save_npz(path,X=selection_features(inp,predict(m,inp)));fmap[sid]=path
    s=selector_fit(root,c,ids,fmap,root/'smoke/selector.pt',args.device,epochs=3)
    inp=scene_inputs(root,ids[0]);first=deploy(m,s,inp)
    reloaded=deploy(load_motion(root/'smoke/motion.pt',c,args.device),
                    load_selector(root/'smoke/selector.pt',args.device),inp)
    roundtrip=float(np.max(np.abs(first[2]-reloaded[2])))
    require(first[:2]==reloaded[:2] and roundtrip<=1e-6,'Saved/reloaded action scores differ')
    # Permutation equivariance of the FORECASTER (rank-dependent scorer is intentionally different).
    permutation=np.arange(len(inp['pool']))[::-1];permuted=dict(inp)
    for key in ('pool','present','motion','skill_eligible'):
        permuted[key]=inp[key][permutation]
    original=predict(m,inp);changed=predict(m,permuted)
    permutation_error=float(np.max(np.abs(changed-original[permutation])))
    require(permutation_error<=2e-5,'Shared-history model changes under candidate reordering')
    class Forbidden:
        def __array__(self,*a,**kw):raise AssertionError('Online forecast accessed future/gain')
    poisoned=dict(inp,targets=Forbidden(),future_local=Forbidden(),gains=Forbidden(),complete_vehicle=Forbidden())
    require(np.array_equal(original,predict(m,poisoned)),'Online forecast depends on added GT/gain fields')
    fallback=~inp['skill_eligible']
    require(np.allclose(original[fallback],cv_predictions(inp)[fallback],atol=1e-5,rtol=0),
            'Fallback behavior changed or uses future availability')
    require(len(first[1])==18 and len(set(first[1]))==18,'Invalid K18 action subset')
    # CPU semantic tests + GPU padded/peer-mask and full-gradient tests execute on the actual server.
    from .selfcheck import gpu_checks
    additional=gpu_checks(m,c,inp,args.device)
    result=dict(signature=c['signature'],runtime=env,passed=True,native_decoder_error_m=err,
                score_roundtrip_error_m=roundtrip,forecast_permutation_error_m=permutation_error,
                additional=additional,elapsed_s=time.perf_counter()-started,
                trainable_motion_parameters=sum(p.numel() for p in m['model'].parameters()),
                frozen_decoder_parameters=sum(p.numel() for p in m['vae'].decoder.parameters()),
                scorer_parameters=sum(p.numel() for p in s['model'].parameters()))
    write(root/'smoke/gate.json',result)
    print('GPU smoke passed:',result,flush=True)
    print('Smoke is a small training subset; wall time for25 calibration/refit models will be logged during fit.',flush=True)

def fit(args):
    from .motion import fit as motion_fit, predict
    root=Path(args.output);c=verified(root);torch,env=runtime(args.device)
    gate=read(root/'smoke/gate.json');require(gate['passed'] and gate['signature']==c['signature'],'Smoke gate missing')
    require(gate['runtime']==env,'Runtime changed after smoke')
    rows=[]
    for fold in range(5):
        folder=root/'folds'/str(fold);done=folder/'complete.json'
        if done.exists():
            record=read(done);require(record['signature']==c['signature'],'Completed fold protocol changed')
            for name,h in record['files'].items():require(sha(folder/name)==h,'Completed fold changed: '+name)
            rows.extend(read(folder/'actions.json'));print('Reused verified outer fold',fold+1,flush=True);continue
        train=[e for e in c['entries'] if c['folds'][e['scene_id']]!=fold]
        test=[e for e in c['entries'] if c['folds'][e['scene_id']]==fold]
        require(not({e['group'] for e in train}&{e['group'] for e in test}),'Outer parent leakage')
        inner=folds(train,4,'inner-'+str(fold));fmap={};assign=[]
        print('Outer %d/5: shared scene encoding + one interaction layer;80 train/20 holdout'%(fold+1),flush=True)
        for k in range(4):
            tr=sorted(e['scene_id'] for e in train if inner[e['scene_id']]!=k)
            te=sorted(e['scene_id'] for e in train if inner[e['scene_id']]==k)
            require(not(set(tr)&set(te)),'Inner crossfit leakage')
            progress(root,'motion_inner',outer_fold=fold+1,inner_fold=k+1,training_logs=len(tr))
            print('  Inner %d/4: %d motion-training logs; %d cross-fit prediction logs'%(k+1,len(tr),len(te)),flush=True)
            model=motion_fit(root,c,tr,folder/('motion_inner_%d.pt'%k),args.device)
            for sid in te:
                inp=scene_inputs(root,sid);future=predict(model,inp)
                path=folder/'features/train'/(sid+'.npz');save_npz(path,X=selection_features(inp,future));fmap[sid]=path
            assign.append(dict(train_ids=tr,predict_ids=te));del model;torch.cuda.empty_cache()
        tr=sorted(e['scene_id'] for e in train)
        progress(root,'motion_final',outer_fold=fold+1,training_logs=len(tr))
        model=motion_fit(root,c,tr,folder/'motion_final.pt',args.device)
        heldout={}
        for e in test:
            sid=e['scene_id'];inp=scene_inputs(root,sid);future=predict(model,inp)
            save_npz(folder/'heldout_motion'/(sid+'.npz'),predicted=future)
            path=folder/'features/test'/(sid+'.npz');save_npz(path,X=selection_features(inp,future));heldout[sid]=path
        del model;torch.cuda.empty_cache()
        progress(root,'selector',outer_fold=fold+1,fixed_updates=PROTOCOL['selector_updates'])
        selector=selector_fit(root,c,tr,fmap,folder/'context_skill.pt',args.device,epochs=PROTOCOL['selector_updates'])
        selections=[]
        for e in test:
            sid=e['scene_id'];score=selector_predict(selector,load_npz(heldout[sid])['X'])
            ix,subset=action(score,e['N'])
            selections.append(dict(scene_id=sid,group=e['group'],fold=fold,
                                   action_index=ix,subset=list(subset),
                                   predicted_gain_m=float(score.max()) if ix is not None else 0.))
            save_npz(folder/'heldout_scores'/(sid+'.npz'),predicted_gain=score)
        del selector
        write(folder/'splits.json',dict(outer_train=tr,outer_test=[e['scene_id'] for e in test],inner=assign))
        write(folder/'actions.json',selections)
        files={str(p.relative_to(folder)).replace('\\','/'):sha(p) for p in sorted(folder.rglob('*'))
               if p.is_file() and p!=done and p.suffix!='.partial'}
        write(done,dict(signature=c['signature'],files=files));rows.extend(selections)
        progress(root,'fold_complete',outer_fold=fold+1,committed_scenes=len(rows))
        print('Completed outer fold %d/5; heldout actions committed before gain/future evaluation'%(fold+1),flush=True)
    require(len(rows)==len({r['scene_id'] for r in rows})==100,'Incomplete heldout coverage')
    write(root/'selected_actions.json',sorted(rows,key=lambda r:r['scene_id']))
    write(root/'fit_complete.json',dict(signature=c['signature'],runtime=env,
                                       actions_sha256=sha(root/'selected_actions.json')))
    progress(root,'fit_complete',committed_scenes=100)
    print('All100 enhanced out-of-fold decisions saved. No heldout gain used to decide.',flush=True)

def fit_gate(root,c):
    root=Path(root);record=read(root/'fit_complete.json')
    require(record['signature']==c['signature'] and record['actions_sha256']==sha(root/'selected_actions.json'),'Decision file changed')
    ids=set();fold_rows=[]
    for k in range(5):
        folder=root/'folds'/str(k);done=read(folder/'complete.json')
        require(done['signature']==c['signature'],'Fold signature changed')
        for name,h in done['files'].items():require(sha(folder/name)==h,'Fold artifact changed: '+name)
        split=read(folder/'splits.json');tr=set(split['outer_train']);te=set(split['outer_test'])
        require(not tr&te and len(tr)==80 and len(te)==20,'Outer split changed')
        require(te=={e['scene_id'] for e in c['entries'] if c['folds'][e['scene_id']]==k},'Outer fold assignment changed')
        ids.update(te)
        for item in split['inner']:
            require(set(item['train_ids'])|set(item['predict_ids'])==tr and not(set(item['train_ids'])&set(item['predict_ids'])),
                    'Crossfit split changed')
        for name in ['motion_final']+['motion_inner_%d'%j for j in range(4)]:
            meta=read(folder/(name+'.json'))
            expected=tr if name=='motion_final' else set(split['inner'][int(name.rsplit('_',1)[1])]['train_ids'])
            require(set(meta['contract']['train_ids'])==expected,'Motion training IDs differ from exact grouped split')
            require(meta['contract']['signature']==c['signature'] and meta['contract']['smoke_updates'] is None,
                    'Motion checkpoint has another experiment/smoke contract')
            require(sha(folder/(name+'.pt'))==meta['sha256'],'Motion checkpoint changed')
            require(PROTOCOL['motion_min_updates']<=meta['selected_updates']<=PROTOCOL['motion_max_updates'],
                    'Selected motion budget outside fixed protocol')
            internal=meta['internal_split'];fg=set(internal['fitting_groups']);vg=set(internal['validation_groups'])
            expected_groups={e['group'] for e in c['entries'] if e['scene_id'] in expected}
            require(not fg&vg and fg|vg==expected_groups,'Motion budget validation split changed/leaks')
            eligible=[r for r in meta['selection_curve'] if r['update']>=PROTOCOL['motion_min_updates']]
            require(eligible and any(r['update']==meta['selected_updates'] for r in eligible),'Selected budget absent from saved curve')
            require(meta['refit_curve'][-1]['update']==meta['selected_updates'],'Refit did not complete selected budget')
        scorer=read(folder/'context_skill.json')
        require(scorer['contract']['signature']==c['signature'] and set(scorer['contract']['train_ids'])==tr
                and scorer['contract']['epochs']==PROTOCOL['selector_updates'], 'Scorer fit contract changed')
        require(sha(folder/'context_skill.pt')==scorer['sha256'],'Scorer checkpoint changed')
        for row in read(folder/'actions.json'):
            sid=row['scene_id'];require(sid in te,'Decision is not in heldout fold')
            scores=load_npz(folder/'heldout_scores'/(sid+'.npz'))['predicted_gain']
            n=next(e['N'] for e in c['entries'] if e['scene_id']==sid)
            ix,subset=action(scores,n)
            require(ix==row['action_index'] and list(subset)==row['subset'],'Heldout action does not reconstruct from committed scores')
            fold_rows.append(row)
    require(len(ids)==100,'Heldout log coverage incomplete')
    all_rows=read(root/'selected_actions.json')
    require(len(all_rows)==100 and sorted(fold_rows,key=lambda r:r['scene_id'])==all_rows,
            'Global heldout decisions differ from completed fold decisions')
    return all_rows

def evaluate(root,c,selections):
    """Pure numeric scoring after decisions are committed; usable in offline CPU checks."""
    controls={r['scene_id']:r for r in read(Path(root)/'controls.json')}
    methods=('history','cv','skill',ARM);rows=[]
    for item in selections:
        sid=item['scene_id'];gain=scene_gains(root,sid);d=gain['D'].ravel();j=float(gain['J0'])
        row=dict(scene_id=sid,group=item['group'],fold=item['fold'],baseline_ADE=j,
                 random_gain=float(d.mean()),oracle_gain=max(0.,float(d.max())))
        for method in methods:
            choice=item if method==ARM else controls[sid]['arms'][method]
            ix=choice['action_index'];u=0. if ix is None else float(d[ix])
            row[method+'_U']=u;row[method+'_ADE']=j-u
            row[method+'_E_matched_swap_rate']=u-(0. if ix is None else float(d.mean()))
            row[method+'_abstained']=int(ix is None)
        rows.append(row)
    draws=load_npz(Path(root)/'bootstrap_plan.npz')['draws']
    # Original draws index source v1.1 sorted selected_actions order, not panel order.
    rows=sorted(rows,key=lambda r:r['scene_id'])
    require(draws.shape==(2000,100) and draws.min()>=0 and draws.max()<100,'Bad source bootstrap plan')
    summary=dict(protocol=PROTOCOL,scenes=100,parents=100,arms={},paired={},
                 baseline_ADE=float(np.mean([r['baseline_ADE'] for r in rows])),
                 oracle_gain=interval([r['oracle_gain'] for r in rows],draws),
                 limitation='Exploratory descriptive intervals conditional on fitted grouped models; no training uncertainty or multiple-comparison adjustment; panel already observed.')
    j=np.array([r['baseline_ADE'] for r in rows])
    for method in methods:
        u=np.array([r[method+'_U'] for r in rows])
        summary['arms'][method]=dict(U_m=interval(u,draws),
            E_matched_swap_rate_m=interval([r[method+'_E_matched_swap_rate'] for r in rows],draws),
            mean_ADE=float((j-u).mean()),ratio_of_mean_ADE_improvement=float(u.mean()/j.mean()),
            mean_scene_relative_gain=interval(u/j,draws),improved=int((u>1e-5).sum()),worsened=int((u< -1e-5).sum()),
            abstained=sum(r[method+'_abstained'] for r in rows),gain_p10_m=float(np.quantile(u,.1)),worst_gain_m=float(u.min()),
            fold_mean_gain={str(k):float(np.mean([r[method+'_U'] for r in rows if r['fold']==k])) for k in range(5)})
    for old in ('history','cv','skill'):
        summary['paired'][ARM+'_minus_'+old]=interval([r[ARM+'_U']-r[old+'_U'] for r in rows],draws)
    summary['descriptive_positive_actual_gain']=summary['arms'][ARM]['U_m']['descriptive_ci95'][0]>0
    summary['descriptive_superiority_over_cv']=summary['paired'][ARM+'_minus_cv']['descriptive_ci95'][0]>0
    summary['descriptive_superiority_over_old_skill']=summary['paired'][ARM+'_minus_skill']['descriptive_ci95'][0]>0
    summary['oracle_capture_ratio_of_means']=summary['arms'][ARM]['U_m']['mean']/summary['oracle_gain']['mean']
    return rows,summary

def report(args):
    from .motion import load as load_motion
    root=Path(args.output);c=verified(root,True);torch,env=runtime(args.device);selected=fit_gate(root,c)
    require(env==read(root/'fit_complete.json')['runtime'],'Report runtime changed')
    progress(root,'report');rows,summary=evaluate(root,c,selected);motion=[]
    vae,_,_=vae_and_stats(c,args.device)
    for item in selected:
        sid=item['scene_id'];inp=scene_inputs(root,sid);gt=scene_targets(root,sid)
        p=load_npz(root/'folds'/str(item['fold'])/'heldout_motion'/(sid+'.npz'))['predicted']
        old=load_npz(Path(c['source'])/'folds'/str(item['fold'])/'heldout_motion'/(sid+'.npz'))['predicted']
        cv=cv_predictions(inp);mask=gt['visible']&inp['skill_eligible'][:,None];complete=gt['complete_vehicle']
        row=dict(scene_id=sid,current_vehicles=int(inp['skill_eligible'].sum()),visible_points=int(mask.sum()),
                 visible_vehicles=int(mask.any(1).sum()),complete_vehicles=int(complete.sum()))
        for name,pred in [('cv',cv),('skill',old),(ARM,p)]:
            err=np.linalg.norm(pred-gt['future_world'],axis=-1)
            if mask.any():
                valid=mask.any(1);row[name+'_visible_ADE']=float(((err*mask).sum(1)[valid]/mask.sum(1)[valid]).mean())
            if complete.any():
                row[name+'_complete_ADE']=float(err[complete].mean())
                row[name+'_complete_FDE']=float(err[complete,-1].mean())
        if complete.any():
            with torch.inference_mode():
                y=tensor(gt['future_local'][complete],args.device);recon=vae.decode(vae.encode(y)[0])
                row['GT_VAE_reconstruction_ADE']=float(torch.linalg.vector_norm(recon-y,dim=-1).mean())
        motion.append(row)
    summary['motion']={}
    keys=sorted({key for row in motion for key in row if key.endswith('_ADE') or key.endswith('_FDE')})
    for key in keys:
        vals=[row[key] for row in motion if key in row]
        md=np.random.default_rng(SEED).integers(0,len(vals),(2000,len(vals)))
        summary['motion'][key]=dict(valid_scenes=len(vals),**interval(vals,md))
    for old in ('cv','skill'):
        vals=[r[old+'_complete_ADE']-r[ARM+'_complete_ADE'] for r in motion if ARM+'_complete_ADE' in r]
        md=np.random.default_rng(SEED).integers(0,len(vals),(2000,len(vals)))
        summary['motion'][old+'_minus_'+ARM+'_complete_ADE']=dict(valid_scenes=len(vals),**interval(vals,md))
    summary['motion_denominators']=dict(total_current_vehicles=sum(r['current_vehicles'] for r in motion),
        total_complete_vehicles=sum(r['complete_vehicles'] for r in motion),
        total_visible_vehicles=sum(r['visible_vehicles'] for r in motion),total_visible_points=sum(r['visible_points'] for r in motion))
    summary['budget_selection']=[]
    for fold in range(5):
        for name in ['motion_final']+['motion_inner_%d'%k for k in range(4)]:
            meta=read(root/'folds'/str(fold)/(name+'.json'))
            summary['budget_selection'].append(dict(fold=fold,model=name,metadata=meta))
    summary['motion_metric_scope']='Candidate vehicle trajectory error; GT reconstruction is privileged offline diagnosis, never online selector input.'
    summary['latency_status']='Pending native replay and complete warm pipeline measurement'
    root.joinpath('tables').mkdir(exist_ok=True)
    write(root/'tables/summary.json',summary);write(root/'tables/motion_per_scene.json',motion)
    with (root/'tables/selection_per_scene.csv').open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    lines=['# 共享历史与单层交互辅助的冻结Skill Selector','',
           '已观察Val100 / 100父日志；固定seed20261003；K=18；最多一次swap；父日志五折评价。',
           '主指标为原生模型的实际收益U；区间为描述性区间。本轮增强一个完整方案，不开展结构消融。','',
           '| 方法 | U(m)及95%描述区间 | E(m) | 平均ADE(m) | 均值ADE改善 | 改善/变差/no-op |',
           '|---|---|---|---|---|---|']
    for method in ('history','cv','skill',ARM):
        a=summary['arms'][method];u=a['U_m'];lo,hi=u['descriptive_ci95']
        lines.append('| %s | %+.6f [%+.6f,%+.6f] | %+.6f | %.6f | %.3f%% | %d/%d/%d |'%
          (method,u['mean'],lo,hi,a['E_matched_swap_rate_m']['mean'],a['mean_ADE'],100*a['ratio_of_mean_ADE_improvement'],
           a['improved'],a['worsened'],a['abstained']))
    lines+=['','同场景实际收益配对差：']
    for name,value in summary['paired'].items():lines.append('- %s: %+.6f m %s'%(name,value['mean'],value['descriptive_ci95']))
    lines+=['','候选预测ADE、最终ego ADE和oracle参考是不同指标。',
            'U>0与优于CV分别判断；候选ADE降低不能自动证明选择收益改善。',
            '原history/CV/skill控制来自已核验的坐标修正版v1.1。',
            '若出现正信号，仍需冻结方案后检查训练种子和未观察日志；当前不称稳定部署收益。']
    (root/'tables/report.md').write_text('\n'.join(lines)+'\n',encoding='utf-8');print('\n'.join(lines),flush=True)

def replay(args):
    from .motion import load as load_motion
    from skill_future_selector_v1_1.learning import load_motion as load_old_motion, deploy_select as old_deploy
    from skill_future_selector_v1_1.workflow import native_prediction
    root=Path(args.output);c=verified(root,True);torch,env=runtime(args.device);selected=fit_gate(root,c)
    require(env==read(root/'fit_complete.json')['runtime'],'Replay runtime changed')
    from val_r2_three_seed_v1.workflow import verify as ov, adapter, load_pool
    oc,op,models=ov(c['reference']);native=adapter(oc,models,MODEL);progress(root,'replay')
    errors=[];byid={e['scene_id']:e for e in c['entries']}
    for k,row in enumerate(selected):
        sid=row['scene_id'];a,_=load_pool(Path(oc['pools'])/(sid+'.npz'));gain=scene_gains(root,sid);j=float(gain['J0'])
        ix=row['action_index'];expected=j-(0. if ix is None else float(gain['D'].ravel()[ix]))
        for subset,target in [(tuple(range(18)),j),(tuple(row['subset']),expected)]:
            with torch.inference_mode():
                pred=native_prediction(native,a,subset);gt=tensor(a['labels'][None,:,:2],args.device)
                actual=float(torch.linalg.vector_norm(pred-gt,dim=-1).mean())
            errors.append(abs(actual-target))
        require(max(errors)<=1e-5,'Native chosen action differs from locked r1 gain table')
        if k%20==0:print('Enhanced native replay %d/100'%(k+1),flush=True)
    bysize=sorted(selected,key=lambda r:(byid[r['scene_id']]['N'],r['scene_id']))
    cases=[bysize[0],bysize[len(bysize)//2],bysize[-1]];timings=[]
    controls={r['scene_id']:r for r in read(root/'controls.json')}
    for row in cases:
        sid=row['scene_id'];folder=root/'folds'/str(row['fold']);oldfolder=Path(c['source'])/'folds'/str(row['fold'])
        motion=load_motion(folder/'motion_final.pt',c,args.device);scorer=load_selector(folder/'context_skill.pt',args.device)
        oldmotion=load_old_motion(oldfolder/'motion_final.pt',c,args.device)
        oldscorers={arm:load_selector(oldfolder/(arm+'.pt'),args.device) for arm in ('history','cv','skill')}
        inp=scene_inputs(root,sid);arrays,_=load_pool(Path(oc['pools'])/(sid+'.npz'))
        # Labels are removed from the timed downstream input. The native predict method does not compute diagnostic z_gt.
        online_arrays={key:arrays[key] for key in ('ego','pool','matrix')}
        def full(method):
            if method=='baseline':return native_prediction(native,online_arrays,tuple(range(18)))
            if method==ARM:
                ix,subset,_=deploy(motion,scorer,inp);expected=row
            else:
                from skill_future_selector_v1_1.core import motion_inputs
                live=dict(inp);live['motion']=motion_inputs(inp['pool'],inp['present'],inp['history_times'])
                live['shared']=shared_features(inp['pool'],inp['ego'],inp['present'])
                ix,subset,_=old_deploy(oldmotion,oldscorers[method],live,method);expected=controls[sid]['arms'][method]
            require(ix==expected['action_index'] and list(subset)==expected['subset'],'Live action differs from frozen heldout decision')
            return native_prediction(native,online_arrays,subset)
        methods=['baseline','history','cv','skill',ARM]
        for _ in range(PROTOCOL['latency_warmup']):
            for method in methods:full(method)
        sample={method:[] for method in methods};rng=np.random.default_rng(SEED)
        for _ in range(PROTOCOL['latency_repetitions']):
            for method in rng.permutation(methods):
                torch.cuda.synchronize();start=time.perf_counter();full(method);torch.cuda.synchronize()
                sample[method].append((time.perf_counter()-start)*1000)
        stats={method:dict(p50_ms=float(np.quantile(v,.5)),p95_ms=float(np.quantile(v,.95)),samples_ms=v)
               for method,v in sample.items()}
        base=stats['baseline']['p95_ms'];enhanced=stats[ARM]['p95_ms']
        timings.append(dict(scene_id=sid,N=len(inp['pool']),methods=stats,p95_relative_overhead=enhanced/base-1,
                            legacy_10pct_overhead_met=enhanced/base-1<=.10,warm_100ms_reference_met=enhanced<=100.))
        print('Complete warm pipeline N=%d: baseline %.3fms, enhanced %.3fms (P95)'%(len(inp['pool']),base,enhanced),flush=True)
    result=dict(signature=c['signature'],runtime=env,replayed_scenes=100,maximum_error_m=max(errors),passed=True,
                timings=timings,latency_target_relative_overhead=.10,
                latency_target_met=all(t['legacy_10pct_overhead_met'] for t in timings),
                supplemental_model_pipeline_budget_ms=100.,
                supplemental_model_pipeline_budget_met=all(t['warm_100ms_reference_met'] for t in timings),
                scope='Three metadata-selected pool sizes;10 warmups/50 interleaved samples per method; includes feature construction, CPU/GPU transfer, forecasts, scores, decision, subset, native model; excludes perception/DB/sensor I/O.',
                limitation='Cached-input warm pipeline measurements; no complete deployed-system latency guarantee. Quantiles are measured on complete calls, not summed module quantiles.')
    write(root/'tables/replay_latency.json',result)
    summary=read(root/'tables/summary.json');summary['latency_status']=result;write(root/'tables/summary.json',summary)
    progress(root,'complete',committed_scenes=100,native_replay_passed=True)
    print('Native replay passed. P95 <=100ms reference:',result['supplemental_model_pipeline_budget_met'],flush=True)

def check(args):
    root=Path(args.output);c=verified(root,True);fit_gate(root,c)
    replay=read(root/'tables/replay_latency.json')
    require(replay['passed'] and replay['signature']==c['signature'] and replay['replayed_scenes']==100,'Final native replay missing')
    rows,summary=evaluate(root,c,read(root/'selected_actions.json'));saved=read(root/'tables/summary.json')
    require(saved['arms']==summary['arms'] and saved['paired']==summary['paired'],'Final metric recomputation differs')
    print('Verified enhanced complete:100/100 scenes;33624 original r1 actions;5 outer folds; native replay and latency saved.',flush=True)

def backup(args):
    check(args);root=Path(args.output);archive=root.parent/'skill_context_selector_results_v2.tar.gz'
    require(not archive.exists(),'Backup already exists; preserve it')
    with tarfile.open(archive,'w:gz') as out:
        for path in sorted(root.rglob('*')):
            if path.is_file() and path.suffix!='.partial' and path.name!='run.lock':
                out.add(path,arcname='skill_context_selector_workspace_v2/'+str(path.relative_to(root)),recursive=False)
        for path in sorted(Path(__file__).parent.glob('*')):
            if path.is_file():out.add(path,arcname='skill_context_selector_v2/'+path.name,recursive=False)
    print('Backup:',archive,flush=True);print('SHA256:',sha(archive),flush=True)
