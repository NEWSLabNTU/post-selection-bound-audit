from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
D=root/'cl_mainline_coord_resume_20261226/takeover/DISPATCH_MTR_WOMD_PC_RELEASE_20261226_r3.md'
A=root/'cl_mainline_owner_mtr_womd_20261226/OWNER_RULING_MTR_WOMD_20261226_1421.md'
T=mt/'first_read_two_kept'
R=mt/'first_read_pre06/RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json'
Dpin='95a05fb3fdc1a9cf1107b779fafd94042b7f598f9387923d1e334609da1bb8c3'
Apin='c5caedf78d3e2904652a3628f27b8c6345491725d2b07675220ef6374dc6b1f3'
Rpin='73966b19d84de9d742fdc21b78910a3aea397e866b3f1abcf81bd412d8ad7bd9'
import os,datetime,stat
run=mt/'run1_1226_pc'
dest=run/'RELEASE.json'
fill=T/'fill_ruling44.py'
fpin='7ce8983b3475933154d64c40bc0858bba92dd32d3ff97ff5b4c87b1165c4c8a8'
ck('dispatch',sha(D.read_bytes()),Dpin)
refs={}
pins={}
for ln in D.read_text('utf8').splitlines():
 a=ln.split(' | ')
 if len(a)==4 and a[1] in ('sha','exec'):
    refs[a[0]]=root/a[2][3:]
    pins[a[0]]=a[3]
def check_originals():
 for name,f in refs.items():ck(name+' '+str(f),sha(f.read_bytes()),pins[name])
 for name,f in [('C37',R),('C16',A),('C73',fill)]:ck(name+' path',refs[name],f)
 ck('authority',sha(A.read_bytes()),Apin)
 ck('fill',sha(fill.read_bytes()),fpin)
 ck('candidate',sha(R.read_bytes()),Rpin)
def canon(d):return (json.dumps(d,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def expected(d):
 from copy import deepcopy
 x=deepcopy(d)
 x.update(valid_from_ns=1798266060000000000,expires_ns=1798525260000000000,owner_ruling={'path':'/home/thsxw/mtr_womd_first_read_run1/signed/'+A.name,'sha256':Apin})
 return canon(x)
def check_code(d):
 m=json.loads(refs['C28'].read_bytes())
 ck('81 entries',len(m),81)
 ck('manifest',d['code']==m,True)
 for n,h in m.items():
    p=T/'code'/n
    ck(n,sha(p.read_bytes()),h)
PIN='c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9'
ck('filled',sha(dest.read_bytes()),PIN)
doc=json.loads(dest.read_bytes())
prelude="nvidia-smi --help >/dev/null || exit 70\nset -eu\numask 077\nexport CUDA_VISIBLE_DEVICES=''\n"
def newfile(name,b):
    if type(b)==str:b=b.encode()
    with (home/name).open('xb') as f:f.write(b)
    say('prepared',name,len(b),sha(b))
    return sha(b)
import ast
wrapper=root/'cl131_post_seed2_tools/phase_b/ssh_log.py'
ck('original wrapper',sha(wrapper.read_bytes()),'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
wsource=wrapper.read_text('utf8')
rules={n.targets[0].id:re.compile(ast.literal_eval(n.value.args[0])) for n in ast.parse(wsource).body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in ('DENY','RM')}
ck('two wrapper rules',sorted(rules),['DENY','RM'])
def static(f,pin):
    raw=f.read_bytes()
    ck(f.name+' input',sha(raw),pin)
    s=raw.decode()
    ck('site first',s.startswith('nvidia-smi --help >/dev/null || exit 70\n'),True)
    ck('LF',b'\r' not in raw and raw.endswith(b'\n'),True)
    for name,r in rules.items():ck(f.name+' '+name,r.findall(s),[])
    return s
import contextlib,base64,zlib
s=static(home/'deploy.sh','c91e1263c337818036b0e5b2528964294fe937d683507433e250763d8087381e')
body=s.split("<<'MTR_PC_INSTALL'\n",1)[1].rsplit('\nMTR_PC_INSTALL\n',1)[0]
compile(body,'offline-shell-body','exec')
logic,tail=body.split('\nidentity()\n')
ck('code pin',sha(logic.split('\nSUPPLEMENT=')[0].encode()),'835fc1378501d72dda08fe68c5f1b5f7e8bd3fc38c3bd4caed9a5f57a28ba027')
env={}
exec(logic,env)
exec(tail.split('install(unpack(')[0],env)
data,seal=env['DATA'],env['SEAL']
ck('separate data',data==(home/'data.z').read_bytes(),True)
ck('payload pin',sha(data),'5e9c904de07290b0ecee85fa83f531a106a0363ad57ca47db0b9e7fc566572f3')
objects=env['unpack'](data,seal)
manifest={n:sha(b) for n,b in objects.items()}
ck('manifest',sha(canon(manifest)),'94a234927aef49aa4ca6a43de484ddb6b3e8a1a4fd95a837a33158d04bdbcb20')
mock=rec/'inert_copy'
p=mock/'p'
q=mock/'q'
z=mock/'spare'
(p/'signed').mkdir(parents=True)
old=p/env['FIX']
with old.open('xb') as f:f.write(refs['C20'].read_bytes())
initial=old.stat()
with contextlib.redirect_stdout(out):env['install'](objects,p,q,z)
ck('readback correction untouched',os.path.samestat(initial,old.stat()) and old.stat().st_mtime_ns==initial.st_mtime_ns and sha(old.read_bytes())==pins['C20'],True)
ck('readback all',all(((q if k.startswith('code/') else p)/k).read_bytes()==v for k,v in objects.items()),True)
ck('code only',sorted(x.relative_to(q/'code').as_posix() for x in (q/'code').rglob('*') if x.is_file())==sorted(doc['code']),True)
ck('no run',os.path.lexists(p/'root'),False)
ck('spare empty',list(z.iterdir()),[])
bad=json.loads(zlib.decompress(data))
k='watch/look41.py'
bad[k]=base64.b64encode(objects[k]+b'!').decode()
wire=zlib.compress(canon(bad))
def reject(fn):
    try:fn()
    except ValueError as e:return str(e)
    return 'not refused'
ck('one extra byte, outer hash recomputed',reject(lambda:env['unpack'](wire,sha(wire))),'manifest')
ck('occupied refusal',reject(lambda:env['install'](objects,p,q,z)),'signed occupied')
ck('remote entry untouched',sha((home/'deploy.sh').read_bytes()),'c91e1263c337818036b0e5b2528964294fe937d683507433e250763d8087381e')
say('Windows: same payload and functions on PC fixture only; POSIX permissions, fsync(dir), host identity, interpreter, shell and network not tested on site.')
ck('after',sha(src.read_bytes()),sys.argv[1])
