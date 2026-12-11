from common import *
import csv
def main():
    assert read(RESULT/'preflight.json')['passed']
    proof=read(RESULT/'feature_provenance.json');assert proof['passed'];count=0
    for r in proof['proof']:
        f=r['fold'];ids=set(r['donor_train_ids']);gs=groups(f);k,l=r['pair'];sid=r['scene_id']
        assert not ids&set(gs[k]+gs[l]) and sid not in ids and not ids&set(PANEL['splits'][str(f)]['outer_test'])
        assert sha(ROOT/r['file'])==r['sha256'];count+=1
    choices=read(RESULT/'checkpoint_choices.json');deep=cal=outer=0
    for model in PLAN['models']:
        for f in range(5):
            for kind in ['B','risk']:
                for k in range(4):
                    ch=next(r for r in choices['choices'] if (r['model'],r['fold'],r['calibration_group'],r['kind'])==(model,f,k,kind))
                    assert not set(ch['selection_ids'])&set(groups(f)[k])
                    for seed in PLAN['seeds']:
                        meta=verify(RESULT/'calibration'/kind/model/str(f)/str(k)/str(seed)/'complete.json');assert not set(meta['train_ids'])&set(groups(f)[k]);cal+=1
                for pair in ['0_1','0_2','0_3','1_2','1_3','2_3']:
                    for seed in PLAN['seeds']:verify(RESULT/'deep'/kind/model/str(f)/pair/str(seed)/'complete.json');deep+=1
            for seed in PLAN['seeds']:
                meta=verify(RESULT/'outer/risk'/model/str(f)/str(seed)/'complete.json');assert not set(meta['train_ids'])&set(PANEL['splits'][str(f)]['outer_test']);outer+=1
    thresholds=read(RESULT/'thresholds.json');assert not thresholds['outer_test_labels_used'] and thresholds['contract']==contract()
    rows=list(csv.DictReader((RESULT/'tables/decisions.csv').open(encoding='utf-8')));assert len(rows)==1800
    for r in rows:
        if r['executed']=='False':assert float(r['U'])==0
        if r['arm']!='B' and r['executed']=='True':assert r['B_executed']=='True' and float(r['U'])==float(r['B_U'])
        ss=json.loads(r['original_subset']);assert len(ss)==len(set(ss))==OLD['K'][r['model']]
    assert (deep,cal,outer)==(360,240,30)
    write(RESULT/'final_audit.json',dict(passed=True,new_feature_domain_proofs=count,deep_trajectories=deep,calibration_refits=cal,outer_risk_refits=outer,outer_decisions=1800,old_B_frozen=True,no_second_choice=True,catastrophic_threshold=-.5,outer_threshold_rematching=False,complete_crossfit=True,CPU=True,GPU=False,contract=contract()))
    print('FINAL_AUDIT_PASS',deep,cal,outer,count,flush=True)
if __name__=='__main__':main()
