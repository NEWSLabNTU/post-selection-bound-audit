"""Research10, this 139 handoff only. Administrative bytes only. No transport."""
from pathlib import Path
from datetime import datetime
import os,time,json,hashlib,re,runpy
D=Path(__file__).resolve().parent
def H(x):return hashlib.sha256(x).hexdigest()
def check(x):
    if not x:raise ValueError('handoff mismatch')
def C(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
helper=D/'resource08p.py'
check(H(helper.read_bytes())=='60c3abc565ff1bf751b7199715144d1ce542c1fda848c8be532e78ffb6b9c362')
v=runpy.run_path(str(helper))
P,O,read=v['P'],v['OUT'],v['exact']
A=P.parents[1]/'cl1312_139'
orig=P.parents[1]/'cl1311_mtr139_r2'
check(not any(P.glob('received.*')) and not (O/'resource.json').exists())
read(P/'challenge.json',v['msg'])
read(P/'transfer.json','ba93a716e61256f628c1a990af3cb9f9784c4c5959c0924dfb4c8bff2493ec6c')
read(P/'contact08.py','7a9307045cef25467733b7dd8b07f3741735ff408766d916fde02290aa2c5b33')
read(D/'PRIORITY139_08.md',v['prio'])
read(D/'OWNER08P_r2.txt','aa92fa53a925f9004a6444774b55f39bfffd2c353cf2297bee7cb3cddd2782b2')
read(D/'DECISION_07B.md','bcf60b8d5267fbecc1e827bd77a0efb3be20aa56b34899babf87ca6ff882bcfb')
for key,h in v['pins'].items():read(O/(key+'.json'),h)
read(P/'resources03.cmd','3b7c5f3ab30e98b1addfcd98b2d6d8e8f92a901646d75f5e0e13f76196700f84')
r=read(P/'resources03.out','847945a7c55ee2e184069eea88946b64a01d28680b7f57fb457056cf2a778acd')
l=read(P/'rights03.out','c28b2f50de641a8e45d1b84a7a14cfb1e57861aa657a5104189a12c223f41c88')
for tag in ['resources03','rights03']:
    _,end,rc=json.loads((P/(tag+'.status')).read_bytes())
    check(rc==0 and (P/(tag+'.err')).read_bytes()==b'' and 0<=time.time()-datetime.fromisoformat(end).timestamp()<300)
f=read(A/'site01_139.out','36916294d736a6a055f20b728371d80d46d0e3d89eca5a0bb85d0474840e4211')
check(f.count(b"GPU_MiB ['6718']")==2)
c={}
for p in sorted(A.glob('*_139.out')):
    b=p.read_bytes()
    x=[line for line in b.splitlines() if line.startswith(b'PROC certificate_produce ') and b'GPU_MiB' in line]
    if x:
        check(len(x)==2 and all(b"GPU_MiB ['6444']" in s and b'4126006 ' in s for s in x))
        c[p.name]=H(b)
check(len(c)==26)
env='a44abd390e3965f453facd0911e899dd7fcecebb55a1b556569c94d809266034'
pair='893cebef79735e4ac42b1b523a80800e4f83040c0ae02323acdf7b1501db25a9'
read(orig/'env.sha256',env)
old=read(orig/'pair139.py','ca2f9dabad30ae15b24dbcf6fe9e8a77ae77ad8f058cde0fd952d0afc144e847')
new=read(P/'overlay/pair139.py',pair)
pkg=read(P/'overlay/PACKAGE.sha256','420fcf5c676b9a23cabc12ef25c2a980b8e1d0509a1f025d186d9952b7658e92')
check(env.encode() in pkg and pair.encode() in pkg and b'size=1 if cert else 128' in old and b'size=1 if cert else 128' in new)
# Measured maxima of samples, never interpreted as guaranteed lifetime maxima.
proof=C(dict(run=v['run'],arm='07 formal 128 plus tail / certificate 1, sequential',
    F=[H(f),2497101,2,6718],C=[c,4126006,52,6444],unit='MiB',
    meaning='peak_mib is largest same-placement process observation, full lifetime unknown',
    forecast='reserve twice the original 12288 MiB gate including sample high and margin; not a cap',
    device='GPU-e60def5c-10c0-7af4-fe88-85515bcea7f6',driver='580.105.08',
    env=env,prior_pair=H(old),pair=pair,package=H(pkg),rights=H(l),resources=H(r),
    capacity='28542 MiB free twice, 3966 MiB beyond 24576. CPU idle 91%, wa 0. No group overlap. Other work not displaced.',
    timing='120h planned, ten-day outer validity for contention. Throughput slowdown unknown.',
    science07='NOT_ACCEPTED',common='UNRESOLVED',production_only=True))
rows=re.findall(rb'epoch_ns (\d+) ram (\d+) gpu 0, GPU-e60def5c-10c0-7af4-fe88-85515bcea7f6, 580\.105\.08, (\d+), (\d+) apps (\d+)',r)
check(len(rows)==2 and all(int(x[1])>=24*2**30 and int(x[2])>=24576 for x in rows))
lo=int(rows[0][0])//10**9
hi=lo+10*86400-300
sched=dict(from_ns=lo*10**9,expires_ns=hi*10**9,duration_ns=120*3600*10**9,
           resource_proof=H(r),priority_proof=v['prio'],peak_proof=H(proof),
           mode='shared',exclusive=False,peak_mib=6718,margin_mib=24576-6718,
           host_bytes=24*2**30,cpu_io_ok=True,priority_clear=True)
raw=C(dict(challenge=v['msg'],run=v['run'],common_sha=v['pins']['common'],resource='RESERVED_08',
           valid_from=lo,valid_until=hi,schedule=sched))
for name,b in [('sample_basis.json',proof),('resource.json',raw)]:
    with (O/name).open('xb') as fp:
        fp.write(b);fp.flush();os.fsync(fp.fileno())
    read(O/name,H(b));print(name,H(b))
