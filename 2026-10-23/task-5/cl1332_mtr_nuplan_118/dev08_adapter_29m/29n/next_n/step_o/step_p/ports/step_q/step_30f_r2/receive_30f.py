from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[8]
O=W.parents[3]
R=O/'ready2_link_r2'
A=O/'ready2'
H=T/'cl_mainline_coord_resume_20261226/takeover'
Z=W/'records'
Z.mkdir(exist_ok=True)
def sha(b): return hashlib.sha256(b).hexdigest()
def log(*a): print(*a,file=out,flush=True)
def eq(k,x,y):
    log(k,'observed=',x,'expected=',y)
    if x!=y: raise ValueError(k)
def pin(p,h):
    eq(str(p)+' exists',p.is_file(),True)
    b=p.read_bytes()
    eq(str(p),sha(b),h)
    return b
def pair(p,h,c):
    b=pin(p.with_name('CLAIMS_'+p.stem+'.txt'),c).decode('utf-8-sig').splitlines()
    eq(p.name+' last',b[-1],'RESULT: PASS')
    row=[x for x in b if h in x]
    log('receipt line',row)
    eq(p.name+' recorded SHA',any(h in x for x in row),True)
    return pin(p,h).decode('utf-8-sig')
def put(p,b):
    with p.open('xb') as f: f.write(b)
    eq(str(p),sha(p.read_bytes()),sha(b))
def run():
    from datetime import timezone,datetime,timedelta
    from types import ModuleType
    p={
     "C7106": [
      "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/combined_29p.sh",
      "8eb58dcaf910e6542f8619d8f5ef366b7441be9d5b88f9babc9edec84ee9d104"
     ],
     "C7107": [
      "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/receive.py",
      "339fb3b511efa7a39dfdac96ae2519d95512e3c3ebdc201b853df7512317c14c"
     ],
     "C7189": [
      "cl131_post_seed2_tools/phase_b/ssh_log.py",
      "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
     ],
     "C6443": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py",
      "14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40"
     ],
     "C7096": [
      "cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md",
      "60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945"
     ]
    }
    trusted={k:pin(T/x,h) for k,(x,h) in p.items()}
    receipt=json.loads(pin(Z/'issued_30f.json',sys.argv[2]))
    eq('request command',receipt['cmd'],r"python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script D:\Codex\2026-10-23\task-5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\combined_29p.sh --timeout 90")
    eq('wrapper return',receipt['exit_code'],0)
    folder=T/'cl131_post_seed2_tools/phase_b/ssh_log/12882_10.4.42.241'
    files={}
    for n in ('meta.json','request.txt','stdout.txt','stderr.txt'):
        path=folder/n
        eq(str(path)+' exists',path.is_file(),True)
        b=path.read_bytes()
        log('ORIGINAL',n,'SHA',sha(b),'lines',len(b.splitlines()),'bytes',len(b))
        files[n]=b
    meta=json.loads(files['meta.json'])
    req=trusted['C7106']
    outp,err=files['stdout.txt'],files['stderr.txt']
    eq('request copy CRLF exact',files['request.txt'],req.replace(b'\n',b'\r\n')) if files['request.txt']!=req.replace(b'\n',b'\r\n') else eq('request copy CRLF SHA',sha(files['request.txt']),sha(req.replace(b'\n',b'\r\n')))
    eq('LF original SHA',meta['request_sha256'],sha(req))
    eq('outer stream SHA',sha(outp),meta['stdout_sha256'])
    eq('error stream SHA',sha(err),meta['stderr_sha256'])
    eq('error bytes',len(err),0)
    eq('host',meta['host'],'10.4.42.241')
    eq('original number',meta['n'],12882)
    eq('actual ssh return',meta['rc'],0)
    eq('terminal LF view',receipt['output'].replace('\r\n','\n'),outp.decode()+'\n[ssh_log] #12882 host=10.4.42.241 rc=0\n')
    log('metadata observed',meta)
    eq('30F slot',datetime.fromisoformat('2026-12-30T11:34:09.350+08:00')<=datetime.fromisoformat(meta['start'])<=datetime.fromisoformat(meta['end'])<datetime.fromisoformat('2026-12-30T12:34:09.350+08:00'),True)
    def module(k):
        m=ModuleType(k)
        exec(compile(trusted[k],k+'.py','exec'),vars(m))
        return m
    rx,res=map(module,('C7107','C6443'))
    received=rx.receive(res,req,outp,err,meta,receipt['exit_code'],12882)
    eq('receiver outer',received['stdout_sha256'],meta['stdout_sha256'])
    eq('receiver inner',received['projection_sha256'],sha(rx.wire(received['frame'])))
    f=received['frame']
    s=f['sample']
    q=received['quota_observation']
    eq('measurement only',(s['state'],f['effective_quota'],f['commitments'],q['policy']),('sample_only',None,None,None))
    eq('same room',tuple(q['free']),(f['home']['free_bytes'],f['home']['free_inodes']))
    zone=timezone(timedelta(hours=8))
    log('Taipei wrapper interval',meta['start'],meta['end'],'station ns',s['start_ns'],s['end_ns'],'station end local',datetime.fromtimestamp(s['end_ns']/10**9,zone).isoformat())
    log('ADMIN cpu_microcores affinity_count pid_headroom usable_bytes', s['quota_microcores'],s['affinity_count'],s['pid_headroom'],s['usable_bytes'],'expected live observations only')
    log('ADMIN home_available_bytes free_inodes unit',*q['free'],received['unit'],'expected same fd minima')
    log('ADMIN status candidate policy',q['status'],q['account_candidate'],q['policy'],'external UNKNOWN')
    for count in (1,2):
        room=s['usable_bytes']-((8+count*32)<<30)
        log('BEFORE PENDING cells',count,'RAM remaining bytes',room,'GiB',room/(1<<30),'first administration bytes',count*(64<<20),'inodes',count*64,'not an allocation')
    for k,(x,h) in p.items():eq('post '+k,sha((T/x).read_bytes()),h)
    prior=pin(T/'cl131_post_seed2_tools/phase_b/ssh_log/12879_10.4.42.241/stdout.txt','eb0776eb9e4aa0c7ee06d042e4d84d32862aa6c9664d8dafeddb078d5450e77b')
    previous=json.loads(prior)['frame']
    eq('different original frames',sha(prior)!=sha(outp),True)
    eq('new measurement strictly later',previous['sample']['end_ns']<s['start_ns'],True)
    eq('scope host device account',tuple(previous[k] for k in ('host','uid'))+tuple(previous['home'][k] for k in ('device','inode')),tuple(f[k] for k in ('host','uid'))+tuple(f['home'][k] for k in ('device','inode')))
    log('old end ns',previous['sample']['end_ns'],'new end ns',s['end_ns'])
    for section,keys in [('sample',['quota_microcores','affinity_count','pid_headroom','usable_bytes']),('home',['free_bytes','free_inodes'])]:
        for key in keys:
            earlier,later=previous[section][key],f[section][key]
            log('CHANGE',key,'#12879',earlier,'#12882',later,'delta',later-earlier,'expected arithmetic only, no admission')
    log('GiB sample',s['usable_bytes']/(1<<30),'GiB before commitments after separate system reserve of 8 GiB',s['usable_bytes']/(1<<30)-8)
    log('SCOPE station command already returned, no station access. Two frames, only one new. Not a reservation.')

with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
