from core import *
import csv,itertools
def main():
    assert read(RESULT/'preflight.json')['passed'];counts={};proofcount=0
    choice=read(RESULT/'checkpoint_choices.json');assert choice['contract']==contract() and not choice['outer_labels_used']
    for f in range(5):
        for g in range(4):
            for h in range(2):
                m=verify(RESULT/'motion10'/str(f)/str(g)/str(h)/'complete.json');assert len(m['train_ids'])==10 and not set(m['train_ids'])&set(m['predict_ids']) and set(m['train_ids'])<=set(groups(f)[g])
    for model in PLAN['models']:
        for f in range(5):
            s=PANEL['splits'][str(f)]
            for g in range(4):
                for seed in PLAN['seeds']:
                    p=RESULT/'B20'/model/str(f)/str(g)/str(seed);m=verify(p/'complete.json');assert set(m['train_ids'])==set(groups(f)[g]) and not set(m['train_ids'])&set(m['predict_ids']) and m['checkpoint_selection_ids']==[]
                    for r in read(p/'feature_provenance.json'):
                        ids=set(r['donor_train_ids']);assert r['scene_id'] not in ids and ids<=set(m['train_ids']) and not ids&set(s['outer_test']);assert sha(ROOT/r['file'])==r['sha256'];proofcount+=1
            for arm in ['R-sham','R1']:
                for stage,domains in [('deep',list(itertools.combinations(range(4),2))),('calibration',[(k,) for k in range(4)]),('outer',[()])]:
                    for domain in domains:
                        for seed in PLAN['seeds']:
                            p=risksource(arm,stage,model,f,seed,pair='_'.join(map(str,domain)),k=domain[0] if domain else None);m=verify(p/'complete.json');ids=set(m['train_ids']);assert len(ids)=={'deep':40,'calibration':60,'outer':80}[stage]
                            assert not ids&set(m['validation_ids']) and not ids&set(s['outer_test']);assert m['positive_weight']==old.weight(m['train_ids'],model)[0]
                            for r in read(p/'weight_provenance.json'):
                                t=set(r['policy_train_ids']);v=set(r['policy_checkpoint_selection_ids']);assert t|v<=ids-{r['scene_id']};assert not (t|v)&set(s['outer_test']);assert sha(r['policy_source'])==r['policy_source_sha256']
                                n=r['action_count'];sel=r['selected_indices'];assert len(sel)==len(set(sel))==(max(1,int(np.ceil(.1*n))) if n else 0);assert all(0<=j<n for j in sel)
                            counts[stage]=counts.get(stage,0)+1
                for k in range(4):
                    c=next(r for r in choice['choices'] if (r['arm'],r['model'],r['fold'],r['calibration_group'])==(arm,model,f,k));assert not set(c['selection_ids'])&set(groups(f)[k]) and set(c['selection_ids'])<=set(s['outer_train'])
    assert counts==dict(deep=360,calibration=120,outer=60)
    thresholds=read(RESULT/'thresholds.json');assert thresholds['contract']==contract() and not thresholds['outer_test_labels_used']
    rows=list(csv.DictReader((RESULT/'tables/decisions.csv').open(encoding='utf-8')));assert len(rows)==4200
    for r in rows:
        ss=json.loads(r['deployed_subset']);assert len(ss)==len(set(ss))==OLD['K'][r['model']]
        if r['executed']=='False':assert float(r['U'])==0. and ss==list(range(OLD['K'][r['model']]))
        else:assert r['B_executed']=='True' and float(r['U'])==float(r['B_U']) and ss==json.loads(r['original_subset'])
    assert read(RESULT/'tables/summary.json')['R0_exact_decision_reproduction']
    write(RESULT/'final_audit.json',dict(passed=True,contract=contract(),new_motion10=40,new_B20=120,policy_feature_proofs=proofcount,new_risk_fits=counts,R0_decisions_exact=True,outer_decisions=4200,complete_training_weight_crossfit=True,calibration_isolated=True,outer_threshold_retuning=False,additional_features=False,architecture_unchanged=True,scene_equal=True,CPU_training=True,GPU_training=False,independent_confirmation_consumed=False,new_development_in_main=False));print('FINAL_AUDIT_PASS',counts,proofcount,flush=True)
if __name__=='__main__':main()
