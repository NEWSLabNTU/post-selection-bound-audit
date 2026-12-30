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

import os,sys,json,csv,io,types,math
import numpy as np
from itertools import permutations
for p,h in [('synthetic_g_wf.py','5f9a587910131801ab1b6b984ce8a4f1abc96620e22af79564fb181d27ea6a5c'),('receive_g_wf.py','7751cfdddcf987722d6fc65337698d58c2abdeba03036823f3cf27c3b65cd695')]:
    read(D/p,h)
sys.path.insert(0,str(D))
import synthetic_g_wf as s,receive_g_wf as rx
request=(D/'request28g_wf.sh').read_bytes()
ck('package',rx.h(request),'ed624d5a3ee9d2f41eeb8ca81381bb455e0c2779811f2c5d72648e955a71f13f')
body=request.split(b"<<'END_28G_PY'\n",1)[1].split(b'\nEND_28G_PY\n',1)[0]+b'\n'
ck('worker',rx.h(body),'72f342384d57c0642ae959fd54efe2932ab729d48c162eaa5e67043c938ca2cc')
ns={'__name__':'synthetic'}
exec(compile(body,'worker.py','exec'),ns)
ck('loadlist',[(k,h) for k,b,h in ns['modules']],[(k,h) for k,h in [["table2","347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30"],["extensions","92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe"],["old_g","23dd39c0a8f1c9f1fa8e0c5c5e208c689691963c770135bc509a1f13ef9669ec"],["cells_g","e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8"],["additions_g","6aabb2055a26cb571442b541190b15464400a4ead67a6e9da3176f61b36ad609"],["job_g","7f1d2eb7a4dd5aad70de5739ae3b68f6d1e2d9ef2fcd4dce2b12a07ca7fbc97c"]]])
before=(D/'request28g.sh').read_bytes()
ck('old request',rx.h(before),'1ba8f453f6fe57eba8bf329c4e786f0151756bcd76e52b51280f967fb8df3927')
ck('receiver binding',(rx.F,rx.PIN),(D/'request28g_wf.sh',rx.h(request)))
la,lb=before.splitlines(),request.splitlines()
ck('new packet lengths',len(lb),len(la))
ck('only embedded modules and worker check differ',[i for i,(x,y) in enumerate(zip(la,lb),1) if x!=y],[21,36])
import ast,difflib
mods=ast.literal_eval(la[20].split(b'=',1)[1].decode('ascii'))
ck('first five bytes',mods[:5]==ns['modules'][:5],True)
ck('job key',(mods[5][0],ns['modules'][5][0]),('job_g','job_g'))
ck('job content',[(D/file).read_bytes()==spec[1] for file,spec in
                    [('job_g.py',mods[5]),('job_g_wf.py',ns['modules'][5])]], [True,True])
print('MODULE DELTA')
for ln in difflib.unified_diff(mods[5][1].decode().splitlines(),ns['modules'][5][1].decode().splitlines(),n=0,lineterm=''):print(ln)
ck('worker digest line',la[35].replace(b'49d18b6bb159b7ec31ba502c6cd2fa74e461a7257ea363779db3407c545b5563',b'72f342384d57c0642ae959fd54efe2932ab729d48c162eaa5e67043c938ca2cc'),lb[35])
J=ns['load']()
ck('published decoder keys',tuple(J.memo((T/'cl1329_keyan11/deep_1225/deep_02.py').read_bytes())),s.S)
ck('distinct admitted names',(len(J.names()),len(set(J.names().values()))),(26,26))
ck('exception only three',[k for k,v in J.names().items() if '/formal_v1/' in v],[seed+'ab-id' for seed in s.S])
def reject(label,fun,msg,kind=J.t.Stop):
    found='accepted'
    try:fun()
    except kind as exc:found=(type(exc).__name__,str(exc))
    ck(label,found,(kind.__name__,msg))
def approx(label,x,y):
    print(label,'observed',x,'expected',y,'synthetic atol',1e-9)
    if not np.allclose(x,y,rtol=0,atol=1e-9):raise SystemExit(1)
guard=object.__new__(J.Store)
guard.lib=()
guard.active=(os.path.abspath('madeup'),False)
ck('guard read event',guard.guard('open',('madeup','r',os.O_RDONLY)),None)
reject('write event',lambda:guard.guard('open',('madeup','w',os.O_WRONLY)),'file',PermissionError)
reject('other path event',lambda:guard.guard('open',('unlisted','r',os.O_RDONLY)),'file',PermissionError)
files,pins=s.build()
def load(fs=files,versions=pins):
    return J.read_cells(s.Buffer(fs).get,versions)
b=load()
ref,batches,pools,arms=b.finish()
models=('AutoBot','NDPNet','Wayformer')
ck('canonical',ref.ids,s.K)
ck('new support',ref.common,s.K[1:])
ck('gates',ref.gates,{m:(True,m=='Wayformer',True) for m in models})
rows,legacy=J.old.fields(ref,batches,b.aux,s.M)
ck('separate AB historical',legacy.tolist(),[False]*3+[True]*4)
seal=J.old.commitment(rows)
ck('packed actual anchor separate',seal!=ns['seal'],True)
seed=s.S[0]
key=seed+'nd-actions'
def change_nd(what):
    z=[json.loads(x) for x in files[key].splitlines()]
    if what=='pair':z[1]['actions'][32][2]=1
    if what=='fold':z[1]['fold']=(z[1]['fold']+1)%5
    return {**files,key:s.jl(z)}
reject('R coordinate',lambda:load(change_nd('pair')),'nd-R')
reject('outer axis',lambda:load(change_nd('fold')),'key-fold')
reject('AB identity',lambda:load(files,{**pins,seed:'a'}),'ab-version')
reject('WF tail',lambda:load({**files,seed+'wf':files[seed+'wf']+b'X'}),'trailing bytes')

def wf_change(what):
    z=J.cells.reduced_load(files[seed+'wf'])
    if what=='seed':z[0]=int(s.S[1])
    if what=='type':z[0]=seed
    if what=='gate':z[3]['gate']['pass']=False
    if what=='rows':z[9]=None
    if what=='full':z[1][2]='bad'
    if what=='prefix':z[1][3]='bad'
    return {**files,seed+'wf':s.wf_byte(z)}
for what,msg in [('seed','wf-seed'),('type','wf-seed'),('gate','wf-unpassed-with-rows'),('rows','wf-passed-missing')]:
    reject('WF '+what,lambda:load(wf_change(what)),msg)
empty=J.cells.reduced_load(wf_change('gate')[seed+'wf'])
empty[9]=None
reject('WF genuine unpassed without rows',lambda:load({**files,seed+'wf':s.wf_byte(empty)}),'wf-unpassed-no-rows')
for what in ['full','prefix']:
    reject('WF '+what,lambda:J.first(load(wf_change(what)),s.M,seal,True),'wf-draw')
armfile=seed+'ab-arm'
z=list(csv.DictReader(io.StringIO(files[armfile].decode())))
z[0]['S_F0_increment_mm']='77'
reject('baseline',lambda:load({**files,armfile:s.csv_byte(z)}),'ab-W')
meta=seed+'nd-meta'
z=json.loads(files[meta])
z['bootstrap']['sha']='bad'
reject('draw identity',lambda:J.first(load({**files,meta:s.js(z)}),s.M,seal,True),'seed-draw')

# Independent scalar expectations. No new estimates on recorded aggregates.
support={'all':list(range(7)),'own':[1,2,3,4,5,6],'0':[1,2],'1':[3,4],'2':[5,6],
         'common':[3,4,5,6],'other':[1,2]}
orders=[[0,1,2,3,4,5,6],[6,5,4,3,2,1,0],[0,1,1,3,4,5,6]]
ck('multiplicity',s.M.tolist(),orders)
def value(i,m,k):
    n=[1,32,33,34,45,65,66][i]
    a=min(n,14 if m=='AutoBot' else 31)
    r=a*(n-a)
    x=[0,1,1,1,4,7,7][i]
    y=[0,3,3,3,2,2,2][i]
    if k.startswith('rm'):return 2*min(int(k[2:]),r)/r if r else 0
    return dict(E=16,B=[0,1,1,1,3,5,5][i],H=2 if i else 0,nR=r,
                extra=(2 if m=='NDPNet' else 1)*a+r,sact=int(bool(i)),
                W1=x,W4=y,W2=x-y,r1m=(3-r)/r if r else 0,r1f=1/r if r else 0)[k]
def mean(idx,fn):return math.fsum(fn(i) for i in idx)/len(idx)
def calc(group,fn,ratio=None):
    idx=support[group]
    def one(xs):
        take=[i for i in xs if i in idx]
        return mean(take,fn)/(mean(take,ratio) if ratio else 1)
    a,b,c=sorted(one(d) for d in orders)
    return [one(idx),.95*a+.05*b,.05*b+.95*c]
want=set()
for m in models:
    for g in ['all','own']:
        for k in 'E B H nR extra sact'.split():want.add(('I4_Q',m,g,k))
        for k in 'rm1 rm3 rm7 rm15 r1m r1f'.split():want.add(('I4_RAND',m,g,k))
    for g in ['0','1','2']+(['common','other'] if m=='AutoBot' else []):
        for k in 'H W4 W2 W1'.split():want.add(('I4_TERCILE' if g.isdigit() else 'I4_ABSPLIT',m,g,k))
ck('keys missing/excess/size',(sorted(want-set(rows)),sorted(set(rows)-want),len(rows)),([],[],116))
for label in sorted(want):
    tag,m,g,k=label
    line=rows[label].split()
    ck('prefix',line[:3],list(label[:3]))
    d=dict(x.split('=',1) for x in line[3:])
    sel=support[g]
    obs=[float(d[k]),*map(float,d['A95'].split(','))]
    ex=calc(g,lambda i:value(i,m,k))
    if tag=='I4_RAND':
        obs.extend([float(d['ratio_to_H']),*map(float,d['ratio_A95'].split(','))])
        ex.extend(calc(g,lambda i:value(i,m,k),lambda i:value(i,m,'H')))
    else:
        obs.append(int(d['n']))
        ex.append(len(sel))
    if tag=='I4_TERCILE':
        r=[value(i,m,'nR') for i in range(7)]
        obs.extend([*map(float,d['cuts'].split(',')),float(d['nR_min']),float(d['nR_max'])])
        ex.extend([(r[2]+2*r[3])/3,(2*r[4]+r[5])/3,r[sel[0]],r[sel[-1]]])
    approx(' '.join(label),obs,ex)
ck('original synthetic lines',J.old.verify(rows,seal),None)
key0=('I4_Q','AutoBot','all','E')
wrong=dict(rows)
wrong[key0]=wrong[key0].replace('E=16.0','E=17.0')
reject('one old number',lambda:J.old.verify(wrong,seal),'old-print')
reject('one old column absent',lambda:J.old.verify({k:v for k,v in rows.items() if k!=key0},seal),'key-coverage',ValueError)

store=s.Buffer(files)
ck('joint',J.flow(store,pins,seal,s.M),'BOTH')
ck('single buffers',(len(store.reads),set(store.reads)==set(files)),(25,True))
ck('overall first',store.events.index('overall')<store.events.index('history'),True)
panel=json.loads(store.writes['overall'])
ck('joint count',panel['n'],6)
def stat(x):
    ck('missing draws',x['invalid_draws'],0)
    return [x['point'],*x['A95']]
for m in models:
    for k in ['E','H','rm1','rm3','rm7','rm15']:
        expected=calc('own',lambda i:value(i,m,k))
        row=panel['models'][m][k]
        approx(m+' '+k,stat(row['mm'])+stat(row['fraction_E']),expected+[x/16 for x in expected])
for m,o in permutations(models,2):
    pair=panel['pairs'][m+'-'+o]
    def budget(i,which):
        r=value(i,m,'nR')
        q=value(i,o,'nR')
        return 2*min(r,q)/(r if which==m else q)
    for what,fn in [('left',lambda i:budget(i,m)),('right',lambda i:budget(i,o)),
                    ('delta',lambda i:budget(i,m)-budget(i,o))]:
        ex=calc('own',fn)
        row=pair['equal_budget'][what]
        approx(m+' '+o+' '+what,stat(row['mm'])+stat(row['fraction_E']),ex+[x/16 for x in ex])
more=json.loads(store.writes['additional'])
ck('children',[more['table2_children'][tag]['n'] for tag in ('32-44','45-64','65+')],[3,1,2])
ck('counts',more['table1']['common_eligible_by_ndp_outer_layer_0_to_9'][2],[0]*9+[6])
for tag,layer in [('ten','9'),('physical','0')]:
    table=more['table3_arms'][tag]
    one=table['by_layer'][layer]
    ck(tag+' counts',[one['low_n'],one['high_n']],[3,2])
    for m in models:
        for k,lo,hi in [('S',1,7),('CG(F0)',2,4),('N6',3,2)]:
            approx(tag+' '+m+' '+k,stat(one['high_minus_low'][m][k])+stat(table['standardized_high_minus_low'][m][k]),[hi-lo]*6)
            if tag=='ten':approx('endpoints '+m+' '+k,stat(one['low'][m][k])+stat(one['high'][m][k]),[lo]*3+[hi]*3)
    for k,delta in [('S-CG(F0)',4),('S-N6',7)]:
        approx(tag+' '+k,stat(more['table3_4'][tag]['equal'][k]),[delta]*3)
reject('one contrast',lambda:J.more.compare([4,7],[4,6]),'paired-check')
fault=dict(files)
for sd in s.S:
    z=J.cells.reduced_load(files[sd+'wf'])
    z[9][1][0][0]='999'
    fault[sd+'wf']=s.wf_byte(z)
q=s.Buffer(fault)
ck('one unconfirmed ego',J.flow(q,pins,seal,s.M),'POOL_GAP')
ck('keep overall, no speed',(q.writes['overall']==store.writes['overall'],'history' in q.reads,json.loads(q.writes['additional'])),(True,False,{'missing':'common-pool'}))
z=[json.loads(line) for line in files['history'].splitlines()]
z[1]['fold']=(z[1]['fold']+1)%5
q=s.Buffer(dict(files,history=s.jl(z)))
reject('wrong exclusion',lambda:J.flow(q,pins,seal,s.M),'speed-fold')
ck('no second adoption',q.writes=={'overall':store.writes['overall']},True)
z=[json.loads(line) for line in files['history'].splitlines()]
z[4]['speed']=8
q=s.Buffer(dict(files,history=s.jl(z)))
ck('positive weight gap',J.flow(q,pins,seal,s.M),'BOTH')
gap=json.loads(q.writes['additional'])
ck('missing both summaries',[gap[k]['physical']['missing'] for k in ('table3_4','table3_arms')],['positive-weight-strata']*2)
ck('no verdict on gap',gap['table3_4']['descriptive_only'],{'S-CG(F0)':None,'S-N6':None})
# Only invented records reach accept. No call to one(), from_log() or any subprocess.
def receipt(status='STORED',rc=0,tail=b'',err=b'',logerr=b'',req=request,stored=request,**changes):
    so=b'W28G-01 OVERALL OK EXTRA '+status.encode()+b'\n'
    proc=types.SimpleNamespace(stdout=so+b'\n[ssh_log] #123 host=10.4.42.241 rc=0\n'+tail,returncode=rc,stderr=err)
    meta=dict(n=123,rc=0,host='10.4.42.241',start='2026-12-28T10:00:00+08:00',end='2026-12-28T10:10:00+08:00',
              request_sha256=rx.h(request),stdout_sha256=rx.h(so),stderr_sha256=rx.h(b''))
    if 'station' in changes:meta['rc']=changes.pop('station')
    meta.update(changes)
    cache={'request.txt':stored,'stdout.txt':so,'stderr.txt':logerr,'meta.json':s.js(meta)}
    def get(n,k):
        if n!=123:raise AssertionError(n)
        return cache[k]
    return rx.accept(proc,req,get)
for status in ['STORED','MISSING']:
    ok=receipt(status,stored=request.replace(b'\n',b'\r\n') if status=='MISSING' else request)
    ck('protected '+status,ok,dict(order='W28G-01',n=123,host='10.4.42.241',rc=0,request=rx.PIN,
          start='2026-12-28T10:00:00+08:00',end='2026-12-28T10:10:00+08:00',overall='IN_DOMAIN_READBACK',additional=status))
for k,v,why in [('req',request+b'X','request'),('stored',request+b'X','audit request'),('rc',1,'wrapper'),
                ('tail',b'X','terminal'),('err',b'X','wrapper'),('logerr',b'X','streams'),('n',124,'identity'),
                ('station',2,'identity'),('host','test','identity'),('stdout_sha256','bad','digest'),
                ('end','2026-12-28T09:00:00+08:00','time')]:
    reject('receipt '+k,lambda:receipt(**{k:v}),why,ValueError)
reject('old packet not accepted',lambda:receipt(req=before),'request',ValueError)
ck('not claimed',(R/'claimed_g.json').exists(),False)
ck('not received',(R/'admin_g.json').exists(),False)
print('RESULT: PASS')
