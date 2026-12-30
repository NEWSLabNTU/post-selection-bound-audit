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
    import ast
    from datetime import datetime
    p={
     "C7598": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/LOCATE_CL131_29Q3.sh",
      "6e6fc98aa6c2df14aafb92b50e547db6fdcc6fc2a4bf2f757d0e9feca140916f"
     ],
     "C7189": [
      "cl131_post_seed2_tools/phase_b/ssh_log.py",
      "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
     ],
     "C5820": [
      "cl131_post_seed2_tools/SHA256SUMS_CL131_A.txt",
      "ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"
     ]
    }
    f={k:pin(T/x,h) for k,(x,h) in p.items()}
    archive=json.loads(pin(Z/'issued_locate.json','c969ae7ac997fdf1578bc76cd0b2320e674173e89a9866955ec6daf6fbd4da32'))
    eq('command as authorized',archive['cmd'],'python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script '+str(T/p['C7598'][0])+' --timeout 90')
    folder=T/'cl131_post_seed2_tools/phase_b/ssh_log/12862_10.4.42.241'
    original={}
    for n in ['meta.json','request.txt','stdout.txt','stderr.txt']:
        path=folder/n
        eq(n+' exists',path.is_file(),True)
        b=path.read_bytes()
        log('ORIGINAL',n,'sha',sha(b),'lines',len(b.splitlines()),'bytes',len(b))
        original[n]=b
    meta=json.loads(original['meta.json'])
    request=f['C7598']
    so=original['stdout.txt']
    se=original['stderr.txt']
    log('OBSERVED meta',meta)
    log('OBSERVED stdout',repr(so),'stderr',repr(se))
    eq('original host',meta['host'],'10.4.42.241')
    eq('original n',meta['n'],12862)
    eq('LF request SHA',meta['request_sha256'],sha(request))
    eq('wrapper CRLF copy bytes equal',original['request.txt']==request.replace(b'\n',b'\r\n'),True)
    eq('stdout SHA',sha(so),meta['stdout_sha256'])
    eq('stderr SHA',sha(se),meta['stderr_sha256'])
    eq('wrapper exit',archive['exit_code'],0)
    eq('stderr bytes',len(se),0)
    eq('terminal view',repr(archive['output'].replace('\r\n','\n')),repr(so.decode()+f"\n[ssh_log] #{meta['n']} host={meta['host']} rc={meta['rc']}\n"))
    start,end=map(datetime.fromisoformat,(meta['start'],meta['end']))
    eq('order of observations',start<=end,True)
    rows=ast.literal_eval(request.decode().split('FILES = (',1)[1].split('\n)',1)[0].join(('(',')')))
    sums=f['C5820'].decode('utf-8-sig').splitlines()
    expected=[b'MT241 CL131-A STATIC 5']
    reasons=('LENGTH','EARLY_EOF','TRAILING','SHA256')
    diag={}
    eq('five fixed names',len(rows),5)
    for name,length,h in rows:
        ref,=[x.split()[0] for x in sums if x.split() and x.split()[-1]=='./tools/cl131/'+name]
        eq('reference '+name,h,ref)
        expected.append(f'{name} {length} {ref}'.encode())
        for why in reasons:
            diag[f'MT241-Q3 STOP {name} {why}\n'.encode()]=(name,why)
    expected.append(b'END MT241')
    eq('permitted separate failure frames',len(diag),20)
    for k,(x,h) in p.items():eq('after '+k,sha((T/x).read_bytes()),h)
    log('FULL STATIC actual SSH observed=',meta['rc'],'expected=',0)
    log('FULL STATIC row count observed=',len(so.splitlines()),'expected=',len(expected))
    log('FULL STATIC exact success bytes observed=',so==b'\n'.join(expected)+b'\n','expected=',True)
    if meta['rc']==73:
        eq('locate only exit',meta['rc'],73)
        eq('exactly one error line',len(so.splitlines()),1)
        eq('exact allowed name and reason with LF',so in diag,True)
        name,why=diag[so]
        log('FIRST STOP',name,why,'STATIC REJECTED. No successful frame, no retry, no inference for old observation.')
    else:
        eq('complete case exit',meta['rc'],0)
        eq('complete case exact bytes',so,b'\n'.join(expected)+b'\n')
        log('FULL STATIC matched for this request only, no runtime assertion.')
    log('The following RESULT concerns archival and classification only.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
