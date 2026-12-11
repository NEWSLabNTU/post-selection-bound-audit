"""Offline only: original saved decisions, inert authorization, completeness and stale-root controls."""
from copy import deepcopy
import datetime as dt
import hashlib
import json
from pathlib import Path
import target_entry as entry
from closeout_logic import require_outcome

HERE=Path(__file__).resolve().parent
S12=HERE.parents[1]/'s12_main_local_01'
def summary(planned,observed,completed,first):
    return completed and first is None and list(planned)==[row['case'] for row in observed] and all(row['expected']==row['observed'] for row in observed)
def main():
    cfg=json.loads((HERE/'TARGET_CONFIG.json').read_bytes())
    assets={n:hashlib.sha256((HERE/n).read_bytes()).hexdigest() for n in entry.ASSETS}
    now=dt.datetime(2001,1,1,12,tzinfo=dt.timezone.utc)
    good=dict(approved=True,purpose='S13 attended synthetic main witness',assets=assets,
              attempt_path=cfg['attempt_path'],staging_path=cfg['staging_path'],interpreter=cfg['interpreter'],modes=cfg['modes'],
              attendant=dict(pid=234,uid=1000,boot_id='inert',start_ticks=101),
              not_before_utc='2001-01-01T11:00:00+00:00',expires_at_utc='2001-01-01T13:00:00+00:00')
    mutations={'absent':(None,'inactive authority'),'expired':({'expires_at_utc':'2001-01-01T11:30:00+00:00'},'authority window'),
               'wrong entry':({'assets':dict(assets,**{'target_entry.py':'0'*64})},'authority asset hashes'),
               'wrong path':({'attempt_path':entry.BUNDLE+'/cases/F4main'},'authority path')}
    saved_modes=('positive','forbidden_access','helper_failure','publication','stalled_child')
    planned=['inert approval',*mutations,*saved_modes,'missing witness','wrong native cause','malformed native receipt',
             'occupied actual extraction destination','incomplete prefix','failure retention']
    rows=[]
    def observe(label,expected,actual):
        row=dict(case=label,expected=expected,observed=actual);rows.append(row);print(json.dumps(row),flush=True)
        if actual!=expected:raise AssertionError(row)
    def refusal(label,wanted,fn):
        try:fn()
        except ValueError as exc:observe(label,wanted,str(exc))
        else:observe(label,wanted,'accepted')
    completed=False;first=None
    try:
        entry.validate_authority(good,cfg,assets,now)
        observe('inert approval','admitted','admitted')
        for label,(patch,reason) in mutations.items():
            a=None if patch is None else dict(good,**patch)
            refusal(label,reason,lambda:entry.validate_authority(a,cfg,assets,now))
        records={}
        for mode in saved_modes:
            d=S12/'cases'/mode/'F4main/main_witness'
            closed=json.loads((d/'closeout.json').read_bytes())
            present=(d/'child_auth.json').is_file()
            stage=json.loads((d/'child_trace.json').read_bytes())['stage']
            observe(mode,True,require_outcome(mode,closed,present,stage))
            records[mode]=closed
        refusal('missing witness','positive ownership/witness/transport',lambda:require_outcome('positive',records['positive'],False,'positive'))
        for name,replace in [('wrong native cause','unrelated'),('malformed native receipt',None)]:
            c=deepcopy(records['helper_failure'])
            if replace is None:c['transport']['payload'].pop('error')
            else:c['transport']['payload']['error']=replace
            refusal(name,'missing or wrong-cause native receipt',lambda:require_outcome('helper_failure',c,False,'helper_failure'))
        refusal('occupied actual extraction destination','occupied attempt destination',lambda:entry.exclusive_install(HERE,{}))
        observe('incomplete prefix',False,summary(planned,rows,False,None))
        observe('failure retention',False,summary([x['case'] for x in rows],rows,True,'preserved primary error'))
        completed=True
    except BaseException as exc:
        first={'type':type(exc).__name__,'message':str(exc)}
        raise
    finally:
        passed=summary(planned,rows,completed,first)
        with (HERE/'AUTH_EVIDENCE_RESULT.json').open('x',encoding='utf8') as f:
            json.dump(dict(passed=passed,completed=completed,first_error=first,planned=planned,rows=rows),f,indent=2)
    if not passed:raise ValueError('incomplete acceptance')
if __name__=='__main__':main()
