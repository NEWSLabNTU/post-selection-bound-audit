from pathlib import Path
from hashlib import sha256
import ast,inspect,types,zlib,sys,os,json
D=Path(__file__).resolve().parent
T=D.parents[13]
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise AssertionError(k)
def h(b):return sha256(b).hexdigest()
def pinned(p,pin):
    b=p.read_bytes()
    eq(p.name,h(b),pin)
    return b
z=pinned(D/'records/zero3.txt','a03215c21b88226c71029b59e866561915fa2c2a52274ab5edd157816b9653fe').decode('utf-8-sig').splitlines()
eq('zero',z[-1],'RESULT: PASS')
pinned(D/'PLAN3.txt','c570541a43d6b92900c68cd327e4195c5150874414fdeb56b8f94128051e5230')
def get(i):
    s,=[x for x in z if x.startswith('C%d | sha | '%i)]
    _,_,rel,pin=s.split(' | ')
    return pinned(T/rel[3:],pin)
def load(name,b):
    m=types.ModuleType(name)
    m.__file__=str(D/(name+'.py'))
    exec(compile(b,m.__file__,'exec'),vars(m))
    return m
def reject(k,reason,fn):
    try:fn()
    except ValueError as e:observed=str(e)
    else:observed='accepted'
    eq(k,observed,reason)
def out(file,b):
    with (D/file).open('xb') as f:f.write(b)
    eq(file,h((D/file).read_bytes()),h(b))
    print('bytes',file,len(b))
phase=pinned(D/'phase.py','df542e45da8c18898dfd314c7f72ed2c6fe30e4d7dc5731a5a56aaa9ce79775b')
M=load('phase',phase)
zb=get(5114)
Z=M.load(zb,M.ZPIN,'deploy_q2')
outer=get(7411)
files=Z.package(T)
tsv=get(7548).decode('utf-8-sig').splitlines()
catalog={r[1]:(int(r[2]),r[3]) for r in (line.split('\t') for line in tsv[1:])}
items=dict(files,**{'deploy_q2.py':zb})
eq('independent-catalog',{n:(len(b),h(b)) for n,b in items.items()}==catalog,True)
eq('ordinary eight',sum(map(len,files.values())),79263)
eq('original three unchanged',not set(Z.BUNDLE).intersection(Path(x.split('\t')[1]).name for x in get(5110).decode().splitlines()[1:]),True)
expected=M.expect(Z)
eq('names',len(expected),9)
bad=dict(files)
bad[Z.LIVE]+=b'!'
reject('byte','Q2-deploy',lambda:M.image(Z,bad,outer))
root=D/'records'/'local'
root.mkdir(mode=0o700)
actual=M.place(Z,root,files,outer)
readback={k:v[1] for k,v in actual.items()}
eq('readback',readback==expected,True)
M.receipt(Z,readback)
reject('occupied','occupied',lambda:M.place(Z,root,files,outer))
reject('receipt','support-receipt',lambda:M.receipt(Z,dict(readback,**{'outer.py':'0'*64})))
eq('sample cost',M.budget(Z,files,outer,4096),(135168,11))
node,=[n for n in ast.walk(ast.parse(phase)) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr=='start']
eq('Z.start kwargs',tuple(k.arg for k in node.keywords),tuple(inspect.signature(Z.start).parameters))
eq('count',len(node.keywords),18)
# Original administrative guard and launch settings. No login or invocation.
orig=get(6458).decode()
guard=orig[:orig.index('def targets(')]
head=ast.literal_eval(next(x.value for x in ast.parse(get(6462)).body if isinstance(x,ast.Assign) and x.targets[0].id=='HEAD'))
head=head.replace(b'ND_INSTALL_ONLY_29O',b'ND_SUPPORT_ONLY_29Q')
wrapper=load('ssh_log',get(3895))
def encode(b):return zlib.compress(b,9).hex()
rows=M.image(Z,files,outer)
code=phase.decode()+'\n'+guard+'\n'+"""def main():
    import pwd,resource
    who=pwd.getpwuid(os.getuid())
    guard(os.uname().nodename,os.getuid(),os.geteuid(),who.pw_name,who.pw_dir,
          sys.executable,sys.implementation.name,sys.version_info[:3],
          (sys.flags.isolated,sys.flags.no_site,sys.flags.dont_write_bytecode),
          resource.getrlimit(resource.RLIMIT_CORE),os.environ,len(os.sched_getaffinity(0)))
    for d in (HOME.parent,HOME):
        s=d.lstat()
        parent_ok(s.st_uid,s.st_mode,stat.S_ISDIR(s.st_mode),d.resolve()==d,0 if d==HOME.parent else os.getuid())
    directory(BASE)
    directory(ROOT)
    decode=lambda s:zlib.decompress(bytes.fromhex(s))
    Z=load(decode(BOOT),ZPIN,'deploy_q2')
    data={k:decode(v) for k,v in BLOB.items()}
    files=Z.verify_bytes({k:data['parent/'+k] for k in Z.BUNDLE})
    for _ in range(2):
        fs=os.statvfs(BASE)
        need_bytes,objects=budget(Z,files,data['outer.py'],max(4096,fs.f_frsize))
        capacity(fs.f_bavail*fs.f_frsize,fs.f_favail,need_bytes,objects,
            resource.getrlimit(resource.RLIMIT_FSIZE)[0],resource.getrlimit(resource.RLIMIT_NOFILE)[0],
            max(map(len,data.values())))
    detail=place(Z,BASE,files,data['outer.py'])
    pins={n:v[1] for n,v in detail.items()}
    receipt(Z,pins)
    print(json.dumps(dict(state='SUPPORT_READ_BACK',files=pins,bytes=sum(v[0] for v in detail.values()),
                          time_ns=time.time_ns()),sort_keys=True,separators=(',',':')),flush=True)
"""
code+="\nHOME=BASE.parent\nBOOT="+repr(encode(zb))+"\nBLOB="+repr({k:encode(b) for k,b in rows.items()})+"\n"
code+="try:main()\nexcept BaseException as e:\n    print('HOLD',type(e).__name__,flush=True)\n    raise SystemExit(1)\n"
compile(code,'support_only.py','exec')
req=head+code.encode()+b'ND_SUPPORT_ONLY_29Q\n'
eq('wrapper deny',wrapper.DENY.search(req.decode()) is None,True)
eq('wrapper removal',wrapper.RM.findall(req.decode()),[])
eq('loader selection',req.count(b'\ntry:main()\n'),1)
eq('embedded',{k:zlib.decompress(bytes.fromhex(encode(v))) for k,v in rows.items()}==rows,True)
out('support_only.sh',req)
out('READBACK.json',(json.dumps(expected,sort_keys=True,separators=(',',':'))+'\n').encode())
out('deploy_q2.py',zb)
print('RESULT: PASS')
