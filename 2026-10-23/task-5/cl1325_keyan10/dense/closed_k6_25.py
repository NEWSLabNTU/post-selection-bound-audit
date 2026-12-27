"""Restricted recipient for a completed E9 only. No file opener, dispatch or release.
Original custodian authenticates closed receipts and supplies the same aggregates.
Preserve the support of each cell, including NA when the passing cohort changes.
"""
from hashlib import sha256
import json, math
PLAN='55a7608372c08aaafd3dfcb8ab2c4556d967dab8472f8a1381c1bdca521b1952'
SEEDS=(20261006,20261007,20261008)
VIEWS=('F0-29','F0-36-weight6')
ANCHORS=dict(P1a=('W4',2),P1b=('W4',4),P2=('W2',4))
def need(x):
    if not x:raise ValueError('incomplete closed E9')
def hx(b):return sha256(b).hexdigest()
def compact(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def decode(x):
    if isinstance(x,list):return tuple(map(decode,x))
    if isinstance(x,dict):
        need(set(x)=={'pairs'})
        out={}
        for k,v in x['pairs']:
            key=decode(k)
            need(key not in out)
            out[key]=decode(v)
        return out
    need(x is None or type(x) in (int,str,bool) or (type(x) is float and math.isfinite(x)))
    return x
TAIL=7200
def quote(i,g):
    need(type(i) is type(g) is int and min(i,g)>0)
    return (2*i+267*g+1999999999)//2000000000+TAIL

def read_ns(value):
    # a02 writes seconds = integer_ns / 1e9. Within the allowed interval,
    # round-trip to its unique ns value. Never round an estimate in seconds.
    need(type(value) in (int,float) and 0<value<=172800)
    ns=round(value*1e9)
    need(ns/1e9==value)
    return ns

def check_budget(budget,t):
    i,g=map(read_ns,(budget['init_seconds'],budget['group_seconds']))
    need(read_ns(t)==read_ns(budget['first_seconds'])==i+g)
    need(type(budget['estimate_seconds']) is int and budget['estimate_seconds']==quote(i,g)<=172800)

def reviewed(*,outer,close,pid,config,group_bytes,raw,expected,receipts,budget):
    need(outer['rc']==0 and outer['pid']==pid and close['release'] is False)
    need(close['groups']==107 and close['choice']=='full107' and hx(group_bytes)==PLAN)
    need(hx(raw)==expected and len(receipts)==107)
    pack=json.loads(raw)
    need(compact(pack)==raw and pack['budget']==close['budget']==hx(compact(budget)))
    t=pack['first_seconds']
    need(budget['first_seconds']==t and 0<t and budget['choice']=='full107' and budget['pid']==pid)
    need(budget['grid']==PLAN and budget['configuration']==config)
    check_budget(budget,t)
    need(hx(compact(receipts[0]))==budget['first'])
    order=[]
    for line in group_bytes.decode().splitlines()[1:]:
        _,_,j,a,k,b,_,_=line.split('\t')
        order.append((int(j),a,int(k),int(b)))
    order.sort(key=lambda x:(x[0] or 20,x[3],x[1],x[2]))
    need(len(order)==len(set(order))==107 and order[0]==(1,'P0',0,0))
    root=pack['summary']
    report=decode(root)
    need(report['release'] is False and tuple(report['groups'])==tuple(order))
    original=dict(root['pairs'])['groups']['pairs']
    for k,(label,x),line in zip(order,original,receipts):
        need(tuple(label)==k and line==dict(pin=config,group=label,value=hx(compact(x))))
    coverage=report['coverage']
    need(set(coverage)=={'oracle_agrees','faults_covered','cv_both'})
    need(all(type(x) is bool for x in coverage.values()))
    cohorts=set()
    for r in report['groups'].values():
        passing=r['passing']
        need(passing==tuple(s for s in SEEDS if s in passing))
        cohorts.add(passing)
    joint=len(cohorts)==1 and len(next(iter(cohorts)))>=2
    need(report['joint_support'] is joint)
    support=[(s,) for s in SEEDS]+(list(cohorts) if joint else [])
    diag=report['diagnostics']
    need(set(diag)=={(s,v) for s in support for v in VIEWS})
    rows=[]
    for (seeds,v),result in diag.items():
        need(result['release'] is False and set(result['anchors'])==set(ANCHORS))
        issues=result['issues']
        need(issues['implementation_disagreement']==(not coverage['oracle_agrees']))
        need(issues['missing_coverage']==(not (coverage['faults_covered'] and coverage['cv_both'])))
        for label,(metric,k) in ANCHORS.items():
            a=result['anchors'][label]
            need((a['anchor'],a['metric'],a['level'],a['certified'])==(label,metric,k,False))
            need(tuple(x['j'] for x in a['detail'])==tuple(range(1,20)))
            flags=issues['by_anchor'][label]
            need(set(a['review'])<=set(flags))
            for j in (1,2,3,0):
                def cell(b):
                    x=report['groups'][j,label[:2],k,b]['cells'][seeds,v][metric]
                    need(set(x)=={'U','W0','g11','g10','g01','g00'})
                    return x
                u,z=cell(0),cell(1)
                match=a['detail'][j-1]['matched'] if j else a['independent']
                need(u['W0']==z['W0'] and u['U']-u['W0']==match['original'] and z['U']-z['W0']==match['residual'])
                need(match['absolute_attenuation']==abs(match['original'])-abs(match['residual']))
                rows.append(dict(seeds=seeds,view=v,anchor=label,j=j,unbroken=u,broken=z,match=match))
    # Preserve original per-anchor flags, including lack of evidence and reversals.
    # M and zero-range values are descriptive. No automatic certification or T1.
    return dict(rows=rows,diagnostics=diag,coverage=coverage,joint_support=joint,
                amplitudes=report['amplitude'],e9=expected,release=False,
                passing_by_group=tuple((k,v['passing']) for k,v in report['groups'].items()),
                cohort_changed=len(cohorts)>1,always_under_two=all(len(x)<2 for x in cohorts))
