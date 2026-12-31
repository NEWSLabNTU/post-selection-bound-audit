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
GB = 10**9
QUANTUM = 10 * GB
HOUR_NS = 3600 * 10**9
MIN_SECONDS = 23760
CONTROL_ROOT = '/home/thsxw/cl829_mtr_scoring/site_20261225/dev0607_control/'

def count(n, field, lower=0):
    need(type(n) is int and n >= lower, field)
    return n

def threshold(amount, seconds, *, step=None):
    """All costs in bytes. Time in seconds, rounded up by the estimator."""
    b = count(amount, 'budget', 1)
    t = max(MIN_SECONDS, count(seconds, 'duration', 1))
    floor = 0 if step == '01_s06_f3' and b == 268435456 else 100*GB
    return max(floor, ((3*b + QUANTUM - 1)//QUANTUM)*QUANTUM,
               b + (10*GB*t + 3599)//3600)

def adapt(body, step, charges):
    """Authenticated packet.body. The collector must check this step's exact control.
    No I/O. Return desk fields, write *deltas*, separate log charges, actual ns.
    Use unique charge keys per volume across pending/extra/logs. Omit reflected
    writes and anything included in primary/backup/control. Empty means known zero.
    """
    try:
        need(step in STEPS and body['control'] == CONTROL_ROOT+step, 'control')
        dev = count(body['control_dev'], 'control_device', 1)
        rows = body['rounds']
        need(type(rows) is list and len(rows)==2, 'rounds')
        a,b = rows
        elapsed = count(b['at_ns'],'clock',1) - count(a['at_ns'],'clock',1)
        need(elapsed > 0, 'clock')
        need(set(a['parents']) == set(b['parents']) == set(charges) == set(PARENTS), 'roots')
        v = {}
        for k,path in PARENTS.items():
            x,y = a['parents'][k], b['parents'][k]
            for m in (x,y):
                need(m['resolved']==path and all(m[f] is True for f in
                     ('directory','writable','searchable')), 'parent')
                count(m['st_dev'],'device',1)
                u = m['underlying']
                need(type(u) is list and len(u)==1 and digest(u[0]), 'device')
                count(m['f_bavail'],'space')
                count(m['f_frsize'],'block',1)
                count(m['write_sectors'],'counter')
            need(all(x[f] == y[f] for f in ('st_dev','underlying','f_frsize')), 'change')
            delta = count(y['write_sectors']-x['write_sectors'],'counter')
            m = v[k] = dict(resolved=path, writable=True, dev=y['st_dev'],
                            device_id=y['underlying'][0], writes=delta,
                            free=y['f_bavail']*y['f_frsize'])
            seen = {'primary','backup','control'}
            need(set(charges[k])=={'pending','extra','logs'}, 'charges')
            for f,items in charges[k].items():
                need(type(items) is dict, 'charges')
                for tag in items:
                    need(type(tag) is str and tag.strip() and tag not in seen, 'overlap')
                    seen.add(tag)
                m[f] = sum(count(n,'charge') for n in items.values())
        need(v['home']['dev']==dev, 'control_device')
        need(all(v['home'][f]!=v['evo'][f] for f in ('dev','device_id')), 'device')
        return v, elapsed
    except (KeyError,TypeError,AttributeError):
        raise Hold('unknown') from None

def decide(s, step):
    """s['disk_input'] carries body, step, charges, cost, expected_seconds.
    s['fresh'] is the existing independent pre-use check. Require updated disk
    evidence for every step. budget() is a planning example only.
    """
    try:
        need(s['fresh'] is True, 'stale')
        d = s['disk_input']
        need(d['step']==step and step in STEPS, 'step')
        cost = d['cost']
        need(set(cost)=={'primary','backup','control'}, 'cost')
        primary = threshold(cost['primary'], d['expected_seconds'], step=step)
        backup = threshold(cost['backup'], d['expected_seconds'], step=step)
        control = count(cost['control'],'control_budget',1)
        v, elapsed = adapt(d['body'],step,d['charges'])
        if 'volumes' in s:
            need(s['volumes']==v, 'conflicting_fields')
        net = {}
        for k,m in v.items():
            need(m['writes']*512*HOUR_NS <= 10*GB*elapsed, 'rate.'+k)
            net[k] = m['free']-m['pending']-m['extra']-m['logs']-(control if k=='home' else 0)
        ok = [k for k,other in (('home','evo'),('evo','home'))
              if net[k]>=primary and net[other]>=backup]
        need(ok,'capacity')
        # Both deltas share the very same sampling period.
        chosen = min(ok,key=lambda k:(v[k]['writes'],-net[k],k))
        return dict(primary=chosen, net=net, required={'primary':primary,'backup':backup})
    except (KeyError,TypeError,AttributeError):
        raise Hold('unknown') from None

def volumes(s,mode,*,step=None):
    try:
        if step is None:
            step = s['disk_input']['step']
        need(step in STEPS and mode==step.split('_')[-1], 'mode')
        return decide(s,step)['primary']
    except (KeyError,TypeError,AttributeError):
        raise Hold('unknown') from None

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
    primary=volumes(s,step.split('_')[-1],step=step)
    need(s['primary']==primary,'selection')
    need(s['owner_scope']==(step,p['seed'],'scoring' if i%2 else F) and s['owner_checked'] is True,'owner')
    need(s['all_dependencies_verified'] is True and s['pending']==[],'incomplete')
    need(s['approved_final']==s['readback'] and len(s['readback'])==3 and all(map(digest,s['readback'])),'final_bytes')
    need(s['gate_pin']==(archive[-1]['gate_pin'] if i%2 else s['current_pin']) and digest(s['gate_pin']) and digest(s['current_pin']),'unlock')
    if i%2:
        need(s['gate_pin']!=s['current_pin'] and s['prior_f3']==(STEPS[i-1],archive[-1]['copies']['f3'][0]),'prior_f3')
    return 'PC_REVIEW_ONLY'
