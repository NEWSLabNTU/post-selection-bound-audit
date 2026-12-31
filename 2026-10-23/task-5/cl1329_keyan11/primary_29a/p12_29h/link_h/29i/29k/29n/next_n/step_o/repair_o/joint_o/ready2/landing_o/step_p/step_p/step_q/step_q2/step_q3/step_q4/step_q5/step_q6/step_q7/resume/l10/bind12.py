"""P12_ND_29Q12_E31A: offline content binding, no imports of candidate code."""
from pathlib import Path
from hashlib import sha256
import json,ast
T=Path.cwd()
A=T/'cl_mainline_coord_resume_20261226/takeover'
D=T/'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/l/v12'
X=Path(__file__).resolve().parent
def sha(b):return sha256(b).hexdigest()
def ck(label,seen,want=True):
    print(label,'observed',seen,'expected',want,flush=True)
    if seen!=want:raise ValueError(label)
def read(p,expected):
    b=p.read_bytes()
    ck(p.name,sha(b),expected)
    return b
def lit(s,name):
    a,=[v.value for v in ast.parse(s).body if isinstance(v,ast.Assign) and getattr(v.targets[0],'id',None)==name]
    return ast.literal_eval(a)
def prior(doc,rec,h,r):
    b=read(doc,h)
    c=read(rec,r) if r else rec.read_bytes()
    lines=c.decode('utf-8-sig').splitlines()
    ck('receipt',(lines[1]=='draft sha256 after fill: '+h,lines[-1]),(True,'RESULT: PASS'))
    refs={}
    for line in b.decode('utf-8-sig').splitlines():
        if ' | sha | T5' in line:
            key,_,p,d=line.split(' | ')
            refs[key]=(T/p[3:],d)
    return refs
refs=prior(A/'ND_AUTHORITY_31A.md',A/'CLAIMS_ND_AUTHORITY_31A.txt','13e20a6cb1381a961e885d07c2d33b9fea2d9b8d303d14f262955aae8336ace6','51414acd14b86c7fbaa97d418fe94c708e1e7c2b1fe783edecb53ac7ecd79f6d')
def c(i):return refs['C'+str(i)]
def pin(i):return c(i)[1]
for i in (7012,7013,9706,9707):read(*c(i))
ck('final authority',pin(9703),'c3d5082f684b8e6bb4cc2ef6e5eb9e5128fc00920045be81ab690400c5262a49')
ck('manifest-root',c(9703)[0]==D/'manifest.txt')
ck('W6 ND prior',pin(9709),'b4ee317624cb313e5b2083d6da1787caabadc355d308312795dd072792308a36')
old=prior(X/'CONFIRM_M.md',X/'CLAIMS_CONFIRM_M.txt','47e80ddcf0410c465f31eea726ec3c118523131a1166079fecc91233fe7290be',None)
read(*old['C9840'])
files=dict(l.split() for l in read(*c(9703)).decode().splitlines())
ck('five',list(files),['dispatch12.ps1','pack12.py','foreground12.py','image12.json','join12.py'])
dispatch,pack,front,image,join=[read(D/n,h).decode('utf8') for n,h in files.items()]
ck('binder',files['pack12.py'] in dispatch)
ck('bytes-map',all(lit(pack,k)==files[f] for k,f in [('MAP','image12.json'),('MAIN','foreground12.py'),('JOIN','join12.py')]))
attempt='P12_ND_29Q12'
epoch=attempt+'_E31A'
audit='P12_ND_29Q_AUDIT12'
ck('epoch',lit(join,'EPOCH'),epoch)
ck('scope',lit(front,'INDEX'),('NDPNet','control-supervise',attempt,audit,1))
ck('pack-attempt',lit(pack,'PREFIX')[1:4],[attempt,audit,'1'])
ck('entry-and-audit',all(t in dispatch and t in pack for t in (attempt,audit)))
q=json.loads(read(*c(9708)))
ck('registration',pin(9708) in join and c(9708)[0].name in join and 'frame_number==12873' in join and str(q['admitted_ns']) in join)
ck('time and envelope', (q['admitted_ns'],q['expires_ns']-q['row'][4],q['cpu'],*[q['resources'][n] for n in ('cores','threads','tasks','allocated_bytes','wall_ns')]),(1798658770321958200,86400*10**9,16,6000000,16,16,32<<30,86400*10**9))
ck('desk pins',(lit(join,'BOOK30'),lit(join,'ISSUE30'))==(pin(9706),pin(9707)))
ck('cpu', 'taskset -c 16-21 ' in pack and 'set(range(16,22))' in front)
im=json.loads(image)
prior_inv={}
for k in ('C9919','C9920'):prior_inv.update(json.loads(read(*old[k])))
inv={}
for f in ('local12.json','ordinary12.json'):
    b=(D/f).read_bytes()
    ck('independent '+f,sha(b) in join)
    inv.update(json.loads(b))
ck('same review roles',set(prior_inv)==set(inv))
ck('cross-map',all(im[k][1]==inv[k][1] for k in set(im)&set(inv)))
cache={}
def get(r):
    p=T/r[0]
    if p not in cache:cache[p]=p.read_bytes()
    b=cache[p]
    ck('link '+p.name,sha(b)==r[1])
    return b
for k,v in inv.items():
    if v!=prior_inv[k] and k not in im:
        ck('revised software only '+k,Path(v[0]).suffix in ('.py','.tsv'))
        get(v)
cb={k:get(v) for k,v in im.items() if k.startswith(('change/','side/','support/')) or k in ('issue','bill','old_bill','owner','phase','side','loader','issuer','M')}
def code(k):return cb[k] if k in cb else get(inv[k])
def h(k):return inv[k][1]
def pins(k,n):return lit(code(k),n)
def table(k):
    rows=[r.split('\t') for r in cb[k].decode('ascii').splitlines()]
    return {n:p for lane,mode,n,p in rows if lane=='software'}, {Path(n).name for lane,mode,n,p in rows if lane=='private'}
previous,slots=table('old_bill')
soft,now=table('bill')
ck('60+5', (len(previous),len(soft),len(now)),(55,60,5))
ck('five slots',slots==now=={'reference_n.py','landing_pin.py','issuer_n.py','keeper_n.py','entry_n.py'})
ck('bill and issue',(h('bill'),h('issue'))==(pin(9704),pin(9705)))
delta={k[7:]:sha(b) for k,b in cb.items() if k.startswith('change/')}
ck('24 edits',len(delta),24)
ck('unchanged base + updates',delta=={k:v for k,v in soft.items() if previous.get(k)!=v} and {**previous,**delta}==soft)
nd={n:v for n,sz,v in (l.split('\t') for l in read(*c(9709)).decode().splitlines()[1:])}
ck('W6 exact members',sum(delta.get(k)==v for k,v in nd.items()),17)
softpins={Path(k).name:v for k,v in soft.items()}
ck('bound30p',softpins['bound30p.py'],'4b6a35de5948c7ac9323f05a3e93cc390c7331ce993b5fc394d1dee2a71043f2')
ck('start->engine',pins(next(k for k in cb if k.endswith('/start_n.py')),'ENGINE')==softpins['engine.py'])
ck('bridge -> start',softpins['start_n.py'].encode() in code('bridge') and h('bridge')==softpins['owner_bridge.py'])
ck('loader',h('loader')==softpins['load_n2.py']==pins('K','LOADER'))
ck('controller',pins('M','BASE')==h('issuer') and pins('M','ASM')==h('A') and pins('A','BASE')==h('keeper') and pins('A','BRIDGE')==h('bridge'))
ck('parent',pins('M','PARENT')==h('parent_q.py') and pins('M','CLIENT')==h('client_q.py')==pins('parent_q.py','CLIENT') and pins('parent_q.py','RUNTIME')==softpins['runtime_n.py'])
ck('kit',pins('K','BILL')==pins('J','BILL')==pins('S','BILL')==h('bill') and pins('J','PARENTS')==h('table'))
side={k[5:]:sha(b) for k,b in cb.items() if k.startswith('side/')}
ck('side x3',pins('side','PINS')==side and all(side[k]==h(m) for k,m in (('service_q3.py','S'),('worker_q3.py','W'),('deploy_q2.py','Z'))))
ck('side bindings',pins('S','GUARD')==h('W') and pins('S','DEPLOY')==pins('phase','ZPIN')==h('Z'))
bundle=pins('Z','BUNDLE')
ck('support x9',len(bundle)==8 and all((T/im['support/parent/'+n][0],im['support/parent/'+n][1])==(T/r[0],r[1]) for n,r in bundle.items()) and pins('phase','OPIN')==im['support/outer.py'][1])
ck('issue locks',pins('issue','PINS')=={**{k:h(k) for k in 'SMAUPKJZ'},'B':pin(9706),'outer':im['support/outer.py'][1],'worker':h('W')})
num=pins('S','NUMERICAL')
ck('numeric role',len(num)==8 and all(soft[k]==v for k,v in num))
ck('6 peers and 14 FIFO + journal',all(x in code('S') for x in (b'range(1,7)',b"('.in','.out')",b"('.journal',)",b'parts_30p.worker(_channel)',b'os.sched_getaffinity(0)!=set(range(16,22))')) and b'len(set(names))==15' in code('owner'))
ck('slots bound to epoch', all(k in join for k in ('def reviewer30(','trust[2]==EPOCH','prior_receipts(side_receipt,support_receipt)','proposed12(inv)','Q.check(S=S,M=M,A=A,U=U,P=P,K=K,Z=Z)','return U.independent(','def assemble30(','reviewed30(authenticated_review,')))
ck('fees',all(s in front for s in ("control=10002432+up(sealed['grant_cap'])+3*65536","other_control=(control,0,156,0)","other_private=(private_bytes,0,5,0)","(control+private_bytes,161)")) and b'(up(8<<20),3)' in code('issue'))
ck('counted locations',join.count('for p in channels[:-1]:')==1 and "yield 'WRITE | 241 | '+channels[-1]" in join)
ck('current release',sha((D/'manifest.txt').read_bytes()),pin(9703))
print('RESULT: PASS')
