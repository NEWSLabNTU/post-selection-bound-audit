"""Only preparation. The real CLI, wrapper, before/after and release are never called on the real slot."""
from pathlib import Path
from types import FunctionType,SimpleNamespace
import sys,ast,copy,json,ctypes as c
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
import contact_o as z
x,p,j=z.x,z.p,z.j
from fixture_o import ck,rejected
def data(b,out,n=1,bad=None):
    m=dict(n=n,host=j.HOST,start='2020-01-01T01:02:03+08:00',request_sha256=j.sha(b),
           end='2020-01-01T01:02:04+08:00',rc=0,stdout_sha256=j.sha(out),stderr_sha256=j.sha(b''))
    if bad:m.update(bad)
    return dict(zip(['request.txt','meta.json','stdout.txt','stderr.txt'],
              [j.win(b),j.win(json.dumps(m,indent=1).encode()),out,b''])),j.win((json.dumps(m)+'\n').encode())
def history_fixture(user):
    # No copy of the package, script, instance or source material here. Only artificial text.
    with x.ExitStack() as stack:
        root=D/'fiction'
        for k in reversed(root.parents):stack.enter_context(p.held(k))
        p.folder(root,user)
        stack.enter_context(p.held(root,user))
        folder=root/'new'
        p.folder(folder,user)
        stack.enter_context(p.held(folder,user))
        ck('empty simulated journal',x.history(folder,user,0)==([],b''),True)
        raw,index=data(b'purely fictional\n',b'fixture\n')
        place=folder/j.serial(1)
        place.mkdir()
        for name,content in raw.items():(place/name).write_bytes(content)
        (folder/'index.jsonl').write_bytes(index)
        ck('protected inheritance and bytes',x.history(folder,user,1)==([raw],index),True)
        rejected('reoccupied fixture',lambda:x.history(folder,user,0),'occupancy')
        rejected('broad DACL fixture',lambda:x.ace(2,0,16,0x1f01ff,False,True),'inherited-acl')
        rejected('different owner fixture',lambda:x.ace(1,0,16,0x1f01ff,False,False),'inherited-acl')
def journal(body):
    proof=j.wire(dict(state='SOFTWARE_READ_BACK',manifest='739bc5174f019ff98cec82db701df716cb0fc18f7b8794310046a7271d745231',
                 files=56,bytes=418877,directories=65,parent=[8,1],root=[8,2],t5=[8,3]))+b'\n'
    row,index=data(body,proof)
    ck('wire CRLF',row['request.txt']!=body and row['request.txt'].replace(b'\r\n',b'\n')==body,True)
    def verify(r=row,i=index,rc=0):return j.reconcile([r],i,[body],rc)
    result=verify()
    ck('full audit',(result[0]['number'],result[0]['exit'],len(result[0]['fields'])),(1,0,4))
    for key,why in [('request.txt','request'),('stdout.txt','stream-pin'),('stderr.txt','stream-pin')]:
        edited=row.copy()
        edited[key]+=b'!'
        rejected('changed '+key,lambda:verify(edited),why)
    rejected('extra index',lambda:verify(i=index+index),'index')
    rejected('outer',lambda:verify(rc=3),'outer-exit')
    for key,val,why in [('rc',2,'inner-exit'),('rc','timeout','inner-exit'),('n',2,'number')]:
        a,b=data(body,proof,bad={key:val})
        rejected('changed '+key,lambda:verify(a,b),why)
    a,b=data(body,proof.replace(b'"files":56',b'"files":55'))
    rejected('wrong installed count',lambda:verify(a,b),'software')
    # Exercise the original close logic as an in-memory function with only the storage boundary injected.
    mem={'INSTALL_29O.sh':body,'issued1.json':j.wire(dict(request=j.PIN,wrapper=j.BASE,key=j.key(1,'dummy','software')))}
    def write(k,buf,user):
        if k.name in mem:raise FileExistsError
        mem[k.name]=buf
    close=FunctionType(x.after.__code__,dict(x.after.__globals__,p=SimpleNamespace(write=write),
             read=lambda r,u,k:mem[k],history=lambda *_:([row],index)))
    order,last=close(Path('fictional'),None,number=1,outer=0)
    ck('persist actual wait evidence and tied summary',order['attempt']=='dummy' and
       mem['wait1.json']==b'{"outer":0}' and json.loads(mem['retained1.json'])['evidence']==result,True)
    rejected('duplicate wait',lambda:close(Path('fictional'),None,number=1,outer=0),'FileExistsError')
def main():
    src=(D/'contact_o.py').read_bytes()
    ck('install entry',j.sha(src),'234bfc3473dc4d2f905045a47546202ccbdf99f21500b4b26c1999e97f348144')
    t=ast.parse(src)
    calls=[k for k in ast.walk(t) if isinstance(k,ast.Call) and ast.unparse(k.func)=='subprocess.run']
    ck('only future fixed subprocess',len(calls),1)
    ck('no shell',ast.literal_eval(next(k.value for k in calls[0].keywords if k.arg=='shell')),False)
    report=z.software_only()
    ck('slot and timeout',(report['key']['sequence'],report['used'],report['timeout']),(1,False,180))
    with x.locked() as (root,user):
        b=z.opening(root,user)
        c.set_last_error(0)
        h=p.newhandle(str(root/'prepared.json'),0x80020000,0,None,3,0x00200000,None)
        err=c.get_last_error()
        if h not in (p.P(-1).value,None):p.close(h)
        ck('second handle blocked by exclusive custody',err,32)
        v=z.actual_argv(root)
        ck('fixed script command',v[0]==sys.executable and v[1]=='-IB' and Path(v[2]).name=='ssh_log.py'
            and v[3:5]==(j.HOST,'--script') and Path(v[5]).name=='INSTALL_29O.sh' and v[-2:]==('--timeout','180'),True)
        journal(b)
    history_fixture(p.s.owner())
    ck('after fixture same unused journal',z.software_only()==report,True)
    print('PC CONTACT PASS. No dispatch, no reservation, no real log.')
if __name__=='__main__':main()
