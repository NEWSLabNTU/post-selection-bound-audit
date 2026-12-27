"""Deterministic arithmetic on released scalar aggregates. No raw evaluation data.
Run from T5: python -I -B -X utf8 cl_mainline_overlap_20261221/audit.py
This script writes only stdout. The two constructed distributions are algebraic examples.
"""
from pathlib import Path
import sys, json, math, hashlib, datetime, re, statistics, itertools
from collections import defaultdict
here=Path(__file__).resolve().parent
root=here.parent
# Pinned authorized summaries, relevant contract files and administrative receipts.
pins={11: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/action_rates.json', '6b3c9b3b162f79cc67ffdfb4749ba13f7399b180eb3209ba9b3e5574831e2001'), 12: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/contrasts_theta.json.indexed', 'bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce'), 13: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/o3_pairs.json', '2080690cd399a58dd6f632c1eb978e126a3c45d7b1e8c62e42ccf22640a3b7bf'), 14: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/coverage.json', '567f97c7d5684a67641f10dd1e33fef2710260a2bd44f4cd1f9debf60c651b3e'), 15: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/o16.json', 'a7bffafeccdc87513ac49803df41f4b9c2d5193cebc66818c701df7e28a0a105'), 16: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/speed.json', '2b7af28e662b820e9ad306f79267e8b61072d8b9c60a36084a65a86c5aaba10f'), 17: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/SHA256SUMS_SUMMARIES_CL999H_02.txt', 'db138cb27b06739d725ff1b6add6b7fe280c13b5351bba9483ee80d75f6d27f5'), 18: ('cl131_post_seed2_tools/phase_b/ssh_log/10200_10.4.42.241/stdout.txt', 'd1c7204221701ca54e766b1e4648907a2783a023b7ba6103a7bb3f78da09bfdf'), 19: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/matching_rates.json', 'f5a5e0d69176493afefb77605ca382aa04be7bdada43d9800a302fbaff4f1b90'), 43: ('cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json', '1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6'), 44: ('cl1323_keyan10/AUTOBOT_WOMD.tsv', '4e160f8749c6b2256e95cef9e564c40af141e7ce924a844f55e01669d3372701'), 45: ('cl1329_keyan11/arm_toff/TOFF_READ_02.txt', 'f56c9f8e1f70df34fae34f3483e76f9d9c91302c95933c9142d16efe20ad13c6'), 46: ('cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt', '75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964'), 54: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/o3_selection.json', 'e9c0ca119201cbd7aa9bd030b3107022b44fac36f86231b8d8edb2dd9062fb72'), 77: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/difficulty.json', 'be286a704b1f18e1a7337bb55afcfea8e9fc3345d62febe6d05ba3bf830de6cc'), 81: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/displacement_v11.json.indexed', '9c3b8fe6f9b05889f26756cec5da179f26fb4057c4069c98bb1ea203f355d57d'), 83: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/o11_totals.json', '966fce49e5e4f708e49a5c6441ff85062c1d24d4253a3973084b5117cca77e91'), 85: ('cl131_post_seed2_tools/phase_b/ssh_log/10357_10.4.42.241/stdout.txt', 'f39813f6d4d77e83f1624bbebb48ce72eced95b90dcc773b6be37de32daf29c0'), 86: ('cl131_post_seed2_tools/phase_b/ssh_log/10360_10.4.42.241/stdout.txt', '28fdb2cf6e8c52578ebbc67ff125fd298b2a7a8f82d9d0de7cba3c760de58641'), 87: ('cl131_post_seed2_tools/phase_b/ssh_log/10364_10.4.42.241/stdout.txt', '7d61b847f07a700d40556c632a0bd488138a1035d1bf15782fce5fa0c9c6fff8'), 88: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/b2_auc.json', '8f8ada3082bfcee84ee01e5a028c46774ea666da16580b63a9143fa9e9b8d335')}
def read(i):
    name,h=pins[i]
    b=(root/name).read_bytes()
    assert hashlib.sha256(b).hexdigest()==h,name
    return b.decode("utf-8-sig")
def data(i):
    return json.loads(read(i))
def same(x,y,tol=2e-10):
    assert math.isclose(x,y,abs_tol=tol,rel_tol=0),(x,y,tol)
def emit(*xs):
    print(' '.join(('%.10f'%x if isinstance(x,float) else str(x)) for x in xs))
def avg(xs):return math.fsum(xs)/len(xs)
def positive(x):return max(0.,x)
def loss(x):return max(0.,-x)
def cols(rows):return list(map(avg,zip(*rows)))
for i in sorted(pins):read(i)
for i in [11,12,13,14,15,16,19,54,77,81,83,88]:
    assert pins[i][1]+' *registered/'+Path(pins[i][0]).name in read(17)
print("Python",sys.version.split()[0],"stdlib only; no RNG. All gains and loss magnitudes in mm.")
rates,tab,strict,cov,pools,speed,order,geometry,native=[data(i) for i in [11,12,13,14,15,16,77,81,83]]
q6=data(18);delta=q6['delta_mm']
w=q6['supplement'];signed=w['gain21_tables'];on=w['contribution_mm']
keys=['20261006','20261007','20261008'];seeds=keys+['average']
def point(k,name):return tab['tables'][name][k]['point']
def get(k,name):return rates[k][name]['day_equal_rate']
assert [cov[z] for z in ('eligible','effective_days','recordings','replaceable','L0_windows')]==[4817,243,243,4081,736]
assert speed['unavailable_speed_windows']==0
K=243*20;budget=K-4817
assert budget==43
assert data(54)['average_row']['pairs_in_seed_order']==[[8,7],[10,7],[10,9]]
print("Raw counts. Each row is n, count S, count N6, common min and max, min only S, min only N6.")
def row(d):
    n=d['counts']['windows']
    assert n>=30 and d['counts']['days']>=5
    rr=[d[arm+'_rate']['raw']*n for arm in ('S','N6')]
    a,b=map(round,rr)
    same(a,rr[0]);same(b,rr[1])
    return (n,a,b,max(a+b-n,0),min(a,b),max(a-b,0),max(b-a,0))
def sum_counts(group):
    return tuple(map(sum,zip(*[row(d) for d in group])))
intervals={}
for k in keys:
    assert pools[k]['counts']['4_finite_nonzero']==4081 and pools[k]['s_best_score_nonfinite']==0
    groups={}
    for label in ('actual_J','P_diff'):
        d=order[label][k]
        assert d['unavailable']==0 and len(d['cells'])==15
        groups[label]=sum_counts(d['cells'].values())
    for name,vals in speed['bands'].items():
        emit(k,name,*row(vals[k]))
    groups['speed']=sum_counts([vals[k] for vals in speed['bands'].values()])
    a,b=[rates[k][q]['acted'] for q in ('S','N6')]
    for name,vals in groups.items():
        n,sa,nb,lo,hi,amin,bmin=vals
        assert (n,sa,nb)==(4817 if name=='speed' else 4081,a,b)
        assert a-hi==amin and b-hi==bmin
        emit(k,name,*vals)
    # Intersection of separate OUTER intervals, no coupling of cells or latent reconstruction.
    lo=max(g[3] for g in groups.values())
    hi=min(g[4] for g in groups.values())
    assert 0<lo<=hi<min(a,b)
    ea=get(k,'S')*K-a;ef=get(k,'N6')*K-b
    assert min(ea,ef)>=0 and max(ea,ef)<=budget
    # w_i = 20/n_day in units of 1/4860. Apply ordinary intersection bounds to nonnegative surplus w_i-1.
    low=(lo+max(0,ea+ef-budget))/K
    high=(hi+min(ea,ef))/K
    A=get(k,'S');F=get(k,'N6')
    assert 0<low<=high<min(A,F) and low>=A+F-1-1e-12
    intervals[k]=(low,high)
    emit(k,"common counts; S-only; N-only; common / S by raw count; by day mass; intersection mass",lo,hi,a-hi,a-lo,b-hi,b-lo,lo/a,hi/a,low/A,high/A,low,high)
    emit(k,"extra units S F; S-only raw fraction; S-only day fraction",ea,ef,1-hi/a,1-lo/a,1-high/A,1-low/A)
print("Full denominator: W1 W4 W2 T DA O T_off u v aA bA; original - strict, S - strict, S - best gate, S - off oracle, strict bound, S - all oracle")
values=[]
strictvals=[]
for i,k in enumerate(seeds):
    core=signed['W2_side_mm'][i];extra=signed['gain_appendix_mm'][i]
    assert core[:3]==extra[:3]==['Q6',list(map(int,keys)) if i==3 else [int(k)],'mm']
    W2,a,b=core[3:];hs,hn,p,q,ca,cb,oracle=extra[3:]
    W1,W4,T=[point(k,nm) for nm in ('S-C-med','N6-C-med','S-A-S')]
    same(W2,point(k,'S-N6'));same(W1-W4,W2);same(a+b,W2)
    same(hn-hs,b);same(p-ca,a);same(q-cb,b);same(oracle,W2-hn)
    da,off,toff=[on[k][x] for x in ('D_A','off_signed','T_off')]
    same(da+off,W2);u=(toff-off)/2;v=(toff+off)/2
    aA,bA=a+u,b-v;same(aA+bA,da)
    if i<3:
        ns=native['systems'][k]
        same(ns['N6 - S0']['value']-ns['C-med - S0']['value'],W4)
        same(ns['S - S0']['value']-ns['N6 - S0']['value'],W2)
        same(geometry['systems'][k]['C_x'],da)
        H=strict['systems'][k]['N6-1se - C-med']['value']
        same(H-W4,strict['systems'][k]['N6-1se - N6']['value'])
        strictvals.append((H,W1-H,W1-max(H,W4),min(W1-u,W2-v,W1-H-toff)))
    else:
        H=strict['average']['N6-1se - C-med']
        same(H,cols(strictvals)[0])
    same(da-u,W2-v);same(da-u,(W2+da-toff)/2)
    best,bnd=strictvals[i][2:] if i<3 else cols(strictvals)[2:]
    emit(k,W1,W4,W2,T,da,off,toff,u,v,aA,bA,W4-H,W1-H,best,W2-v,bnd,oracle)
    values.append((W1,W4,W2,T,da,off,toff,u,v,aA,bA,hs,hn,p,q,ca,cb))
for actual,computed in zip(values[3],cols(values[:3])):same(actual,computed)
for j in range(4):
    g=tab['tables']['S-A-S'][seeds[j]]
    assert g['day']['low']>0 and g['cluster']['low']>0
emit("off share of W2 pooled",values[3][5]/values[3][2])
print("Common amount lower bounds. C+, C-, positive gain share, loss share, absolute X share, d+ min, d- min, respective shares and absolute d share within A. Net X_only then net I outer intervals.")
def amounts(name,x,hs,hn,p,q,ca,cb,da=None,u=None,v=None):
    good=x+hs-p;bad=hs-cb
    same(bad,hn-q)
    assert min(good,bad)>0
    out=[good,bad,good/(x+hs),bad/hs,(good+bad)/(x+2*hs)]
    if da is not None:
        jp=q-v;jn=ca-u
        assert min(jp,jn)>=-2e-6
        same(p+jp-jn-cb,da,2e-6)
        out+=[jp,jn,jp/(p+jp),jn/(jn+cb),(jp+jn)/(jp+jn+p+cb),-cb,p,da-p,da+cb]
    emit(name,*out)
    return good,bad
for k,V in zip(seeds,values):
    x,y,d,T,da,off,toff,u,v,aA,bA,hs,hn,p,q,ca,cb=V
    good,bad=amounts(k,x,hs,hn,p,q,ca,cb,da,u,v)
    same(good,y+hn-ca)
    same(x+2*hs+y+2*hn-2*(good+bad),p+q+ca+cb)
ab=data(43)['endpoints'];row44=read(44).splitlines()[-1].split('\t')
row45=read(45).splitlines()[7].split('\t')
assert row44[2]==row45[0]=='mean'
amounts("AutoBot_WOMD_mean",ab['W1']['point'],*map(float,row44[6:12]),float(row45[2]),float(row45[5]),float(row45[6]))
wf=json.loads(read(46).splitlines()[2].split(' ',3)[3])
xf,=[r[5] for r in wf['core'] if len(r[3])==3 and r[4]=='W1']
amt=wf['gain_appendix_mm'][-1]
assert len(amt[1])==3
amounts("Wayformer_WOMD_mean",xf,*amt[3:9])
print("Amount needed on S-only: W2/2 (larger than rest), DA/2 (larger than common), mean thresholds across allowed masses, common mu_X if only <= W2/2.")
for k,V in zip(keys,values):
    x,y,d,T,da,off,toff,u,v,aA,bA,hs,hn,p,q,ca,cb=V
    A=get(k,'S');lo,hi=intervals[k]
    emit(k,d/2,da/2,d/(2*(A-lo)),d/(2*(A-hi)),(x-d/2)/hi,(da-d/2)/hi)
    # Moment-comparison lower and upper bounds for the part where N6 loses / gains more than t vs C.
    for m in (A,hi):
        emit(k,"mass upper",m,"net loss group lower; gain group upper at t=Delta; rest upper; t when equal W2, W2/2, zero, gain-zero",
             bA-delta*m,aA+delta*m,d-bA+delta*m,(bA-d)/m,(bA-d*.5)/m,bA/m,-aA/m)
    if k==keys[1]:
        for t0 in (0.,3.,delta,5.,9.,10.,15.):
            emit("07 t, B_loss LB, B_gain UB, remainder UB",t0,bA-t0*hi,aA+t0*hi,d-bA+t0*hi)
        assert bA-delta*A>d>0>aA+delta*A
# Check the analytic inequalities on all sign/crossing branches on a deterministic grid.
for A,F,r,s,t0 in itertools.product([0,1],[0,1],[-50.,-4.,-2.,0.,1.,5.,25.],[-81.,-5.,-2.,0.,1.,3.,67.],[0.,1.,delta,4.,5.,7.,81.]):
    x=A*r;y=F*s;d=x-y
    I=A*F
    l=I*(positive(loss(y)-t0)-positive(loss(x)-t0))
    g=I*(positive(positive(x)-t0)-positive(positive(y)-t0))
    assert A*(loss(y)-loss(x))-t0*I<=l+1e-10 and l<=I*(y < -t0)*d+1e-10
    assert I*(y > t0)*d<=g+1e-10 and g<=A*(positive(x)-positive(y))+t0*I+1e-10
print("Piecewise inequalities: all grid checks passed. The report contains direct inequalities.")
# Two constructive witnesses within a moment model. They preserve the measured single-arm
# marginal amounts, rates and all coupled sign totals (not the full day designs or partitions).
# Mass is artificial. A row holds total contributions (weight * gain), not raw per-unit gains.
def build(k,V,shift,y0):
    x,y,d,T,da,off,toff,u,v,aA,bA,hs,hn,p,q,ca,cb=V
    A,F=get(k,'S'),get(k,'N6')
    M=avg(intervals[k])
    g=(x+hs-p-y0)/2
    h=(hs-cb)/2
    assert min(g,h,p-(7-y0),cb-.5,ca-u,q-v)>0
    z=.04
    rr=(M-z)/4
    rows=[(1,1,z,6.5-shift,y0),(1,0,z,.5+shift,0.),
          (1,1,rr,g+p-(7-y0),g),(1,1,rr,g,g+ca-u),
          (1,1,rr,-h,-h-q+v),(1,1,rr,-h-cb+.5,-h),
          (1,0,A-M-z,-.5,0.),(0,1,(F-M)/2,0.,u),(0,1,(F-M)/2,0.,-v),
          (0,0,1-A-F+M,0.,0.)]
    assert all(w>0 and (a or not r) and (f or not s) for a,f,w,r,s in rows)
    E=lambda fn:math.fsum(w*fn(a,f,r/w,s/w) for a,f,w,r,s in rows)
    stats=[E(lambda a,f,r,s:1),E(lambda a,f,r,s:a),E(lambda a,f,r,s:f),E(lambda a,f,r,s:a*f),
           E(lambda a,f,r,s:r),E(lambda a,f,r,s:s),E(lambda a,f,r,s:r-s),E(lambda a,f,r,s:a*(r-s)),
           E(lambda a,f,r,s:(1-a)*abs(r-s)),E(lambda a,f,r,s:(1-a)*(r-s)),
           E(lambda a,f,r,s:loss(r)),E(lambda a,f,r,s:loss(s)),
           E(lambda a,f,r,s:positive(positive(r)-positive(s))),E(lambda a,f,r,s:positive(loss(s)-loss(r))),
           E(lambda a,f,r,s:positive(positive(s)-positive(r))),E(lambda a,f,r,s:positive(loss(r)-loss(s))),
           E(lambda a,f,r,s:min(r,r-s)),E(lambda a,f,r,s:a*(1-f)*r),E(lambda a,f,r,s:a*f*(r-s))]
    for actual,target in zip(stats,[1,A,F,M,x,y,d,da,toff,off,hs,hn,p,q,ca,cb,d-hn,shift,da-shift]):
        same(actual,target)
    def dist(j):
        return sorted((round(w,12),round((r,s,r-s)[j]/w,9)) for _,_,w,r,s in rows)
    return stats,dist(0),dist(1),dist(2)
for k,V in zip(keys,values):
    for y0 in [0.,.25]:
        left=build(k,V,0.,y0);right=build(k,V,6.,y0)
        for i in [1,2]+([3] if y0==0 else []):assert left[i]==right[i]
        emit("Witness: fit, shared Y amount, M, only & joint (case 1 / case 2)",k,y0,left[0][3],*left[0][-2:],*right[0][-2:])
print("Witnesses reproduce all specified signed and absolute moment identities and equal single-arm marginals between worlds.")
tz=datetime.timezone(datetime.timedelta(hours=8))
dtime=lambda ns:datetime.datetime.fromtimestamp(ns/1e9,tz).isoformat()
first=json.loads(read(86).splitlines()[0]);second=json.loads(read(87).splitlines()[0]);assert first['attempt']==second['attempt']
emit('NDPNet',first['attempt'],dtime(first['launch_ns']),dtime(second['at_ns']),second['state'])
dense=read(85);assert 'GROUP_MARKERS 95' in dense and 'R (running)' in dense
stamp=datetime.datetime.strptime(dense.split()[0],"%Y-%m-%dT%H:%M:%S%z")
emit("DenseTNT group markers 95/107; timestamp and projected at assumed 1230 seconds each",stamp,stamp+datetime.timedelta(seconds=12*1230))
emit("Final identities and input checks passed.")

# Absolute effects vs. trajectory movement. Same weights, same calibration, measured single-swap outputs.
# No common-activation indicators are consumed. V_prime uses distance from C, not distance to N6.
emit("Common group: fit, N6 positive/negative/absolute, S positive/negative/absolute upper; S/N6 min-max ratios by component")
for k,V in zip(keys,values):
    x,y,d,T,da,off,toff,u,v,aA,bA,hs,hn,p,q,ca,cb=V
    pos=y+hn-u;neg=hn-v;net=pos-neg;tot=pos+neg
    same(net,x-da);same(tot,y+2*hn-toff)
    same(bA,neg-hs);same(aA,x+hs-pos)
    lowerpos=x+hs-p;lowerneg=hs-cb
    emit(k,pos,neg,tot,x+hs,hs,x+2*hs,lowerpos/pos,(x+hs)/pos,lowerneg/neg,hs/neg,(lowerpos+lowerneg)/tot,(x+2*hs)/tot)
    tg=geometry['systems'][k]
    assert tg['geometry_check']['passed'] and tg['violations']['first']==tg['violations']['second']==0
    tm=tg['groups']
    def movement(g):return g['acted_U']/g['acted_per_mm']
    ms=movement(tm['V_prime'])
    same(ms,movement(tm['V']))
    same(tm['V_prime']['acted_U'],x)
    same(tm['V']['acted_U'],da)
    slack=ms-tot
    margin=da-slack
    same(margin,x+2*neg-ms)
    robust=margin-1.e-6
    emit(k,"S overall displacement, N6 overall lower, S disp minus common N6 lower, joint net plus movement saving lower, minus numerical allowance, implied saving when S-only > W2/2",ms,y+2*hn,slack,margin,robust,d/2-slack-1e-6)
    if k=='20261007':
        assert min(pos-(x+hs),neg-hs,robust)>0
        assert robust>da/2 and ms<y+2*hn
        same(tot-(x+2*hs),bA-aA)
        emit("07 at least this fraction less: positive, negative, absolute; difference in absolute amounts",1-(x+hs)/pos,1-hs/neg,1-(x+2*hs)/tot,tot-(x+2*hs))
emit("Additional identities and allowances verified.")
