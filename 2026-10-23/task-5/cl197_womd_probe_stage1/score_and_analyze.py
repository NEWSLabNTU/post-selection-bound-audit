"""WOMD truth adapter plus bound scoring, CL152 descriptives and CL172 fits."""
import os,sys,time,json,pickle,copy,hashlib,importlib.util,math
import numpy as np
from cl197_runtime import *
from cl131 import cache_build as CB, scoring as SC

def import_bound(name,path,want):
    assert sha(path)==want,'STOP: bound analysis module mismatch '+str(path)
    spec=importlib.util.spec_from_file_location(name,path);mod=importlib.util.module_from_spec(spec)
    sys.modules[name]=mod;spec.loader.exec_module(mod);return mod

def truth_native(path,seed,index):
    # Both completed ledgers are verified before any future-value read.
    require('all_ledger','shared')
    for s in SEEDS:require('ledger',s)
    log=OUT/('WOMD_TRUTH_ACCESS_%d.jsonl'%seed)
    with log.open('a') as f:
        f.write(json.dumps(dict(time=now(),file=str(path),purpose='CL197 scoring only; native center_gt frames21-50',seed=seed,window_index=index))+'\n')
        f.flush();os.fsync(f.fileno())
    # Native data class supplies the exact same centre transform used for inputs.
    sys.path.insert(0,'/home/thsxw/cl131/cl196_womd_stage0')
    import window_candidates_stage0_v2 as ST
    conf=ST.OmegaConf.load(UR/'unitraj/configs/config.yaml');method=ST.OmegaConf.load(UR/'unitraj/configs/method/autobot.yaml')
    conf.method=method;conf=ST.OmegaConf.merge(conf,method)
    conf.only_train_on_ego=True;conf.max_num_agents=15;conf.past_len=21;conf.future_len=60
    conf.remove_outliers=False;conf.load_data_workers=1;conf.debug=True
    dataset=ST.Stage0Dataset(conf,is_validation=True);dataset.starting_frame=0
    with Path(path).open('rb') as f:scene=pickle.load(f)
    output=dataset.process(dataset.preprocess(scene))
    assert len(output)==1
    return output[0]['center_gt_trajs'],output[0]['center_gt_trajs_mask']

def score(seed,rows):
    start=time.monotonic();require('all_ledger','shared')
    DESC=import_bound('cl152_desc',OUT/'code/cl152_desc.py','072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59')
    ES=SC.load_ego_scorer(str(OUT/'code/scorer'))
    directory=OUT/('scores_%d'%seed);directory.mkdir(exist_ok=True);(directory/'w').mkdir(exist_ok=True)
    ledger=OUT/('ledger_%d'%seed);records=load(ledger/'INDEX.json');assert len(records)==len(rows)
    for processed,(r,lr) in enumerate(zip(rows,records)):
        k=int(r['window_index'])
        assert k==lr['window_index'],'STOP: ledger/cache window indices differ'
        stop_check();meta,ca=CB.load_window(str(OUT/'cache'),r)
        p=ledger/lr['file'];assert sha(p)==lr['sha256'],'STOP: ledger checksum'
        output_path=directory/'w'/('%06d.json'%k)
        if output_path.exists():
            completed=load(output_path)
            assert completed['ledger_sha256']==lr['sha256'],'STOP: scored chunk binding mismatch'
            continue
        with np.load(p,allow_pickle=False) as z:
            arrays={key:z[key] for key in ['traj','probs','top1','a_type','o_slot','i_index']}
            side=json.loads(bytes(z['side_json']).decode());order_traj=z['order_traj'];order_probs=z['order_probs']
        gt,mask=truth_native(meta['source_file'],seed,k)
        m30=np.asarray(mask)[:30]
        actions,wrow=SC.score_window(ES,arrays,side,gt,mask)
        assert actions is not None and wrow['scorable']
        feats={f:ca[f] for f in ['feat_dist_t0_m','feat_cur_valid']}
        desc,checks=DESC.window_row(ES,arrays,side,meta,feats,gt,mask,actions,{meta['vehicle_day']:'WOMD'},set())
        assert abs(desc['H_top1']-wrow['H_w_mm'])<=1e-9
        ref=ES.RP.references(ca['s0_obj_trajs'][0,:,:2],ca['s0_obj_trajs_mask'][0])
        cv=ES.ade(ref['cv'],np.asarray(gt,dtype=float),m30) if ref['available'] else None
        order_ade=[ES.multimodal_metrics(tr,pr,gt,m30)['top1_ade'] for tr,pr in zip(order_traj,order_probs)]
        # All truth-dependent numerical work occurs here. Later analysis uses only stored losses.
        record=dict(window_index=k,ledger_sha256=lr['sha256'],desc=desc,checks=checks,cv=cv,cv_available=ref['available'],
            cv_lag_frames=ref.get('lag_frames'),J=[float(a['J_top1_mm']) for a in actions],order_J=order_ade,
            actions=actions)
        save(output_path,record)
        if (processed+1)%100==0:print('SCORE',processed+1,flush=True)
    summary=dict(windows=len(rows),elapsed_s=time.monotonic()-start)
    save(directory/'SUMMARY.json',summary)
    done('score',seed,[directory/'SUMMARY.json',OUT/('WOMD_TRUTH_ACCESS_%d.jsonl'%seed)],summary['elapsed_s'])

def analyze(seed):
    start=time.monotonic();require('score',seed)
    assert sha(OUT/'code/cl172_analysis.py')=='60965bf642cfe674b2268a7f3ab4c124f09b9b0658bae2557cbe2172f7ee6b0f'
    assert sha(OUT/'code/cl172_sampler.py')=='e4afc1bb0156cb2c395bb818ec3bb036c5ed1d3eedc1bf063f015c3712399d08'
    assert sha(OUT/'code/cl155_posthoc.py')=='4ae24d7d31d4bcfb439c609bb118b48a79329ebad95acb7bfdeb146875495640'
    from statistics_core import additive,candidate_alignment,label_values,bootstrap
    windows=[json.loads(s) for s in (ROOT/'stage0/windows.jsonl').read_text().splitlines()]
    included=load(OUT/'INCLUDED_WINDOW_INDICES.json')
    label_path=ROOT/'stage0/label_join_details.json'
    assert sha(label_path)=='fdd3baa92941d98e67d9c9efdfd9dd745f12802bb996f260e538eb37ba029bb3'
    labels={r['scenario_id']:set(r['selected']) for r in load(label_path)}
    cuts=load(OUT/'INPUT_SUMMARY.json')['history_valid_tertiles'];out=[]
    counts=dict(windows=0,L0=0,L_ge_2=0,L_ge_32=0,annotated=0,full_fit_undefined=0,
        holdout_unavailable=0,holdout_undefined=0,swap_abstention=0,deletion_abstention=0,
        annotated_fit_windows=0,annotated_fit_swap_abstention=0,annotated_fit_deletion_abstention=0,
        cv_unavailable=0)
    for processed,k in enumerate(included):
        w=windows[k]
        stop_check();record=load(OUT/('scores_%d'%seed)/'w'/('%06d.json'%k));d=record['desc']
        J=np.array(record['J']);n=w['context_occupancy'];L=w['L']
        deletions=J[0]-J[1:1+n];D=(J[0]-J[1+n:]).reshape(14,L) if L else np.zeros((14,0))
        best=tuple(map(int,np.unravel_index(int(np.argmax(D)),D.shape))) if L and D.max()>0 else None
        oj=J[0]-np.array(record['order_J'])
        row=dict(window_index=k,L=L,n_occ=n,E=d['S0_top1'],H=d['H_top1'],Hdel=d['Hdel_top1'],
            Hdelall=d['Hdelall_top1'],Hcomb=d['Hcomb_top1'],W=d['W_top1'],random_swap=d['E_rand'],
            boundary=d['b_D'],boundary_absolute=d['b_absD'],CV=record['cv'],
            model_minus_CV=None if record['cv'] is None else d['S0_top1']-record['cv'],
            order_mean=float(oj.mean()) if n else None,order_absolute_mean=float(np.abs(oj).mean()) if n else None,
            order_max=float(oj.max()) if n else None,swap_best=d['H_top1'])
        av,fit=additive(D,k);row.update(av);row.update(candidate_alignment(D,deletions,k))
        row.update(label_values(w,labels.get(w['scenario_id']),fit,cuts,k,D,deletions,best,L>0))
        out.append(row);counts['windows']+=1;counts['L0']+=int(L==0);counts['L_ge_2']+=int(L>=2)
        counts['L_ge_32']+=int(L>=32);counts['annotated']+=int(w['scenario_id'] in labels)
        counts['full_fit_undefined']+=int(L>=2 and av['R2'] is None)
        counts['holdout_unavailable']+=int(av.get('holdout_unavailable',0));counts['holdout_undefined']+=int(av.get('holdout_undefined',0))
        counts['swap_abstention']+=int(best is None);counts['deletion_abstention']+=int(not L or not len(deletions) or deletions.max()<=0)
        counts['cv_unavailable']+=int(record['cv'] is None)
        if w['scenario_id'] in labels and fit is not None:
            counts['annotated_fit_windows']+=1
            counts['annotated_fit_swap_abstention']+=int(best is None)
            counts['annotated_fit_deletion_abstention']+=int(deletions.max()<=0)
        if (processed+1)%250==0:print('ANALYSIS',processed+1,flush=True)
    save(OUT/('per_window_%d.json'%seed),out)
    stats=bootstrap(out)
    denom=324.95481599264366 if seed==20261007 else 316.0639528117274
    stats['E_over_nuPlan']=dict(value=stats['E']['mean']/denom,ci95=[v/denom for v in stats['E']['ci95']],n=len(out))
    diagnostic=stats['model_minus_CV']['ci95']
    passed=diagnostic is not None and diagnostic[1]<0
    summary=dict(seed=seed,counts=counts,original_windows=5954,excluded_windows=5954-len(included),history_valid_tertiles=cuts,stats=stats,numpy_version=np.__version__,python_version=sys.version,
        domain_diagnostic_pass=passed,diagnostic_scope_n=stats['model_minus_CV']['n'],
        interpretation='通过域外诊断' if passed else '未通过域外诊断，不作判读',elapsed_s=time.monotonic()-start)
    save(OUT/('summary_%d.json'%seed),summary)
    done('stats',seed,[OUT/('summary_%d.json'%seed)],summary['elapsed_s'])
