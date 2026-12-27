"""Owner session only. No network, original results, private tables, file output or second collection."""
from pathlib import Path
import re,sys,json,hashlib,math,os
from datetime import datetime
T=Path(__file__).resolve().parents[1]
K=T/'cl1330_keyan10/t1'
E=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/event30'
L=T/'cl131_post_seed2_tools/phase_b/ssh_log'
def check(x,field):
    if not x:raise RuntimeError(field)
def digest(b):return hashlib.sha256(b).hexdigest()
def wire(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()
def load(p,h):
    b=p.read_bytes()
    check(digest(b)==h,p.name)
    return b
def check_chain(num,meta_sha,expected):
    check(sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode and sys.flags.optimize==0,'mode')
    check(num.isdecimal() and int(num)>10457 and all(re.fullmatch('[0-9a-f]{64}',x) for x in (meta_sha,expected)),'identifiers')
    acl=K/'exit_custody/owner_only.py'
    env={'__file__':str(acl),'__name__':'pc_acl'}
    exec(compile(load(acl,'25a74dce42e47dea3f954ccbf4b435c81a7e48ae6a3025c8ce8258bf29ca2064'),str(acl),'exec'),env)
    env['identity']()
    w=L/(num+'_10.4.42.241')
    for folder in (w,E):
        env['hold'](folder)
        env['private'](folder,True)
    for p in (w/'meta.json',E/'exit241.json'):env['private'](p,False)
    m=json.loads(load(w/'meta.json',meta_sha))
    check(m['host']=='10.4.42.241' and m['n']==int(num) and m['rc']==0 and m['stderr_sha256']==digest(b''),'remote')
    check(m['request_sha256']=='e5a34ccf9b948988a10abb1c97f9d3ca87e5f4d4b80960d66e592f2493060e53','request')
    iss=json.loads(load(K/'ISSUED_T1_r4.json','327f5c1f1ea6c4043399db2e818784542d00d9d1041db8cffcc0bf131b32a57e'))
    check(iss['attempt']=='DenseTNT-CL1330-T1-a01' and iss['scope']=='DenseTNT-T1-internal-primary8-supplement33','issue')
    b=load(L/'10457_10.4.42.241/stdout.txt','4d9242cdcb0bb99c01c8b3e3ab84fd04e986b470b09dc0e9a9a8aee06c3eaffc')
    a=json.loads(b.removeprefix(b'T1_ADMIN_STATUS '))
    check(a['state']=='outer_zero' and a['attempt']==iss['attempt'] and a['session']==iss['originals']['stage241'],'outer')
    check(a['done']=={f'{r}-2026100{s}':True for r in ('reserve','closed') for s in (6,7,8)},'closures')
    raw=load(E/'exit241.json',expected)
    q=json.loads(raw)
    check(raw==wire(q) and q['status']=='closed','canonical')
    check(q['exit']==a['outer_exit'] and q['exit']['rc']==0 and q['exit']['event']==a['session'] and q['exit']['pid']==2704514,'exit')
    check(digest(wire(q['returned']))==a['returned']==q['exit']['returned'] and q['returned']['receipt']==a['complete_sha'],'complete')
    check(digest(wire(q['detach']))==a['detach_sha']==iss['originals']['detach241'],'detach')
    check(q['returned']['stage']=='241' and q['returned']['release'] is False,'restricted')
    return q['paper']['primary']
def brief(primary):
    passed=primary['passing']
    check(passed==[s for s in range(20261006,20261009) if s in passed],'seeds')
    n=len(passed)
    check(len(primary['rows'])==8*(n+int(n>1)),'width')
    summary={'passing':passed}
    if n<2:return summary
    for i,k in [(3,'W4'),(5,'W2'),(6,'W1')]:
        key,r=primary['rows'][8*n+i]
        check(key==k and len(r)==13 and r[0]=='DenseTNT' and r[2:6]==['F0-29','mm','joint',passed] and r[7]==k,'identity')
        delta=r[6]
        check(math.isfinite(delta) and delta>=0 and summary.setdefault('reference_mm',delta)==delta,'reference')
        p,band,bad,state,status=r[8:]
        check(math.isfinite(p) and isinstance(bad,int) and bad>=0,'value')
        if bad:check(band is None and state is None and status=='interval unavailable','missing')
        else:
            check(status=='available' and state in ('A','B','C','D','E') and len(band)==2 and all(map(math.isfinite,band)) and band[0]<=band[1],'interval')
        summary[k]=[p,band,state,status]
    return summary
def example():
    for n in range(4):
        ids=list(range(20261006,20261006+n))
        rows=[None]*(8*(n+int(n>1)))
        if n>=2:
            for i,k in [(3,'W4'),(5,'W2'),(6,'W1')]:
                rows[8*n+i]=[k,['DenseTNT','label','F0-29','mm','joint',ids,8.,k]+([2.,[1.,3.],0,'C','available'] if i!=6 else [-1.,None,2,None,'interval unavailable'])]
        p={'passing':ids,'rows':rows}
        b=brief(p)
        check(b['passing']==ids and (('W4'in b)==(n>=2)),'cases')
        if n>=2:
            check(b['W1'][1] is None and b['W2'][0]==2.,'projection')
            rows[8*n+5][1][2]='other'
            try:brief(p)
            except RuntimeError as e:check(str(e)=='identity','refusal')
            else:raise RuntimeError('wrong identity accepted')
    print('synthetic four passing counts, signed points, intervals, missing and identity guard PASS, no results opened')
if __name__=='__main__':
    try:
        if sys.argv[1:]==['test']:example()
        else:
            check(len(sys.argv)==5 and sys.argv[1]=='owner-brief','action')
            print(json.dumps(brief(check_chain(*sys.argv[2:])),allow_nan=False))
    except Exception as exc:
        print('HOLD',type(exc).__name__,str(exc) if isinstance(exc,RuntimeError) else 'invalid')
        sys.exit(1)
