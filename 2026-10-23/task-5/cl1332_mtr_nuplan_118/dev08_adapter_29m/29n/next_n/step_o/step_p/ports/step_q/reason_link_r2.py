from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[7]
O=W.parents[2]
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
    pair(H/'PRIMARY_RUNWAY_29Q.md','7e0f470dab5cf8f650baf1829bf4bd6364895674c373cc97d9c4704a24ce6d9e','96e711b694768cd025d1895420c877f20d60fa5aec6fdb26a7c39988247b0f84')
    doc=pin(W/'HANDOFF_118_29Q.md','07b46c344048ba4deb2c821e38eb9faa466beb4845592af595ec2feb4bbafbea')
    old=(W/'CLAIMS_HANDOFF_118_29Q.txt').read_bytes()
    log('prior receipt sha',sha(old))
    saved=json.loads(pin(Z/'gate_HANDOFF_118_29Q.txt','38f290f1e161547d3f66d1c8eb3431c1098b2ca30ec77b3ed5e211ae11d74c73'))
    eq('prior gate status retained',saved['exit_code'],1)
    for i,l in enumerate(old.decode('utf-8-sig').splitlines(),1):
        if 'flags:' in l or l.startswith(('line 13:','RESULT:', 'draft sha256')):log('prior',i,l)
    log('original wording',doc.decode('utf-8-sig').splitlines()[12])
    for path,h,idx in [(Z/'receive_q.txt','c5279c25fd9eef537551c260474becdc60e42be9f2646732b2ba92ff1fd9ebf3',41),
               (W.parent/'join_29p.py','d3cd4025512e57a643bc8b80f5df310d0d505dc7df9fca28bf9bec354dbe943d',30),
               (W/'finite_29q.py','881bdf616cf40131d3bf8fb5be2e1970e311475d61f21477e9152c182a8d46b9',191),
               (H/'p12_measure_29p'/'receive.py','339fb3b511efa7a39dfdac96ae2519d95512e3c3ebdc201b853df7512317c14c',45)]:
        b=pin(path,h)
        log(path.name,idx,b.decode('utf-8-sig').splitlines()[idx-1])
    log('Authorized wording-only change. Cite the exact in-memory value on its original record line and corresponding controller fields instead of treating it as a file digest. No new sample, calculation, data access, program edit or second test.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
