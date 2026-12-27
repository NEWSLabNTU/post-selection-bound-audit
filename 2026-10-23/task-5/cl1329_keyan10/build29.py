"""Offline HP07 resource-only delta. No dispatch or site data generator."""
from pathlib import Path as P
import hashlib, zipfile,io,json,difflib,ast
D=P(__file__).resolve().parent
W=P('cl1324_hp_origin')
K=P('cl1324_keyan10/hp')
L=P('cl131_post_seed2_tools/phase_b/ssh_log')
H=P('cl1326_keyan10/hp')
def sha(b):return hashlib.sha256(b).hexdigest()
def need(x):
    if not x:raise ValueError('inconsistent input')
def get(p,h):
    b=p.read_bytes()
    if sha(b)!=h:raise ValueError(str(p))
    return b
def records(p):
    return {n:h for h,n in (s.split('\t') for s in p.read_text().splitlines())}
def one(s,x,y):
    if s.count(x)!=1:raise ValueError(str(x))
    return s.replace(x,y)
prev={}
for n,h in records(W/'cold/COLD.tsv').items():
    prev[n]=get((K if n in ('registry24.py','accept24_split.py') else W)/n,h)
for path,h in records(W/'handoff24/FILES.tsv').items():
    prev[P(path).name]=get(P(path),h)
prev['coordinator24.py']=get(W/'parent24_r2/coordinator24.py','33b11c2d7ee13271aa2ba49356495a25835bb037bae2a51889ad73dd595daf91')
for n,h in zip(('disk26','hp25','quota26','supply25'),(
'9713d3dd26d2b7c9a24e115d38045a7b78b2a9058f9fae1236108cc34955c01a',
'c6d9608f2ce0522d409227636b0bcdc7f8af1411940af1650ec31005f7a15a69',
'b31bdf1973e80823a2cc77cb77af8670d1331b62db74461c2ae13fbf582a23db',
'd5893c678e3f2217601e8dc20bdd5c5a8c2b393de38ad1a3aad3cf59c548e07a')):
    prev[n+'.py']=get(H/(n+'.py'),h)
out=prev.copy()
def revise(k,fn):
    out[k]=fn(out[k].decode()).encode()
def rep(k,a,b): revise(k,lambda s:one(s,a,b))
def rebind(k,*deps):
    for v in deps:rep(k,sha(prev[v]),sha(out[v]))
z='bound24_r2.zip'
need(sha(prev[z])=='a69755258250571ad2c844eee452f323c5941d00f5e6db20eb5e6d85cc077c28')
with zipfile.ZipFile(io.BytesIO(prev[z])) as f:
    old={n:f.read(n) for n in f.namelist()}
need(len(old)==22 and records(W/'records/FILES_r2.tsv')=={k:sha(b) for k,b in old.items()})
new=old.copy()
pj='projection.json'
for tag in ['inputs','limits18']:
    path=json.loads(old[pj])['modules'][tag]['path']
    new[path]=one(old[path],b'mtr06_accepted',b'mtr06_resource_clear')
    need(sha(old[path]).encode() in new[pj])
    new[pj]=new[pj].replace(sha(old[path]).encode(),sha(new[path]).encode())
buf=io.BytesIO()
with zipfile.ZipFile(buf,'w') as f:
    for n,b in sorted(new.items()):f.writestr(zipfile.ZipInfo(n),b)
out[z]=buf.getvalue()
host,reg,accept,loader,event,origin,cust,registrar,coord,supply,hp,disk=(n+'.py' for n in 'host24_r2 registry24 accept24_split load24 event241_r2 origin_inputs24 custody24 registrar24 coordinator24 supply25 hp25 disk26'.split())
for k in (host,reg):rep(k,sha(old[pj]),sha(new[pj]))
rebind(host,z)
rebind(accept,host,reg,z)
rebind(loader,host,reg,z,accept)
rep(loader,sha(prev[accept])[:16],sha(out[accept])[:16])
rebind(event,loader,accept)
rebind(origin,loader,event)
rep(origin,"need(site['controls']['mtr06_accepted']", "need('mtr06_accepted' not in site['controls'])\n    need(site['controls']['mtr06_resource_clear']")
rebind(cust,event,loader,origin)
for k in (cust,registrar,coord):rep(k,sha(prev[event])[:16],sha(out[event])[:16])
rebind(registrar,cust)
need(len(prev[registrar])==len(out[registrar])==2884)
rebind(coord,registrar)
term=get(L/'9830_10.4.42.241/stdout.txt','22a9d626fdf2f5d8ed9f02140a3ec0d2ab8926b3073c5a384214d1790ff5a58a')
proof=json.loads(term.splitlines()[1])
pre=(D/'release29.src').read_text().replace('@RECEIPTS@',repr(proof)).rstrip()
revise(supply,lambda s:s[:s.index('def bind(')]+pre+'\n'+s[s.index('    def gpu(query)'):])
rep(supply,"    return out,pins['release']","    need(int(gpu('--query-gpu=memory.free'))*1048576>=19327352833)\n    return out,pins['release']")
rep(supply,"site['controls']['mtr06_accepted']","site['controls']['mtr06_resource_clear']")
rep(hp,'KEYAN10_CL1324_coord_hp_'+sha(prev[coord])[:16],'KEYAN10_CL1329_coord_hp_'+sha(out[coord])[:16])
rebind(hp,coord,supply)
a02='b675386dfbb1ed6c18c7884bb0347506241f16a85a5f13108029bdd50cdaaaa7'
get(L/'9820_10.4.42.241/stdout.txt',a02)
rep(hp,'    d=k.unpack(raw,pin)',f"    need(pin=='{a02}')\n    d=k.unpack(raw,pin)\n    need(d['released'] is True and d['both_absent'] is True)")
rep(hp,'supply.bind(terminal,decisions,authenticate)','supply.bind(terminal,decisions,authenticate,site,schedule)')
rebind(disk,hp)
dirs={'HP07-a01.cold.'+sha(out[accept])[:16]:list(records(W/'cold/COLD.tsv')),
      'HP07-a01.link.'+sha(out[event])[:16]:[P(x).name for x in records(W/'handoff24/FILES.tsv')],
      'KEYAN10_CL1329_coord_hp_'+sha(out[coord])[:16]:[coord],
      'KEYAN10_CL1329_HP_'+sha(out[disk])[:16]:[disk,hp,supply,'quota26.py']}
diff=''
for k,b in {**out,**new}.items():
    if k.endswith('.py'):compile(ast.parse(b,feature_version=(3,10)),k,'exec')
    a=prev.get(k,old.get(k))
    if b==a or k==z:continue
    diff+=''.join(difflib.unified_diff(a.decode().splitlines(True),b.decode().splitlines(True),'base/'+k,'hp29/'+k))
index={folder+'/'+n:sha(out[n]) for folder,ns in dirs.items() for n in ns}
need(len(index)==len(prev)==18)
for n,b in {**out,'delta.diff':diff.encode(),'FILES.tsv':''.join(h+'\t'+k+'\n' for k,h in sorted(index.items())).encode()}.items():
    path=D/'hp29'/n
    path.parent.mkdir(exist_ok=True)
    with path.open('xb') as f:f.write(b)
    print(sha(b),n)
