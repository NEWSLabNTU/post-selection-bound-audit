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
    p={
     "C7533": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/INSPECT_CL131_29Q.sh",
      "fc8c025f01d572e747f1f67244549d82ecb3d0ad2d85c2a600a8d83e9a3df373"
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
    archive=json.loads(pin(Z/'issued_five.json','f8f21814338078a0974e7d8839030f204ba0a365c522d0e3ba0487c24bcc48c5'))
    eq('issued command',archive['cmd'],r"python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\INSPECT_CL131_29Q.sh --timeout 90")
    folder=T/'cl131_post_seed2_tools/phase_b/ssh_log/12861_10.4.42.241'
    original={}
    for n in ['meta.json','request.txt','stdout.txt','stderr.txt']:
        path=folder/n
        b=path.read_bytes()
        log('ORIGINAL',n,'sha',sha(b),'lines',len(b.splitlines()),'bytes',len(b))
        original[n]=b
    meta=json.loads(original['meta.json'])
    request=f['C7533']
    so=original['stdout.txt']
    se=original['stderr.txt']
    log('OBSERVED meta',meta)
    log('OBSERVED stdout',repr(so),'stderr',repr(se))
    log('expected zero exits, error bytes zero and exact original seven lines. Static evidence only if all match.')
    checks=[]
    def record(key,x,want):
        log(key,'observed=',x,'expected=',want,'match=',x==want)
        checks.append(x==want)
    record('original host',meta['host'],'10.4.42.241')
    record('original n',meta['n'],12861)
    record('LF request SHA',meta['request_sha256'],sha(request))
    record('wrapper CRLF copy SHA',sha(original['request.txt']),sha(request.replace(b'\n',b'\r\n')))
    record('stdout SHA',sha(so),meta['stdout_sha256'])
    record('stderr SHA',sha(se),meta['stderr_sha256'])
    record('wrapper exit',archive['exit_code'],0)
    record('actual ssh exit',meta['rc'],0)
    record('stderr bytes',len(se),0)
    record('terminal exit agrees with meta',archive['output'].splitlines()[-1],f"[ssh_log] #{meta['n']} host={meta['host']} rc={meta['rc']}")
    rows=ast.literal_eval(request.decode().split('FILES = (',1)[1].split('\n)',1)[0].join(('(',')')))
    sums=f['C5820'].decode('utf-8-sig').splitlines()
    expected=[b'MT241 CL131-A STATIC 5']
    for name,length,h in rows:
        ref,=[x.split()[0] for x in sums if x.split() and x.split()[-1]=='./tools/cl131/'+name]
        record('reference '+name,h,ref)
        expected.append(f'{name} {length} {ref}'.encode())
    expected.append(b'END MT241')
    lines=so.splitlines()
    record('lines of output',len(lines),len(expected))
    for n,x in enumerate(expected):
        record('line '+str(n+1),lines[n] if n<len(lines) else 'NO LINE RECEIVED',x)
    record('exact frame',so==b'\n'.join(expected)+b'\n',True)
    for n,x in enumerate(request.decode().splitlines(),1):
        if ', 73)' in x or 'sys.stdout.write(' in x:log('script branch',n,x)
    for k,(x,h) in p.items():eq('after '+k,sha((T/x).read_bytes()),h)
    log('ADMIN observations total matched/expected',sum(checks),len(checks))
    log('STATIC EVIDENCE', 'ELIGIBLE' if all(checks) else 'REJECT. Preserve initial evidence, no retry, no module inference.')
    log('RESULT below concerns archival only. No audit success if static evidence rejected.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
