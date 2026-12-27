"""PC synthetic only. No production source, credential or label reader."""
from pathlib import Path
import sys, math, copy, runpy
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
import exposure_r2 as e
assert not sys.flags.optimize
source='1'*64
comp='2'*64
def seal(rows,fl,h):
    return e.stage(dict(rows=rows),fl,h,source_sha=source,comparison_sha=comp)
def reject(f):
    try:f()
    except (KeyError,ValueError):return
    raise AssertionError("bad data accepted")
def flags(v0,v1,v2,v3):return dict(zip(e.FLAGS,(v0,v1,v2,v3)))
def point_table(rows,ys):
    result={}
    for j,s in enumerate(e.SEEDS):
        a={k:[y+j for y in ys] for k in e.FIVE}
        b={k:[None]*len(rows) for k in e.FIVE}
        c={k:dict(finite=len(rows),missing=0) for k in e.FIVE}
        result[s]=dict(keys=tuple(r['key'] for r in rows),values=a,reasons=b,counts=c,n=len(rows))
    return result
def test():
    # 10 days, 2 recordings/day, 1+5 windows/recording. Never pool all 60 windows.
    rows,fl,st,ys=[],{},{},[]
    for d in range(10):
        day='d'+str(d)
        city=str(d%2)
        fl[(city,day)]=flags(d<5,True if d==0 else (None if d==1 else False),d<5,None)
        for i in range(6):
            k=str(6*d+i)
            rows.append(dict(key=k,day=day,city=city,recording=day+str(int(i>0)),
                             vehicle='a' if d<5 else str(d),date=day))
            st[k]=dict(tight=True if i==0 else (None if i==1 else False),wide=d<6 or i==0)
            ys.append(100.*(d>=5)+(0 if i==0 else 2.))
    data=point_table(rows,ys)
    z=seal(rows,fl,st)
    res=e.summarize(z,e.digest(z),data)
    a,b,c,d=[res['margins'][key] for key in e.FLAGS]
    assert res['all_eligible']['points']['mean']['J']['mm']==52.
    assert all(a[k]['points']['mean']['J']['status']=='ok' for k in ('seen','unseen'))
    assert a['seen']['support']['windows']==30 and a['seen']['support']['days']==5
    assert a['seen']['points']['mean']['J']['mm']==2.
    assert a['unseen_minus_seen']['points']['20261006']['J']['status']=='single_unit'
    assert b['unseen']['points']['mean']['J']['status']=='ok' and b['unknown']['windows']==6
    assert b['seen']['points']['mean']['J']['status']=='suppressed'
    assert c['unseen_minus_seen']['points']['mean']['J']['mm']==100.
    assert d['unseen_minus_seen']['points']['20261006']['J']['status']=='unavailable'
    assert len(res['joint'])==81 and all(set(g)=={'flags','support'} for g in res['joint'])
    assert sum(g['support']['days'] for g in res['joint'])==10
    t,w=res['exclusions'].values()
    assert t['retained']['support']['windows']==50 and t['undetermined']['windows']==10
    assert t['retained']['points']['mean']['J']['mm']==53.
    assert not w['retained']['display'] and w['retained']['support']['days']==4
    assert set(t['retained']['points']['mean'])==set(e.FOUR)
    assert set(c['unseen_minus_seen']['points']['mean'])==set(e.FIVE)
    reject(lambda:e.summarize(z,'0'*64,data))
    bad=copy.deepcopy(data)
    bad[20261007]['keys']=bad[20261007]['keys'][::-1]
    reject(lambda:e.summarize(z,e.digest(z),bad))
    reject(lambda:seal(rows+[rows[-1]],fl,st))
    reject(lambda:seal(rows,fl,{**st,'bad':st['0']}))
    reject(lambda:seal(rows,fl,{**st,'0':dict(tight=True,wide=False)}))
    reject(lambda:seal(rows,fl,{**st,'0':dict(tight=1,wide=True)}))
    reject(lambda:seal(rows,dict(list(fl.items())[1:]),st))
    data[20261006]['values']['H'][0]=math.nan
    reject(lambda:e.summarize(z,e.digest(z),data))
    data[20261006]['reasons']['H'][0]='nonfinite'
    data[20261006]['counts']['H']=dict(finite=59,missing=1)
    x=e.summarize(z,e.digest(z),data)
    assert x['all_eligible']['points']['mean']['H']['status']=='NA'
    assert x['all_eligible']['points']['mean']['J']['mm']==52
    assert x['exclusions']['tight']['retained']['points']['mean']['H']['mm']==53
    section=x['margins'][e.FLAGS[0]]
    assert section['seen']['support']['windows']==30
    assert section['seen']['points']['20261006']['H']['support']['windows']==29
    assert section['seen']['points']['mean']['H']['status']=='suppressed'
    assert section['seen']['points']['20261007']['H']['status']=='ok'
    assert section['seen']['points']['mean']['J']['status']=='ok'
    assert section['unseen']['points']['mean']['H']['status']=='ok'
    u=x['margins'][e.FLAGS[2]]['unseen_minus_seen']['points']
    assert u['mean']['H']['status']=='suppressed' and u['mean']['J']['mm']==100
    print('R:50 finite-side 29/30, single-unit per cell and independent quantities passed')
    print('PC 60 windows, 20 recordings, 10 days. Equal limits, single-unit, ternary, regrouping, unknown and dependency NA passed. Eight malformed inputs refused.')
def chain():
    U=D.parents[3]/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/audit22'
    for name,h in [('fixture.py','f22bbb1a794139d9d2fa1f0f0e16eec05abb5180691e5ea38c8cb9e2534b8625'),
                   ('check.py','52a331a93a434c41bd8ad67f7feb380587c8ee68791580c661fffe73714feecb')]:
        assert e.digest((U/name).read_bytes())==h
    sys.path.insert(0,str(U))
    b=runpy.run_path(str(U/'check.py'))
    rows=b['x'].metadata['rows']
    fl={(r['city'],r['day']):flags(False,True,None,False) for r in rows}
    h={r['key']:dict(tight=(i==0),wide=(i<2)) for i,r in enumerate(rows)}
    z=seal(rows,fl,h)
    good=e.summarize(z,e.digest(z),b['view'])
    fail=e.summarize(z,e.digest(z),b['err'])
    assert good['all_eligible']['support']['windows']==fail['all_eligible']['support']['windows']==101
    assert fail['all_eligible']['points']['mean']['J']['status']=='NA'
    assert good['all_eligible']['points']['mean']['J']['status']=='ok'
    assert good['exclusions']==fail['exclusions']
    print('PC audit22 3 x 101 synthetic post-pass projections. Original and missing. Common denominator and separate removals verified.')
test()
if sys.argv[1:]==['--chain']: chain()
