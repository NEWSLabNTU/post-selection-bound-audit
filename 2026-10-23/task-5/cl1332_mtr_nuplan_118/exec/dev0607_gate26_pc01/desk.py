"""Pure data decisions for paper review; no I/O, no launch or approval primitive."""
from prepare import STEPS,PARENTS,F,sha,H
import re
class Hold(Exception): pass
def need(ok,k):
    if not ok: raise Hold(k)
def digest(x):return type(x) is str and re.fullmatch(H,x) is not None
def intact(current,expected):
    need(current.keys()==expected.keys() and all(sha(b)==expected[n] for n,b in current.items()),'bytes')
def history(old,new):
    for field in ('path','size','mtime_s'):
        need(field in new and field in old and type(new[field]) is type(old[field]) and new[field]==old[field],'history.'+field)
def budget(mode):
    # Planning assumptions only, bytes. Control, shared log increment and exit on home in the example.
    both=2*(2563170*4096+2915*4096) if mode=='score' else 0
    main=both+(2*2563170*2048 if mode=='score' else 0)+2**28
    return dict(primary=main,backup=both+2**28,control=2**26)
def volumes(s,mode):
    v=s['volumes']
    need(s['fresh'] is True,'stale')
    for k in PARENTS:
        m=v[k]
        need(m['resolved']==PARENTS[k] and m['writable'] is True and m['dev'] and m['device_id'],'parent')
        need(all(type(m[n]) is int and m[n]>=0 for n in ('free','pending','writes','extra')),'load')
    need(all(v['home'][f]!=v['evo'][f] for f in ('dev','device_id')),'device')
    need(v['home']['free']>=200_000_000_000,'floor')
    cost=budget(mode)
    net={k:m['free']-m['pending']-m['extra']-(cost['control'] if k=='home' else 0) for k,m in v.items()}
    ok=[k for k,other in [('home','evo'),('evo','home')] if net[k]>=cost['primary'] and net[other]>=cost['backup']]
    need(ok,'capacity')
    return min(ok,key=lambda k:(v[k]['writes'],-net[k],k))
def projection(x):
    need(set(x)=={'passed_count','sha256'} and type(x['passed_count']) is int and x['passed_count']>=0 and digest(x['sha256']),'export')
    return x['passed_count'],x['sha256']
def reconcile(i,ref,r):
    score=i%2==1
    use='scoring' if score else F
    need(r['step']==STEPS[i] and r['seed']==ref['seed'] and r['purpose']==use and r['formal']==ref['formal']['sha256'] and r['cert']==(ref['certificate']['sha256'] if score else None),'identity')
    need(r['external_exit']==(STEPS[i],r['request'],0) and digest(r['request']) and r['observed_exit'] is True,'exit')
    number=r['station']
    need(type(number) is int and number>0 and r['custody']==number==r['reserved']==r['access']==r['end'] and r['chain_ok'] is True,'log')
    need(r['opened'] is True and r['usable'] is True and r['actual_h5']==ref['h5']['sha256'] and r['closure']=='closed','opened')
    need(r['reads']==r['distinct']==(2915 if score else 795) and r['support_ok'] is True,'count')
    need(r['failure_inventory']==[],'failure')
    if score:
        need(r['events']==['formal_committed','formal_radii_completed','certificate_committed','certificate_f3_committed'] and r['write_failures']==[],'events')
        for role in ('formal','certificate'):
            z=r[role+'_check']
            need(z['status']=='passed' and z['ledger']==ref[role]['sha256'] and z['files_verified'] is True and z['invalid_absent'] is True,'receipt.'+role)
            need(z['radius_status']=='passed' and z['radius_ledger']==z['ledger'] and z['radius_input']==z['receipt'] and digest(z['radius_digest']) and z['radius_verified'] is True,'radius.'+role)
            need(z['receipt']==r['copies'][role][0],'pair.'+role)
        need(r['formal_event_receipt']==r['formal_check']['receipt'],'formal_event')
        need(r['cert_description_complete'] is True,'certificate_f3')
    else:
        need(r['passed'] is True and r['registered_comparisons_valid'] is True and r['split']=='dev' and r['identity']==ref['a1_identity'] and r['constructed'] is False and r['rehearsal_list'] is False,'f3')
    for role in (('formal','certificate','certificate_f3') if score else ('f3',)):
        pair=r['copies'][role]
        need(len(pair)==2 and digest(pair[0]) and pair[0]==pair[1],'copies.'+role)
    projection(r['outbound'])
def review(i,s,archive,refs):
    need(0<=i<4 and len(archive)==i,'order')
    need(s['exclusive'] is True and s['womd_clear'] is True and s['log_reconciled'] is True,'slot')
    need(s['unused'] is True and s['in_flight'] is False,'reissue')
    need(s['detached'] is True and s['external_witness'] is True,'lifetime')
    for j,r in enumerate(archive):
        reconcile(j,refs[j],r)
        if j: need(r['station']>archive[j-1]['station'],'sequence')
    step=STEPS[i]
    p=refs[i]
    history(p['h5'],s['stat'])
    primary=volumes(s,step.split('_')[-1])
    need(s['primary']==primary,'selection')
    need(s['owner_scope']==(step,p['seed'],'scoring' if i%2 else F) and s['owner_checked'] is True,'owner')
    need(s['all_dependencies_verified'] is True and s['pending']==[],'incomplete')
    need(s['approved_final']==s['readback'] and len(s['readback'])==3 and all(map(digest,s['readback'])),'final_bytes')
    need(s['gate_pin']==(archive[-1]['gate_pin'] if i%2 else s['current_pin']) and digest(s['gate_pin']) and digest(s['current_pin']),'unlock')
    if i%2:
        need(s['gate_pin']!=s['current_pin'] and s['prior_f3']==(STEPS[i-1],archive[-1]['copies']['f3'][0]),'prior_f3')
    return 'PC_REVIEW_ONLY'
