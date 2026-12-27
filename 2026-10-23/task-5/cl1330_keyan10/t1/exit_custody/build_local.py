"""PC only, offline. Render auditable copies for the custodian's one confirmed exit.
No command is executed. Frozen original scripts remain in place.
"""
from pathlib import Path
import hashlib,difflib
D=Path(__file__).resolve().parent
T=D.parents[2]
F=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense'
A=F/'join30/outer30_r2/pc24.py'
B=T/'cl131_post_seed2_tools/phase_b/ssh_log.py'
HA='17242be6c21578e5d41d493c125b14fced12e4b923b5da36cfef1f7a7a4b09db'
HB='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
HU='7a699f28497f54088565eb8421e9cc272eae24f285d4aa5f6e7eb02a65c916cc'
HJ='8b5063be8d4e3309523640059e686b0b142cf38f5d28dd17b9426dbf8c3c7da8'
HS='5bfdc438eac2dbf6c868c945b7b34287e60940d311f80c1e84d71ad85806fc49'
HO='25a74dce42e47dea3f954ccbf4b435c81a7e48ae6a3025c8ce8258bf29ca2064'
def sha(b): return hashlib.sha256(b).hexdigest()
def check(p,h):
    b=p.read_bytes()
    assert sha(b)==h
    return b.decode().replace('\r\n','\n')
def diff(p,name,s,t):
    return ''.join(difflib.unified_diff(s.splitlines(True),t.splitlines(True),p.name,name))
def sub(s,x,y):
    assert s.count(x)==1,x
    return s.replace(x,y)
def render():
    check(D/'owner_only.py',HO)
    a,b=check(A,HA),check(B,HB)
    guard=f'''import sys,os,hashlib,time
from pathlib import Path
sys.excepthook=lambda *exc:sys.stderr.write('PC HOLD\\n')
SAFE=Path({str(D)!r})
def require(b):
    if not b:raise RuntimeError('PC HOLD')
def pinned_local(p,h):require(hashlib.sha256(p.read_bytes()).hexdigest()==h)
require(sys.flags.isolated and sys.dont_write_bytecode and __debug__ and Path.cwd()==Path({str(T)!r}))
require(Path(__file__).parent==SAFE==SAFE.resolve(strict=True))
pinned_local(SAFE/'owner_only.py','{HO}')
sys.path.insert(0,str(SAFE))
import owner_only as acl
acl.identity()
for p in (SAFE/'owner_only.py',Path(__file__)):acl.existing(p,False)
pinned_local(Path({str(A)!r}),'{HA}')
pinned_local(Path({str(B)!r}),'{HB}')
EV=Path({str(F/'join30/event30')!r})
def local_order():
    require(time.time()<1798043981)
    for f,h in [('issue','{HJ}'),('permit','{HU}'),('stage241','{HS}')]:
        p=EV/(f+'.json')
        acl.existing(p,False)
        pinned_local(p,h)
    for n in ('exit241.json','exit241.sent'):require(not os.path.lexists(EV/n))
'''
    c=sub(b,'HERE = pathlib.Path(__file__).resolve().parent',
           guard+f'HERE = pathlib.Path({str(B.parent)!r})')
    c=sub(c,'    ap = argparse.ArgumentParser()',f'''    require(sys.argv[1:]==['10.4.42.241','--script',str(EV/'exit241.sh'),'--timeout','160'])
    local_order()
    acl.hold(EV)
    acl.private(EV,True)
    acl.private(EV/'exit241.sh',False)
    pinned_local(EV/'exit241.sh','e5a34ccf9b948988a10abb1c97f9d3ca87e5f4d4b80960d66e592f2493060e53')
    acl.hold(LOG)
    acl.existing(LOG/'index.jsonl',False)
    ap = argparse.ArgumentParser()''')
    c=sub(c,"    LOG.mkdir(exist_ok=True)",'''    require(hashlib.sha256(data).hexdigest()=='e5a34ccf9b948988a10abb1c97f9d3ca87e5f4d4b80960d66e592f2493060e53')
    with (EV/'exit241.sent').open('xb') as sent:
        sent.write(hashlib.sha256(data).hexdigest().encode('ascii'))
        sent.flush()
        os.fsync(sent.fileno())
    acl.private(EV/'exit241.sent',False)''')
    c=sub(c,"; d.mkdir()","\n    acl.protect(d,fresh=True)")
    c=sub(c,'    cmd = [\'ssh\',',"""    acl.private(d/'request.txt',False)
    require({p.name for p in d.iterdir()}=={'request.txt'})
    acl.private(EV,True)
    acl.private(d,True)
    cmd = ['ssh',""")
    c=sub(c,"    sys.stdout.write(so.decode('utf-8', 'replace')); sys.stderr.write(se.decode('utf-8', 'replace')[-4000:])",
          """    for name in ('request.txt','stdout.txt','stderr.txt','meta.json'):acl.private(d/name,False)""")
    m=sub(a,'D=Path(__file__).resolve().parent',guard+f'D=Path({str(A.parent)!r})')
    m=sub(m,"    else:cmd+=[str(L),'10.4.42.241','--script',str(WORK/fname),'--timeout','160']",
          f"""    else:
        require(host=='241' and op=='exit' and WORK==EV)
        acl.private(WORK/fname,False)
        child=SAFE/'exit_log.py'
        pinned_local(child,'{sha(c.encode())}')
        cmd=[sys.executable,'-IB',str(child),'10.4.42.241','--script',str(WORK/fname),'--timeout','160']
        require(sha(raw)=='e5a34ccf9b948988a10abb1c97f9d3ca87e5f4d4b80960d66e592f2493060e53')""")
    m=sub(m,"    u=take(K/release,pin)",f"""    require(op=='exit' and not extra and release=={str(F/'prep30_r4/review_bytes.json')!r} and pin=='{HU}')
    local_order()
    require(not os.path.lexists(EV/'exit241.sh'))
    u=take(K/release,pin)""")
    m=sub(m,"        result=admin('241','exit',dict(go=ident(cached('issue'))))",
          f"""        require(WORK==EV and u['attempt']=='DenseTNT-CL1330-T1-a01')
        order=Path({str(F/'prep30_r4/order30.py')!r})
        pinned_local(order,'54e4a7e07e7f6ae0cbed8ac7bdaf6582660c8d630855260dbb1f16c6c65c8c0e')
        sys.path.insert(0,str(order.parent))
        import order30
        order30.compare('detach',pin)
        acl.protect(EV,fresh=False)
        result=admin('241','exit',dict(go=ident(cached('issue'))))
        acl.private(EV/'exit241.json',False)""")
    return {'exit_log.py':c,'exit_pc.py':m,'local.diff':diff(A,'exit_pc.py',a,m)+diff(B,'exit_log.py',b,c)}
if __name__=='__main__':
    assert __debug__
    for name,src in render().items():
        if name.endswith('.py'):compile(src,name,'exec')
        with (D/name).open('xb') as f:f.write(src.encode())
        print(name,sha((D/name).read_bytes()))
