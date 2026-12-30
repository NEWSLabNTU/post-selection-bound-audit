"""30H PC-only delta. No process/real I/O other than reading the pinned software and plan."""
from contextlib import nullcontext
from hashlib import sha256
from pathlib import Path
from types import ModuleType, SimpleNamespace as NS
import ast
import inspect
import os
import pickle
import stat
import sys
import textwrap

base=Path(__file__).resolve().parent
peer_dir=Path.cwd()/'cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/g/h'
SEED=20261006

def check(k, got, want):
    print(k,'observed',got,'expected',want)
    if got != want:
        raise AssertionError(k)

def reject(k, op, why='30H held'):
    try:
        op()
    except ValueError as exc:
        check(k,str(exc),why)
    else:
        raise AssertionError(k)

def load_host(data):
    m=ModuleType('p09_host30h')
    sys.modules[m.__name__]=m
    exec(compile(data,'host30h.py','exec',dont_inherit=True),vars(m))
    return m

def by_name(data):
    return {n.name:n for n in ast.parse(data).body if isinstance(n,ast.FunctionDef)}

def check_shape(h,host_data,route_data,parent_data,port):
    r=h.module(route_data,h.ROUTE,'route06')
    g=h.module(parent_data,h.SUPERVISOR,'parent30h')
    reject('1 changed route',lambda:h.module(route_data+b' ',h.ROUTE,'route06'),'software origin')
    code=port.split('    import hashlib, sys, types',1)[1].split('\n\nrole is ',1)[0]
    ast.parse(textwrap.dedent('    import hashlib, sys, types'+code))
    check('1 spawn named target',pickle.loads(pickle.dumps(h.boot06)) is h.boot06,True)
    check('1 seed pair',(h.SEED,g.SEED),(SEED,SEED))
    check('1 route signatures',[(f.__name__,list(inspect.signature(f).parameters)) for f in
        [r._host,r._local_plan,r.source06,r.holder06]],
        [('_host',['image']),('_local_plan',['approved']),
         ('source06','image live batch custody witness lease'.split()),
         ('holder06','image live control lease'.split())])
    funcs=by_name(host_data)
    ordered=[ast.unparse(n.func) for n in sorted(
       (n for n in ast.walk(funcs['_activate']) if isinstance(n,ast.Call)), key=lambda n:n.lineno)]
    route=['route._host','release._software','q7._installed','link._images','loader.activate',
           'routes.bind','link._parent_path','q7.inventory']
    check('1 graph sequence',[n for n in ordered if n in route],route)
    for label,entry,callee,skip,extra in [
          ('_parent','guard.parent_entry',g.supervise06,set(),{'j','peer','engine','original_code','review_bytes'}),
          ('boot06','guard.child_entry',g.worker06,set(),{'j','peer','engine','original_code','review_bytes','dev'})]:
        calls={ast.unparse(n.func):n for n in ast.walk(funcs[label]) if isinstance(n,ast.Call)}
        fields=set(calls['_input'].args[-1].value.split())
        keys={a.arg for a in calls[entry].keywords}
        check('1 explicit '+label,keys==({'plan','host','peer',None}|(
            {'boot'} if label=='_parent' else {'child_fields'})),True)
        check('1 parameters '+label,sorted(fields|extra|{'plan'}|({'boot'} if label=='_parent' else set())),
              sorted(set(inspect.signature(callee).parameters)-skip))
    sink=next(node for node in ast.walk(by_name(parent_data)['worker06'])
              if isinstance(node,ast.FunctionDef) and node.name=='sink')
    calls=[ast.unparse(c.func) for c in ast.walk(sink) if isinstance(c,ast.Call)]
    check('4 unique sender and readback',(calls.count('push'),calls.count('pull'),
          'saved is None' in ast.unparse(sink)),(1,1,True))
    return g

def commitment(g,changed):
    keys=('invented',)
    snap=NS(seed=SEED,generation='changed' if changed else 'generation',source_id='basis',keys=keys,pins={})
    proof={'generation':'generation','basis':'basis','keys':g.sha(g.wire(keys)),'pins':{}}
    # No software capture. Only the existing post-transfer comparison is exercised.
    args={k:None for k in ('address','entry','summary','source_pid','token','key','root','attestor','source_ids')}
    rx=NS(source=None,close=lambda:None,endpoint=lambda *a,**kw:(None,None))
    peer=NS(run=NS(_deadline=lambda x:nullcontext(),_Receiver=lambda **kw:rx,_peer=lambda *a:None),
            receive_pins=lambda *a:args)
    j=NS(target=lambda *a:b'x',child_o=NS(receive_one=lambda *a,**kw:snap))
    return g._receive(j,peer,None,'entry',b'',proof,lambda *a:(b'',{}),1,b'',b'') is snap

def cover(g,changed):
    n=g.N
    obs=[]
    row=dict(seed=SEED,binding_sha256='pin',activations=1,h5_checks=1,fetches=n,
             unique=n,closed=True,keys_sha256='keys',attempts=n,lookups=n-int(changed),
             generation=(1,2,3,4,5))
    p=g._worker_port(NS(close_receipt=lambda *a:True,audit_source=lambda *a:row),
                     lambda stage,k:obs.append((stage,k)),'pin','keys')
    p.cursor=NS(closed=True,stream=NS(closed=True),generation=row['generation'])
    p.n=n
    p.close_receipt(SEED,'pin',1,1,n,n)
    return obs,p.done

class Memory:
    O_TMPFILE=1
    O_RDWR=2
    O_CLOEXEC=4
    SEEK_SET=0
    def __init__(self,tamper):
        self.buf=b''
        self.mode=0o600
        self.published=False
        self.tamper=tamper
        self.seq=[]
    def geteuid(self):return 42
    def get_inheritable(self,fd):return False
    def open(self,path,flags,mode,*,dir_fd):
        check('5 anonymous',(path,flags,mode,dir_fd),('.',7,0o600,2))
        self.seq.append('open')
        return 7
    def fstat(self,fd):
        if fd!=7:raise AssertionError('object')
        return NS(st_mode=stat.S_IFREG|self.mode,st_nlink=int(self.published),st_size=len(self.buf),
                  st_uid=42,st_dev=1,st_ino=2,st_mtime_ns=3,st_ctime_ns=4)
    def write(self,fd,view):
        self.seq.append(('write',fd))
        self.buf+=bytes(view)
        return len(view)
    def fsync(self,fd):self.seq.append(('sync',fd))
    def lseek(self,fd,off,how):
        self.seq.append(('rewind',fd,off,how))
        return 0
    def read(self,fd,n):
        self.seq.append(('read',fd,n))
        return self.buf[:-1]+b'!' if self.tamper else self.buf
    def fchmod(self,fd,mode):
        self.seq.append(('deny',fd,mode))
        self.mode=mode
    def link(self,src,dst,*,dst_dir_fd,follow_symlinks):
        self.seq.append(('publish',src,dst,dst_dir_fd,follow_symlinks))
        self.published=True
    def close(self,fd):self.seq.append(('close',fd))
    def stat(self,name,*,dir_fd,follow_symlinks):
        self.seq.append(('metadata',name,dir_fd,follow_symlinks))
        return self.fstat(7)

def evidence(g):
    check('2 retained',commitment(g,False),True)
    reject('2 generation',lambda:commitment(g,True))
    check('3 full',cover(g,False),([('audit',2915)],True))
    reject('3 missing lookup',lambda:cover(g,True))
    raw=b'x'*(g.CHUNK+1)
    for alter in (False,True):
        packets=[]
        g.push(packets.append,(raw[:-1]+b'!' if alter else raw))
        read=iter(packets).__next__
        back=g.pull(read,len(raw))
        if alter:reject('4 changed',lambda:g.match(raw,back))
        else:check('4 returned',g.match(raw,back),None)
        check('4 no spare packet',next(read,None),None)
    g_os=g.os
    for changed in (False,True):
        memory=Memory(changed)
        g.os=memory
        try:
            op=lambda:g.put(2,b'raw',g.match)
            if changed:reject('5 changed',op)
            else:check('5 return',op(),(b'raw',[1,2,3,3,4]))
        finally:
            g.os=g_os
        start=['open',('write',7),('sync',7),('rewind',7,0,0),('read',7,3)]
        ok=[('deny',7,0),('sync',7),('publish','/proc/self/fd/7','20261006.cg-dev',2,True),
            ('close',7),('sync',2),('metadata','20261006.cg-dev',2,False)]
        check('5 sequence',memory.seq,start+([('close',7)] if changed else ok))

def main():
    files=[Path(__file__),base/'host30h.py',base/'CALL.txt',base/'PLAN.tsv']
    check('arguments',len(sys.argv)-1,len(files))
    hashes=dict(zip(files,sys.argv[1:]))
    def pins(stage):
        for f,pin in hashes.items():
            check(stage+' '+f.name,sha256(f.read_bytes()).hexdigest(),pin)
    pins('before')
    data=files[1].read_bytes()
    h=load_host(data)
    g=check_shape(h,data,(base.parent/'route06.py').read_bytes(),
                  (peer_dir/'parent30h.py').read_bytes(),files[2].read_text('utf8'))
    evidence(g)
    pins('after')
    print('PASS 5 delta pairs only; no business, site, real data, custody or process launch')
if __name__=='__main__':main()
