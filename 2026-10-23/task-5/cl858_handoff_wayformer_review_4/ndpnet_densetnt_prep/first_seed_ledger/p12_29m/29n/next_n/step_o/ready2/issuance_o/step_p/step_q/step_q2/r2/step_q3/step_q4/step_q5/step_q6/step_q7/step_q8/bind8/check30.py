from pathlib import Path
import json,sys,types,re,copy
from hashlib import sha256
W=Path(__file__).resolve().parent
D=W.parent
T=D.parents[18]
U=W/'records'
def h(b):return sha256(b).hexdigest()
def eq(n,x,y=True):
    print(n,'observed',x,'expected',y,flush=True)
    if x!=y:raise AssertionError(n)
def no(n,f):
    try:f()
    except (ValueError,KeyError):eq(n,'deny','deny')
    else:eq(n,'accepted','deny')
def same(n,a,b):eq(n,a==b)
def pairs(x,y):
    t=y.decode('utf-8-sig').splitlines()
    return t[-1]=='RESULT: PASS' and t[1]=='draft sha256 after fill: '+h(x)
a=T/'cl_mainline_coord_resume_20261226/takeover'
md=(a/'NDP_REVIEW_AND_WITNESS_30A.md').read_bytes()
ack=(a/'CLAIMS_NDP_REVIEW_AND_WITNESS_30A.txt').read_bytes()
eq('order',pairs(md,ack) and h(md)=='1c65704de559654f7e69106a2f6e2964c2a520ba0b543e247181cbf311e3c399' and h(ack)=='68975f3ad32abcea238ec35000b6b9fde6d34f4b8da058bfec7f18d6481f4b69')
def claims(raw):
    return {int(k[1:]):(T/f[3:],p) for k,_,f,p in (s.split(' | ') for s in raw.decode('utf-8-sig').splitlines() if re.match(r'C\d+ \| sha \| ',s))}
refs=claims(md)
def orig(i):
    p,b=refs[i]
    raw=p.read_bytes()
    eq('C%d'%i,h(raw)==b)
    return raw
for s in (7012,7013,7979,7946,8143,7926,7925,7787):orig(s)
for line in orig(7013).decode('utf-8-sig').splitlines():
    k,pin=line.split()
    eq(k,h((Path.home()/'.codex/skills'/k/'SKILL.md').read_bytes())==pin)
for i,j in [(8141,8142),(7980,7981),(7977,7978),(7952,7953),(7909,7910),(7928,7929),(7923,7924),(7795,7796),(7888,7889)]:
    eq('pair '+str(i),pairs(orig(i),orig(j)))
parent,pin=claims(orig(7909))[7896]
manifest,build,sums,report,template,cont,first,second=[orig(k) for k in range(8133,8141)]
table=json.loads(manifest)
lines=sums.decode().splitlines()
rep=json.loads(report)
eq('package',rep['which']=='p01' and rep['sums_sha256']==h(sums) and rep['template_sha256']==h(template))
eq('build',b"'nl04' / 'code'" in build.splitlines()[10] and b"out['code/' + k] = b" in build.splitlines()[30])
eq('FILES',lines[0].split()==[h(manifest),'code/FILES.json'] and h(manifest).encode() in build)
t=template.decode().splitlines()
b=cont.decode().splitlines()
eq('same root',t[7]==b[10] and t[7].startswith('R=/') and '"$R"' in t[38] and 'cd "$R"' in b[23])
eq('sum commands',all('sha256sum -c' in x and 'SUMS_OK' in x for x in (t[43],b[30])))
eq('10562',b'#10562 ' in first and b'rc=8' in first and b'SUMS_OK' in first.splitlines() and b'STOP dry' in first)
eq('10564',b'#10564 ' in second and b'rc=0' in second and b'SUMS_OK' in second.splitlines())
row=(U/'build30.txt').read_text(encoding='utf-8-sig').strip().split(' | ')
entry,pack,main,inventory,join=row[-5:]
for n,key in [('dispatch30.ps1',entry),('pack30.py',pack),('join30.py',join)]:
    same(n,h((W/n).read_bytes()),key)
p=types.ModuleType('p30')
p.__file__=str(W/'pack30.py')
exec(compile(Path(p.__file__).read_bytes(),p.__file__,'exec'),vars(p))
j=p.bridge()
inv=j.inventory()
eq('binding',p.MAIN==main and inventory==p.MAP and p.JOIN==join and pack.encode() in (W/'dispatch30.ps1').read_bytes())
eq('original parent',inv['parent'][1]==pin and T/inv['parent'][0]==parent)
view,embedded=j.scope30()
rel='tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/'
for n,k,x in [(45,'ledger_refs.json',view['reference_sha']),(52,'parent30.py',pin)]:
    eq('identity '+str(n),table[rel+k]==x and lines[n-1].split()==[x,'code/'+rel+k])
same('exact original',view['reference'],t[7][2:]+'/'+lines[44].split()[1])
eq('whole',len(view['files']),9)
eq('nested',sum(map(len,embedded.values())),9)
eq('readonly',len(set(j.access30())),22)
J,K,Q=[j.module(inv,k) for k in ('J','K','issue')]
epoch='synthetic'
proofs={r:dict(epoch=epoch,sha256=f['sha256'],isolated_no_label=True,embedded={k:dict(sha256=v,isolated_no_label=True) for k,v in embedded[r].items()}) for r,f in view['files'].items()}
def make(p):return j.listed30(epoch,'/synthetic/observer',p)
v=make(proofs)
eq('accepted listing',v['files']==view['files'] and v['request_sha']==J.REQUEST)
bad=copy.deepcopy(v)
bad['reference']='/synthetic/ledger_refs.json'
eq('wrong root refused',Q.same(bad,make(proofs)),False)
for k in proofs:
    q=copy.deepcopy(proofs)
    q[k]['sha256']='0'*64
    no('wrong whole '+k.split('/')[0],lambda:make(q))
    for name in embedded[k]:
        q=copy.deepcopy(proofs)
        q[k]['embedded'][name]['isolated_no_label']=False
        no('wrong isolation '+name,lambda:make(q))
params=dict(order='ND_TWO_BYTES_29Q7',authenticated_attempt=j.ATTEMPT,authenticated_epoch=epoch,epoch=epoch,rows={'reference_n.py':(1078,True),'landing_pin.py':(74,True)})
sizes=j.source30(**params)
eq('source_sizes',len(sizes),2)
no('epoch',lambda:j.source30(**dict(params,authenticated_epoch='other')))
names=K.slots(j.source(inv,'bill'))
locks=K.originals(j.source(inv,'loader'))
expected={s:(locks.get(k,h(k.encode())),sizes.get(k,12)) for k,s in names.items()}
issuer=expected[names['issuer_n.py']][0]
test=(expected,issuer,{s:n for s,(_,n) in expected.items()})
approved={s:(a,n,n) for s,(a,n) in expected.items()}
def check(v):return j.reviewed30(test,v,issuer,epoch,epoch)
eq('five',len(check(approved)),5)
for s,(a,n,c) in approved.items():
    no('wrong cap',lambda:check({**approved,s:(a,n,c+1)}))
pins=dict(zip(('entry','binder','main','inventory','join'),row[-5:]))
doc=('Action: run\n'+' | '.join(row[:6]+['1','2']+row[-5:])).encode()
receipt=('commit_gate v6 on synthetic\ndraft sha256 after fill: '+h(doc)+'\nRESULT: PASS').encode()
eq('row',p.order(doc,receipt,1,pins),2)
no('wrong version',lambda:p.order(doc,receipt,1,dict(pins,join='0'*64)))
print('RESULT: PASS')
