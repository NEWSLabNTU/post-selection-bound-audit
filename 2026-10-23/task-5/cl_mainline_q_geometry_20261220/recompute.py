"""From T5 run python -I -B cl_mainline_q_geometry_20261220/recompute.py
CPython stdlib, no draws. Aggregate records only. All distances, gains and sums in mm.
"""
from pathlib import Path
from statistics import mean
from datetime import datetime,timezone,timedelta
import json, math, csv, sys, hashlib, platform
sys.stdout.reconfigure(encoding='utf-8')
T=Path(__file__).resolve().parents[1]
def rd(path):
    raw=(T/path).read_bytes()
    print('IN',hashlib.sha256(raw).hexdigest(),path)
    return raw.decode('utf-8-sig')
def j(path):return json.loads(rd(path))
def pr(*v): print(*[f'{a:.8f}' if type(a)==float else a for a in v])
def eq(a,b): assert abs(a-b)<1.e-8,(a,b)
def av(rows):return list(map(mean,zip(*rows)))
print('CPython',platform.python_version(),'mm. All dimensions on original masks; no draws.')
print('script',hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
seeds=list(map(str,(20261006,20261007,20261008)))
base='cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/'
def ssh(k):return rd('cl131_post_seed2_tools/phase_b/ssh_log/'+str(k)+'_10.4.42.241/stdout.txt').splitlines()
rates=j(base+'action_rates.json')
v=j(base+'displacement_v11.json.indexed')['systems']
h=j(base+'contrasts_theta.json.indexed')['tables']
q=json.loads(ssh(10200)[0])['supplement']
arm=list(csv.DictReader(rd('cl1323_keyan10/AUTOBOT_WOMD.tsv').splitlines(),delimiter='\t'))
toff=j('cl1329_keyan11/arm_toff/RECEIPT_TOFF_9813.json')['T_off_mm']
ab_w=j('cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json')
w=json.loads(rd('cl989_keyan3_dispatch_womd_open_readings/exec/POST_READ_STDOUT.txt').splitlines()[-1])
wf=json.loads(rd('cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt').splitlines()[2].split(' ',3)[3])
cells={'Hold':[],'WOMD':[],'WF':[]}
for i,sid in enumerate(seeds):
    x,y,delta=[h[k][sid]['point'] for k in ['S-C-med','N6-C-med','S-N6']]
    eq(x-y,delta)
    row=q['gain21_tables']['gain_appendix_mm'][i]
    assert row[:3]==['Q6',[int(sid)],'mm']
    ss=v[sid];assert ss['geometry_check']['passed'] and not any(ss['violations'].values())
    g,gw=ss['groups']['V_prime'],ss['groups']['V']
    assert ss['A']['windows']==rates[sid]['S']['acted'] and g['counts']==gw['counts']
    eq(g['pi'],gw['pi']);eq(g['acted_U'],x)
    ra=rates[sid]['S']['day_equal_rate']; pg=ra*g['pi']
    xa=g['group_U'];wa=gw['group_U'];da=q['contribution_mm'][sid]['D_A']; t=q['contribution_mm'][sid]['T_off']
    eq(da,gw['acted_U']); eq(da+q['contribution_mm'][sid]['off_signed'],delta)
    m=x/g['acted_per_mm'];mg=xa/g['group_per_mm'];eq(mg,m*g['sigma']);eq(m,da/gw['acted_per_mm'])
    cells['Hold'].append([x,y,*row[3:9],m,mg,da,t,ra,pg,xa,wa])
    a=arm[i]; assert a['member']==sid
    s=w['seeds'][sid]; assert s['violations']==0
    x,da=[z['point'] for z in s['A']['contribution']]
    y=x-float(a['W2_mm'])
    xa,wa=s['G']['contribution']
    ra=s['A']['support']/5858; pg=s['G']['support']/5858
    eq(pg,ra*s['pi'])
    m=x/s['A']['per_mm'][0];mg=xa/s['G']['per_mm'][0];eq(mg,m*s['sigma'])
    cols=[float(a[k]) for k in ['h_S_mm','h_N_mm','p_mm','q_mm','cost_improve_mm','cost_avoid_mm']]
    cells['WOMD'].append([x,y,*cols,m,mg,da,toff[i],ra,pg,xa,wa])
    out={r[4]:r[5] for r in wf['core'] if r[3]==[int(sid)]}
    eq(out['W1']-out['W4'],out['W2'])
    row=wf['gain_appendix_mm'][i]; assert row[:3]==['WF36',[int(sid)],'mm']
    cells['WF'].append([out['W1'],out['W4'],*row[3:9]])
pool={k:av(r) for k,r in cells.items()}
eq(pool['WOMD'][0],ab_w['arms_pooled']['S(F0)-C-eval']['point'])
eq(pool['WOMD'][1],ab_w['arms_pooled']['N6-C-eval']['point'])
for v0,tag in zip(pool['WF'][:2],['W1','W4']):eq(v0,next(r[5] for r in wf['core'] if len(r[3])==3 and r[4]==tag))
def split(x,y,lx,ly):
    u=x/lx;v0=y/ly
    amt=(lx-ly)*(u+v0)/2;bal=(lx+ly)*(u-v0)/2
    eq(amt+bal,x-y);eq(bal-amt,x*ly/lx-y*lx/ly)
    assert (bal>=(x-y)/2)==(x*ly**2>=y*lx**2)
    return amt,bal
def calc(tag,row):
    x,y,hx,hy,p,r,l,u=row[:8]
    pos,neg=p+r,l+u
    eq(pos-neg,x-y);eq(x+hx-y-hy,p-l);eq(hy-hx,r-u)
    lx=x+2*hx;ly=y+2*hy;ld=pos+neg
    eq(ld,2*pos-(x-y))
    assert abs(lx-ly)<=ld+1e-9 and ld<=lx+ly+1e-9
    qs=(x+hx)/lx; qn=(y+hy)/ly; qd=pos/ld
    for z,b in [(x,hx),(y,hy)]:
        assert (.5<=(z+b)/(z+2*b)<=.7)==(z>=0 and b>=.75*z)
    a1,a2=split(x,y,lx,ly)
    pr(tag,x,y,x-y,lx,ly,qs,qn,100*(qs-qn),a1,a2,ld,qd,pos,neg,(lx+ly-ld)/2,x*ly/(lx*y))
    return qs,qn,a1,a2,ld,qd,lx,ly
print('1 tag VS VN W2 LS LN QS QN diff_pp amount balance Lpair Qpair pair+ pair- common_abs_eachArm betaS/betaN')
vstats={}
for dom,rr in cells.items():
    scores=[calc(dom+k,r) for k,r in zip(seeds+['pool'],rr+[pool[dom]])]
    vstats[dom]=scores
    for ix in [0,1]:
        eq(scores[-1][ix],sum(q1[ix]*q1[6+ix] for q1 in scores[:3])/sum(q1[6+ix] for q1 in scores[:3]))
    pr('simple-mean/seed',dom,*av(scores[:3])[:4],av(scores[:3])[5])
    for i in range(3):calc(dom+'-omit'+seeds[i],av([rr[j] for j in range(3) if j!=i]))
print('2 group mass, S,N,W2 full contributions; S,N,W2 conditional densities; M_S, V_S/M_S')
groups={}
def subgroup(z):
    x,y,hx,hy,p,r,l,u,m,mg,da,t,pa,pg,xg,wg=z
    return [(pg,xg,xg-wg,mg),(pa-pg,x-xg,x-xg-da+wg,m-mg),(1-pa,0.,y-x+da,0.)]
for dom in ['Hold','WOMD']:
    groups[dom]=[]
    for sid,z in zip(seeds+['pool'],cells[dom]+[pool[dom]]):
        g=subgroup(z);groups[dom].append(g)
        for k,(w0,x0,y0,m0) in zip(['Top','Rest','Off'],g):
            pr(dom,sid,k,w0,x0,y0,x0-y0,x0/w0,y0/w0,(x0-y0)/w0,m0,x0/m0 if m0 else '-')
        eq(sum(gi[0] for gi in g),1);eq(sum(gi[2] for gi in g),z[1])
        eq(-g[1][2]-g[2][2],g[0][2]-z[1])
    for i in range(3):pr('per-seed mean conditional S,N',dom,i,*av([[g[i][1]/g[i][0],g[i][2]/g[i][0]] for g in groups[dom][:3]]))
print('3 gap Hold minus WOMD per group, G, rest active, off: delta VS VN W2, weight & density components of delta W2; density contributions S,-N')
for i in range(3):
    (p1,x1,y1,_),(p0,x0,y0,_)=groups['Hold'][-1][i],groups['WOMD'][-1][i]
    w1=x1-y1;w0=x0-y0
    wterm=(p1-p0)*(w1/p1+w0/p0)/2
    sterm=(x1/p1-x0/p0)*(p1+p0)/2;nterm=-(y1/p1-y0/p0)*(p1+p0)/2
    eq(wterm+sterm+nterm,w1-w0)
    pr(i,x1-x0,y1-y0,w1-w0,wterm,sterm+nterm,sterm,nterm)
print('Compare three matched seed suffixes Hold-WOMD: ΔW2 all, ΔW2 rest; ΔS rest, ΔN rest. Different domains, descriptive.')
for i,k in enumerate(seeds):
    g=groups['Hold'][i][1];b=groups['WOMD'][i][1];h0,w0=cells['Hold'][i],cells['WOMD'][i]
    pr(k,h0[0]-h0[1]-w0[0]+w0[1],g[1]-g[2]-b[1]+b[2],g[1]-b[1],g[2]-b[2])
print('4 On A. LS, LN_on, QS, QN_on, difference pp, amount, balance, paired L_on, Qdiff_on, Qdiff_off; L_S/M_S; min eff ratio')
for dom in ['Hold','WOMD']:
    for sid,z in zip(seeds+['pool'],cells[dom]+[pool[dom]]):
        x,y,hx,hy,p,r,l,u,m,mg,da,t,*_=z
        lx=x+2*hx;ly=y+2*hy
        la=ly-t;ld=p+r+l+u; na=x-da;qs=.5+x/2/lx;qn=.5+na/2/la
        assert abs(x-y-da)<=t+1e-8 and abs(da)<=ld-t+1e-8 and abs(na)<=la+1e-8
        pr(dom,sid,lx,la,qs,qn,100*(qs-qn),*split(x,na,lx,la),ld-t,.5+da/2/(ld-t),.5+(x-y-da)/2/t,lx/m,x*ly/m/y)
print('5 Supplement. Minimal diagnostic change or new direction?')
for dom,rr in cells.items():
    z=pool[dom];qs,qn,a1,a2,ld,qd,lx,ly=vstats[dom][-1]
    x,y=z[:2];print(dom)
    pr('if L_S shrunk by uniform thinning to min(LS,LN) for both, gain gap; half criterion margin V_S L_N/L_S - V_N L_S/L_N',
       min(lx,ly)*(x/lx-y/ly),a2-a1)
    pr('eligibility for forecast 1 by arm; forecast 2 half in aggregate; same status by single seed',
       int(.5<=qs<=.7),int(.5<=qn<=.7),int(2*a2>=x-y),*[('NA' if r0[0]<=r0[1] else int(2*g[3]>=r0[0]-r0[1])) for r0,g in zip(rr,vstats[dom])])
    gap=x-y
    pr('Q_pair vs half pp; Qs-Qn pp; action-gap share Lpair/(LS+LN)',100*(qd-.5),100*(qs-qn),ld/(lx+ly))
print('6 Limits at fixed paired gains. Raw examples (equal weights), ADE anchored by construction in 1D.')
def met(u,v):
    return [mean(abs(z) for z in x) for x in (u,v,[a-b for a,b in zip(u,v)])]
for u,v in [([4,-2],[3,-2]),([4,-2],[-2,3])]:
    lx,ly,ld=met(u,v)
    pr(u,v,'Vx,Vy,Lx,Ly,Qx,Qy,Ldelta,Qdelta',mean(u),mean(v),lx,ly,.5+mean(u)/2/lx,.5+mean(v)/2/ly,ld,.5+(mean(u)-mean(v))/2/ld)
for cbase in ([6.,7.],[7.,3.],[5.,5.]):
    u=[z-x for z,x in zip(cbase,[3.,7.])];v=[z-y for z,y in zip(cbase,[5.,6.])]
    lx,ly,ld=met(u,v); x,y=mean(u),mean(v)
    pr('C',cbase,'Qx,Qy,W2,amt,bal,Qpair',.5+x/2/lx,.5+y/2/ly,x-y,*split(x,y,lx,ly),.5+(x-y)/2/ld)
print('7 MTR admin receipts Taipei. No training artifacts opened.')
for n,k in zip([10159,10175,10214,10225,10238,10243],['p06','c06','p07','c07','p08','c08']):
    lines=ssh(n);z=json.loads(lines[1])
    assert z['stage']==k and z['state']=='CLOSED' and z['rows']==36854 and z['parent_exit']==0 and z['codes']==[0]*(2 if k[0]=='p' else 1)
    print(k,datetime.fromtimestamp(z['end']//10**9,timezone(timedelta(hours=8))).isoformat(),z['state'],z['codes'],z['parent_exit'])
assert '32132 MiB' in lines[10] and 'net 26536685040' in lines[9]
pr(lines[0],'net GiB GPU free MiB',26536685040/2**30,32132)
trace=json.loads(ssh(10235)[1]);assert trace['state']=='CLOSED' and trace['rc']==0
for x in trace['summary']['results']:pr('trace06',x['role'],x['first_effective'],x['peak_mm'],x['clamped_peak_mm'])
print('PASS')

print('8 Mixtures vs picking existing predictions after seeing outcomes. C=0. H_SN=E max(X,Y); H_CSN=E max(0,X,Y).')
print('dom seed H_SN vs coin, S vs coin, ratio, H_SN, H_SN-S, H_CSN, H_CSN-H_SN, S reject-only U, N reject-only U, U retention S,N')
for dom in cells:
    for sid,z in zip(seeds+['pool'],cells[dom]+[pool[dom]]):
        x,y,hx,hy,p,r,cp,cr=z[:8]
        ld=p+r+cp+cr; coin=(x+y)/2; top=coin+ld/2
        top3=y+hy+p
        eq(top3,x+hx+cp);eq(top-x,cp+cr);eq(top-y,p+r)
        eq(top3-top,hy-r);eq(top3-top,hx-cr)
        assert top3>=top and 0<=x/(x+hx)<=1
        pr(dom,sid,ld/2,x-coin,(x-y)/ld,top,top-x,top3,top3-top,x+hx,y+hy,x/(x+hx),y/(y+hy))
print('9 W2 decomposition re-based with fixed pair (same C average) and paired Q. Two-frame scalar space.')
for cbase in ([4,9],[8,5]):
    u=[z-x for z,x in zip(cbase,[3,7])];v0=[z-y for z,y in zip(cbase,[5,6])]
    lx,ly,ld=met(u,v0); x,y=mean(u),mean(v0)
    pr(cbase,mean(cbase),x,y,.5+x/2/lx,.5+y/2/ly,x-y,*split(x,y,lx,ly),.5+(x-y)/2/ld)
# Same sample means V,L,Q for a fixed two-frame movement within each world. Gain ±d or 0.
for d0 in [1,10,100]:
    mu=[((d0,d0),.6/d0),((-d0,-d0),.4/d0),((d0,-d0),.5*(1-1/d0)),((-d0,d0),.5*(1-1/d0))]
    gains=[(mean(abs(t)-abs(t-d0) for t in r),p) for r,p in mu]
    tv=.5*sum(abs(p-dict(mu)[tuple(-a for a in r)]) for r,p in mu)
    net=sum(z*p for z,p in gains); gross=sum(abs(z)*p for z,p in gains)
    eq(net,.2);eq(gross,1);eq(tv,net/d0)
    pr('same V,L,Q; M,eta,TV',net,gross,.5+net/2/gross,d0,net/d0,tv)
print('10 Deterministic synthetic grid. Residual h along -x gives radial displacement along +x.')
mx=0;count=0
for a in range(-5,6):
    for b in range(-5,6):
        d=math.hypot(a,b); C=math.hypot(d-a,b); B=abs(b); U=d-a
        for i in range(-7,8):
            for j0 in range(-7,8):
                def loss(x,y):return math.hypot(i+x,j0+y)
                f=loss(a,b);g=loss(a,-b);ell=loss(a,0)
                side=(g-f)/2;penalty=(g+f)/2-ell;delta=loss(d,0)-f
                assert penalty>=-1e-10
                eq(side-penalty,ell-f)
                assert abs(side)+penalty<=B+1e-10 and abs(delta)<=C+1e-10
                assert abs(delta-side+penalty)<=U+1e-10
                eq(C*C,B*B+U*U);eq(C*C,2*d*U)
                mx=max(mx,abs(side)+penalty-B,abs(delta-side+penalty)-U);count+=1
print('triples, max excess (roundoff)',count,mx)
print('11 Reference reversal example for thinned policy. eta_S>eta_N, V_S<V_N, hence t<=1 cannot work.')
pr('V_S,M_S,V_N,M_N,etas',1,1,2,4,1,.5)
print('FULL PASS')
