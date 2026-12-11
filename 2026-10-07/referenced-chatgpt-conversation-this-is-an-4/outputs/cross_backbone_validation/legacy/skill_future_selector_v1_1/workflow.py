import csv
import time
import tarfile
from pathlib import Path
import numpy as np
from .core import *
from .data import verified, scene_inputs, scene_targets, scene_gains
from .learning import (runtime, vae_and_stats, motion_fit, motion_predict, load_motion,
                       selector_fit, selector_predict, load_selector, deploy_select, tensor)

def feature_file(root,folder,sid,inputs,trajectory,static=False):
    p=Path(root)/folder/(sid+'.npz')
    save_npz(p,X=selection_features(inputs,trajectory,static))
    return p

def smoke(args):
    root=Path(args.output);c=verified(root);torch,env=runtime(args.device)
    require(env==read(root/'repair_audit.json')['original_runtime'],
            'Runtime differs from v1; resolve before a controlled correction rerun')
    from val_r2_three_seed_v1.workflow import verify as old_verify, adapter, old_replay, r1, load_pool
    oc,op,models=old_verify(c['reference']);model=adapter(oc,models,MODEL)
    vae,_,_=vae_and_stats(c,args.device)
    z=torch.arange(32,dtype=torch.float32,device=args.device).reshape(4,8)/20
    with torch.inference_mode():
        a=vae.decode(z);b=model.pl.model.decoder.vae.decode(z)
    error=float((a-b).abs().max());require(error<=1e-6,'Copied VAE/native decoder mismatch')
    for e in sorted(op['entries'],key=lambda e:e['scene_id'])[:3]:
        arrays,meta=load_pool(Path(oc['pools'])/(e['scene_id']+'.npz'))
        d,j,_=r1(Path(c['reference']),oc,op,MODEL,e,meta)
        old_replay(model.bind(arrays,meta),d,j)
    # Same frozen weights must transmit a gradient to the new causal latent predictor.
    z=z.clone().detach().requires_grad_(True);vae.decode(z).square().mean().backward()
    require(z.grad is not None and torch.isfinite(z.grad).all() and z.grad.abs().sum()>0,
            'Frozen VAE blocks gradients to the motion predictor')
    del model
    ids=sorted(e['scene_id'] for e in c['entries'] if c['folds'][e['scene_id']]!=0)[:12]
    m=motion_fit(root,c,ids,root/'smoke/motion.pt',args.device,epochs=3)
    fmap={}
    for sid in ids:
        inp=scene_inputs(root,sid)
        fmap[sid]=feature_file(root,'smoke/features',sid,inp,motion_predict(m,inp))
    s=selector_fit(root,c,ids,fmap,root/'smoke/selector.pt',args.device,epochs=3)
    inp=scene_inputs(root,ids[0]);pred=deploy_select(m,s,inp,'skill')
    reloaded=deploy_select(load_motion(root/'smoke/motion.pt',c,args.device),
                           load_selector(root/'smoke/selector.pt',args.device),inp,'skill')
    require(pred[0:2]==reloaded[0:2] and np.allclose(pred[2],reloaded[2],rtol=0,atol=1e-6),
            'Pilot checkpoint roundtrip mismatch')
    write(root/'smoke/gate.json',dict(signature=c['signature'],runtime=env,
          native_vae_max_error=error,passed=True,used_only_training_fold=True,
          motion_parameters=sum(p.numel() for p in m['model'].parameters()),
          frozen_decoder_parameters=sum(p.numel() for p in m['vae'].decoder.parameters()),
          selector_parameters=sum(p.numel() for p in s['model'].parameters())))
    print('GPU smoke passed: native VAE equality, frozen gradients, old-r1 replay, checkpoint roundtrip.',flush=True)
    print('Trainable motion/scorer parameters: %d / %d; frozen decoder: %d' %
          (sum(p.numel() for p in m['model'].parameters()),sum(p.numel() for p in s['model'].parameters()),
           sum(p.numel() for p in m['vae'].decoder.parameters())),flush=True)

def fit(args):
    root=Path(args.output);c=verified(root);torch,env=runtime(args.device)
    gate=read(root/'smoke/gate.json');require(gate['passed'] and gate['signature']==c['signature'],'Smoke gate missing')
    require(gate['runtime']==env,'Runtime changed after smoke')
    all_rows=[]
    for fold in range(5):
        out=root/'folds'/str(fold);done=out/'complete.json'
        if done.exists():
            done_record=read(done);require(done_record['signature']==c['signature'],'Fold protocol changed')
            for name,h in done_record['files'].items():require(sha(out/name)==h,'Completed fold artifact changed')
            all_rows.extend(read(out/'actions.json'));print('Reused verified fold',fold+1,flush=True);continue
        train=[e for e in c['entries'] if c['folds'][e['scene_id']]!=fold]
        test=[e for e in c['entries'] if c['folds'][e['scene_id']]==fold]
        require(not ({e['group'] for e in train}&{e['group'] for e in test}),'Outer log leakage')
        inner=folds(train,4,'inner-'+str(fold));predictions={};assign=[]
        print('Outer %d/5: 80 selector-training logs / 20 held-out logs; cross-fit candidate futures' % (fold+1),flush=True)
        for k in range(4):
            motion_train=[e['scene_id'] for e in train if inner[e['scene_id']]!=k]
            motion_test=[e['scene_id'] for e in train if inner[e['scene_id']]==k]
            require(not(set(motion_train)&set(motion_test)), 'Inner motion leakage')
            print('  motion inner %d/4: %d -> %d logs' % (k+1,len(motion_train),len(motion_test)),flush=True)
            model=motion_fit(root,c,motion_train,out/('motion_inner_%d.pt'%k),args.device)
            for sid in motion_test:
                predictions[sid]=motion_predict(model,scene_inputs(root,sid))
            assign.append(dict(train_ids=motion_train,predict_ids=motion_test))
            del model
        motion_train=[e['scene_id'] for e in train]
        model=motion_fit(root,c,motion_train,out/'motion_final.pt',args.device)
        for e in test:
            sid=e['scene_id'];predictions[sid]=motion_predict(model,scene_inputs(root,sid))
            save_npz(out/'heldout_motion'/(sid+'.npz'),predicted=predictions[sid])
        del model
        rows={e['scene_id']:dict(scene_id=e['scene_id'],group=e['group'],fold=fold,arms={}) for e in test}
        for arm in ARMS:
            print('  selector:',arm,'| fixed 100 full-batch updates',flush=True)
            fmap={}
            for e in train+test:
                sid=e['scene_id'];inp=scene_inputs(root,sid)
                future=predictions[sid] if arm=='skill' else cv_predictions(inp)
                fmap[sid]=feature_file(out,'features/'+arm,sid,inp,future,static=arm=='history')
            selector=selector_fit(root,c,motion_train,fmap,out/(arm+'.pt'),args.device)
            # Held-out gains/futures are never loaded here. Save decisions before scoring.
            for e in test:
                sid=e['scene_id'];pred=selector_predict(selector,load_npz(fmap[sid])['X'])
                chosen,subset=action(pred,e['N'])
                rows[sid]['arms'][arm]=dict(action_index=chosen,subset=list(subset),
                    predicted_gain_m=float(pred.max()) if chosen is not None else 0.)
                save_npz(out/'heldout_scores'/arm/(sid+'.npz'),predicted_gain=pred)
            del selector
        write(out/'splits.json',dict(outer_train=motion_train,outer_test=[e['scene_id'] for e in test],inner=assign))
        write(out/'actions.json',list(rows.values()))
        files={str(p.relative_to(out)).replace('\\','/'):sha(p) for p in sorted(out.rglob('*')) if p.is_file() and p!=done}
        write(done,dict(signature=c['signature'],files=files))
        all_rows.extend(rows.values());print('Completed outer fold %d/5; held-out decisions saved.'%(fold+1),flush=True)
    require(len(all_rows)==len({r['scene_id'] for r in all_rows})==100,'Held-out coverage incomplete')
    write(root/'selected_actions.json',sorted(all_rows,key=lambda x:x['scene_id']))
    write(root/'fit_complete.json',dict(signature=c['signature'],runtime=env,actions_sha256=sha(root/'selected_actions.json')))
    print('All100 out-of-fold selections saved. No held-out gain used for selection.',flush=True)

def fit_gate(root,c):
    record=read(Path(root)/'fit_complete.json')
    require(record['signature']==c['signature'] and record['actions_sha256']==sha(Path(root)/'selected_actions.json'),
            'Completed held-out decisions changed')
    for fold in range(5):
        folder=Path(root)/'folds'/str(fold);done=read(folder/'complete.json')
        require(done['signature']==c['signature'],'Fold signature differs')
        for name,h in done['files'].items():require(sha(folder/name)==h,'Fold changed before scoring: '+name)
    return read(Path(root)/'selected_actions.json')

def report(args):
    root=Path(args.output);c=verified(root);torch,_=runtime(args.device)
    selections=fit_gate(root,c);rows=[];motion=[];vae,_,_=vae_and_stats(c,args.device)
    for item in selections:
        sid=item['scene_id'];gain=scene_gains(root,sid);d=gain['D'].ravel();j=float(gain['J0'])
        row=dict(scene_id=sid,group=item['group'],fold=item['fold'],baseline_ADE=j,random_gain=float(d.mean()),
                 oracle_gain=max(0.,float(d.max())))
        for arm in ARMS:
            chosen=item['arms'][arm]['action_index'];u=0. if chosen is None else float(d[chosen])
            row[arm+'_U']=u;row[arm+'_ADE']=j-u
            row[arm+'_E_matched_swap_rate']=u-(0. if chosen is None else float(d.mean()))
            row[arm+'_abstained']=int(chosen is None)
        rows.append(row)
        inp=scene_inputs(root,sid);target=scene_targets(root,sid)
        pred=load_npz(root/'folds'/str(item['fold'])/'heldout_motion'/(sid+'.npz'))['predicted']
        cv=cv_predictions(inp);mask=target['visible']&inp['skill_eligible'][:,None]
        m=dict(scene_id=sid,current_vehicles=int(inp['skill_eligible'].sum()),visible_points=int(mask.sum()),
               complete_vehicles=int(target['complete_vehicle'].sum()))
        if mask.any():
            # Equal weight per vehicle inside each scene, not longer visible tracks.
            v=mask.any(1)
            for name,p in [('cv',cv),('skill',pred)]:
                err=np.linalg.norm(p-target['future_world'],axis=-1)
                m[name+'_ADE']=float(((err*mask).sum(1)[v]/mask.sum(1)[v]).mean())
        complete=target['complete_vehicle']
        if complete.any():
            for name,p in [('cv',cv),('skill',pred)]:
                m[name+'_complete_future_ADE']=float(np.linalg.norm(
                    p[complete]-target['future_world'][complete],axis=-1).mean())
            with torch.no_grad():
                y=tensor(target['future_local'][complete],args.device)
                recon=vae.decode(vae.encode(y)[0])
                m['VAE_reconstruction_ADE']=float(torch.linalg.vector_norm(recon-y,dim=-1).mean())
        motion.append(m)
    rng=np.random.default_rng(SEED);draws=rng.integers(0,100,(2000,100))
    save_npz(root/'tables/bootstrap_plan.npz',draws=draws)
    summary=dict(protocol=PROTOCOL,scenes=100,parents=100,baseline_ADE=float(np.mean([r['baseline_ADE'] for r in rows])),
                 own_oracle_gain=interval([r['oracle_gain'] for r in rows],draws),arms={},paired={},motion={},
                 limitation='Descriptive intervals condition on fitted cross-validation models; overlapping training folds and training uncertainty not captured. Already observed panel; one seed; unadjusted multiple comparisons.')
    for arm in ARMS:
        u=np.array([r[arm+'_U'] for r in rows]);j=np.array([r['baseline_ADE'] for r in rows])
        summary['arms'][arm]=dict(U_m=interval(u,draws),E_matched_swap_rate_m=interval([r[arm+'_E_matched_swap_rate'] for r in rows],draws),
            mean_ADE=float((j-u).mean()),ratio_of_mean_ADE_improvement=float(u.mean()/j.mean()),
            mean_scene_relative_gain=interval(u/j,draws),improved=int((u>1e-5).sum()),worsened=int((u < -1e-5).sum()),
            abstained=sum(r[arm+'_abstained'] for r in rows),worst_gain_m=float(u.min()),gain_p10_m=float(np.quantile(u,.1)),
            fold_mean_gain={str(k):float(np.mean([r[arm+'_U'] for r in rows if r['fold']==k])) for k in range(5)})
    for arm in ('history','cv'):
        summary['paired']['skill_minus_'+arm]=interval([r['skill_U']-r[arm+'_U'] for r in rows],draws)
    for key in ('cv_ADE','skill_ADE','cv_complete_future_ADE','skill_complete_future_ADE','VAE_reconstruction_ADE'):
        v=[m[key] for m in motion if key in m]
        summary['motion'][key]=dict(mean=float(np.mean(v)) if v else None,valid_scenes=len(v))
    v=[m['cv_ADE']-m['skill_ADE'] for m in motion if 'cv_ADE' in m]
    if v:
        md=np.random.default_rng(SEED).integers(0,len(v),(2000,len(v)))
        summary['motion']['cv_minus_skill_ADE']=interval(v,md)
    primary=summary['arms']['skill']['U_m']['descriptive_ci95'][0]>0
    paired=all(x['descriptive_ci95'][0]>0 for x in summary['paired'].values())
    summary['exploratory_positive_gain_signal']=bool(primary and paired)
    summary['implementation_revision']='ego_body_velocity_fix_v1_1'
    summary['motion_metric_scope']=dict(
        visible_future='cv_ADE and skill_ADE: currently visible vehicles with at least one observed future point',
        matched_complete_future='cv_complete_future_ADE, skill_complete_future_ADE and VAE_reconstruction_ADE: same complete-30-step vehicles; scene-equal means',
        reconstruction='Actual future encoded to posterior mean then decoded; offline representation diagnostic, not a deployed forecast or an ADE lower bound')
    summary['lightweight_status']='Pending measured native replay and end-to-end timing; small parameter count is not a latency guarantee'
    write(root/'tables/summary.json',summary)
    write(root/'tables/motion_per_scene.json',motion)
    with (root/'tables/selection_per_scene.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    lines=['# Skill未来辅助选择：小型探索实验','',
           '固定 SkillFormer seed20261003；Val100 按父日志五折评价；K=18；最多单替换。',
           '未来监督只在各训练折中使用；所有测试决定先落盘，再读取真实收益。',
           '以下区间为描述性区间，不包含重训不确定性，不是新的独立确认。','',
           '| 方法 | U(m)及95%区间 | 平均ADE(m) | 相对平均ADE改善 | 改善/变差/不替换 |',
           '|---|---|---|---|---|']
    for arm in ARMS:
        a=summary['arms'][arm];u=a['U_m'];lo,hi=u['descriptive_ci95']
        lines.append('| %s | %+.6f [%+.6f, %+.6f] | %.6f | %.3f%% | %d/%d/%d |' %
            (arm,u['mean'],lo,hi,a['mean_ADE'],a['ratio_of_mean_ADE_improvement']*100,a['improved'],a['worsened'],a['abstained']))
    lines+=['','## 同场景配对差']
    for name,a in summary['paired'].items():lines.append('- %s: %+.6f m，95%%描述区间 %s'%(name,a['mean'],a['descriptive_ci95']))
    lines+=['','不能把运动预测准确直接等同于下游收益；不能把未检出改善说成所有skill selector不可行。',
            '本轮检验ego训练的冻结VAE向候选车辆运动表示的迁移；行人/自行车使用CV。',
            'history/cv/skill均使用相同当前观测和相同184维打分网络。运动预测评估缺失数量见JSON。']
    (root/'tables/report.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print('\n'.join(lines),flush=True)

def native_prediction(adapter,arrays,subset):
    # No GT fields or diagnostic z_gt computation in the timed prediction path.
    import torch
    mapping=dict(agents=np.concatenate([arrays['ego'][None],arrays['pool'][list(subset)]]),matrix=arrays['matrix'])
    with torch.inference_mode():
        return adapter.pl.model.predict([mapping],adapter.model.device)

def replay(args):
    root=Path(args.output);c=verified(root);torch,env=runtime(args.device);selected=fit_gate(root,c)
    from val_r2_three_seed_v1.workflow import verify as old_verify, adapter, load_pool
    oc,op,models=old_verify(c['reference']);native=adapter(oc,models,MODEL)
    byid={e['scene_id']:e for e in op['entries']};errors=[]
    def score(arrays,subset):
        y=native_prediction(native,arrays,subset)
        gt=tensor(arrays['labels'][None,:,:2],args.device)
        return float(torch.linalg.vector_norm(y-gt,dim=-1).mean())
    # All held-out chosen actions replayed, with a baseline at every scene.
    for k,row in enumerate(selected):
        sid=row['scene_id'];arrays,meta=load_pool(Path(oc['pools'])/(sid+'.npz'));g=scene_gains(root,sid)
        j=float(g['J0']);errors.append(abs(score(arrays,tuple(range(18)))-j))
        for arm in ARMS:
            a=row['arms'][arm];ix=a['action_index'];expected=j-(0. if ix is None else float(g['D'].ravel()[ix]))
            errors.append(abs(score(arrays,tuple(a['subset']))-expected))
        require(max(errors)<=1e-5,'Native held-out replay differs from stored r1 lookup; stop')
        if k%20==0:print('Native chosen-action replay %d/100'%(k+1),flush=True)
    bysize=sorted(selected,key=lambda r:(byid[r['scene_id']]['N'],r['scene_id']))
    sampled=[bysize[0],bysize[len(bysize)//2],bysize[-1]];timings=[]
    for row in sampled:
        sid=row['scene_id'];folder=root/'folds'/str(row['fold'])
        motion=load_motion(folder/'motion_final.pt',c,args.device);sel=load_selector(folder/'skill.pt',args.device)
        arrays,_=load_pool(Path(oc['pools'])/(sid+'.npz'));inp=scene_inputs(root,sid)
        def full():
            # Count historic/current feature construction, CPU->GPU, forecast,
            # score, decision, subset assembly and native prediction. No DB I/O.
            live=dict(inp)
            live['motion']=motion_inputs(inp['pool'],inp['present'],inp['history_times'])
            live['shared']=shared_features(inp['pool'],inp['ego'],inp['present'])
            ix,subset,_=deploy_select(motion,sel,live,'skill')
            require(ix==row['arms']['skill']['action_index'],'Live selection differs from offline held-out action')
            native_prediction(native,arrays,subset)
        for _ in range(5):native_prediction(native,arrays,tuple(range(18)));full()
        base=[];end=[]
        for _ in range(30):
            torch.cuda.synchronize();start=time.perf_counter();native_prediction(native,arrays,tuple(range(18)))
            torch.cuda.synchronize();base.append((time.perf_counter()-start)*1000)
            start=time.perf_counter();full();torch.cuda.synchronize();end.append((time.perf_counter()-start)*1000)
        b95=float(np.quantile(base,.95));e95=float(np.quantile(end,.95))
        timings.append(dict(scene_id=sid,N=len(inp['pool']),baseline_p95_ms=b95,skill_pipeline_p95_ms=e95,
                            p95_relative_overhead=e95/b95-1,baseline_samples_ms=base,pipeline_samples_ms=end))
    result=dict(signature=c['signature'],runtime=env,replayed_scenes=100,maximum_error_m=max(errors),timings=timings,
                latency_target_relative_overhead=0.10,latency_target_met=all(t['p95_relative_overhead']<=.10 for t in timings),
                supplemental_model_pipeline_budget_ms=100.0,
                supplemental_model_pipeline_budget_met=all(t['skill_pipeline_p95_ms']<=100.0 for t in timings),
                supplemental_budget_scope='User/Jerry approximate 100 ms engineering reference; only three warm cached-input model pipelines measured, not complete deployed system.',
                caveat='Warm measurements on three metadata-selected pool sizes; excludes sensor acquisition/DB extraction. No production latency guarantee.')
    write(root/'tables/replay_latency.json',result)
    summary=read(root/'tables/summary.json');summary['lightweight_status']=result
    write(root/'tables/summary.json',summary)
    print('Native replay passed. Original P95 overhead target met:',result['latency_target_met'],flush=True)
    print('Supplemental 100 ms warm model-pipeline reference met:',result['supplemental_model_pipeline_budget_met'],flush=True)
    from .fix import unaffected_reproduction_audit
    unaffected_reproduction_audit(root,c)

def backup(args):
    root=Path(args.output);c=verified(root);fit_gate(root,c)
    require(read(root/'tables/replay_latency.json')['signature']==c['signature'],'Final replay missing')
    unaffected=read(root/'tables/unaffected_reproduction.json')
    require(unaffected['signature']==c['signature'] and unaffected['passed'], 'Unaffected-control reproduction missing or failed')
    archive=root.parent/'skill_future_selector_results_v1_1.tar.gz'
    if archive.exists():raise FileExistsError('Backup exists; preserve it: '+str(archive))
    with tarfile.open(archive,'w:gz') as tar:
        for path in sorted(root.rglob('*')):
            if path.is_file() and path.suffix not in ('.partial',) and path.name!='run.lock':
                tar.add(path,arcname='skill_future_selector_workspace_v1_1/'+str(path.relative_to(root)),recursive=False)
        for path in sorted(Path(__file__).parent.glob('*')):
            if path.is_file():tar.add(path,arcname='skill_future_selector_v1_1/'+path.name,recursive=False)
    print('Backup:',archive,flush=True);print('SHA256:',sha(archive),flush=True)
