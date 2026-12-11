"""Preserve verified unaffected SF/donor runs; fix empty WF legal-action lists before WF training."""
from common import *
def main():
    old=read(ROOT/'REGISTRATION_MANIFEST_v1.json');new=read(ROOT/'REGISTRATION_MANIFEST.json')
    assert old['files']['common.py']!=new['files']['common.py']
    assert all(old['files'][n]==new['files'][n] for n in PLAN['contract_files'] if n!='common.py')
    original=hashlib.sha256(''.join(old['files'][n] for n in PLAN['contract_files']).encode()).hexdigest()
    assert not list((RESULT/'deep').glob('*/WF/*/*/*/complete.json'))
    assert min(PANEL['native_N']['SF'].values())>18
    changed=[]
    for q in RESULT.rglob('complete.json'):
        r=read(q)
        if 'contract' not in r or 'files' not in r:continue
        assert r['contract']==original
        for n,h in r['files'].items():assert sha(ROOT/n)==h
        if r.get('kind'):
            assert r['model']=='SF';w,p=weight(r['train_ids'],'SF')
            assert r['positive_weight']==w and r['scene_equal_prevalence']==p
        else:assert 'motion20' in q.parts
        r['previous_verified_contract']=original;r['compatibility_fix']='zero-legal-action WF scene prevalence=0; SF domains contain no empty lists and all weights identical; motion code unchanged'
        r['contract']=contract();write(q,r);changed.append(str(q.relative_to(ROOT)))
    partial=[]
    for q in (RESULT/'deep').glob('*/*/*/*/*'):
        if q.is_dir() and q.name in [str(x) for x in PLAN['seeds']] and not (q/'complete.json').exists():
            dest=RESULT/'interrupted_pre_fix'/q.relative_to(RESULT/'deep');dest.parent.mkdir(parents=True,exist_ok=True);q.rename(dest);partial.append(str(dest.relative_to(ROOT)))
    write(RESULT/'empty_list_fix_audit.json',dict(passed=True,WF_models_completed_before_fix=0,WF_zero_action_scenes=[sid for sid,n in PANEL['native_N']['WF'].items() if n==19],preserved_verified_unaffected_runs=changed,preserved_partial_runs=partial,training_hyperparameters_changed=False,contract=contract()))
    print('EMPTY_LIST_FIX_VERIFIED',len(changed),len(partial),flush=True)
if __name__=='__main__':main()
