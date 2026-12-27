"""Not connected to either launcher. Future guard for a separately authorized
co-tenant AFTER actual MTR release. It cannot authorize a launch or waive HP.
No O measurement exists yet. Missing bounds must keep the shared path closed.
"""
from .server23 import GPU,RUN,need,digest
def check_shared(policy,snapshot,phase,own_pid,authenticated):
    # Trusted operator attests complete cost envelope, no unannounced arrivals,
    # exact allowed process identities and fresh memory observations in bytes.
    need(authenticated.verify_shared_amendment(policy,snapshot,phase) is True)
    need(digest(policy['amendment']) and policy['run']==RUN and policy['gpu']==snapshot['gpu']==GPU)
    need(policy['mtr06_accepted_and_released'] is True and policy['hp07_clear'] is True)
    need(policy['continuous_slot'] is True and policy['no_unbounded_growth'] is True)
    need(phase in ('before_stage','after_stage','intent','pre_order','final_order'))
    seen=snapshot['processes']
    need(len({r['pid'] for r in seen})==len(seen))
    if phase=='final_order':
        need(type(own_pid) is int and own_pid>1 and authenticated.verify_this_order(own_pid,snapshot) is True)
        need(sum(r['pid']==own_pid for r in seen)==1)
    else:need(own_pid is None)
    def key(r):return (r['pid'],r['starttick'],r['uid'],r['receipt'])
    peers={key(r):r for r in policy['peers']}
    live={key(r):r for r in seen if r['pid']!=own_pid}
    need(len(peers)==len(policy['peers'])>0 and live.keys()==peers.keys())
    need(all(digest(p['receipt']) and p['role'] not in ('MTR06','HP07','WF-O') for p in peers.values()))
    def positive(x):
        need(type(x) is int and x>0)
        return x
    margin=positive(policy['other_costs_and_reserve'])
    wf=positive(policy['wf_full_process_peak_bound'])
    need(digest(policy['bound_evidence']))
    for k,r in live.items():
        left=positive(peers[k]['hard_peak_bound'])-positive(r['used'])
        need(left>=0)
        margin+=left
    if phase=='final_order':
        need(positive(next(r['used'] for r in seen if r['pid']==own_pid))<=wf)
    else:margin+=wf
    need(positive(snapshot['free'])>margin)
    return True
