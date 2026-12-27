"""PC invented data only. No site imports or protected files."""
from pathlib import Path
import hashlib
import importlib.util
import json
import math
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
V2 = HERE.parent / 'transfer7b_pc'
MT = HERE.parents[2]/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt'
def check(path,pin):
    assert hashlib.sha256(path.read_bytes()).hexdigest()==pin
check(V2/'transfer7b_r3.py','3df4dbe17292d1779ce6f600757499533a2e831b96e01ac4fb6299289c15327e')
check(V2/'join_r2.py','925656842969a3f44a48854f88be8b81adb833bb3b0436d412179746fc5c2ed5')
check(HERE/'transfer_tap.py','dd7a59ce76cdf00ce89b42a033f90cdddd02808be5125a2cca496ec8bbd2cd33')
check(MT/'secondary22/secondary_r2.py','674851b4ae8682205210cdbd7fb201e494c5f8b2be7a6815d8ef54322c656871')
check(MT/'cosine22/bands.py','8c87627fe90f8eea1f263895095d5db071ededd6f4b44f603e64840f280a086b')
check(MT/'audit22/fullpass.py','35461ddadad1ff9584cd2fac3a78b431abc15e6341e8965402d8a0577ea80b9b')
sys.path[:0] = [str(HERE),str(V2),str(MT.parent)]
from wf_k31_day_mt.secondary22 import secondary_r2 as sec
from wf_k31_day_mt.cosine22 import bands
import cosine4 as c
import join_r2
import transfer7b_r3
import transfer_tap
spec = importlib.util.spec_from_file_location('wf_k31_day_mt.r2.fullpass',MT/'audit22/fullpass.py')
calc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(calc)
S = c.SEEDS
a,b,d = S
def blank():
    return {s:[] for s in S}

def create():
    rows,W,M,N = [],blank(),blank(),blank()
    rng = np.random.default_rng(917)
    for j in range(35):
        for u in range(1+j%4):
            i=len(rows)
            rec='record'+str(j)
            key=dict(recording_id=rec, anchor_us=i, center_id='ego')
            L=0 if i%11==0 else 1+i%2
            row=dict(key=json.dumps([rec,i,'ego']),recording=rec,day='day'+str(j),
                     city=sec.day.CITIES[j%5],vehicle='v'+str(j%7),date='date'+str(j//7),excess=L)
            rows.append(row)
            ids=['b','ç'][:L]
            slots=['ego']+['i'+str(k) for k in range(31)]
            actions=[dict(kind=k,slot=o,candidate=v,object_id=slots[o] if o>=0 else None,
                          candidate_id=ids[v] if v>=0 else None)
                     for k,o,v in [('S0',-1,-1)]+[('D',o,-1) for o in range(1,32)]
                     +[('R',o,v) for o in range(1,32) for v in range(L)]]
            wid=hashlib.sha256(json.dumps(key,sort_keys=True,separators=(',',':')).encode()).hexdigest()
            w=dict(window_id=wid,key=key,vehicle_day=row['day'],slot_ids=slots,candidate_ids=ids,actions=actions)
            for s in S:
                W[s].append(w)
                n=len(actions)
                t=np.zeros((n,6,30,2))
                p=np.zeros((n,6))
                p[:,4]=1
                y=np.zeros((30,2))
                t[:,4,:,0]=3.
                if s==a:
                    t[0,4,:,0]=2.
                    t[32:34,4,:,0]=1.  # positive tie, lower slot then b
                elif s==b:
                    t[0,4,:,0]=0. if i%7==1 else (-1. if i%3==1 else 1.)
                    t[32:33,4,:,0]=2.  # negative on a's winner, including H=0
                    if i%3==0 and i%7!=1:
                        t[33:34,4,:,0]=.25
                else:
                    t[0,4]=rng.normal(size=(30,2))*.9
                    t[32:33,4,:,0]=.1+j/100
                pred=t,p,p.argmax(axis=1)
                m=calc.all_metrics(pred,y,n)
                M[s].append(m)
                N[s].append(c.capture(row,w,pred,y))
    return rows,W,M,N

def independent(rows,W,M,N):
    refs={}
    for s,t in transfer_tap.CROSS:
        eligible=[]
        undef=set()
        raw={}
        for i,row in enumerate(rows):
            L=row['excess']
            if not L:
                raw[i]=(0.,0.)
                continue
            gains={k:M[k][i][0,0]-M[k][i][32:,0] for k in (s,t)}
            win=sorted(((-float(g),x['slot'],x['candidate_id'].encode(),j)
                         for j,(g,x) in enumerate(zip(gains[s],W[s][i]['actions'][32:])) if g>0))
            raw[i]=(float(gains[t][win[0][3]]) if win else 0., max(0.,max(gains[t])))
            x,y=[N[k][i][2].reshape(-1).tolist() for k in (s,t)]
            den=math.sqrt(sum(z*z for z in x))*math.sqrt(sum(z*z for z in y))
            if den==0:
                undef.add(i)
            else:
                eligible.append((sum(v*w for v,w in zip(x,y))/den,W[s][i]['window_id'].encode(),i))
        ranked=sorted(eligible)
        for mode in c.METHODS:
            bins={g:set() for g in c.GROUPS}
            bins['undefined']=undef
            bins['not_replaceable']={i for i,r in enumerate(rows) if not r['excess']}
            if mode=='equal_count':
                for j,ix in enumerate(np.array_split([e[2] for e in ranked],3)):
                    bins[c.GROUPS[j]].update(ix)
            else:
                for z,_,i in ranked:
                    bins[c.GROUPS[int(z>=.755)+int(z>=.987)]].add(i)
            refs[mode,s,t]=(bins,raw)
    return refs

def avg(rows,values,ix):
    def m(v):
        return math.fsum(v)/len(v) if v else None
    groups={}
    for i in ix:
        r=rows[i]
        groups.setdefault(r['day'],{}).setdefault(r['recording'],[]).append(values[i])
    return m([m([m(x) for x in v.values()]) for v in groups.values()])

def reject(fn):
    try:
        fn()
    except ValueError:
        return
    raise AssertionError('unexpected success')

def run():
    rows,W,M,N = create()
    n=len(rows)
    valid=np.ones(n,bool)
    cov=dict(totals=dict(qualified=n,replaceable=sum(r['excess']>0 for r in rows),
                         requested=243,active_days=35,no_eval_days=208))
    scale=dict(seed=b,reading='main',S0_top1_day_equal_mm=1000.)
    def orig(tr,m):
        return join_r2.prepare(tr,sec,rows,W,m,scale,cov)
    tapped,old=orig(transfer_tap,M),orig(transfer7b_r3,M)
    v2=sec.allocate(tapped.series)
    old_out=old.finish(v2)
    batch=c.prepare(rows,valid,W,N,tapped.v2_rows,bands)
    extra=bands.bind(v2,batch.series)
    assert len(extra)>len(v2) and all(extra[k] is val for k,val in v2.items())
    original=tapped.finish(v2)
    assert original==old_out
    assert original['positive_tie_windows'][str(a)]>0
    print('PASS synthetic same-window fullpass, 3 seeds,',n,'windows, 35 days. All v2 aggregates and both bands unchanged.',len(extra),'index signatures incl',len(v2),'original.')
    out=batch.finish(extra,original)
    reject(lambda:batch.finish(extra,original))
    json.dumps(out,allow_nan=False)
    refs=independent(rows,W,M,N)
    def close(x,y):
        assert (x is y is None) or (x is not None and y is not None and abs(x-y)<1e-9),(x,y)
    allidx=range(n)
    ct=0
    for mode in c.METHODS:
        result=out['methods'][mode]
        assert len(result['directions'])==6
        for t in S:
            z=result['T'][str(t)]
            assert z['restored']
            close(z['point'],original['T'][str(t)]['point'])
        for s,t in transfer_tap.CROSS:
            bins,raw=refs[mode,s,t]
            g,h=zip(*[raw[i] for i in allidx])
            direction=result['directions'][c.name(s,t)]
            assert direction['restored']
            close(direction['G_mm'],avg(rows,g,allidx))
            close(direction['H_mm'],avg(rows,h,allidx))
            opp=avg(rows,h,allidx)
            close(direction['ratio'],avg(rows,g,allidx)/opp)
            for group,ix in bins.items():
                cell=direction['groups'][group]
                mirror=result['directions'][c.name(t,s)]['groups'][group]
                assert cell['support']==mirror['support'] and cell['cosine_range']==mirror['cosine_range']
                assert cell['support']['windows']==len(ix)
                assert cell['support']['days']==len({rows[i]['day'] for i in ix})
                assert cell['support']['recordings']==len({rows[i]['recording'] for i in ix})
                close(cell['m'],avg(rows,[int(i in ix) for i in allidx],allidx))
                eg,eh=avg(rows,g,ix),avg(rows,h,ix)
                bg,hg=[avg(rows,[v[i] if i in ix else 0 for i in allidx],allidx) for v in (g,h)]
                close(cell['missed_mm'],hg-bg)
                for part,expected in [('conditional',dict(G=eg,H=eh,ratio=eg/eh if eh else None)),
                                      ('full',dict(b=bg,h=hg,q=hg/opp,r=bg/hg if hg else None))]:
                    for k,pt in expected.items():
                        eff=cell[part][k]
                        close(eff['point'],pt)
                        assert eff['support']['D']['windows']==(n if part=='full' else len(ix))
                        assert 'usable' in eff['day'] and 'usable' in eff['cluster']
                        if pt is not None:
                            assert eff['day'].get('index_sha256') and 'error_info' not in eff['cluster']
                        ct+=1
    assert ct==420
    print('PASS 2 partitions x 6 directions x 5 groups x 7 effects. Independent signed amounts, eligible-only conditional supports, full weights, reverse bins, T x 6.')
    case=out['methods']['fixed']['directions'][c.name(a,b)]['groups']
    assert case['undefined']['full']['b']['point']<0 and case['undefined']['full']['h']['point']==0
    assert case['undefined']['full']['r']['reason']=='zero denominator'
    assert case['middle']['conditional']['G']['reason']=='no support'
    assert case['not_replaceable']['full']['b']['point']==0.
    assert c.fixed(.755)==1 and c.fixed(.987)==2
    fake=c.partition(np.ones(5,bool),np.ones(5,bool),['e','b','c','a','d'],dict.fromkeys(range(5),.6))
    assert fake['equal_count'].tolist()==[2,0,1,0,1]
    print('PASS physical positive tie, exact boundaries, equal-cosine UTF8 order, empty bin, zero norm and negative b when h=0, structural zero, no second finish.')
    q={s:list(N[s]) for s in S}
    q[a][1]=q[a][2]
    reject(lambda:c.prepare(rows,valid,W,q,tapped.v2_rows,bands))
    q[a][1]=N[a][1][:2]+(np.zeros((30,2)),N[a][1][3])
    reject(lambda:c.prepare(rows,valid,W,q,tapped.v2_rows,bands))
    reject(lambda:c.prepare(rows,~valid,W,N,tapped.v2_rows,bands))
    q[a][1]=None
    sub=c.prepare(rows,valid,W,q,tapped.v2_rows,bands)
    assert all('reason' in sub.out['methods'][m]['directions'][c.name(a,b)] and
               'restored' in sub.out['methods'][m]['directions'][c.name(b,d)] for m in c.METHODS)
    q[a][1]=N[a][1][:2]+(np.full((30,2),np.nan),N[a][1][3])
    sub=c.prepare(rows,valid,W,q,tapped.v2_rows,bands)
    assert sub.out['methods']['fixed']['directions'][c.name(a,b)]['reason'].startswith('nonfinite')
    print('PASS reject misaligned key, wrong S0, wrong mask. Missing/nonfinite native errors affect only their pairs.')
    print('SYNTHETIC ONLY. No real inputs, transport, private outputs or site action.')
if __name__=='__main__':
    run()
