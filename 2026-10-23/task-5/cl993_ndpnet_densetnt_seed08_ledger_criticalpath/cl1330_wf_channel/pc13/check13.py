"""Static audit of named public source paths. No endpoint imports or transport."""
import ast
import json
from hashlib import sha256
from pathlib import Path
from wire13 import BASE, T5, CUSTODY, C_SHA, R_SHA, RELAY, need

service=CUSTODY.parent
issue=service.parent/'issue13_r3'
site=T5/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/mig142_pc_r1/site142_r2'
r2=BASE/'r2'


def verify(p,pin):
    need(p.resolve(strict=True)==p)
    raw=p.read_bytes()
    need(sha256(raw).hexdigest()==pin)
    return raw


def rows(raw):
    lines=[s.split('\t') for s in raw.decode('utf-8-sig').splitlines()[1:]]
    need(all(len(row)==3 for row in lines))
    return lines


def functions(data):
    tree=ast.parse(data)
    return {f.name:f for f in ast.walk(tree) if isinstance(f,ast.FunctionDef)}


verify(issue/'INDEX13.json','383a1e872d3d0aa5c5cb60f206d934bd9754723b835e3414ca52342dab294af4')
verify(issue/'SCOPE13.md','88e509952bba3e27503b99f4d3c5f9fc42e341959842b1d62c3df86d42dac031')
verify(service/'FIT_TIMING.md','2a459db1c05b29ff690bbf361e63849abc5a954337f685168d3af25ef7b86b51')
items=rows(verify(issue/'SOURCES13.tsv','cf6d847e0ac14c10b88d563ace06f4a7b73f3c3438eb4f18f0db7c070074f14a'))
def signed(p):
    h,=[h for h,_,s in items if s==p.relative_to(T5).as_posix()]
    return h
roles=json.loads(verify(issue/'ROLES13.json',signed(issue/'ROLES13.json')))
selected=roles['selected']
need(roles['complete_inventory'] is False and roles['authorization'] is False)
pins=rows(verify(r2/'PINS.tsv',signed(r2/'PINS.tsv')))
files={}
for name in ('channel30','relay30','prior30','phase','bind241_r4','endpoint142'):
    p=r2/(name+'.py')
    h=signed(p)
    need(['overlay',h,p.relative_to(T5).as_posix()] in pins)
    files[name]=functions(verify(p,h))
    if name!='endpoint142':
        need(selected['241/code/'+p.name]==h)
    if name not in ('phase','bind241_r4'):
        need(selected['142/transport-or-forward/'+p.name]==h)
for name in ('attach142','port30_142'):
    p=site/(name+'.py')
    need(signed(p)==selected['142/transport-or-forward/'+p.name])
    files[name]=functions(verify(p,signed(p)))
for name in ('bootstrap241','dependencies24'):
    p=BASE/'service241'/(name+'.py')
    need(signed(p)==roles['evidence'][p.relative_to(T5).as_posix()])
    files[name]=functions(verify(p,signed(p)))
need(selected['PC/relay30.py']==R_SHA==signed(RELAY) and RELAY.parents[3]==T5)
files['custody']=functions(verify(CUSTODY,C_SHA))
for mod,fn in [('bootstrap241','station'),('phase','exchange_from_verified_bootstrap'),
               ('bind241_r4','prebind'),('port30_142','prepare'),('endpoint142','complete'),
               ('custody','relay_stage'),('relay30','once'),('relay30','reconcile')]:
    f=files[mod][fn]
    print(mod,fn,f.lineno,f.end_lineno)
need([a.arg for a in files['custody']['relay_stage'].args.args]==['custodian','relay30','stage'])
need(b'PASS four independent synthetic phases' in verify(r2/'synthetic30_01.txt',signed(r2/'synthetic30_01.txt')))
need(b'once=lambda *args:pc' in verify(service/'other_hooks02.py','de31c3ee32737c6482527d4322598ebc6547af91c6df1afa69bd6bb4e0c9b183'))
need(b'PC fixtures only' in verify(service/'records/hooks02.txt','956c9c53aa45586a72dc25e0ca667bd86e511ad9db12ee3d725e9784dc4d37b3'))
print('STATIC ONLY | r2 6/6 | 142 attachments 2/2 | 241 service evidence 2/2 | PC custody + relay')
print('no real handles, grant, registration or endpoint checks | live unspent unknown | 142 dependencies unknown')

# Inspect call signatures without importing either station or creating any jobs.
adapters=[ast.parse((Path(__file__).parent/n).read_bytes()) for n in ('ends13.py','wire13.py')]
for name,mod,fn in [('bootstrap241.station','bootstrap241','station'),
                    ('phase.exchange_from_verified_bootstrap','phase','exchange_from_verified_bootstrap'),
                    ('endpoint142.prepare','port30_142','prepare'),
                    ('endpoint142.complete','endpoint142','complete'),
                    ('self.c.relay_stage','custody','relay_stage')]:
    call,=[x for a in adapters for x in ast.walk(a)
           if isinstance(x,ast.Call) and ast.unparse(x.func)==name]
    args=files[mod][fn].args
    need(not args.vararg and not args.kwarg and not args.posonlyargs)
    need(len(call.args)==len(args.args) and len(call.keywords)==len(args.kwonlyargs))
    need({q.arg for q in call.keywords}=={q.arg for q in args.kwonlyargs})
    print('call shape',name,len(call.args),len(call.keywords))
print('External registry, live service callbacks and real exits NOT exercised')
