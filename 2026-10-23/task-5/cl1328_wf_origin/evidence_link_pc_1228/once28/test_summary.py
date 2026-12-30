from pathlib import Path
import hashlib
d=Path(__file__).resolve().parent
count=0
def check(name,want,got):
    global count
    count+=1
    print(count,name,'expected',want,'observed',got,file=o,flush=True)
    if type(want)!=type(got) or want!=got:raise SystemExit(2)
def rejects(fn):
    try:fn()
    except g['Hold']:return 'HOLD'
    except g['Missing']:return 'MISSING'
    return 'ACCEPT'
def inspect_wire(reply,allow):
    def verify(n=123456,rc=0,wrapper=0,packet=reply,err=b'',pin=jobpin,act=None,m_ix=None):
        meta=wire(dict(host='10.4.42.241',n=n,rc=rc,start='2026-12-01T00:00:00+08:00',end='2026-12-01T00:01:00+08:00',
                       request_sha256=jobpin,stdout_sha256=sha(packet if act is None else act),stderr_sha256=sha(err)))
        return inspect_once(123456,pin,wrapper,g['MODE'],request,meta,packet,err,g['validate'])
    check('receipt only',allow,verify())
    for k,kw in [('wrong number',{'n':123455}),('effective rc',{'rc':41}),('timeout',{'rc':'timeout'}),
                 ('wrong issuer pin',{'pin':hashof(7)}),('wrapper exit',{'wrapper':1}),('wrong stream',{'act':b'other'}),
                 ('warning',{'err':b'warning'}),('extra text',{'packet':reply+b'X'})]:
        check(k,'HOLD',verify(**kw))
    doc=json.loads(reply)
    doc['rows'][0]='forbidden'
    check('out-of-contract row','HOLD',verify(packet=wire(doc)))
    doc=json.loads(reply)
    doc['downstream_release']=True
    check('false release mandatory','HOLD',verify(packet=wire(doc)))
def init(job,pin):
    global jobpin,g,request,inspect_once
    jobpin=pin
    b=(d/'fake.py').read_bytes()
    check('fixture','32e16073309dbd5dbf750e9303b394a5ceb03027258d6a819edb6de8be13225f',hashlib.sha256(b).hexdigest())
    exec(compile(b,'<fixture>','exec'),globals())
    g,request,inspect_once=parsejob(job,pin,check)

def encode(x):
    if type(x) is dict:return [[encode(k),encode(v)] for k,v in x.items()]
    if type(x) in (tuple,list):return [encode(y) for y in x]
    return x
def packed(x):return json.dumps(encode(x),ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
def scenario(change=''):
    s=(20261006,20261007,20261008)
    ff=s[:2] if change=='gate' else s
    frozen={i:{k:dict(n=8,mean=1.25,ci95=(1.,2.),median=.75,q25=-101.5,q75=102.5)
               for k in ('E','H','Hdel','W','Hcomb','Hdelall')} for i in ff}
    for seed in ff:
        for name in ('E','H','Hdel','W'):frozen[seed][name]['median_ci95']=(.5,.8)
    gates={i:{'n':8,'point':-1.5,'low':-2.,'high':-1.,'pass':i in ff} for i in s}
    if change=='small':frozen[s[1]]['W']=dict(n=3,mean=2.)
    if change=='tinyband':frozen[s[1]]['W']['n']=3
    if change=='bool':frozen[s[1]]['W']['n']=True
    if change=='gate_type':gates[s[2]]['pass']=1
    if change=='nometrics':del frozen[s[0]]['H']
    if change=='wide':frozen[s[2]]['E']['ci95']=[1.,2.,3.]
    if change=='string':frozen[s[1]]['H']['median']='42'
    if change=='absentband':frozen[s[2]]['E']['ci95']=None
    core=packed(([['reserved,]\\"[',99425]],gates,frozen))
    if change=='nonfinite':core=core.replace(b'1.25',b'1e500',1)
    if change=='duplicate':core=core.replace(b'["n",8]',b'["n",8],["n",8]',1)
    marker=787699999
    pairs={}
    def band():return dict(n=8,point=3.25,main95=[2.,4.],nominal9875=[1.,5.],defined=1999)
    def dist():return dict(n=8,five=[0.,1.,2.,3.,4.])
    for i,j in ((s[0],s[1]),(s[0],s[2]),(s[1],s[2])):
        if i not in ff or j not in ff:
            pairs[i,j]=None
            continue
        t1={k:dict(n=8,rho=-.25) for k in ('all','replaceable')}
        t4={'1: replaceable windows whose oracle swaps are the same action (both non-abstain)':2,
            'both':1,'inclusive':3,'scenario_mean':.2,'flat_mean':.3,'median':.4}
        for direction in ((i,j),(j,i)):
            t4[direction]=dict(**dist(),above_middle_below=[2,3,3],exact=2,deletion=.25,Hdel=1.,ratio=.25)
        base=dict(m_mm=.1,n=8,replaceable=8,T1=t1,T2=dict(**dist(),mean=.33,excluded=0),
                  T3={(i,j):{'hidden':marker}},T4=t4)
        a=dict(n2=6,common=5,excluded=1,L2=1,constant=[1,2,3,4],near=1,raw_difference=0)
        for k in ('r_out','r_in','d'):a[k]=(band(),dist(),[(1,.19),(2,.22),(2,.3)])
        b={(p,q):{'terms':[band() for _ in range(5)],'sum of the five scenario-equal means':1.1,
                  'observed':1.1,'split':6,'L1':1} for p in (i,j) for q in (i,j)}
        pairs[i,j]=(base,dict(T1=a,T2=b,T3=dict(n=8,same=2,both=1)))
    if change=='unknown':pairs[s[0],s[1]][0]['T4']['unexpected']=marker
    if change=='wrongpair':pairs[s[1],s[0]]=pairs.pop((s[0],s[1]))
    if change=='noT4':del pairs[s[0],s[1]][0]['T4']
    if change=='count':pairs[s[0],s[1]][1]['T1']['constant'][0]=-1
    if change=='hidden':pairs[s[0],s[1]][0]['T3']=[marker+1,'[,escaped " ]',None]
    side=packed(dict(core=hashof('wrong') if change=='core' else sha(core),pairs=pairs,ratios=[marker],archive={'skip':marker}))
    return core,side

with (d/'records/summary_test.txt').open('x',encoding='utf8',newline='\n') as o:
    init('summary','914e950288653fcffca53d339e81da14183b7797ece54088eb64e53c4ca08cee')
    def make(k='',mod=''):return Fake(g,k,*scenario(mod))
    def packet(k='',mod=''):return g['emit'](make(k,mod))
    def rows(k='',mod=''):return json.loads(packet(k,mod))['rows']
    r=make()
    b=g['emit'](r)
    check('two summary sources only',True,len(r.seen)==31 and r.seen==set(r.scope))
    check('only catalog slots',906,len(g['SLOTS']))
    check('upper positions',96,sum(key[0]=='CORE' for key in g['SLOTS']))
    check('paired positions',810,sum(key[0]=='SIDE' for key in g['SLOTS']))
    check('complete fixture',906,sum(x[0]=='VALUE' for x in json.loads(b)['rows']))
    check('omit identifiers and extras',False,any(k in b for k in (b'787699999',b'99425',b'101.5',b'102.5',b'202610',b'COMMIT',b'T3',b'pairs')))
    check('base T3 replacement invariant',True,packet(mod='hidden')==b)
    check('one ineligible seed and two excluded pairs',572,rows(mod='gate').count(['INELIGIBLE']))
    check('n at most 4, only n and mean retained',5,rows(mod='small').count(['MISSING']))
    check('one omitted metric',7,rows(mod='nometrics').count(['MISSING']))
    check('one omitted T4',32,rows(mod='noT4').count(['MISSING']))
    check('null band',2,rows(mod='absentband').count(['NULL']))
    check('one absent side',810,rows('noside').count(['MISSING']))
    no=make('nocore')
    check('no core no release',906,json.loads(g['emit'](no))['rows'].count(['MISSING']))
    check('side unopened without core',False,any(k.endswith('SUPPLEMENT_PRIVATE.json') for k in no.seen))
    for k in ('internal','operator','seed','member','rc','parent','gap','noreg','changed','handler'):
        x=make(k)
        check(k,'MISSING' if k in ('gap','noreg') else 'HOLD',rejects(lambda:g['emit'](x)))
        check(k+' early stop',int(k=='changed'),sum('/private/' in a for a in x.seen))
    for k in ('bool','gate_type','tinyband','wide','core','wrongpair','unknown','count','string','nonfinite','duplicate'):
        check(k,'HOLD',rejects(lambda:packet(mod=k)))
    inspect_wire(b,'RESTRICTED_WIRE_ONLY')
    print('PASS synthetic only',count,file=o)
    print(count,'checks')
