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

SOURCES={"7932":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/routes_q3.py","de3662025f60d53da2c5fb579886b10e5972e873b047a5e166188cb6ba325bec"],"8727":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/program/native_dev_q.py","98a08261b26be3489194770341597eec0aee7acf7d32562c3f0419714ebf58a1"],"8813":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/program/native_dev_p.py","04383d93aa2924f201d492951fe4c1d8b8b3abe8a3350a919044f05f04558d45"],"8816":["cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/g/h/parent30h.py","8ac6ab434c74f0a8c22394a4baa033d6367736a33a19cbab2fc7e67f237b16fc"],"8821":["cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/g/h/limits/cl812_limits30h.py","cdb9efccbbfa5bee809f76470e4b25767daafc88ce53d0581b7e4d2edeaef5df"],"8822":["cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/g/h/limits/host30h_l.py","f4c221b80bc5eddd017c673183dcfea226b0bffd60ef27caa5cee843e93f2e28"],"8823":["cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/g/h/limits/parent30h_l.py","7698bfdb5cddfc3e5250dd3994c5b8d5da27c4f6e6305254e49a1e23ebc2d1b4"],"8824":["cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/g/h/limits/PORT_LIMITS.txt","d4dde5fee5d92cca1061354358e5d3d86ce923a5a76f3889f64660c5f8355868"]}
def software(n):
    name,pin=SOURCES[str(n)]
    raw=(Path.cwd()/name).read_bytes()
    check('source '+str(n),sha256(raw).hexdigest(),pin)
    return raw

def param_names(node):
    return [x.arg for x in node.args.args+node.args.kwonlyargs]

def child_layers(fields,parent_data):
    # Arguments are consumed by child_entry, then child_fields, then Development.
    # Compute the actual remaining argument set at each boundary.
    ce=by_name(parent_data)['child_entry']
    check('1 child entry parameters',param_names(ce),
          'seed host peer child_fields plan parent_ids lifetime'.split())
    calls={ast.unparse(c.func):c for c in ast.walk(ce) if isinstance(c,ast.Call)}
    args=calls['child_fields']
    check('1 child_fields call',ast.unparse(args),'child_fields(host, plan, seed, channels=None, **fields)')
    cf=by_name(software(7932))['child_fields']
    incoming=(fields|{'original_code','review_bytes','channels'})-set(param_names(ce))
    check('1 all child_fields inputs',sorted(incoming),sorted(x.arg for x in cf.args.kwonlyargs))
    check('1 positional child_fields',param_names(cf)[:3],['h','plan','seed'])
    factory,=[n for n in ast.walk(cf) if isinstance(n,ast.Call) and ast.unparse(n.func)=='h._Original']
    check('1 consumers',[ast.unparse(t) for t in factory.args[-2:]],['provider','witness'])
    out=next(n.value for n in ast.walk(cf) if isinstance(n,ast.Return))
    mapping={kw.arg:ast.unparse(kw.value) for kw in out.keywords}
    expected={name:name for name in 'plan binding_bytes proof original journal authority original_code review_bytes channels receive_seconds'.split()}
    check('1 mapped fields',mapping,dict(expected,engine='h.cg_single',take='original.attach(take)'))
    pops=sorted(n.args[0].value for n in ast.walk(ce) if isinstance(n,ast.Call) and ast.unparse(n.func)=='args.pop')
    check('1 consumed explicitly',pops,['channels','original'])
    dev=calls['host.native_dev_q.Development']
    check('1 original into dev',ast.unparse(dev.args[0]),"args.pop('original')")
    check('1 real arguments',{x.arg:ast.unparse(x.value) for x in dev.keywords},
          dict(seed='seed',expected_sha256='plan.tickets[0].expected_sha256',
               binding_bytes="args['binding_bytes']",proof="args['proof']"))
    subclass,prior=[next(n for n in ast.parse(software(i)).body if isinstance(n,ast.ClassDef) and n.name=='Development')
                     for i in (8727,8813)]
    check('1 inherited constructor',([ast.unparse(b) for b in subclass.bases],
          any(getattr(n,'name','')=='__init__' for n in subclass.body)),(['_Prior'],False))
    init=next(n for n in prior.body if getattr(n,'name','')=='__init__')
    check('1 constructor keys',param_names(init),['self','original']+[x.arg for x in dev.keywords])
    worker=calls['worker06']
    check('1 worker explicit',{x.arg:ast.unparse(x.value) for x in worker.keywords},
          {'j':'host.junction_o','peer':'peer','dev':'dev','parent_ids':'parent_ids','lifetime':'lifetime',None:'args'})
    return (set(mapping)-set(pops))|{x.arg for x in worker.keywords if x.arg is not None}

def limits(data,route_data,host_data,parent_data,port):
    # Source inspection only. No kernel, target runtime or sealed filesystem operations.
    tree=ast.parse(data)
    const={n.targets[0].id:n.value.value for n in tree.body if isinstance(n,ast.Assign)
           and isinstance(n.targets[0],ast.Name) and isinstance(n.value,ast.Constant)}
    check('1 wrapper pins',[const[x] for x in ('ROUTE','HOST','PARENT')],[sha256(b).hexdigest() for b in (route_data,host_data,parent_data)])
    src=by_name(data)['run06']
    check('1 role signature',param_names(src),'main_name role protected reads spools route_bytes image live host_bytes parent_bytes supply'.split())
    calls={ast.unparse(n.func):n for n in ast.walk(src) if isinstance(n,ast.Call)}
    check('1 distinct routes',all(k in calls for k in ('_enter','route.source06','route.holder06','app.run06','_bound_supply')),True)
    check('1 pre-activation',all(calls['_enter'].lineno<calls[k].lineno for k in ('route.source06','route.holder06','app.run06')),True)
    check('1 read guard','require_guard(path)' in ast.unparse(by_name(parent_data)['_inaccessible']),True)
    top=port.split('    import hashlib, sys, types',1)[1].split('\n\nB. Ordinary',1)[0]
    entry=ast.parse(textwrap.dedent('    import hashlib, sys, types'+top))
    check('1 wrapper anchor',sha256(data).hexdigest() in top,True)
    invoke=next(n for n in ast.walk(entry) if isinstance(n,ast.Call) and ast.unparse(n.func)=='limits.run06')
    check('1 top-level fields',[k.arg for k in invoke.keywords],['role','protected','reads','spools','route_bytes','image','live',None])
    for name in ('_worker_port','_receive','push','pull','match','put','worker06','child_entry','parent_entry'):
        a=software_parent
        check('same implementation '+name,ast.get_source_segment(a,by_name(a)[name])==
              ast.get_source_segment(parent_data.decode('utf8'),by_name(parent_data)[name]),True)

def load_host(data,name='p09_host30h'):
    m=ModuleType(name)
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
        flattened=fields|extra|{'plan'}|({'boot'} if label=='_parent' else set())
        given=child_layers(fields,parent_data) if label=='boot06' else flattened
        check('1 parameters '+label,sorted(given),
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
        packets_iter=iter(packets)
        read=packets_iter.__next__
        back=g.pull(read,len(raw))
        if alter:reject('4 changed',lambda:g.match(raw,back))
        else:check('4 returned',g.match(raw,back),None)
        check('4 no spare packet',next(packets_iter,None),None)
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
    files=[Path(__file__),base/'host30h.py',base/'CALL.txt',base/'PLAN3.tsv',base/'CALL_L.txt',base/'PLAN.tsv',base/'check.py']
    check('arguments',len(sys.argv)-1,len(files))
    hashes=dict(zip(files,sys.argv[1:]))
    def pins(stage):
        for f,pin in hashes.items():
            check(stage+' '+f.name,sha256(f.read_bytes()).hexdigest(),pin)
    pins('before')
    data=files[1].read_bytes()
    h=load_host(data)
    global software_parent
    route_data=(base.parent/'route06.py').read_bytes()
    old=software(8816)
    software_parent=old.decode('utf8')
    check_shape(h,data,route_data,old,files[2].read_text('utf8'))
    host_data=software(8822)
    parent_data=software(8823)
    limits(software(8821),route_data,host_data,parent_data,files[4].read_text('utf8'))
    new=load_host(host_data,'cl812_host30h_l')
    g=check_shape(new,host_data,route_data,parent_data,files[2].read_text('utf8'))
    evidence(g)
    pins('after')
    print('PASS 5 delta pairs only; no business, site, real data, custody or process launch')
if __name__=='__main__':main()
