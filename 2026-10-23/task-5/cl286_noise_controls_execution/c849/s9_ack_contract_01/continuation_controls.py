"""Offline checks of the actual continuation selector; none calls CT.main, SSH or subprocess."""
import copy
import datetime
from driver_contract import OLD,HERE,S8,S7,need,read_prior,prior_state,select_arguments,require_time,current_equals_prior,authority,row,sha,obj
CHECKS=[]

def positive(label,observed,expected):
    need(observed==expected,label)
    CHECKS.append(dict(name=label,expected=expected,observed=observed,disposition='accepted'))

def reject(label,fn,*args):
    try:fn(*args)
    except ValueError as exc:
        need(str(exc)==label,'wrong negative disposition: '+str(exc))
        CHECKS.append(dict(name=fn.__name__,expected=label,observed=str(exc),disposition='rejected'))
        print('EXPECTED_REFUSAL',label); return
    raise AssertionError('unrejected '+label)

def main():
    prior=read_prior()
    w=prior['witness']
    original=obj(OLD/'PREPARED.json')
    launch=obj(OLD/'task/truth_run_01/remote_launch.json')
    init=obj(OLD/'records/initial_copy.json')
    baseline=sha(S8/'SYNTHETIC_BASELINE.md')
    altered=dict(original);altered['bindings_sha256']='0'*64
    reject('prior run identity',prior_state,w,altered,launch,init,baseline)
    missing=dict(w);del missing['roles']
    reject('missing first-generation evidence',prior_state,missing,original,launch,init,baseline)
    reject('initial restart or wrong F4a generation',select_arguments,'F4a',1,[],prior)
    positive('future F4a argv',select_arguments('F4a',2,[],prior),['--continue','truth_run_01'])
    positive('adopted original baseline',prior['initial'],2)
    positive('adopted request history',sorted(prior['requests']),[launch['request']])
    for name in ('F4b','F4c','F4d','F4e','F4old'):
        positive(name+' initial action',select_arguments(name,1,[],None),[])
    positive('unchanged saved witness',current_equals_prior(w,w),None)
    live=copy.deepcopy(w);live['exit_checks'][-1]['pid']=True
    reject('fresh F4a process not quiescent',current_equals_prior,w,live)
    changed=copy.deepcopy(w);changed['spawns'].append('A3')
    reject('fresh F4a prior evidence differs',current_equals_prior,w,changed)
    a=obj(S7/'APPROVAL.json')
    end=datetime.datetime.fromisoformat(a['expires_at_utc'])
    within=end-datetime.timedelta(microseconds=1)
    positive('within original window',require_time(a,within),None)
    reject('original approval time window',require_time,a,end)
    reject('missing or unbound future authorization',authority,HERE/'ABSENT_FUTURE_APPROVAL_CONTROL.json','0'*64,HERE/'LOCAL_CONTINUATION_S9.json',within)
    result={'passed':True,'checks':CHECKS,'prior_generation':1,'first_future_generation':2,'prior_nonce':sorted(prior['requests']),'original_initial_number':prior['initial'],'first_action':['--continue','truth_run_01'],'current_execution':'offline controls only'}
    import json
    with (HERE/'records/CONTINUATION_CONTROLS.json').open('x',encoding='utf8') as f:json.dump(result,f,indent=2)
    print('S9_CONTINUATION_CONTROLS_PASS',json.dumps(result))

if __name__=='__main__':
    main()
