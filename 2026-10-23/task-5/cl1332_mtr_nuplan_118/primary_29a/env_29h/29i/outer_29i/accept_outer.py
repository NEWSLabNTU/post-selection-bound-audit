"""P06 29I. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[4]
pins={
 "C5700": [
  "cl_mainline_coord_resume_20261226/takeover/NEXT_RUNTIME_PRIMARY_29I.md",
  "d8b20984fcd6ff5f6c5e1351d893b7e7d03a41460291acb314881ff354557a96"
 ],
 "C5701": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_NEXT_RUNTIME_PRIMARY_29I.txt",
  "b6892363d3d72a8c12b93ac5d68296b3fcce51341115511f897504a50ec3f72b"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C5702": [
  "cl_mainline_coord_resume_20261226/takeover/records/accept_late29i.txt",
  "d1277ec3dce6d22c8eb39777b4c8197d5dd552bcce6fa575cc88448ab8df5b21"
 ],
 "C4063": [
  "cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json",
  "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
 ],
 "C4416": [
  "cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh",
  "e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"
 ],
 "C4438": [
  "cl_mainline_coord_resume_20261226/takeover/records/bind_admin29i.txt",
  "ccfe6a630607f4dc2787e9b465bc03013f94d0485e60e867337276109845085d"
 ],
 "C4460": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_COMPONENTS_29I.md",
  "a0027dae60e89beec915b34fc56154e6f505df6ce7c181379ecf8a2c5611a135"
 ],
 "C4461": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_HANDOFF_P06_COMPONENTS_29I.txt",
  "591937afcb76817e0c7f0c6b0ce799fd132aec7c0ae6a259c80680844f9495e6"
 ],
 "C4607": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ],
 "C4477": [
  "cl_mainline_coord_resume_20261226/takeover/records/accept_late29i.txt",
  "d1277ec3dce6d22c8eb39777b4c8197d5dd552bcce6fa575cc88448ab8df5b21"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "C5703": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/step0_outer.py",
  "da4ab8f48687a5496925987ba38e995eb011548aec20615172f94c9a78f5c8e3"
 ],
 "C5704": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/records/step0_outer.txt",
  "77710b277f298f9cb93453ddb348fd94e3f51b6ef1f17382896ace9e373c95be"
 ],
 "C5705": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/P06_OUTER_29I.sh",
  "ecac1d6bb6e00bc26b57cc259d5232e9f2d541f8fdccb12f31eeb6085da8539a"
 ],
 "C5706": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/receive_outer.py",
  "8b0f3879a437c52111953e6dc3da3ea955f5ddf8b38f65aaa5dbaa51ab00ab1f"
 ],
 "C3201": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
  "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
 ],
 "C5059": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/receive_i.txt",
  "df34fe1bc41ffd070a7d449d2efd4f8c18e5254b7d4c339948cc70563893d518"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/accept_outer.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    import ast, io, stat, types
    me()
    for k,n,h in (('C5708','PLAN_OUTER_29I.md',sys.argv[2]),('C5709','CLAIMS_PLAN_OUTER_29I.txt',sys.argv[3])):
        pins[k]=[str((W/n).relative_to(T)),h]
    pair('C5708','C5709')
    assignment=pair('C5700','C5701')
    eq("first item only",lines('C5704')[-1],"RESULT: PASS")
    # Extract only the original ordinary constants. Never execute existing host programs.
    original=ast.parse(raw('C4607').decode('utf-8-sig'))
    defs={a.targets[0].id:a.value for a in original.body if isinstance(a,ast.Assign)}
    roots=tuple(ast.literal_eval(v) for v in defs['ROOTS'].elts[1:])
    names=ast.literal_eval(defs['OUTER'])
    eq('R1 original roles',names,('cl149_gate','cl131','cl131.common','cl131.scoring'))
    eq('R1 two roots',len(roots),2)
    req=raw('C5705')
    log("request bytes",len(req))
    head="nvidia-smi --help >/dev/null 2>&1 || exit $?\nexport CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1\nexec "+ast.literal_eval(defs['PYTHON'])+" -IBS -X utf8 -c '\n"
    text=req.decode('ascii')
    eq('R1 shell',text.startswith(head) and text.count("'")==2 and text.endswith("\n'\n") and '\r' not in text,True)
    body=text[len(head):-2]
    def inside(code):
        tree=ast.parse(code)
        base=ast.literal_eval(tree.body[1].value)
        roles=ast.literal_eval(tree.body[2].value)
        calls={ast.unparse(n.func) for n in ast.walk(tree) if isinstance(n,ast.Call)}
        return (base==roots and roles==names and
            [a.name for a in ast.walk(tree) if isinstance(a,ast.alias)]==['hashlib','json','os','stat','sys'] and
            {n for n in calls if n.startswith('os.')}=={'os.open','os.close','os.stat','os.fstat','os.read'} and
            not calls.intersection({'__import__','open','eval','exec','compile'}) and
            'follow_symlinks=False' in code and code.count('os.O_NOFOLLOW')==2 and
            'os.O_RDONLY' in code and 'os.O_PATH' in code and not any(v in code for v in ('O_RDWR','O_WRONLY','O_CREAT')))
    eq("R1 static allowed",inside(body),True)
    eq("R1 wrong root",inside(body.replace(roots[1],roots[1]+'/other',1)),False)
    eq("R1 extra list",inside(body+'\nos.listdir(".")\n'),False)
    eq("R1 business import",inside(body+'\nimport cl131\n'),False)
    eq("R1 open changed",inside(body.replace("O_RDONLY","O_RDWR",1)),False)
    exe=compile(body,'<candidate-in-memory-only>','exec',dont_inherit=True)
    receiver=types.ModuleType('receive_outer')
    exec(compile(raw('C5706'),'receive_outer.py','exec',dont_inherit=True),receiver.__dict__)
    eq("R1 receiver fixed names roots digest",(receiver.NAMES,receiver.ROOTS,receiver.REQUEST),(names,roots,sha(req)))
    # A hand-constructed source layout. The bytes are not importable software.
    A,B=(tuple(x.strip('/').split('/')) for x in roots)
    base=[A+('cl149_gate.py',),B+('cl131','__init__.py'),B+('cl131','common.py'),B+('cl131','scoring.py')]
    payloads=[b'gate\0',b'',b'\xff'*65539,b'not-a-program']
    allowed={root+tuple((n.replace('.','/')+ext).split('/')) for root in (A,B) for n in names for ext in ('.py','/__init__.py')}
    prefixes={p[:i] for p in allowed for i in range(len(p)+1)}
    eq("R1 finite source candidates",len(allowed),16)
    def node(ino,data=None):
        return types.SimpleNamespace(st_dev=4,st_ino=ino,st_nlink=1,st_size=len(data or b''),data=data,
            st_mode=(stat.S_IFDIR|0o700) if data is None else (stat.S_IFREG|0o600),st_mtime_ns=33,st_ctime_ns=42)
    class Memory:
        O_PATH=1
        O_NOFOLLOW=2
        O_CLOEXEC=4
        O_DIRECTORY=8
        O_RDONLY=16
        O_NONBLOCK=32
        O_NOCTTY=64
        def add(self,p,b):
            for i in range(1,len(p)):
                self.tree.setdefault(p[:i],node(200+len(self.tree)))
            self.tree[p]=node(200+len(self.tree),b)
        def __init__(self,fault):
            self.tree={():node(1)}
            self.seq=3
            self.handles={}
            self.fault=fault
            self.opens=[]
            self.errors=[]
            self.paths=base.copy()
            if fault=='valid_package':self.paths[0]=A+('cl149_gate','__init__.py')
            if fault=='valid_nested':self.paths[-1]=B+('cl131','scoring','__init__.py')
            if fault=='parent':self.paths[-1]=A+('cl131','scoring.py')
            if fault=='module_parent':self.paths[1]=B+('cl131.py',)
            for p,b in zip(self.paths,payloads):self.add(p,b)
            if fault=='missing':del self.tree[base[-1]]
            if fault=='double':self.add(B+('cl149_gate.py',),payloads[0])
            if fault=='both':self.add(A+('cl149_gate','__init__.py'),payloads[0])
            if fault=='link':self.tree[base[0]].st_mode=stat.S_IFLNK|0o777
            if fault=='link_parent':self.tree[B+('cl131',)].st_mode=stat.S_IFLNK|0o777
            if fault=='link_root':self.tree[A].st_mode=stat.S_IFLNK|0o777
            if fault=='special':self.tree[base[2]].st_mode=stat.S_IFIFO|0o600
            if fault=='multiple':self.tree[base[-1]].st_nlink=2
            if fault=='alias':self.tree[base[2]].st_ino=self.tree[base[0]].st_ino
            if fault=='root_alias':self.tree[B].st_ino=self.tree[A].st_ino
            if fault=='short':self.tree[base[2]].st_size+=1
            if fault=='long':self.tree[base[2]].st_size-=1
        def path(self,fd,n):
            if fd is None and n=='/':return ()
            p=self.handles[fd][0]+(n,)
            if p not in prefixes or '/' in n or n in ('.','..'):self.errors.append('outside')
            return p
        def stat(self,n,*,dir_fd,follow_symlinks):
            if follow_symlinks is not False:self.errors.append('follow')
            p=self.path(dir_fd,n)
            if p not in self.tree:raise FileNotFoundError()
            return self.tree[p]
        def open(self,n,flags,*,dir_fd):
            p=self.path(dir_fd,n)
            v=self.tree[p]
            if stat.S_ISDIR(v.st_mode):
                if flags!=15:self.errors.append('dir flags')
            else:
                if flags!=118 or p not in allowed:self.errors.append('file flags')
                self.opens.append(p)
                if self.fault=='denied' and p==base[0]:raise PermissionError()
                if self.fault=='replace' and p==base[0]:v=node(888,v.data)
            self.seq+=1
            self.handles[self.seq]=[p,v,0]
            return self.seq
        def fstat(self,fd):return self.handles[fd][1]
        def read(self,fd,length):
            p,v,at=self.handles[fd]
            if self.fault=='revision' and p==base[0]:v.st_ctime_ns=43
            if self.fault=='late' and p==base[-1]:self.add(B+('cl149_gate.py',),b'late')
            if self.fault=='swapdir' and p==base[-1]:self.tree[A]=node(889)
            b=v.data[at:at+length]
            self.handles[fd][2]+=len(b)
            return b
        def close(self,fd):del self.handles[fd]
    def run(fault):
        mem=Memory(fault)
        out=io.BytesIO()
        def exit_code(rc):raise SystemExit(rc)
        mods={'os':mem,'stat':stat,'json':json,'hashlib':hashlib,'sys':types.SimpleNamespace(exit=exit_code,stdout=types.SimpleNamespace(buffer=out))}
        def provide(name,*args):return mods[name]
        built={k:__import__('builtins').__dict__[k] for k in ('__build_class__','Exception','OSError','FileNotFoundError','str','dict','len','min','bool','enumerate','reversed')}
        built['__import__']=provide
        code=None
        try:exec(exe,{'__name__':'outer_memory','__builtins__':built})
        except SystemExit as ex:code=ex.code
        return code,out.getvalue(),mem
    def compact(obj):return (json.dumps(obj,sort_keys=True,separators=(',',':'))+'\n').encode('ascii')
    def args(rc,so):
        meta=compact(dict(n=101,host='10.4.42.241',start='2000-01-01T00:00:02+08:00',end='2000-01-01T00:00:03+08:00',
            rc=rc,request_sha256=sha(req),stdout_sha256=sha(so),stderr_sha256=sha(b'')))
        return dict(request=req,logged_request=req.replace(b'\n',b'\r\n'),stdout=so,stderr=b'',metadata=meta,
            number=101,meta_sha=sha(meta),start='2000-01-01T00:00:01+08:00',until='2000-01-01T00:00:05+08:00')
    cases=[('R2','valid','SOURCE_BYTES'),('R2','valid_package','SOURCE_BYTES'),('R2','valid_nested','SOURCE_BYTES'),
        ('R2','missing','MISSING'),('R2','double','AMBIGUOUS'),('R2','both','AMBIGUOUS'),
        ('R2','parent','PARENT'),('R2','module_parent','PARENT'),
        ('R3','link','LINK'),('R3','link_parent','LINK'),('R3','link_root','NOT_DIRECTORY'),
        ('R3','special','NOT_SINGLE_SOURCE'),('R3','multiple','NOT_SINGLE_SOURCE'),
        ('R3','alias','ALIAS'),('R3','root_alias','ROOT_ALIAS'),
        ('R4','short','SHORT'),('R4','long','LONG'),('R4','revision','CHANGED'),('R4','late','CHANGED'),
        ('R4','swapdir','CHANGED'),('R4','replace','CHANGED'),('R4','denied','OS_ERROR')]
    for prop,fault,want in cases:
        code,so,mem=run(fault)
        row=json.loads(so)
        success=want=='SOURCE_BYTES'
        key=prop+' '+fault
        eq(key+' state',(code,row['state']),(0 if success else 1,want))
        eq(key+' clean',(mem.errors,len(mem.handles)),([],0))
        obj=receiver.receive(**args(code,so))
        if success:
            expected={name:dict(path='/'+'/'.join(p),size=len(b),sha256=sha(b)) for name,p,b in zip(names,mem.paths,payloads)}
            eq(key+' same path size SHA and reads',obj==dict(state='STATIC_SOURCES_ONLY',reason=None,sources=expected) and mem.opens==mem.paths,True)
        else:
            eq(key+' no partial',obj==dict(state='HOLD',reason=want,sources=None) and row['records'] is None,True)
            if prop in ('R2','R3'):eq(key+' no content',len(mem.opens),0)
        if fault=='valid':positive=so
    original=args(0,positive)
    faults=[('meta_sha','0'*64,'receipt'),('number',102,'channel'),('request',req+b'x','request'),
            ('logged_request',req,'request'),('stdout',positive+b'\n','streams'),('stderr',b'x','streams'),
            ('until','2000-01-01T00:00:03+08:00','window')]
    def rejected(kwargs):
        try:receiver.receive(**kwargs)
        except receiver.Hold as ex:return str(ex)
        return 'ACCEPTED'
    for k,value,why in faults:eq('R5 '+k,rejected({**original,k:value}),why)
    for key,why in [('origin','frame'),('missing','incomplete'),('root','location'),('parent','parent'),('size','identity'),('digest','identity'),('extra','frame')]:
        bad=json.loads(positive)
        if key=='origin':bad[key]='other'
        if key=='missing':bad['records'].pop()
        if key=='root':bad['records'][0][0]=True
        if key=='parent':bad['records'][3][0]=0
        if key=='size':bad['records'][0][2]=-1
        if key=='digest':bad['records'][0][3]='?'
        if key=='extra':bad['path']='unexpected'
        eq('R6 '+key,rejected(args(0,compact(bad))),why)
    eq('R6 changed exit',rejected(args(1,positive)),'stop')
    eq('counts',(len(cases),len(faults),8),(22,7,8))
    raw('C5705')
    raw('C5706')
    me()
    log('RESULT: PASS')
print('P06 local synthetic outer sources only')
