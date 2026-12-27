"""PC-only mock booleans and digest strings. No physical permissions or log objects."""
import sys, json, traceback
from pathlib import Path
from copy import deepcopy
from contextlib import redirect_stdout,redirect_stderr
sys.path.insert(0,str(Path(__file__).resolve().parent))
from prepare import STEPS,HERE,enc,F,sha,R,PARENTS
from desk import Hold,review,reconcile,projection,budget,intact
def token(label):return sha(('fixture:'+label).encode())
def trial(name,want,fn):
    try: got=fn()
    except Hold as e:got=str(e)
    print(name,'observed',got,'expected',want,flush=True)
    if got!=want:raise AssertionError(name)
def main():
    pack={}
    for line in (HERE/'PACK.sha256').read_text().splitlines():
        d,n=line.split('  ')
        pack[n]=d
    raw={k:(HERE/'review'/k).read_bytes() for k in pack}
    trial('members',16,lambda:len(pack))
    trial('pins',None,lambda:intact(raw,pack))
    bounds=[json.loads(raw[t+'.bindings.in']) for t in STEPS]
    refs=[x['fixed'] for x in bounds]
    for mode in ('f3','score'):print('estimated bytes only',mode,budget(mode))
    archive=[]
    for i,t in enumerate(STEPS):
        cfg=bounds[i]
        p=refs[i]
        use='scoring' if i%2 else F
        req=json.loads(raw[t+'.request.in'])['UNISSUED_TEMPLATE']
        worker=json.loads(raw[t+'.worker.in'])['UNISSUED_SCRIPT']
        launch=json.loads(raw[t+'.launch.in'])['UNISSUED_SCRIPT']
        pending=set(cfg['substitution'])
        import re
        found=set(re.findall('@[A-Z0-9_]+@',str(req)+worker+launch))
        trial(t+' markers',sorted(pending),lambda:sorted(found))
        trial(t+' command',True,lambda:'tmux new-session -d' in launch and 'mkdir attempt' in launch and t in launch and 'attempt/EXIT' in worker and ('scoring_entries.py '+t.split('_')[-1]+' ') in worker and p['bundle'] in worker)
        trial(t+' scope',True,lambda:req['split']=='dev' and req['formal']==p['formal'] and req['receipts']['B10']==p['receipts']['B10'] and req['order_decision']==p['signed']['ORDER_RULING'] and ('F3' in req['receipts'])==bool(i%2) and (not i%2 or (req['decision']==p['signed']['PACKING_RULING'] and req['certificate']==p['certificate'])))
        for role in ('request','worker','launch','bindings'):
            k=t+'.'+role+'.in'
            trial(t+' appended byte '+role,'bytes',lambda:intact({**raw,k:raw[k]+b' '},pack))
        vols={k:dict(resolved=parent,writable=True,dev=100+j,device_id='mock'+k,free=300_000_000_000,pending=100,writes=2-j,extra=200) for j,(k,parent) in enumerate(PARENTS.items())}
        finals=[token(t+x) for x in ('request','worker','launch')]
        scope=(t,p['seed'],use)
        s=dict(exclusive=True,womd_clear=True,log_reconciled=True,unused=True,in_flight=False,detached=True,external_witness=True,
            stat={k:p['h5'][k] for k in ('path','size','mtime_s')},fresh=True,volumes=vols,primary='evo',
            owner_scope=scope,owner_checked=True,all_dependencies_verified=True,pending=[],approved_final=finals,readback=finals.copy(),
            current_pin=token(t),gate_pin=token(STEPS[i-i%2]))
        if i%2:s['prior_f3']=(STEPS[i-1],archive[-1]['copies']['f3'][0])
        go=lambda x:review(i,x,archive,refs)
        trial(t+' synthetic only','PC_REVIEW_ONLY',lambda:go(s))
        for k,val,why in [('owner_scope',None,'owner'),('pending',sorted(pending),'incomplete'),('unused',False,'reissue'),('in_flight',True,'reissue'),('log_reconciled',False,'slot'),('exclusive',False,'slot'),('womd_clear',False,'slot'),('detached',False,'lifetime'),('external_witness',False,'lifetime'),('fresh',False,'stale'),('readback',[token('changed')]+finals[1:],'final_bytes')]:
            trial(t+' '+k,why,lambda:go({**s,k:val}))
        if i%2:
            trial(t+' absent actual F3','prior_f3',lambda:go(dict(s,prior_f3=None)))
            trial(t+' wrong prior','prior_f3',lambda:go(dict(s,prior_f3=('other',s['prior_f3'][1]))))
        if i:
            a=deepcopy(archive)
            a[-1]['closure']='unresolved'
            trial(t+' unclosed','opened',lambda:review(i,s,a,refs))
        else:trial('skip to 07','order',lambda:review(2,s,archive,refs))
        for k in s['stat']:
            st=s['stat'].copy()
            v=st.pop(k)
            trial(t+' missing '+k,'history.'+k,lambda:go(dict(s,stat=st)))
            st[k]=v+('/other' if k=='path' else 1)
            trial(t+' different '+k,'history.'+k,lambda:go(dict(s,stat=st)))
        for field,val,why in [('dev',101,'device'),('device_id','mockevo','device'),('resolved','/else','parent'),('free',199999999999,'floor'),('pending',300000000000,'capacity')]:
            v=deepcopy(vols)
            v['home'][field]=val
            trial(t+' volume '+field,why,lambda:go(dict(s,volumes=v)))
        num=90000+i
        public=dict(passed_count=1,sha256=token(t+'mock_check'))
        r=dict(step=t,seed=p['seed'],purpose=use,formal=p['formal']['sha256'],cert=p['certificate']['sha256'] if i%2 else None,
            external_exit=(t,finals[0],0),request=finals[0],observed_exit=True,station=num,custody=num,reserved=num,access=num,end=num,
            chain_ok=True,opened=True,usable=True,actual_h5=p['h5']['sha256'],closure='closed',support_ok=True,reads=2915 if i%2 else 795,
            failure_inventory=[],copies={},gate_pin=s['gate_pin'],outbound=public)
        r['distinct']=r['reads']
        for role in (('formal','certificate','certificate_f3') if i%2 else ('f3',)):
            r['copies'][role]=[token(t+role)]*2
        if i%2:
            r.update(events=['formal_committed','formal_radii_completed','certificate_committed','certificate_f3_committed'],
                write_failures=[],formal_event_receipt=token(t+'formal'),cert_description_complete=True)
            for k in ('formal','certificate'):
                r[k+'_check']=dict(status='passed',ledger=p[k]['sha256'],files_verified=True,invalid_absent=True,receipt=token(t+k),
                    radius_status='passed',radius_ledger=p[k]['sha256'],radius_input=token(t+k),radius_digest=token(t+k+'radius'),radius_verified=True)
        else:r.update(passed=True,registered_comparisons_valid=True,split='dev',identity=p['a1_identity'],constructed=False,rehearsal_list=False)
        close=lambda x:reconcile(i,p,x)
        trial(t+' closed',None,lambda:close(r))
        for k,val,why in [('observed_exit',False,'exit'),('access',None,'log'),('opened',False,'opened'),('reads',0,'count'),('failure_inventory',['one failure'],'failure'),('outbound',dict(public,mean=1),'export')]:
            trial(t+' '+k,why,lambda:close({**r,k:val}))
        if i%2:
            for role in ('formal','certificate'):
                z=deepcopy(r)
                z[role+'_check']['radius_status']='failed'
                trial(t+' '+role+' radius','radius.'+role,lambda:close(z))
                z=deepcopy(r)
                z[role+'_check']['status']='owner_disposition_required'
                trial(t+' '+role+' receipt','receipt.'+role,lambda:close(z))
            trial(t+' missing certificate description','certificate_f3',lambda:close(dict(r,cert_description_complete=False)))
            trial(t+' missing event','events',lambda:close(dict(r,events=r['events'][:-1])))
        else: trial(t+' F3 not passed','f3',lambda:close(dict(r,passed=False)))
        for k in r['copies']:
            x=deepcopy(r)
            x['copies'][k][1]=None
            trial(t+' missing mirror '+k,'copies.'+k,lambda:close(x))
        failure_public=dict(passed_count=0,sha256=token(t+'failure'))
        trial(t+' fault projection',(0,failure_public['sha256']),lambda:projection(failure_public))
        trial(t+' fault leak','export',lambda:projection(dict(failure_public,best='mock')))
        archive.append(r)
    print('PASS PC ONLY')
if __name__=='__main__':
    with (R/'synthetic01.txt').open('x',encoding='utf8') as f,redirect_stdout(f),redirect_stderr(f):
        try:main()
        except Exception:
            traceback.print_exc()
            raise SystemExit(1)
