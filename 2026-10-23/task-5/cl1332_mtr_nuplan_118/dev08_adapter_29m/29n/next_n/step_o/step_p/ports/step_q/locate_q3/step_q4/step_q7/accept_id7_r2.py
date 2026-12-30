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
    # Synthetic only. Never execute shell, wrapper, business code or any real application hook.
    import ast, base64, io, zipfile
    from copy import deepcopy
    from types import ModuleType, SimpleNamespace as NS
    plan,receipt=sys.argv[2:4]
    pair(W/'PLAN_ID7.md',plan,receipt)
    pins={
     "C4800": [
      "cl_mainline_coord_resume_20261226/takeover/P06_CLOSURE_29Q7.md",
      "889e2c960834cd95bb0f383e08ab9b23cc0d1e27f14bc1367b07a571e8fa8abf"
     ],
     "C4801": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CLOSURE_29Q7.txt",
      "3051fcae3fe53e1f4c8bb995310487a88debe97505f87c093aef0f2be7b3df9d"
     ],
     "C4806": [
      "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/check_29l.txt",
      "283bc13f44f489bc92a6f7d95386898edd83726e7539f1e87f0542a2ca927bb1"
     ],
     "C4809": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/P06_ID_29Q7.sh",
      "3eca62f4b0db5d32159cad97ba5c29ee0c331b8f51faa9914f2e4038ee3640d9"
     ],
     "C4810": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/receive_id7.py",
      "55ab4c60251d022b31980b96de473054c8e594be6064c0ac90f892ee494bdca1"
     ],
     "C4811": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/build_contact7.py",
      "185f6f4e2927cd287fbc87d30f406e602e3dc3250aa5ce9bf6632d84a30610b3"
     ],
     "C9813": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/release_q4.py",
      "ff43bf2180f1e689eb9a9492c06eae867554f38f6da75c49998e8ee948c0124c"
     ],
     "C8928": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/CURRENT_O_NUMPY.in.json",
      "a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf"
     ],
     "C6324": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/records/ORIGIN_REQUEST_N.json",
      "4422a5ffb94d330c87db37c6b27b754137d9d9d28e7b6f8b623cd3a6b4d430b8"
     ],
     "C6409": [
      "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/P06_BASE_29K.sh",
      "e39495d184dab9764d5fab7cf427ca0f93f65e50f0bb2b23f9293abfdea5bde7"
     ],
     "C610": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/review5/code/deps241.py",
      "9ea67514df1de7e1a78cb1fb770ecc7be6912567f5163dbae5ad2d474a4e3e60"
     ],
     "C4416": [
      "cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh",
      "e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"
     ],
     "C3895": [
      "cl131_post_seed2_tools/phase_b/ssh_log.py",
      "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
     ],
     "C6618": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/runtime_q6.py",
      "a967a8080eb63541542a175e374ff1371e71d37c47f32b814e0d5a38140f01ee"
     ],
     "C6619": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/link06_q6.py",
      "3c76498a1fdc3c4d1d5b02e0c36b7605a7f9820d44a838cedbd0e11016147f97"
     ]
    }
    src={k:pin(T/p,h) for k,(p,h) in pins.items()}
    count=[0,0]
    def yes(name,got,want):
        eq('POS '+name,got,want)
        count[0]+=1
    def no(name,reason,fn):
        got='ACCEPTED'
        try:fn()
        except ValueError as e:got=str(e)
        eq('NEG '+name,got,reason)
        count[1]+=1
    def module(key):
        m=ModuleType(key)
        exec(compile(src[key],pins[key][0],'exec'),vars(m))
        return m
    def encode(x):
        return (json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode('ascii')
    r,bridge,origin=map(module,('C4810','C4811','C9813'))
    request=src['C4809']
    previous=src['C4806']
    prior=src['C8928']
    base=json.loads(prior)
    index=json.loads(src['C6324'])
    paths=index['installation']
    exe=base['runtime']['python']['sha256']
    host=index['host']
    prefix=index['install_prefix']
    binary=paths['python']
    info='h5py-3.16.0.dist-info/'
    info_abs=paths['h5py.RECORD'][:-6]
    expected_paths=[binary,paths['h5py.RECORD'],info_abs+'WHEEL']
    eq('pinned path',base['runtime']['python'],dict(path=binary,real=binary,sha256=exe))
    eq('locked executable',all(exe.encode() in src[k] for k in ('C610','C4416','C6409')),True)
    eq('alias',base['alias'],index['alias'])
    eq('new bytes',sha(request),r.REQUEST)
    eq('relative script',pins['C4809'][0],r.REL)
    eq('wrapper bytes',sha(src['C3895']),r.WRAPPER)
    def approved_shell(buf):
        old=src['C6409'].decode().splitlines()
        lines=buf.decode().splitlines()
        if not (b'\r' not in buf and buf.endswith(b'\n') and lines[:3]==old[:3] and
                lines[3]==old[3].replace('P06_BASE_PY','P06_ID_Q7') and
                lines[-1]=='P06_ID_Q7' and lines.count('P06_ID_Q7')==1):
            raise ValueError('shell')
        code='\n'.join(lines[4:-1])+'\n'
        tree=ast.parse(code,feature_version=(3,10))
        imports=set()
        for n in ast.walk(tree):
            if type(n) is ast.Import:imports.update(i.name for i in n.names)
            if type(n) is ast.ImportFrom:imports.add(n.module)
        if imports!={'base64','csv','hashlib','io','json','os','re','stat','sys','email.parser'}:
            raise ValueError('imports')
        if any(isinstance(n,ast.Attribute) and n.attr in
               {'listdir','scandir','walk','glob','rglob','iterdir','system','popen'} for n in ast.walk(tree)):
            raise ValueError('enumeration')
        return code
    code=approved_shell(request)
    yes('A.shell',code.splitlines()[0].startswith('"""Metadata delta'),True)
    no('A.first','shell',lambda:approved_shell(request.replace(b'--help',b'-q',1)))
    no('A.package','imports',lambda:approved_shell(request.replace(b'import base64',b'import h5py, base64',1)))
    no('A.enumeration','enumeration',lambda:approved_shell(request.replace(b'os.uname()',b'os.listdir()',1)))
    m=ModuleType('id_29q7')
    exec(compile(code,'<P06_ID_Q7>','exec'),vars(m))
    yes('A.paths',[m.PATHS[k] for k in ('python','RECORD','WHEEL')],expected_paths)
    eq('only these keys',sorted(m.PATHS),['RECORD','WHEEL','python'])
    wh=b'Wheel-Version: 1.0\nRoot-Is-Purelib: false\nTag: cp310-cp310-manylinux_2_28_x86_64\n\n'
    meta=b'Name: h5py\nVersion: 3.16.0\n\n'
    so='h5py/h5.cpython-310-x86_64-linux-gnu.so'
    other='h5py/_other.abi3.so'
    entry='h5py/__init__.py'
    members={entry:b'fake entry',info+'METADATA':meta,info+'WHEEL':wh,so:b'fake extension',other:b'other'}
    def manifest(items):
        rows=[]
        for k,b in items.items():
            d=base64.urlsafe_b64encode(bytes.fromhex(sha(b))).decode().rstrip('=')
            rows.append(k+',sha256='+d+','+str(len(b)))
        rows.extend(['unrelated/ignored.py,,',info+'RECORD,,'])
        return ('\n'.join(rows)+'\n').encode()
    rec=manifest(members)
    fake_exe=b'<abstract executable object for pinned hash>'
    def fingerprints(b):
        # A simulated digest provider for the absent binary alone. No executable was supplied.
        return NS(hexdigest=lambda:exe) if b==fake_exe else hashlib.sha256(b)
    m.hashlib=NS(sha256=fingerprints)
    class Version(tuple):
        releaselevel='final'
    class OS:
        O_DIRECTORY,O_PATH,O_NOFOLLOW,O_CLOEXEC,O_RDONLY,O_NONBLOCK,O_NOCTTY=1,2,4,8,0,16,32
        def __init__(self,change):
            self.change=change
            self.opened=[]
            self.handles={}
            self.next=0
            self.body=dict(zip(expected_paths,[fake_exe,rec,wh]))
            if change=='exe':self.body[binary]=b'wrong'
            if change=='wheel':self.body[expected_paths[2]]=wh+b'!'
            if change=='missing':self.body.pop(expected_paths[2])
        def uname(self):
            return NS(nodename='wrong' if self.change=='host' else host)
        def resolve(self,parent,name):
            return name if parent is None else self.handles[parent].rstrip('/')+'/'+name
        def open(self,name,flags,dir_fd=None):
            path=self.resolve(dir_fd,name)
            if not flags & self.O_NOFOLLOW:raise AssertionError('follow')
            if flags & self.O_DIRECTORY:
                if not flags & self.O_PATH:raise AssertionError('directory read')
            elif path not in expected_paths:raise AssertionError('input scope')
            else:self.opened.append(path)
            self.next+=1
            self.handles[self.next]=path
            return self.next
        def props(self,path):
            if path in expected_paths and path not in self.body:raise FileNotFoundError
            kind=0o100600 if path in self.body else 0o40700
            size=len(self.body.get(path,b''))
            if path==expected_paths[1]:
                if self.change=='link':kind=0o120777
                if self.change=='limit':size=4194305
            return NS(st_dev=1,st_ino=1,st_mode=kind,st_size=size,st_mtime_ns=2,st_ctime_ns=3)
        def stat(self,name,dir_fd,follow_symlinks):
            if follow_symlinks:raise AssertionError('stat follows')
            return self.props(self.resolve(dir_fd,name))
        def fstat(self,fd):
            q=self.props(self.handles[fd])
            if self.change=='race' and self.handles[fd]==binary:q.st_ino=7
            return q
        def fdopen(self,fd,mode,closefd):
            if mode!='rb' or closefd:raise AssertionError('mode')
            return io.BytesIO(self.body[self.handles[fd]])
        def close(self,fd):self.handles.pop(fd)
    def invoke(change=''):
        m.os=OS(change)
        m.sys=NS(flags=NS(isolated=True,no_site=change!='site'),dont_write_bytecode=True,
                 executable=binary,prefix=prefix,base_prefix='x' if change=='prefix' else prefix,
                 implementation=NS(name='cpython'),version_info=Version((3,10,73)),
                 stdout=NS(buffer=io.BytesIO()))
        rc=m.main()
        if m.os.handles:raise AssertionError('handles')
        return rc,m.sys.stdout.buffer.getvalue(),m.os.opened
    rc,obs,readers=invoke()
    declared={k:[sha(b),len(b)] for k,b in members.items()}
    fixture=dict(kind='P06_ID_Q7_OBSERVATION',host=host,python=binary,exe_sha256=exe,reported='3.10.73',
                 h5py=dict(directory=info,record_sha256=sha(rec),tags=['cp310-cp310-manylinux_2_28_x86_64'],
                           build=None,declared=declared),release=False,authorization=False,loaded=False)
    yes('B.entry',(rc,sha(obs),readers),(0,sha(encode(fixture)),expected_paths))
    yes('B.format',r.frame(obs),fixture)
    for delta,reason in {'host':'host','site':'isolation','prefix':'prefix','exe':'executable',
         'link':'RECORD','limit':'RECORD','race':'python','wheel':'wheel_record',
         'missing':'identity_unavailable'}.items():
        exit_code,returned,opened=invoke(delta)
        eq('NEG B.'+delta,(exit_code,returned),(5,encode(dict(kind='HOLD',reason=reason))))
        count[1]+=1
    def rejects_manifest(buf,body=wh):
        try:m.projection(buf,body)
        except m.Hold as e:raise ValueError(str(e)) from e
    no('B.injection','extension_name',lambda:rejects_manifest(rec.replace(b'h5py/h5.',b'h5py/../h5.')))
    no('B.duplicate','unique',lambda:rejects_manifest(rec+rec.splitlines(keepends=True)[0]))
    no('B.meta','coverage',lambda:rejects_manifest(manifest({k:v for k,v in members.items() if k!=info+'METADATA'})))
    no('B.hash','record_fields',lambda:rejects_manifest(rec.replace(b'sha256=',b'other=',1)))
    bad_tag=wh.replace(b'cp310-',b'cp311-',1)
    no('B.tag','tag',lambda:rejects_manifest(manifest({**members,info+'WHEEL':bad_tag}),bad_tag))
    # C: transport. The synthetic frame deliberately reuses the three old observer hashes.
    old=r.previous(previous)
    ref=previous.decode('utf-8-sig').splitlines()
    yes('C.history',old,dict(entry=ref[70].split()[2],meta=ref[101].split()[2],record=ref[105].split()[2]))
    wire=deepcopy(fixture)
    wire['h5py']['record_sha256']=old['record']
    wire['h5py']['declared'][entry][0]=old['entry']
    wire['h5py']['declared'][info+'METADATA'][0]=old['meta']
    def transaction(change=''):
        row=deepcopy(wire)
        if change in ('loaded','release','authorization'):row[change]=True
        if change=='record':row['h5py']['record_sha256']='f'*64
        if change=='entry':row['h5py']['declared'][entry][0]='f'*64
        if change=='meta':row['h5py']['declared'][info+'METADATA'][0]='f'*64
        if change=='path':row['h5py']['declared']['h5py/../x.so']=row['h5py']['declared'].pop(so)
        if change=='ambiguous':row['h5py']['declared']['h5py/h5.so']=['b'*64,42]
        if change=='size':row['h5py']['declared'][so][1]=True
        if change=='ver':row['reported']='3.11.1'
        if change=='key':row['unexpected']=None
        if change=='alias':row['python']=index['alias']
        if change=='directory':row['h5py']['directory']='another'
        if change=='tags':row['h5py']['tags']=['cp311-cp311-linux_x86_64']
        out=encode(row)
        if change=='duplicate':out=b'{"loaded":false,'+out[1:]
        if change=='crlf':out=out.replace(b'\n',b'\r\n')
        if change=='extra':out+=out
        err=b'oops' if change=='error' else b''
        hdr=dict(n=1,host='10.4.42.241',start='2001-01-01T10:00:01+08:00',
            end='2001-01-01T10:00:02+08:00',rc=0,request_sha256=sha(request),
            stdout_sha256=sha(out),stderr_sha256=sha(err))
        if change in ('n','host','rc','end','start','request_sha256','stdout_sha256','stderr_sha256'):
            hdr[change]={'n':2,'host':'x','rc':False,'end':'2001-01-01T10:00:03+08:00',
                         'start':'2001-01-01T10:00:01+00:00'}.get(change,'f'*64)
        bundle={'request.txt':request if change=='copy' else request.replace(b'\n',b'\r\n'),
                'meta.json':encode(hdr),'stdout.txt':out,'stderr.txt':err}
        term=dict(cmd=r.COMMAND,exit_code=1 if change=='outer' else 0,
                  output=(out.decode('ascii')+'\n[ssh_log] #1 host=10.4.42.241 rc=0\n').replace('\n','\r\n'))
        if change=='command':term['cmd']+=' '
        if change=='terminal':term['output']+='#'
        return r.receive(request+(b' ' if change=='request' else b''),
                src['C3895']+(b' ' if change=='wrapper' else b''),bundle,term,
                number=1,start='2001-01-01T10:00:00+08:00',until='2001-01-01T10:00:03+08:00',
                history=previous+(b' ' if change=='old' else b''),log=log if not change else lambda *v:None)
    yes('C.complete',transaction(),dict(observation=wire,number=1,
          start='2001-01-01T10:00:01+08:00',end='2001-01-01T10:00:02+08:00',
          raw=sha(encode(wire)),history=sha(previous),authorization=False))
    cases={'loaded':'boundary','release':'boundary','authorization':'boundary',
        'record':'historical record','entry':'historical entry','meta':'historical meta',
        'path':'extension','ambiguous':'ambiguous','size':'row','ver':'version','key':'kind',
        'alias':'identity','directory':'locator','tags':'tags','duplicate':'duplicate','crlf':'encoding',
        'extra':'frame','error':'error size','n':'number','host':'host','rc':'real exit','end':'window',
        'start':'timezone','request_sha256':'sent','stdout_sha256':'stdout','stderr_sha256':'stderr',
        'copy':'saved copy','outer':'wrapper exit','command':'command','terminal':'terminal',
        'request':'request','wrapper':'wrapper','old':'history pin'}
    for key,why in cases.items():no('C.'+key,why,lambda:transaction(key))
    # D: trusted inputs are separate synthetic issuer documents, never a site-derived baseline.
    def packed(items):
        stream=io.BytesIO()
        with zipfile.ZipFile(stream,'w') as z:
            for k,v in items.items():
                z.writestr(zipfile.ZipInfo(k,(2001,1,1,0,0,0)),v)
        return stream.getvalue()
    def item(path,h):return dict(path=path,real=path,sha256=h)
    site=paths['h5py'][:-len(entry)]
    py=dict(version='3.10.73',file=base['runtime']['python'],alias=index['alias'])
    lib=dict(version='3.16.0',entry=item(site+entry,sha(members[entry])),
             native={'h5py.h5':item(site+so,sha(members[so]))})
    def verify(role,value,doc,source,change=''):
        o=dict(host=host,origin='INDEPENDENT_RELEASE',role=role,document=sha(doc),value=deepcopy(value))
        if change=='alias':o['value']['alias']=binary
        if change=='host':o['host']='other'
        if change=='member':o['value']['native']['h5py.h5']['sha256']='b'*64
        if change=='module':o['value']['native']['h5py.wrong']=o['value']['native'].pop('h5py.h5')
        if change=='extension':o['value']['native']={}
        if change=='origin':o['origin']='OBSERVED'
        raw=encode(o)
        return bridge.independent(origin,role,doc+(b'x' if change=='doc' else b''),raw,
               'f'*64 if change=='pin' else sha(raw),prior,source=source)
    lock='APPROVED_SAME_BUILD_LOCK'
    pub='TRUSTED_RELEASE_RECORD'
    wheel='ORIGINAL_WHEEL'
    obj=packed(members)
    doc=b'test review for both roles'
    p=verify('python',py,doc,lock)
    h=verify('h5py',lib,doc,pub)
    z=verify('h5py',lib,obj,wheel)
    yes('D.python',p['value'],py)
    yes('D.record',h['value'],lib)
    yes('D.wheel',z['checked'],{k:declared[k] for k in (entry,info+'METADATA',info+'WHEEL',so)})
    def match(v,buf=obs):return bridge.compare(origin,r,prior,v,buf)
    for name,v in (('python',p),('record',h),('wheel',z)):
        k=v['role']
        yes('D.align_'+name,match(v),dict(role=k,observation=sha(obs),
             review=v['proof'][k+'_pin'],match=True,authorization=False,loaded=False))
    yes('D.reuse',sorted((p['proof']|z['proof']).keys()),['h5py','h5py_pin','python','python_pin'])
    for key,why in {'alias':'python lock','host':'python source','origin':'python source',
                    'pin':'python projection','doc':'python source'}.items():
        no('D.'+key,why,lambda:verify('python',py,doc,lock,key))
    for key,why in {'member':'wheel bytes','module':'h5py extension','extension':'h5py build'}.items():
        no('D.'+key,why,lambda:verify('h5py',lib,obj,wheel,key))
    no('D.provenance','source',lambda:verify('python',py,doc,'SITE'))
    no('D.measured','observed source',lambda:verify('python',py,obs,lock))
    no('D.old','observed source',lambda:verify('h5py',lib,previous,pub))
    no('D.wrong_role','wheel role',lambda:verify('python',py,doc,wheel))
    no('D.version','wheel metadata',lambda:verify('h5py',lib,packed({**members,info+'METADATA':
          meta.replace(b'3.16.0',b'3.16.1')}),wheel))
    no('D.changed','review changed',lambda:match({**p,'authorization':True}))
    no('D.patch','patch',lambda:match(p,encode({**fixture,'reported':'3.10.74'})))
    bad=deepcopy(fixture)
    bad['h5py']['declared'][so][0]='b'*64
    no('D.extension_difference','declared member',lambda:match(h,encode(bad)))
    bad=deepcopy(fixture)
    bad['h5py']['declared'][info+'WHEEL'][1]+=1
    no('D.wheel_difference','archive rows',lambda:match(z,encode(bad)))
    for k,(rel,h) in pins.items():eq('post '+k,sha((T/rel).read_bytes()),h)
    eq('plan unchanged',sha((W/'PLAN_ID7.md').read_bytes()),plan)
    eq('receipt unchanged',sha((W/'CLAIMS_PLAN_ID7.txt').read_bytes()),receipt)
    log('SUMMARY ID7 synthetic POS NEG',count,'pinned',len(pins),'no live input or command')

with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
