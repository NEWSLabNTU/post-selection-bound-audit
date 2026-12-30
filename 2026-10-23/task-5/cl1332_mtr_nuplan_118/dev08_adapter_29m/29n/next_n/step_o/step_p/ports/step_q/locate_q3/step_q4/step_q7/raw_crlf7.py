from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[10]
O=W.parents[5]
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
    for p,windows in [(W/'accept_id7.py',[(263,316)]),(W/'receive_id7.py',[(62,70),(122,141)]),
                      (T/'cl131_post_seed2_tools/phase_b/ssh_log.py',[(52,59)]),
                      (Z/'accept_id7.txt',[(1,1),(41,180)])]:
        b=p.read_bytes()
        log('RAW source',p.name,sha(b))
        for i,line in enumerate(b.decode('utf-8-sig').splitlines(),1):
            if not any(a<=i<=z for a,z in windows):continue
            log('RAW',p.name,i,repr(line[:210]))
    body=b'{}\r\n'
    suffix='\n[ssh_log] #1 host=10.4.42.241 rc=0\n'
    term=body.decode('ascii')+suffix
    log('RAW literal endings only with empty JSON object. No receiver or test invocation.')
    for k,b in [('fake body',body),('fake terminal',term.encode()),('terminal field after replace',term.replace('\r\n','\n').encode()),('body plus suffix',body+suffix.encode())]:
        log('RAW',k,repr(b),b.hex())
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
