"""Audit only released aggregate results. No evaluation rows or execution code imported."""
from pathlib import Path
import json, hashlib, math
from statistics import mean

here=Path(__file__).resolve().parent
root=here.parent
h=root/'cl999_heldout_protected_build_prep/exec_glue/cl999h'
logs=root/'cl131_post_seed2_tools/phase_b/ssh_log'
manifest=(h/'SHA256SUMS_SUMMARIES_CL999H_02.txt').read_text(encoding='utf-8-sig')
lines=[]
def out(*items):
    lines.append(' '.join(f'{v:.12f}' if isinstance(v,float) else str(v) for v in items))
def get(file):
    name='registered/'+file
    raw=(h/'summaries'/name).read_bytes()
    dig=hashlib.sha256(raw).hexdigest()
    assert dig+' *'+name in manifest
    out(file,dig)
    return json.loads(raw)
def eq(a,b):
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-9),(a,b)
def count(p,n):
    x=p*n
    eq(x,round(x))
    return round(x)
def receipt(num):
    return (logs/(str(num)+'_10.4.42.241')/'stdout.txt').read_bytes()
T=get('contrasts_theta.json.indexed')['tables']
R=get('action_rates.json')
O=get('o3_pairs.json')['systems']
V=get('speed.json')['bands']
D=get('difficulty.json')
E=get('o16.json')
C=get('coverage.json')
Q=json.loads(receipt(10200))
delta=Q['delta_mm']
eq(delta,3.1852250056378315)
sup=Q['supplement']
g=sup['gain21_tables']
seeds=list(sorted(R))
assert seeds==['20261006','20261007','20261008']
assert C['candidate_keys']==4817 and C['L0_windows']==736
out('delta mm',delta,'windows',4817,'eligible',4081)
def bands(name,key):
    a=T[name][key]
    b=[a[d][k] for d in ['day','cluster'] for k in ['low','high']]
    assert a['day']['n_days']==243 and a['cluster']['usable']
    out(key,name,'estimate, nominal day and cluster limits',a['point'],*b)
    return b
def counts(s,rows,table):
    diffs=[]
    for rec in rows:
        n=rec['S_rate']['day_equal']['windows']
        assert n==rec['N6_rate']['day_equal']['windows']
        a,f=[count(rec[k+'_rate']['raw'],n) for k in ['S','N6']]
        diffs.append((a,f,n))
    A,F=[R[s][arm]['acted'] for arm in ('S','N6')]
    assert [sum(x) for x in zip(*diffs)]==[A,F,4817 if table=='speed' else 4081]
    lo=sum(abs(a-f) for a,f,n in diffs)
    hi=sum(min(a+f,2*n-a-f) for a,f,n in diffs)
    out(s,table,'xor lower, upper (upper uses cell population)',lo,hi)
    if table=='speed':
        out(s,'speed rows (S,N6,n)',diffs)
    return lo,hi
pool=[]
for idx,s in enumerate(seeds):
    p=lambda arm:T[arm][s]['point']
    A,F=R[s]['S']['acted'],R[s]['N6']['acted']
    assert E[s]['N']==4081 and E[s]['counts']['4_finite_nonzero']==4081 and E[s]['s_best_score_nonfinite']==0
    rates=lambda key:R[s][key]['day_equal_rate']
    x,y,z=map(rates,['S','N6','N6-1se'])
    for key in ('S','N6'):
        assert R[s][key]['windows']==4817
        eq(R[s][key]['raw_rate'],R[s][key]['acted']/4817)
        w=R[s]['W-'+key+'-recording']
        assert w['acted']==R[s][key]['acted']
        eq(w['day_equal_rate'],rates(key))
    w,a,b=g['W2_side_mm'][idx][3:]
    assert g['W2_side_mm'][idx][1]==g['gain_appendix_mm'][idx][1]==[int(s)]
    hs,hn,pp,qq,ca,cb,rr=g['gain_appendix_mm'][idx][3:]
    X,Y=p('S-C-med'),p('N6-C-med')
    eq(X-Y,w);eq(w,p('S-N6'));eq(a+b,w);eq(b,hn-hs);eq(a,pp-ca);eq(b,qq-cb);eq(rr,w-hn)
    out(s,'counts, eligible shares, all day-equal shares and gap in pp',A,F,A/4081,F/4081,x,y,100*(x-y))
    bb=bands('S-N6',s)
    assert max(bb[0],bb[2])<delta<min(bb[1],bb[3])
    out(s,'X Y W a b',X,Y,w,a,b)
    limits=[counts(s,[V[k][s] for k in ('v0<0.5','0.5<=v0<5','v0>=5')],'speed')]
    for k in ['P_diff','actual_J']:
        grid=D[k][s]
        assert not grid['suppressed']['cells'] and len(grid['cells'])==15
        limits.append(counts(s,grid['cells'].values(),k))
    low=max(l for l,r in limits)
    high=min(r for l,r in limits)
    assert 0<=low<=high and (low+A-F)%2==0
    out(s,'xor outer lower upper, min S-only, min N-only, min discordant shares all & eligible',
        low,high,(low+A-F)//2,(low+F-A)//2,low/4817,low/4081)
    # X and Y are gains relative to the same calibration. Off the respective gate each is zero.
    on,off,t=[sup['contribution_mm'][s][k] for k in ('D_A','off_signed','T_off')]
    eq(on+off,w);assert t>=abs(off)
    u,v=(t-off)/2,(t+off)/2
    a_on,b_on=a+u,b-v
    eq(a_on+b_on,on);eq((Y+hn-u)-(hn-v),Y+off);eq(X-(Y+off),on)
    out(s,'N-only (a,b,W), S-active (a,b,W) = (upper a11,lower b11,W_on)',-u,v,off,a_on,b_on,on)
    if s.endswith('07'):
        assert a_on<0<b_on and b_on>b/2
        out(s,'b11 / b lower, W_off / W, W_on / W',b_on/b,off/w,on/w)
    # Independent thinning of the arm whose weighted exposure is higher. This is an identity in expectation.
    f=min(x,y)
    yld=X/x-Y/y
    at=f*((X+hs)/x-(Y+hn)/y)
    bt=f*(hn/y-hs/x)
    eq(at+bt,f*yld)
    fr=(x-y)*(X/x+Y/y)/2
    ef=(x+y)*yld/2
    eq(fr+ef,w)
    out(s,'per active S,N; symmetric rate, yield; uniform thinning a,b,W',X/x,Y/y,fr,ef,at,bt,at+bt)
    # Keep original quotas by recording. A-S also preserves the S mask.
    ws=X-p('S-W-S-recording')
    wn=Y-p('N6-W-N6-recording')
    rand=X-p('S-A-S')
    out(s,'S-N, W_S-N, S-W_N, W_S-W_N, A_S-N; S-W_S, S-A_S',w,ws-Y,X-wn,ws-wn,rand-Y,p('S-W-S-recording'),p('S-A-S'))
    Y1=O[s]['N6-1se - C-med']['value']
    eq(Y1-Y,O[s]['N6-1se - N6']['value'])
    assert z<y
    out(s,'1se N rate, gap pp, W vs 1se, dropped net, per dropped',z,100*(x-z),X-Y1,Y-Y1,(Y-Y1)/(y-z))
    pool.append([fr,ef,at+bt,ws-Y,X-wn,ws-wn,rand-Y,X-Y1])
    if s.endswith('07'):
        # Preserve both N6 actions. Independently accept with probability h on the 1se set
        # and l on the marginal (N6 minus 1se) set, zero outside. No within-set re-ranking.
        assert 0<z<x<y and Y1>0>Y-Y1
        for tag,r,n,small in [('weighted',x,y,z),('count',A,F,R[s]['N6-1se']['acted'])]:
            # target, pool, high band passed explicitly for the two measures
            def case(h):
                l=(r-small*h)/(n-small)
                eq(small*h+(n-small)*l,r)
                assert 0<=l<=h+1e-10<=1+1e-10
                gain=h*Y1+l*(Y-Y1)
                return l,gain
            t0,lowN=case(r/n);t1,highN=case(1.)
            eq(t0,r/n)
            assert Y1-small/(n-small)*(Y-Y1)>0
            # Also verify both endpoints by mixtures of abstention, N6-1se and N6.
            eq(lowN,t0*Y);eq(highN,(1-t1)*Y1+t1*Y)
            assert ws-highN<ws-lowN<delta<X-highN<X-lowN
            out('07',tag,'target,pool,strict; l at h=min,max; N band',r,n,small,t0,t1,lowN,highN)
            out('07',tag,'S diff limits, W_S diff limits, minimum margins above and below',
                X-highN,X-lowN,ws-highN,ws-lowN,X-highN-delta,delta-ws+lowN)
            if tag=='weighted':
                needed=X-Y1-delta
                out('07 within-band target: selected mass, needed total and conditional, rest mass and conditional at target',
                    x-z,needed,needed/(x-z),y-x,(Y-Y1-needed)/(y-x))
                eq(Y1+needed,X-delta)
                eq(needed-(x-z)*(Y-Y1)/(y-z),X-highN-delta)
        eq((X-highN)-(ws-highN),p('S-W-S-recording'))
out('mean symmetric rate, yield, thin, W_S-N, S-W_N, W_S-W_N, A_S-N, S-N1se',*map(mean,zip(*pool)))
for key in ['S-N6','S-W-S-recording','N6-W-N6-recording','S-A-S']:
    for s in seeds+['average']:
        if s in ['20261007','average']:bands(key,s)
    eq(mean(T[key][s]['point'] for s in seeds),T[key]['average']['point'])
# Cross-check on 07 and contrast to 08 with only the N threshold changed.
out('07-08 gap difference pp under 1se',100*((R[seeds[1]]['S']['day_equal_rate']-R[seeds[1]]['N6-1se']['day_equal_rate'])-(R[seeds[2]]['S']['day_equal_rate']-R[seeds[2]]['N6-1se']['day_equal_rate'])))
out('No new response access. Counterfactual ranges are extrema of expected point summaries, not statistical intervals.')
raw=('\n'.join(lines)+'\n').encode()
dst=here/'CHECKS.txt'
if dst.exists():
    if dst.read_bytes()!=raw:
        # Only refresh this derived check log before the report is published.
        assert not (here/'REPORT.md').exists()
        dst.write_bytes(raw)
else:
    dst.write_bytes(raw)
print('All checks passed.')
