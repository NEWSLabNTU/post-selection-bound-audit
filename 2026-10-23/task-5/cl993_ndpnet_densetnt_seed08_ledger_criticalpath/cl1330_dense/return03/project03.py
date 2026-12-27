"""Read-only projection functions. No I/O or registration at import. Python 3.9+."""
import hashlib,json,math
from pathlib import Path

A='DenseTNT-CL1329-E9-a03'
H='241'
PID=3654495
EVENT='2297fb79da16636e0702048fcab74ec7bdad8b4c0ec70cf2250960b5e904d5f2'
GO='f533aef52e9ba4321488386e63c5dea2bc4745aa2c585682f3f78667d3be3c8a'
CFG='3f1923b4c7bb12eb12a6a68b015499b4e84555a59bacb2fc0127bf722a350a1e'
PLAN='55a7608372c08aaafd3dfcb8ab2c4556d967dab8472f8a1381c1bdca521b1952'
GRANT='1013d44cafa6e16bf7f63d37e69963d5c9036cdb5d7c46f1b8a77d69fed26600'
READER='51f183f80c9a375f15b45a91b348e2f80c773d404804b04a91992f273c87b342'
DEADLINE=1797991580
EXPIRES=1797962765477691500
ROOT=Path('/home/thsxw/womd_recv_v1/DenseTNT_CL1329_E9_a03')
SEEDS=(20261006,20261007,20261008)
VIEWS=('F0-29','F0-36-weight6')
ANCHORS={'P1a':('W4',2),'P1b':('W4',4),'P2':('W2',4)}
REASONS=('ladder unresolved','ineffective reassignment','persistent recovery',
         'independent recovery absent','attenuation not consistent across matched pairs',
         'empirical screen excursion','direction reversal to inspect')
FAULTS='physical fold views sign arms native draw pool failed report'.split()
def need(v):
    if not v: raise ValueError('hold')
def sha(b):return hashlib.sha256(b).hexdigest()
def wire(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()
def compact(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def pin(s):
    need(type(s)==str and len(s)==64 and s==bytes.fromhex(s).hex() and int(s,16)>0)
    return s
def unique(items):
    d=dict(items);need(len(d)==len(items));return d
def decode(b,encoder):
    x=json.loads(b,object_pairs_hook=unique)
    need(encoder(x)==b)
    return x
def fields(x,expected):
    need(type(x)==dict and set(x)==set(expected.split()))
    return x
def pairs(x):
    rows=fields(x,'pairs')['pairs']
    need(type(rows)==list and all(type(z)==list and len(z)==2 for z in rows))
    return rows
def obj(x):
    p=pairs(x);need(all(type(k)==str for k,v in p))
    return unique(p)
def boolean(b):
    need(type(b)==bool)
    return b
def positive(x):
    need(type(x) in (int,float) and math.isfinite(x) and x>0)
    return x
def order(raw):
    need(sha(raw)==PLAN)
    rows=[]
    for line in raw.decode().splitlines()[1:]:
        label,stream,j,a,k,b,z,_=line.split('\t')
        need(label=='.'.join((stream,j,a,k,b)) and z==stream+'.'+j+'.P0.0.0')
        rows.append((int(j),a,int(k),int(b)))
    need(len(set(rows))==len(rows)==107)
    return sorted(rows,key=lambda x:(x[0] or 20,x[3],x[1],x[2]))
def decision(plan):
    return dict(series='2db37581577595ba56c093c074aca9c1ea4acbb85ae5027d08479ea8f53d3b2f',
        grid=PLAN,scope='E9',model='DenseTNT',configuration=CFG,reader=READER,attempt=A,
        rule='ceil(I+133.5G)+7200',mode='preapproved_conditional_106',limit_s=230400,
        overhead_s=7200,rest=sha(compact(plan[1:])),expires_ns=EXPIRES,authority=GRANT,
        adapter='8c6a56524f609135bdb94e5271ba74dfdf5ba18622bc4815ef3a311a73c7a83f')
def exit_ok(x):
    fields(x,'exit budget')
    e=fields(x['exit'],'event pid outer argv rc returned when maxrss_kib elapsed_ns user_s system_s')
    need(e['event']==EVENT and e['pid']==PID and e['rc']==0 and type(e['rc'])==int)
    argv=['/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python',
          '-IB',str(ROOT.as_posix())+'/code/worker24.py',H,EVENT]
    need(e['argv']==sha(wire(argv)))
    pin(e['returned'])
    for k in ('outer','when','maxrss_kib','elapsed_ns'):need(type(e[k])==int and e[k]>0)
    need(1797732905813798698<e['when']<DEADLINE*10**9 and min(e['user_s'],e['system_s'])>=0)
    c=fields(x['budget'],'groups choice budget release')
    need(c['release'] is False and c['groups']==107 and c['choice']=='full107')
    pin(c['budget'])
def showpair(v):
    z=obj(v)
    return {k:boolean(z[k]) for k in ('recovery','after_recovery','decreased','reversal')}
def anchor(name,v):
    z=obj(v)
    need((z['anchor'],z['metric'],z['level'])==(name,*ANCHORS[name]) and z['certified'] is False)
    b=obj(z['band']);s=obj(z['screen'])
    need(b['release'] is False and s['release'] is False)
    need(b['k_star'] is None or (type(b['k_star'])==int and 1<=b['k_star']<=4))
    need(len(b['recovered'])==4 and all(len(row)==3 for row in b['recovered']))
    grid=[[boolean(x) for x in row] for row in b['recovered']]
    rev=z['review'];need(type(rev)==list and all(r in REASONS for r in rev))
    need(len(rev)==len(set(rev)) and len(z['detail'])==19)
    matched=[];effective=[]
    for j,raw in enumerate(z['detail'],1):
        t=obj(raw);need(t['j']==j and type(t['effective'])==int and t['effective']>=0)
        effective.append(t['effective']>0)
        if j<=3:matched.append(showpair(t['matched']))
        else:need(t['matched'] is None)
    ctr=z['independent_counts'];need(len(ctr)==3 and type(ctr[2])==int and ctr[2]>=0)
    return dict(certified=False,recovered=boolean(z['recovered']),review=rev,
        grid=grid,k_star=b['k_star'],lower_anomalies=boolean(b['lower_anomalies']),
        effective19=effective,independent_effective=ctr[2]>0,matched=matched,
        independent=showpair(z['independent']),screen={k:boolean(s[k]) for k in
        ('residual_within_range','any_recovery','independent_zero_in_range')})
def diagnosis(v):
    z=fields(obj(v),'anchors issues release')
    need(z['release'] is False)
    anchors=fields(obj(z['anchors']),'P1a P1b P2')
    out={k:anchor(k,t) for k,t in anchors.items()}
    issues=fields(obj(z['issues']),'by_anchor implementation_disagreement missing_coverage release')
    need(issues['release'] is False)
    extra={'P1a':[],'P1b':['no strong-anchor increase'],'P2':['no actual replacement']}
    by=fields(obj(issues['by_anchor']),'P1a P1b P2')
    for k,r in by.items():
        need(r==out[k]['review'] or r==out[k]['review']+extra[k])
    return dict(anchors=out,by_anchor=by,implementation_disagreement=boolean(issues['implementation_disagreement']),
                missing_coverage=boolean(issues['missing_coverage']),release=False)

def project(read_one,plan,exit_doc):
    exit_ok(exit_doc)
    need(len(plan)==107 and len(set(plan))==107 and plan[0]==(1,'P0',0,0))
    seen={}
    def take(k):
        need(k not in seen)
        raw=read_one(k)
        seen[k]=sha(raw)
        return decode(raw,compact)
    b=take('budget')
    need(seen['budget']==exit_doc['budget']['budget'])
    d=decision(plan)
    need(b['decision']==sha(compact(d)) and b['rest']==d['rest'] and b['grid']==PLAN)
    need(b['pid']==PID and b['configuration']==CFG and b['choice']=='full107')
    need(type(b['at_ns'])==int and 1797732905813798698<b['at_ns']<exit_doc['exit']['when'])
    need(positive(b['estimate_seconds'])<=230400 and positive(b['peak_kib'])<=exit_doc['exit']['maxrss_kib'])
    for k in ('init_seconds','group_seconds','first_seconds'):positive(b[k])
    r=fields(take('restricted'),'first_seconds budget summary')
    need(r['budget']==seen['budget'] and r['first_seconds']==b['first_seconds'])
    for seed in SEEDS:
        expected=dict(seed=seed,pin=CFG,summary=seen['restricted'],
            reserve=sha(compact(dict(pin=CFG,seed=seed,scope='E9'))))
        need(compact(take('close-'+str(seed)))==compact(expected))
    x=fields(obj(r['summary']),'groups diagnostics amplitude joint_support coverage release')
    need(x['release'] is False)
    rows=pairs(x['groups'])
    need(len(rows)==107)
    passed=[]
    for i,(key,original) in enumerate(rows):
        need(compact(key)==compact(plan[i]))
        name='group-%03d'%i
        rec=take(name)
        need(compact(rec)==compact(dict(group=key,pin=CFG,value=sha(compact(original)))))
        if not i:need(seen[name]==b['first'])
        rec=fields(obj(original),'cells passing choices moves')
        p=rec['passing']
        need(type(p)==list and all(type(s)==int for s in p) and p==[s for s in SEEDS if s in p])
        passed.append(p)
    need(len(seen)==112)
    equal=all(p==passed[0] for p in passed)
    joint=equal and len(passed[0])>=2
    need(x['joint_support'] is joint)
    supports=[[s] for s in SEEDS]+([passed[0]] if joint else [])
    # Verify the stored two-view coverage. Do not calculate any outcome.
    for (key,original),p in zip(rows,passed):
        if key[1]=='P0':base=p
        valid=[[s] for s in SEEDS]+([p] if p==base and len(p)>=2 else [])
        cells=pairs(obj(original)['cells'])
        need([k for k,t in cells]==[[s,v] for s in valid for v in VIEWS])
        for k,t in cells:fields(obj(t),'W4 W2')
    diag=pairs(x['diagnostics'])
    expect=[[s,v] for s in supports for v in VIEWS]
    need([k for k,t in diag]==expect)
    cov=fields(obj(x['coverage']),'oracle_agrees cv_both faults_covered')
    for v in cov.values():boolean(v)
    result=[]
    for (s,v),t in diag:
        item=diagnosis(t)
        need(item['implementation_disagreement']==(not cov['oracle_agrees']))
        need(item['missing_coverage']==(not(cov['cv_both'] and cov['faults_covered'])))
        result.append(dict(support=s,view=v,**item))
    return dict(attempt=A,session=EVENT,go=GO,configuration=CFG,release=False,certified=False,
        order=PLAN,ordered=True,passing=passed,same=equal,joint_support=joint,
        diagnostics=result,coverage=cov,coverage_basis='aggregate flags + pinned orthogonal19.py:86-95,230-234',
        fault_set_if_covered=FAULTS if cov['faults_covered'] else None,
        cv_set_if_covered=['joint','seed only'] if cov['cv_both'] else None,
        hashes=seen,exit_sha=sha(wire(exit_doc)),
        timing={k:b[k] for k in ('first_seconds','init_seconds','group_seconds','estimate_seconds','peak_kib')},
        outer={k:exit_doc['exit'][k] for k in ('elapsed_ns','maxrss_kib','when')})
