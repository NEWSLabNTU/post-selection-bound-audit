"""Postfit selected-dangerous supervision and memorization audit, all arms same policies."""
from core import *

def main():
    choices=read(RESULT/'checkpoint_choices.json');out=[];probes=[]
    for path in sorted(RESULT.glob('**/R1/**/complete.json')):
        meta=read(path);stage=meta['stage'];model=meta['model'];f=meta['fold'];seed=meta['seed'];excluded=meta['excluded_groups'];base=path.parent
        proof={r['scene_id']:r for r in read(base/'weight_provenance.json')};support=read(base/'training_support.json')
        for arm in PLAN['arms']:
            source=risksource(arm,stage,model,f,seed,pair='_'.join(map(str,excluded)),k=excluded[0] if excluded else None);verified=verifyrisk(source,arm)
            assert set(verified['train_ids'])==set(meta['train_ids'])
            rows=read(source/'training_support.json') if arm!='R0' else support
            armproof={r['scene_id']:r for r in read(source/'weight_provenance.json')} if arm!='R0' else proof
            assert {r['scene_id'] for r in rows}==set(meta['train_ids'])
            cat_mass=[];top_mass=[];cat_ids=[];top_ids=[];near_ids=[];near_in_noop=[]
            for r in rows:
                sid=r['scene_id'];record=proof[sid];n=record['action_count'];d=gain(model,sid);assert len(d)==n
                if (d<-.5).any():cat_ids.append(sid)
                if r['crossfit_Top1_cat']:top_ids.append(sid)
                if arm=='R0':
                    mass=float(np.mean(d<-.5)) if n else 0.;selected=record['selected_indices'];qtop=1/n if n else 0.
                else:
                    selected=armproof[sid]['selected_indices']
                    mass=r['cat_probability_mass'];qtop=(.5/n + (.5/len(selected) if r['crossfit_Top1_index'] in selected else 0.)) if n else 0.
                if n and (d[selected]<-.5).any():
                    near_ids.append(sid)
                    if not r['crossfit_B_exec']:near_in_noop.append(sid)
                cat_mass.append(mass);top_mass.append(qtop if r['crossfit_Top1_cat'] else 0.)
            out.append(dict(model=model,arm=arm,stage=stage,fold=f,seed=seed,excluded_groups=excluded,train_scenes=len(rows),any_cat_scenes=cat_ids,crossfit_selected_cat_scenes=top_ids,emphasized_cat_scenes=near_ids,emphasized_cat_in_B_noop_scenes=near_in_noop,mean_cat_loss_mass=float(np.mean(cat_mass)),mean_selected_cat_loss_mass=float(np.mean(top_mass)),R0_emphasized_set_is_R1_diagnostic_reference=arm=='R0'))
            steps=[100,1000] if stage=='deep' else [choices['outer_steps'][arm][model][str(f)]] if stage=='outer' else [next(v['step'] for v in choices['choices'] if (v['arm'],v['model'],v['fold'],v['calibration_group'])==(arm,model,f,excluded[0]))]
            for step in steps:
                danger=[]
                for r in rows:
                    if r['crossfit_Top1_cat']:
                        score=npz(source/str(step)/'train'/(r['scene_id']+'.npz'))['scores'];danger.append(dict(scene_id=r['scene_id'],D=r['crossfit_Top1_D'],risk_logit=float(score[r['crossfit_Top1_index']])))
                probes.append(dict(model=model,arm=arm,stage=stage,fold=f,seed=seed,excluded_groups=excluded,step=step,train_selected_cat_count=len(danger),raw_logit0_recall=float(np.mean([r['risk_logit']>0 for r in danger])) if danger else None,train_cat_rows=danger,in_sample_risk_diagnostic=True))
    summary=[]
    for model in PLAN['models']:
        for stage in ['deep','calibration','outer']:
            for arm in PLAN['arms']:
                rr=[r for r in out if (r['model'],r['stage'],r['arm'])==(model,stage,arm)]
                summary.append(dict(model=model,stage=stage,arm=arm,fits=len(rr),unique_any_cat_scenes=len({s for r in rr for s in r['any_cat_scenes']}),unique_crossfit_selected_cat_scenes=len({s for r in rr for s in r['crossfit_selected_cat_scenes']}),unique_emphasized_cat_scenes=len({s for r in rr for s in r['emphasized_cat_scenes']}),unique_emphasized_cat_in_B_noop_scenes=len({s for r in rr for s in r['emphasized_cat_in_B_noop_scenes']}),mean_cat_loss_mass=float(np.mean([r['mean_cat_loss_mass'] for r in rr])),mean_selected_cat_loss_mass=float(np.mean([r['mean_selected_cat_loss_mass'] for r in rr]))))
    assert len(out)==990 # (180 deep +120 calibration +30 outer) R1 domains, times 3 objectives.
    write(RESULT/'tables/support_audit.json',dict(summary=summary,per_fit=out,train_selected_cat_probes=probes,no_new_independent_training_scenes=True,no_rule_changes=True,R0_uses_identical_crossfitted_B_policy_for_diagnostics=True,classification_logit0_is_not_deployment_threshold=True))
    with (ROOT/'实验结果.md').open('a',encoding='utf-8') as h:
        h.write('\nSelection-conditioned监督量审计：\n\n')
        for r in summary:
            if r['stage']=='outer':h.write(f"- {r['model']} {r['arm']}: any-cat独立scene={r['unique_any_cat_scenes']}，cross-fitted B Top1-cat独立scene={r['unique_crossfit_selected_cat_scenes']}，mean selected-cat loss mass={r['mean_selected_cat_loss_mass']:.6f}，mean all-cat loss mass={r['mean_cat_loss_mass']:.6f}。\n")
        h.write('\n这里只改变已有scene的loss质量分配；重复fold、seed、action不构成新独立监督。R0的nearTop集合仅作为同一B策略上的诊断参考，并未用于R0训练。训练内危险Top1拟合探针见support_audit.json，不得将固定logit0的分类诊断当成veto阈值。\n')
    print('SUPPORT_AUDIT_COMPLETE',len(out),flush=True)

if __name__=='__main__':main()
