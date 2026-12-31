"""P12_ND_29Q13_E31F: offline content binding, no imports of candidate code.
Independent replacement for the Q12 check only for the new 31F release.
Scope: prior controls, 31F registration, 5 named files, image, original
and revised software locks, gate semantics and failure path, fee formula.
Old synthetic records are evidence only for their original scope.
No station, business, private material, new tests, signing keys or debit."""
from pathlib import Path
from hashlib import sha256
import json,ast
T=Path.cwd()
A=T/'cl_mainline_coord_resume_20261226/takeover'
D=T/'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/l/q13r'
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
refs=prior(A/'ND_AUTHORITY_31F.md',A/'CLAIMS_ND_AUTHORITY_31F.txt','d0d36ed95b6676eda591a7f7bf90e319c2c882fa14a28881d7966b4d2725d590','6e5275668888e3f925997dde47714a6b9814cf31844f1e7cec95385b10aa090b')
def c(i):return refs['C'+str(i)]
def pin(i):return c(i)[1]
for i in (7012,7013,7014,7015,9700,9701,9702,9706,9707,9710,9711):read(*c(i))
ck('final authority',pin(9703),'0662e9261ae372cf01a722da4582f90f423f21a43a17c3ee0384fbb40efaaad5')
ck('manifest-root',c(9703)[0]==D/'manifest.txt')
ck('W6 ND prior',pin(9709),'b4ee317624cb313e5b2083d6da1787caabadc355d308312795dd072792308a36')
old=prior(X/'CONFIRM_31A.md',X/'CLAIMS_CONFIRM_31A.txt','73d7f01c84174c85bb898becf1906bbda3c633f16227674e360e1071c89c868f','b0bf8f41f19ec4934c5910babe4be3dcbf86598bdcede5a1515cfd9451d0eb7d')
for k in ('C9940','C9941','C9959','C9960','C9961','C9963'):read(*old[k])
files=dict(l.split() for l in read(*c(9703)).decode().splitlines())
ck('five',list(files),['dispatch13.ps1','pack13.py','foreground13.py','image13.json','join13.py'])
dispatch,pack,front,image,join=[read(D/n,h).decode('utf8') for n,h in files.items()]
ck('binder',files['pack13.py'] in dispatch)
ck('bytes-map',all(lit(pack,k)==files[f] for k,f in [('MAP','image13.json'),('MAIN','foreground13.py'),('JOIN','join13.py')]))
attempt='P12_ND_29Q13'
epoch=attempt+'_E31F'
audit='P12_ND_29Q_AUDIT13'
ck('epoch',lit(join,'EPOCH'),epoch)
ck('scope',lit(front,'INDEX'),('NDPNet','control-supervise',attempt,audit,1))
ck('pack-attempt',lit(pack,'PREFIX')[1:4],[attempt,audit,'1'])
ck('entry-and-audit',all(t in dispatch and t in pack for t in (attempt,audit)))
ck('register pin',pin(9708),'b709c5c5ef54beeeaf8a1e6279408b1550464041df09bef4439249fd15c32336')
q=json.loads(read(*c(9708)))
ck('admission window',(q['row'][4],q['last_check_ns']),(1798705800000000000,1798705799999999999))
ck('registration',pin(9708) in join and c(9708)[0].name in join and 'frame_number==12873' in join and str(q['admitted_ns']) in join)
ck('time and envelope', (q['admitted_ns'],q['expires_ns']-q['row'][4],q['cpu'],*[q['resources'][n] for n in ('cores','threads','tasks','allocated_bytes','wall_ns')]),(1798687931887567100,86400*10**9,16,6000000,16,16,32<<30,86400*10**9))
ck('desk pins',(lit(join,'BOOK30'),lit(join,'ISSUE30'))==(pin(9706),pin(9707)))
ck('cpu', 'taskset -c 16-21 ' in pack and 'set(range(16,22))' in front)
im=json.loads(image)
prior_inv={}
for k in ('C9953','C9954'):prior_inv.update(json.loads(read(*old[k])))
inv={}
for f in ('local13.json','ordinary13.json'):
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
ck('25 edits',len(delta),25)
ck('unchanged base + updates',delta=={k:v for k,v in soft.items() if previous.get(k)!=v} and {**previous,**delta}==soft)
nd={n:v for n,sz,v in (l.split('\t') for l in read(*c(9709)).decode().splitlines()[1:])}
reused=set('reduce_29g.py band_k.py bound30p.py training_j.py paired_h.py paired_pool.py pool_parts.py plane_29d.py'.split())
updated=set('link_n.py chain_i.py measured_next.py worlds_i.py common_link.py parts_30p.py entry_h.py f029.py job29r2.py'.split())
ck('W6 baseline',len(nd),17)
ck('W6 same',sorted(Path(k).name for k,v in nd.items() if delta.get(k)==v),sorted(reused))
ck('W6 rebound',sorted(Path(k).name for k,v in nd.items() if k in delta and delta[k]!=v),sorted(updated))
v12={n:v for lane,mode,n,v in (l.split('\t') for l in read(*old['C9949']).decode().splitlines()) if lane=='software'}
ck('prior inventory',set(v12)==set(soft))
rev=updated|set('fit_n_r3.py engine.py owner_bridge.py start_n.py runtime_n.py load_n2.py owner_n2.py single_r3.py'.split())
ck('Q12 -> Q13 ordinary delta',sorted(Path(k).name for k,v in soft.items() if v!=v12[k]), sorted(rev))
ck('front uses current patch','len(patch)==25' in front and '==540672' in front and 'unit==4096' in front)
oldim=json.loads(read(*old['C9947']))
def rounded(b):return (len(b)+4095)//4096*4096
diff=0
for k,v in soft.items():
    if v12[k]==v:continue
    f='change/'+k
    orig=oldim.get(f,[k,v12[k]])
    ck('baseline '+Path(k).name,orig[1]==v12[k])
    diff+=rounded(cb[f])-rounded(get(orig))
ck('ordinary billed delta against Q12',diff,0)
softpins={Path(k).name:v for k,v in soft.items()}
by={Path(k).name:b for k,b in cb.items() if k.startswith('change/')}
ck('distinct modules',(len(softpins),len(by)),(60,25))
fixed={i:read(*c(i)) for i in range(9712,9721)}
for i in (9714,9715,9716,9717,9720):
    key=c(i)[0].name
    ck('control pin '+key, softpins[key]==pin(i) and by[key]==fixed[i])
ck('side and parent authority',(h('S'),h('parent_q.py')),(pin(9718),pin(9719)))
for top,deps in {
  'engine':'runtime_n', 'runtime_n':'single_r3',
  'single_r3':'owner_n2 link_n fit_n_r3', 'owner_n2':'load_n2',
  'load_n2':'f029 job29r2', 'job29r2':'f029 ledger_fields_j packet_fields_j',
  'link_n':'f029 job29r2', 'f029':'measured_next training_j',
  'chain_i':'worlds_i weights_i','worlds_i':'common_link','common_link':'entry_h',
  'entry_h':'parts_30p bound30p paired_h','measured_next':'chain_i parts_30p entry_h'
}.items():
    for dep in deps.split():
        ck(top+' binds '+dep,softpins[dep+'.py'].encode() in by[top+'.py'])
for f,tag,count in [('entry_h.py','SOURCES',18),('measured_next.py','COMMON',21)]:
    group=lit(by[f],tag)
    ck(f+' references',(len(group),all(soft.get(k)==v for k,v in group)),(count,True))
def contains(label,b,*values):
    ck(label,all(x.encode() in b for x in values))
def ordered(label,b,*values):
    start=0
    for value in values:
        index=b.find(value.encode(),start)
        if index<0:ck(label+' at '+value,False)
        start=index+len(value)
    ck(label,start>0)
contains('old EOF evidence only',fixed[9712],"Q-EOF preserved across after rejection observed True expected True",
    "hold(read,ValueError,False), no acceptance observed True expected True","exit=0")
contains('fit evidence only',fixed[9713],'fit_n_r3.py observed '+pin(9714),
    'f029.check on same packet observed PASS expected PASS','exit=0')
ck('no reuse as final f029 test',pin(9715).encode() in fixed[9713],False)
ordered('native, independent check and mm geometry',fixed[9714],'s.original_score=s.score.copy()',
    "if name=='NDPNet':",'gain=C.gains(Y,0,Y[0][None]-chosen[None])[0,1:]',
    'winner==s.j[i] and np.isfinite(raw)','raw.tobytes()==s.original_score[i].tobytes()',
    "bool(raw>z['tau'])==bool(s.act[i])",'k==s.j[i] and np.isfinite(values[k])',
    "if name!='NDPNet':","bool(values[k]>z['tau'])==bool(s.act[i])",'s.score[i]=values[k]')
contains('ND S only and unchanged act projection',fixed[9715],
    "gate=arm.original_score if cell.name=='NDPNet' and arm is p.arms['S'] else arm.score",
    "np.isfinite(gate)&(gate>p.choices[key]['tau'])","np.where(arm.act[:,None,None],arm.raw_mm,0.)")
contains('four worlds',by['single_r3.py'],"('AB','none','A','B')")
ordered('first completion after 2000 draws',fixed[9720],"progress('read')","progress('project-and-draw')",
    "progress(code+'/generate')","progress(code+'/fit-combine')","progress(code+'/fixed')","progress(code+'/profile')",
    "==len(ids)==2000","report['completed'].append(code)","len(report['completed'])==1: progress('first-world-complete')")
ordered('sent then validated return',fixed[9716],'ch.send((key, point, packet))',
    "peers.progress('block-sent')",'pool_parts._receive(layout, pending.pop(ch), ch.recv(), answers)',
    'peers.received = True',"peers.progress('block-returned')")
events="('block-sent','block-returned','first-world-complete')"
contains('bounded terminal projection',fixed[9717],events,"if msg=='winner-or-gate-mismatch': exc.nd_gate=True",
    "kind='ValueErrorGate'","safe['first_failure']=[stage,kind,team is not None and team.received is True]")
contains('progress separate from acceptance',fixed[9718],"elif kind=='progress':","elif kind=='accepted':",
    "need(gate.accepted and not gate.errors)")
ordered('EOF drain and rejection',fixed[9719],events,'early_eof = exc','sel.unregister(rx)',
    'total<=65536','need(index==current)',"if name=='block-returned': need(len(stages) in seen)",
    "if name=='first-world-complete': need(current==6)",'result.extend(part)','raise early_eof',
    "need(rc==0 and receipt['terminal']=='ok')","packet.get('first_failure')","keep(self.sink,'hold',self.pid,*detail)")
contains('real source lengths, separate epoch and caps',join.encode(),
    "need(sizes=={'reference_n.py':1078,'landing_pin.py':74})","epoch==authenticated_epoch",
    'Q.same(caps,{s:n for s,(pin,n) in expected.items()})','approved_fields,issuer_pin,epoch,authenticated_epoch')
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
ck('slots bound to epoch', all(k in join for k in ('def reviewer30(','trust[2]==EPOCH','prior_receipts(side_receipt,support_receipt)','proposed13(inv)','Q.check(S=S,M=M,A=A,U=U,P=P,K=K,Z=Z)','return U.independent(','def assemble30(','reviewed30(authenticated_review,')))
ck('fees',all(s in front for s in ("control=10002432+up(sealed['grant_cap'])+3*65536","other_control=(control,0,156,0)","other_private=(private_bytes,0,5,0)","(control+private_bytes,161)")) and b'(up(8<<20),3)' in code('issue'))
ck('counted locations',join.count('for p in channels[:-1]:')==1 and "yield 'WRITE | 241 | '+channels[-1]" in join)
ck('current release',sha((D/'manifest.txt').read_bytes()),pin(9703))
print('RESULT: PASS')
