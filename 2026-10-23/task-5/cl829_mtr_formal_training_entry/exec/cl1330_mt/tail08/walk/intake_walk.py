"""Test only. The PC intake against streams that the real collectors printed on one synthetic host. intake_walk.py ROOT (fresh host, 08B sealed)"""
import sys,os,json,types,time
rootname=sys.argv[1]
src=open('cases_ocert2.py',encoding='utf-8').read();sys.argv=['x',rootname,'i']
exec(compile(src[:src.index('def later(')],'cases_ocert2.py','exec'))
z3=json.loads((root/'subst3.json').read_bytes());numbers=[(int(a),b) for a,b in z3['numbers']]
def load(p,sub=True):
    b=p.read_bytes()
    if sub:b=Sub(root,z3['digests'],numbers)(p.name,b)
    m=types.ModuleType(p.stem);m.__file__=str(p);exec(compile(b,str(p),'exec'),m.__dict__);return m
I=load(TAIL/'intake/receive_tail.py');compare=load(E.parents[1]/'cl1330_keyan10/mt/primary30/order_return.py',False).compare
R8=load(root/'pc/b08/receive08b.py',False);bad=0
def line(name,ok,**k):
    global bad;bad+=not ok;print('PASS' if ok else 'FAIL',name,'|',json.dumps(k,sort_keys=True)[:900],flush=True)
def attempt(f):
    try:return f()
    except Exception as e:return type(e).__name__+' '+str(e)[:60]
def mutants(raw,rc,f,final):
    """Each line left out once, each number and each digest in each line changed once: none may pass as the finished result."""
    import re
    lines=raw.decode().splitlines(True);passed=[];tried=0;whole=f(raw,rc)
    def test(what,b):
        nonlocal tried;tried+=1;r=attempt(lambda:f(b,rc))
        # Three things carry no digest: the two clock lines and the length of an error or controller log; the lengths are shown in the result.
        free=what[1]=='time' or what[1]=='changed' and ('error_bytes' in what[2] or 'controller_bytes' in what[2]) and isinstance(r,dict) and r!=whole
        if isinstance(r,dict) and r['state']==final and not free:passed.append([what,'accepted'])
    for i,l in enumerate(lines):
        if l.strip()=='':continue
        test((i,'left out'),''.join(lines[:i]+lines[i+1:]).encode());test((i,'twice'),''.join(lines[:i]+[l,l]+lines[i+1:]).encode())
        kind='time' if i in (0,len(lines)-1) else 'changed'
        for m in list(re.finditer(r'[0-9a-f]{64}|(?<![0-9a-f])\d+(?![0-9a-f])',l)):
            t=m[0];new=('0' if t[0]!='0' else '1')+t[1:] if len(t)==64 else str(int(t)+1)
            test((i,kind,l[max(0,m.start()-24):m.end()][:60]),''.join(lines[:i]+[l[:m.start()]+new+l[m.end():]]+lines[i+1:]).encode())
    return tried,passed
def collect(s,g):rc,out,err=R.collect(s,g);assert not err,err;return out.encode(),rc
# 08B
rows=json.loads((root/'h/MT_CL1330_08B/authority.json').read_bytes());tk=(root/'h/MT_CL1330_08B/authority.json').read_bytes();impl=sha((root/'h/MT_CL1330_08B/FILES').read_bytes())
rc,out,err=K.shell(K.T.ask((K.T.D/'receive08b.py').read_bytes(),impl,sha(tk)));f=lambda b,rc:I.receive08b(b,sha(tk),R8.check)
r=attempt(lambda:f(out.encode(),rc));line('08B sealed',isinstance(r,dict) and r['state']=='SEALED' and rc==0,result=r)
n_,p=mutants(out.encode(),rc,f,'SEALED');line('08B changed streams refused',not p,tried=n_,passed=p[:6])
# a number that waits, then is stopped
g=R.grant('08');c=Change();card(free=8191)(c);install('08',g);p=job('08');waits('08');a,rc=collect('08',g);fg=lambda s,g:(lambda b,rc:I.receive_cert(b,rc,s,enc(g),sha(enc(g)),compare))
r=attempt(lambda:fg('08',g)(a,rc));line('waiting',isinstance(r,dict) and r['state']=='WAITING',result=r)
(CODE['08']/'COMMON_STOP').write_bytes(b'x');p.communicate(timeout=60);a,rc=collect('08',g);r=attempt(lambda:fg('08',g)(a,rc));line('stopped',isinstance(r,dict) and r['state']=='HELD' and rc==1,rc=rc,result=r);c.back();aside('x')
# both numbers to the end
for s in ('08','07'):
    g=R.grant(s);install(s,g);job(s).communicate(timeout=60);a,rc=collect(s,g);f=fg(s,g)
    r=attempt(lambda:f(a,rc));line(s+' closed',isinstance(r,dict) and r['state']=='CLOSED' and rc==0,result=r)
    if not isinstance(r,dict):print(a.decode()[:3000])
    if isinstance(r,dict):
        n_,p=mutants(a,rc,f,'CLOSED');line(s+' changed streams refused',not p,tried=n_,passed=p[:6])
        other=dict(g,package='9'*64);line(s+' under another grant refused',not isinstance(attempt(lambda:fg(s,other)(a,rc)),dict))
print('failures',bad);sys.exit(bool(bad))
