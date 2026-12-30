from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ls=pair(A/'BRIDGE_AB_OLD_SUPPORT_28G.md','3643535e6cb2fa3a9ec65ce8f917d9fe782196ea2fe4fca07943a0c5cf196e86','c1544952e981f0686dfec226b08d12a9c3f70e6fd56e142ee8ac0b097f4de474')
print('\n'.join(ls))
proof=read(T/'cl1329_keyan11/b2_1226/deliv3/B3_ITEM4B_SPEED_LAYERS_R2_20261226.md','bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470')
ck('C167 same_set=yes',sum(r.startswith('C167 |') and 'same_set=yes' in r for r in proof),1)
print('RESULT: PASS')
