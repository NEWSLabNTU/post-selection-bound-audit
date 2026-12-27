"""Five-model review; compute only from released summaries plus synthetic examples.
From T5: python -IB -X utf8 cl_mainline_five_models_20261222/compare.py
Python standard library, no RNG. All amounts in mm with full study support.
"""
import hashlib,json,math,statistics,sys,datetime
from pathlib import Path
from fractions import Fraction as Q
from decimal import Decimal,ROUND_CEILING,ROUND_FLOOR
base=Path(__file__).resolve().parents[1]
pins={43: ('cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json', '1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6'), 12: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/contrasts_theta.json.indexed', 'bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce'), 81: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/displacement_v11.json.indexed', '9c3b8fe6f9b05889f26756cec5da179f26fb4057c4069c98bb1ea203f355d57d'), 18: ('cl131_post_seed2_tools/phase_b/ssh_log/10200_10.4.42.241/stdout.txt', 'd1c7204221701ca54e766b1e4648907a2783a023b7ba6103a7bb3f78da09bfdf'), 83: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/o11_totals.json', '966fce49e5e4f708e49a5c6441ff85062c1d24d4253a3973084b5117cca77e91'), 199: ('cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt', '75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964'), 407: ('cl131_post_seed2_tools/phase_b/ssh_log/10417_10.4.42.241/stdout.txt', '9802d2d8fe583ad752cebc304d15bf998375a071a3c75ff0d18a3b719360883b'), 703: ('cl1303_keyan10_mainlines/paper/MEANS.tsv', 'c8b0df87be1e26516c66f13db3f1da24066e81157e3a9a939e38efd8fa378425'), 221: ('cl1329_keyan11/arm_toff/TOFF_READ_02.txt', 'f56c9f8e1f70df34fae34f3483e76f9d9c91302c95933c9142d16efe20ad13c6'), 222: ('cl1303_keyan10_mainlines/paper/BANDS.tsv', 'e522b4c344582e938464cf8411bb5749c98971b2d1e58f7e71d9d3c122c4551f'), 671: ('cl1329_keyan11/supp_w2/r2/DA_EXISTING.tsv', '6f206bbf0e42be80b0e007f13e7cb42d0197f967e7cb0bb6b10d5aa091bd3f32'), 11: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/action_rates.json', '6b3c9b3b162f79cc67ffdfb4749ba13f7399b180eb3209ba9b3e5574831e2001'), 220: ('cl1323_keyan10/AUTOBOT_WOMD.tsv', '4e160f8749c6b2256e95cef9e564c40af141e7ce924a844f55e01669d3372701'), 219: ('cl1324_keyan10/AUTOBOT_MAIN.tsv', '748e54c6f6055651ea37b327bb23aab696728bb72f7d14184796404aabe4e090'), 285: ('cl290_own_swap_override/part1/REPORT_CL290_PART1.md', '16dcb2a1b88653cb1c08fe5bf0ae41d5e31c96b6daaedac099f0e63e49c9ffa0'), 521: ('cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod/phaseC08_0704.out', '3e0a59ab2061f67f77e45636f778a2bba9743621e50810281c3ce7961967a252'), 327: ('cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod/phaseC08_0951.out', '440d301318a30e49117fbb1d6d6ef96833aa35dc015704e2e518b17fe3f9fde4'), 280: ('cl_mainline_operations_20261222/OPERATIONS_1010.md', '0c8f954a36e7dfe67c117180b5d1bc165325010ad77b36c4e1a864f0eccf5d2d')}
def read(i):
    f,h=pins[i]
    b=(base/f).read_bytes()
    assert hashlib.sha256(b).hexdigest()==h,i
    return b.decode('utf-8-sig')
for n in pins:read(n)
def j(i):return json.loads(read(i))
def t(i):return [v.split('\t')for v in read(i).splitlines()]
def avg(x):return statistics.fmean(x)
def check(a,b,e=2.e-9):assert abs(a-b)<=e,(a,b)
def out(*xx):print(*(format(x,'.9f') if type(x)==float else x for x in xx))
def ci(z):
    assert z[0]<=z[1]
    return '['+', '.join(str(Decimal(str(p)).quantize(Decimal('.001'),rounding=d)) for p,d in zip(z,(ROUND_FLOOR,ROUND_CEILING)))+']'
def span(v,name):return v[name]['low'],v[name]['high']
def plus(x,y):return [x[i]+y[i] for i in [0,1]]
print(sys.version.split()[0],'stdlib; no RNG. Paired summaries only. Ratio of equal-fit averages, not average of ratios.')
ks=['20261006','20261007','20261008']
ab=j(43);np=j(12)['tables'];ds=j(81);q6=j(18);na=j(83)
wf=json.loads(read(199).splitlines()[2].split(' ',3)[3])
ws=json.loads(read(407).split(' ',1)[1])
assert len(ws['arms'])==4 and ws['arms'][-1]['seeds']==list(map(int,ks))
arm=ws['arms'][-1]['values']
def core(k):return {r[4]:r[5:] for r in wf['core'] if list(map(str,r[3]))==k}
def tab(i,k):return {r[2]:r[3:] for r in t(i) if r[0]=='WOMD' and r[1]==k}
rates={(r[0],r[1]):float(r[7]) for r in t(703)[1:] if r[2]=='S-C'}
def compare(x,y):return tuple(a-b for a,b in zip(x,y))
data=[]
def add(key,k,w,s,D,hs,hn,p,q,ca,cb,da=None,T=None,A=None):
    check(s-w,D);check(q-cb,hn-hs);check(p-ca+q-cb,D)
    X=s+2*hs;Y=w+2*hn;GD=2*(p+q)-D
    cp=s+hs-p;cm=hs-cb;over=cp+cm
    check(cp,w+hn-ca);check(cm,hn-q);check(over,(X+Y-GD)/2)
    check(X-over,p+cb);check(Y-over,q+ca)
    assert min(cp,cm,p,q,ca,cb)>0
    upper_t=q+ca
    low=D-q;high=D+ca
    assert max(-cb,0)<=p
    if da is not None:
        assert low-1e-6<=da<=high+1e-6
        off=D-da
        u=(T-off)/2;v=(T+off)/2
        assert -1e-6<=u<=ca+1e-6 and -1e-6<=v<=q+1e-6
        assert -1e-6<=T<=upper_t+1e-6
        share=1-A; check((w+da)-s,-off)
        if key=='AB-W':
            line=t(221)[4+ks.index(k)]
            for aa,bb in zip([D,da,off,T,u,v],line[1:7]):check(aa,float(bb),1.1e-6)
        else:check(da,ds['systems'][k]['C_x'])
    else:
        z=t(671)[9+ks.index(k)];check(low,float(z[6]));check(high,float(z[7]))
    pos=p-ca;save=q-cb
    # Fraction of N6 baseline loss avoided versus positive amount foregone.
    mult=q/hn/(ca/(w+hn))
    # Uniform attenuation of relative ADE gain does not imply uniform path attenuation.
    K=p-cb
    data.append({h:a for h,a in locals().items() if type(a) in (float,str)})
for r,k in enumerate(ks):
    q0=q6['supplement'];c=q0['contribution_mm'][k]
    ra=j(11)[k]['S']['day_equal_rate'];check(ra,rates['nuPlan held-out',k])
    np_row=[np[z][k]['point'] for z in ('N6-C-med','S-C-med','S-N6')]
    gl=q0['gain21_tables']['gain_appendix_mm'][r]
    assert gl[1]==[int(k)]
    add('AB-N',k,*np_row,*gl[3:9],c['D_A'],c['T_off'],ra)
    row=t(220)[r+1];assert row[2]==k
    an=tab(219,k);z=t(221)[r+4]
    add('AB-W',k,*[float(an[n][0]) for n in ('W4','W1','W2')],*map(float,row[6:12]),float(tab(222,k)['C_A S-N6'][0]),float(z[4]),rates['WOMD',k])
    rr=core([k]);wl=wf['gain_appendix_mm'][r];assert wl[1]==[int(k)]
    add('WF-W',k,*[rr[n][0] for n in ('W4','W1','W2')],*wl[3:9])
keys=['AB-W','WF-W','AB-N']
def fits(key):return [r for r in data if r['key']==key]
def pool(key):return {n:avg(r[n] for r in fits(key)) for n,v in fits(key)[0].items() if type(v)==float}
for r in data:
    assert r['K']>0
out('OVERLAP cell fit GY GX GD Cplus Cminus C C/GY C/GX DA_lo DA_hi EX_gain_delta saved_loss K loss_ratio/positive_ratio')
for key in keys:
    for r in fits(key)+[pool(key)]:
        X,Y,z=r['X'],r['Y'],r['over']
        out(key,r.get('k','mean'),Y,X,r['GD'],r['cp'],r['cm'],z,z/Y,z/X,r['low'],r['high'],r['pos'],r['save'],r['K'],r['mult'])
out('ROUTING cell fit W4 W1 W2 DA off H-C H-S noS Toff Toff/GY Toff/GD |Y|off/|Y|on u v B_lo B_hi max_guaranteed_gap_if_suppress_losses')
for key in ['AB-W','AB-N']:
    for r in fits(key)+[pool(key)]:
        w,s,D,da,off,f,T,Y,GD,u,v=[r[z]for z in 'w s D da off share T Y GD u v'.split()]
        out(key,r.get('k','mean'),w,s,D,da,off,w+da,-off,f,T,T/Y,T/GD,T/f/((Y-T)/(1-f)),u,v,-r['cb'],r['p'],da-u)
    z=pool(key)
    check(z['da'],float(t(671)[4 if key=='AB-W' else 8][3]))
    check(z['D'],float(t(671)[4 if key=='AB-W' else 8][2]))
v=pool('WF-W')
out('WF-W lower bound on fraction of |Y| when S acts is C/GY',v['over']/v['Y'],'pooled DA limits',v['low'],v['high'])
out('AB-N 07 movement average on all S not restricted to U')
d=ds['systems'][ks[1]]['groups']['V_prime']
out(d['acted_U']/d['acted_per_mm']/fits('AB-N')[1]['A'])
out('PRIMARY key B W3 W4 W2 W1 Delta; original main intervals, endpoints rounded outward; nominal level per source.')
for name in keys:
    z=pool(name)
    if name=='AB-W':
        aa=ab['arms_pooled']
        B=aa['C-eval-S0']['point'];tr=ab['endpoints']['W3']['point']
        delta=ab['thresholds']['delta_W_mm']
        main=ab['endpoints']; bnd=['A95','AF']
        sn=aa['S(F0)-C-eval']['point'];direct=ab['descriptive']['N6-M1']
        m1=aa['M1-C-eval']['point'];control=aa['CG(F0)-C-eval']['point']
        da=list(map(float,tab(222,'pool')['C_A S-N6'][2:4]))
        def bd(n,b):return main[n][b]
    if name=='WF-W':
        rr=core(ks);B,tr=rr['B'][0],rr['W3'][0]
        delta=wf['threshold'][1];bnd=['ci95']
        sn=arm['S|F0']['point'];direct=arm['N6-M1']
        m1=arm['M1']['point'];control=arm['CG|F0']['point']
        def bd(n,b):return rr[n][1:3]
    if name=='AB-N':
        B=na['average']['C-med - S0'];tr='-';delta=q6['delta_mm']
        main={n:np[d]['average'] for n,d in [('W1','S-C-med'),('W2','S-N6'),('W4','N6-C-med')]}
        sn=main['W1']['point'];bnd=['day','cluster'];direct=np['N6-M1']['average']
        m1=z['w']-direct['point'];control=None
        def bd(n,b):return span(main[n],b)
    check(sn,z['s']);check(direct['point'],z['w']-m1)
    out(name,B,tr,z['w'],z['D'],sn,delta,'ratio W4/W1',z['w']/sn,'S-M1',sn-m1,'S-CG',sn-control if control else '-')
    for band in bnd:
        if name=='AB-N':
            m=span(direct,band);da=span(ds['bands']['C_x']['average'],band)
        elif name=='AB-W':
            m=direct['A95'] if band=='A95' else direct['companion']['A98']
        else:m=direct['ci95']
        out(name,band,*[ci(bd(v,band))for v in ['W4','W2','W1']],ci(da) if name=='AB-N' or band=='A95' else 'no_DA_band','projection S-M1',ci(plus(bd('W2',band),m)))
        if name=='WF-W':out('WF-W projection original W2(95) + N6-M1(98.75)',ci(plus(bd('W2',band),direct['ci9875'])))
        if name=='AB-N':out('AB-N T and band',np['S-A-S']['average']['point'],ci(span(np['S-A-S']['average'],band)))
# CL290 reports 3x5 outer fits. Modes a and b retain N6 on a local override.
modes=[r.split('|')[5].split(',')[2].strip() for r in read(285).splitlines()[108:123]]
assert len(modes)==15 and set(modes)==set('abc')
out('CL290 chosen local modes a,b,c, a+b',*(modes.count(x) for x in 'abc'),sum(z!='c'for z in modes))
# Exact toy: continuous ADE from positions held fixed over all 30 frames.
ys=[Q(x) for x in [12,Q(3,2),6]]
def gains(s):return [abs(z)-abs(z-s) for z in ys]
X,Y=gains(6),gains(12)
def pos(x):return max(x,0)
def amounts(x,y):
    f=lambda a:sum(a,Q(0))/len(a)
    s,w=f(x),f(y)
    p=f([pos(pos(a)-pos(b)) for a,b in zip(x,y)])
    cb=f([pos(pos(-a)-pos(-b)) for a,b in zip(x,y)])
    q=f([pos(pos(-b)-pos(-a)) for a,b in zip(x,y)])
    ca=f([pos(pos(b)-pos(a)) for a,b in zip(x,y)])
    hn=f([pos(-b) for b in y])
    return s,w,s-w,p-cb,q,ca,hn
s,w,d,K,q,ca,hn=amounts(X,Y)
mult=(q/hn)/(ca/(w+hn))
assert (s,w,d,K,mult)==(3,1,2,2,Q(4,3))
out('TOY fixed direction, no selective gate: W1 W4 W2 K multiplier',s,w,d,K,mult)
assert amounts([4,-2],[8,0])[:4]==(1,4,-3,-1)
# These independent experiments have the same signed first moments, counts and sign counts.
def indK(a,b):
    return amounts([x for x in a for y in b],[y for x in a for y in b])[3]
out('Independent K with identical counts and positive sums',indK([3,3],[2,4]),indK([1,5],[2,4]))
# One can even keep all observed X-Y sign totals while changing the independence reference.
def test_ind(x,y):
    obs=amounts(x,y)
    return obs,indK(x,y)
ia,ib=test_ind([1,3],[2,2]),test_ind([1,3],[1,3])
x1,x2=[1,5],[2,4];y0=[1,4]
a,b=test_ind(x1,y0),test_ind(x2,y0)
assert a[0]==b[0] and a[1]!=b[1]
out('Same observed aggregates at Y=(1,4), X=(1,5) or (2,4); K observed then independent K',a[0][3],a[1],b[1])
# Compare D_A, W2 and B when one of the full-step gains is exactly zero.
out('synthetic X=2 Y=0 and A=1: F=0 gives B=2, F=1 gives B=0; C,N,S losses 2,2,0')
r1=read(521).splitlines();r2=read(327).splitlines()
t0,t1=[datetime.datetime.fromisoformat(a[0]) for a in [r1,r2]]
z0,z1=[int(a[8].split()[3]) for a in [r1,r2]]
assert z0==1466711 and z1==1686745 and '3,150,786' in read(280)
seconds=(t1-t0).total_seconds()
out('08 C recent seconds actions per_hour forecast_hours if unchanged',seconds,z1-z0,3600*(z1-z0)/seconds,(3150786-z1)*seconds/(z1-z0)/3600)
out('CHECKS PASSED')
