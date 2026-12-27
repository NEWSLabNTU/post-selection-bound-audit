"""Authorized aggregate-copy audit, internal only. Standard library, no label or row input.
Run from T5 with python -IB -X utf8. No resampling, no protocol or network calls.
"""
import json,math,hashlib,sys,statistics as stat
from pathlib import Path
from decimal import Decimal,ROUND_CEILING,ROUND_FLOOR
from itertools import combinations
base=Path(__file__).resolve().parents[1]
pins={1800: ('cl_mainline_operations_20261222\\dense_board_ii_20261222\\DENSE_WOMD_SCIENCE.json', '1754e1062ab38d88ee5ecc8231d4048ce2d3c958fe20106612a0157b9df1fabe'), 1801: ('cl_mainline_operations_20261222\\records\\dense_board_ii_delivery01.txt', '57abf597f9f1a5279c031cda757ee4c11dfaa71e11b14906c9ea18d57dfd5a57'), 734: ('cl_mainline_five_models_20261222\\COMPARE.txt', '53cfaa19494edb67897d4a04b54845b6a3676dbe24a718d750f6ae66ec6d61fc'), 736: ('cl_mainline_five_models_20261222\\ELIGIBLE.txt', 'b834000b88048e9aed55f984b0d5fc7d8fb52709b3ea88a02e20ed3e630b2bb3'), 754: ('cl_mainline_difficulty_20261222\\COMPARISONS.txt', '9227ea786e783b0a98e618120ecd7cdfe375b39c17c0da194ce7ef054db5c28c'), 1408: ('cl_mainline_calibrated_menu_20261222\\STUDY.txt', '31b06bf63b6c4498142f6dcacaa9e13cd1e8311878d378aacb6784076b939c25')}
def read(n):
    f,h=pins[n]
    b=(base/f).read_bytes()
    assert hashlib.sha256(b).hexdigest()==h,n
    return b.decode('utf-8-sig')
def jsonof(n):return json.loads(read(n))
def row(n,k):return read(n).splitlines()[k-1].split()
def mean(t):return stat.mean(list(t))
resid=[]
def eq(a,b,eps=2e-9):
    assert math.isfinite(a) and math.isfinite(b)
    e=abs(a-b);assert e<eps,(a,b,e)
    resid.append(e)
def out(*xs):
    print(*[format(x,'.9f') if type(x) is float else x for x in xs])
def ci(x,d=3):
    def q(x,r):return Decimal(str(x)).quantize(Decimal(1).scaleb(-d),rounding=r)
    lo,hi=x;assert math.isfinite(lo) and math.isfinite(hi) and lo<=hi
    return '[%s,%s]'%(q(lo,ROUND_FLOOR),q(hi,ROUND_CEILING))
def state(a,b,k):
    l,h=b
    if l>0:
        if a>=k:return 'A'
        return 'B' if h>=k else 'C'
    return 'E' if h>=k else 'D'
def printE(x):return f'{x:.3f}'
print('Internal aggregate audit | Python',sys.version.split()[0], '| mm. Original interval endpoints rounded out. Signed gains. Conditional on three fits. No resampling.')
K=['20261006','20261007','20261008']
allk=K+['joint']
cols=['B','W3','B_minus_W3','W4','N6_S0','W2','W1','S_S0']
doc=jsonof(1800);receipt=jsonof(1801)
assert set(doc)=={'primary','supplement','groups'} and receipt['recipient']=='01a2920b-47dc-7981-b42b-9c08a501e3d5'
assert receipt['sha256']==pins[1800][1] and receipt['bytes']==len((base/pins[1800][0]).read_bytes())
for k,v in doc.items():
    assert hashlib.sha256(json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode('ascii')).hexdigest()==receipt['section_sha256'][k]
assert doc['primary']['passing']==list(map(int,K)) and len(doc['primary']['rows'])==32
assert len(doc['supplement']['fields'])==33 and len(set(doc['supplement']['fields']))==33 and len(doc['supplement']['rows'])==4
P,CI,SS,ST={},{},{},{}
for j,k in enumerate(allk):
    P[k]={};CI[k]={}
    for i,(label,raw) in enumerate(doc['primary']['rows'][8*j:8*j+8]):
        assert len(raw)==13 and raw[:4]==['DenseTNT','3 of three registered seeds pass','F0-29','mm']
        assert raw[4:6]==(['seed',[int(k)]] if j<3 else ['joint',list(map(int,K))])
        de,h,pt,pair,bad,tag,st=raw[6:]
        assert h==cols[i] and label==['B','W3','B-W3','W4','B+W4','W2','W1','B+W1'][i] and bad==0 and st=='available'
        if j<3:assert de is None and tag is None
        else:
            if not i:d=de
            assert de==d
            if tag is not None:ST[h]=tag
        P[k][h]=pt;CI[k][h]=pair
    rr=doc['supplement']['rows'][j]
    assert len(rr)==33 and rr[:3]==['DenseTNT','WOMD',k if j<3 else 'mean']
    SS[k]=dict(zip(doc['supplement']['fields'],rr))
assert set(ST)=={'W4','W1','W2','W3'}
G=doc['groups'];assert set(G)=={'arms','ratios','diagnostics','transfer'}
print('SHA copy and 3 sections OK. passing',K,'scenarios',*[SS[k]['windows']for k in K])
assert list(P)==allk and len(SS)==4
for k in allk:
    assert set(P[k])==set(cols)
    m=P[k]
    eq(m['B']-m['W3'],m['B_minus_W3']);eq(m['W4']+m['W2'],m['W1'])
    eq(m['B']+m['W4'],m['N6_S0']);eq(m['B']+m['W1'],m['S_S0'])
    eq(m['S_S0']-m['N6_S0'],m['W2'])
for h in cols:eq(P['joint'][h],mean(P[k][h] for k in K))
for h in ['W3','W4','W2','W1']:assert state(P['joint'][h],CI['joint'][h],d)==ST[h]
out('scale fixed Delta, native',d,d*100)
print('DENSE 8 original 95% | columns 06 07 08 joint, state')
for h in cols:
    print(h,*[f'{P[k][h]:.6f}'+ci(CI[k][h])for k in allk],ST.get(h) or '-')
for k in allk:
    m=P[k];n,x,y=m['N6_S0'],m['W1'],m['W4']
    out('secondary',k,'N6-train S-train W2/Delta W4/Delta W4/W1',n-m['W3'],m['S_S0']-m['W3'],m['W2']/d,y/d,y/x)
print('Attribution: A=S acts, Y=N6 vs C, X=S vs C. All published full-support means.')
metrics={}
for k in allk:
    m=P[k];s=SS[k]
    X,Y,D=m['W1'],m['W4'],m['W2']
    def val(tag):return s[tag+'_mm']
    assert s['D_A_status']=='same_read' and s['windows']==5858*(3 if k=='joint' else 1)
    assert val('W2')==D
    hs,hn,p,q,ca,cb=map(val,('h_S','h_N','p','q','cost_improve','cost_avoid'))
    a,b=X+hs-Y-hn,hn-hs
    assert min(hs,hn,p,q,ca,cb)>=-1e-9
    eq(a,val('net_improve'));eq(b,val('net_avoid'));eq(a,p-ca);eq(b,q-cb)
    eq(a+b,D);eq(p+q,val('N6_positive'));eq(ca+cb,val('N6_negative'))
    GD=p+q+ca+cb;GX=X+2*hs;GY=Y+2*hn
    eq(GD,val('N6_abs'));eq(p,val('oracle_positive'));eq(p-D+hn,val('oracle_negative'))
    da,to,off,ya,u,v=map(val,('D_A','T_off','D_off','N_A_vs_C','u_off','v_off'))
    eq(to,u+v);eq(off,v-u);eq(D,da+off);eq(ya,Y+off);eq(X-ya,da)
    eq(val('a_A'),a+u);eq(val('b_A'),b-v)
    eq(val('R_A'),val('R')+u);eq(val('absD_A'),GD-to);eq(val('absY_A'),GY-to)
    yp,ym=Y+hn,hn
    ip,im=yp-u,ym-v
    eq(ip,(val('absY_A')+ya)/2);eq(im,(val('absY_A')-ya)/2)
    assert min(hs+p,yp,ym,GD,GX,GY)>0 and min(u,v,ca-u,q-v)>=-1e-9
    assert abs(off)<=to+1e-9 and abs(da)<=GD-to+1e-9
    act,empty,n=s['S_acted'],s['empty_double_fallback'],s['windows']
    assert 0<act<=n-empty<=n
    pi=act/(n-empty);pi0=act/n;sp=ip/yp;sn=im/ym;sm=1-to/GY
    best=max(0,D,da,off);va=best-max(0,D)
    eq(va,(abs(da)+abs(off)-abs(D))/2)
    Qx=(X+hs)/GX;Qy=yp/GY;Qd=(p+q)/GD
    amp=(GX-GY)*(Qx+Qy-1);frac=(GX+GY)*(Qx-Qy)
    eq(D,amp+frac);eq(da-u,D-v)
    eq((X+hs-p)+(hs-cb),(GX+GY-GD)/2)
    ov=(GX+GY-GD)/2
    terms=(q-v)+(ca-u)
    eq(terms,GY-to-ov)
    assert terms>=-1.e-9
    out('gate',k,act,empty,n,'pi_all pi_eligible Y+ Y- |Y| onA margins',pi0,pi,sp,sn,sm,sp-pi,sn-pi)
    out('routing',k,'DA O u v T_off A_N6+ A_N6- Sfirst_vs_C Sfirst_vs_S V_A DA-u',da,off,u,v,to,ip,im,Y+da,-off,va,da-u)
    out('concentration',k,'T_off/GY T_off/GD half_all half_elig |Y|on/off',to/GY,to/GD,(1-pi0)/2,(1-pi)/2,(sm/pi)/((1-sm)/(1-pi)) if sm<1 else 'undefined')
    out('bounds',k,'B_S_lo hi D_I_lo hi guaranteed_I_abs_frac overlap J0',-cb,p,da-p,da+cb,terms/GD,ov,q-v-ca+u)
    out('magnitude',k,'S_abs N_abs diff_abs Qs Qn Qd amplitude fraction',GX,GY,GD,Qx,Qy,Qd,amp,frac)
    out('balance',k,'X+ X- Y+ Y- gain_delta loss_reduction a_A b_A p q ca cb',X+hs,hs,yp,hn,a,b,a+u,b-v,p,q,ca,cb)
    metrics[k]=dict(amp=amp,frac=frac,va=va,da=da,off=off,Qx=Qx,Qy=Qy,Qd=Qd,sm=sm,sp=sp,sn=sn,pi=pi,pi0=pi0,u=u,v=v,to=to,GY=GY,GX=GX,GD=GD)
for key,v in SS['joint'].items():
    if key.endswith('_mm'):eq(v,mean(SS[z][key]for z in K))
    if key in ('windows','S_acted','empty_double_fallback'):assert v==sum(SS[z][key] for z in K)

arms=G['arms'];rat=G['ratios']
nine=['C|F0','CG|F0']+['N%d|F0'%j for j in range(1,7)]+['M1']
armlist=nine+['N6-1se','S|F0','M2','Sdonor|F0']
print('Arms vs C_eval: point [A95] x 06 07 08 joint')
for key in armlist:
    cells=[]
    for k in allk:
        assert set(arms[k])==set(armlist)
        v=arms[k][key];assert not v['undefined']
        if key in ['N6|F0','S|F0']:
            h={'N6|F0':'W4','S|F0':'W1'}[key]
            assert v['point']==P[k][h] and v['A95']==CI[k][h]
        cells.append(printE(v['point'])+ci(v['A95']))
    eq(arms['joint'][key]['point'],mean(arms[k][key]['point']for k in K))
    print(key,*cells)
for k in allk:
    a=arms[k];x=P[k]['W1']
    order=sorted(nine,key=lambda v:-a[v]['point'])
    out('direct',k,'best',order[0],'N6_rank',order.index('N6|F0')+1,'S-best C CG M1 1se donor M1-N6',
        *[x-a[v]['point']for v in [order[0],nine[0],nine[1],'M1','N6-1se','Sdonor|F0']],a['M1']['point']-P[k]['W4'])
print('Ratios 06 07 08 joint. Last is the equal-weight mean of ratios')
for tag in ['swap_donor','native_donor','swap_sign','native_sign','swap_rot','native_rot','H_over_E','Hcomb_over_E']:
    hs=[];cells=[]
    for k in K:
        r=rat[k][tag]
        if tag.startswith('H'):
            assert r['n']==5858
            val0,band=r['value'],r['ci95']
        else:
            assert r['state']=='defined' and not r['undefined_draws']
            if tag.endswith('_donor'):
                assert r['empty_pool']==0 and r['support']==[5858,5858]
            val0,band=r['point'],r['interval']
        hs.append(val0);cells.append(f'{val0:.6f}'+ci(band,4))
    z=rat['joint'][tag]
    eq(mean(hs),z['point']);assert not z['undefined']
    out(tag,*cells,z['point'],ci(z['band'],4))
tr=G['transfer'];diag=G['diagnostics'];direct=tr['directions'];terms=diag['directions']
assert not tr['missing_pairs'] and len(direct)==len(terms)==6 and len(diag['shared'])==3
H={};T={};E={};gs=[]
for s,b in combinations(K,2):
    pair=s+'-'+b
    z=diag['shared'][pair];n=SS[s]['windows']-SS[s]['empty_double_fallback']
    assert n==SS[b]['windows']-SS[b]['empty_double_fallback']
    out('pair',s[-2:],b[-2:],'rho_all repl within excluded same both_off eligible same/elig',*[z[l] for l in ('rank_all','rank_replaceable','rank_within','excluded','same','both_abstain')],n,z['same']/n)
for k in K:
    rows=[]
    for j in K:
        if j==k:continue
        key=j+'>'+k;z=direct[key];a=terms[key]
        hh=z['H'];g=z['mean']['value'];r=z['ratio']
        eq(g/hh,r);rows.append(r);gs.append(g)
        if k in H:eq(hh,H[k])
        H[k]=hh
        out('direction',j[-2:]+'>'+k[-2:],'gain',g,ci(z['mean']['P95']),'ratio',r,'win tie loss out in interaction',*[a[h] for h in ('win','tie','loss','out','in','interaction')])
    tt=tr['T'][k];eq(tt['point'],mean(rows));T[k]=tt['point']
    E[k]=hh/rat[k]['H_over_E']['value']
    out('target',k,'H T A98 implied_E',H[k],T[k],ci(tt['A98'],4),E[k])
eq(mean(E.values()),100*d,2.e-7)
out('joint H T meanG T_min max',mean(H.values()),mean(T.values()),mean(gs),min(x['ratio'] for x in direct.values()),max(x['ratio'] for x in direct.values()))

print('Cross-check old data from the stated rounded summaries. Gained mm relative to C unless labelled.')
pooled={}
for name,at,other in [('AB-W',28,9),('WF-W',31,16),('AB-N',34,None)]:
    m=row(734,at);assert m[0]==name
    B=float(m[1]);y,D,x,delta=map(float,m[3:7])
    eq(y+D,x)
    pooled[name]=(y,D,x,delta)
    if other:
        aa=list(map(float,row(754,other)[2:]))
        eq(aa[7],y);eq(aa[-1],x);eq(x-aa[8],float(m[11]))
        ee=row(754,other+13);eq(mean(map(float,ee[2:5])),float(ee[5]))
        dd=[row(754,i) for i in range(other+14,other+17)]
        h,T0,g=[mean(float(r[i]) for r in dd) for i in [3,4,5]]
        for i,vv in zip((2,3,5),(h,T0,g)):eq(float(row(754,other+18)[i]),vv)
        for r in dd:eq(float(r[3])*float(r[4]),float(r[5]),1e-8)
        out(name,'y x D N-train S-train S-C S-CG S-M1 S-best S-1se H T donor meanG',y,x,D,B+y-float(m[2]),B+x-float(m[2]),x-aa[0],x-aa[1],x-aa[8],x-max(aa[:9]),x-aa[9],h,T0,float(ee[5]),g)
    if name!='WF-W':
        i=19 if name=='AB-W' else 23
        rr=row(734,i);da,o=map(float,rr[5:7]);u,v=map(float,rr[14:16])
        eq(da+o,D);eq(o,v-u);eq(da-u,float(rr[-1]))
        for col in (2,3,4,5,6,14,15):eq(float(rr[col]),mean(float(row(734,j)[col])for j in range(i-3,i)))
        out(name,'DA O fixed S when A; free C-or-N6 fallback vs N6 lo hi; VA',da,o,da-u,da+v,max(0,D,da,o)-max(0,D))
    i={'AB-W':15,'WF-W':18,'AB-N':21}[name]
    a=row(1408,i);eq(float(a[3]),x);eq(float(a[7]),x/float(a[6]))
    out(name,'ceiling W1/EHC',x/float(a[6]))
oldgaps=[]
for i in (3,4,5,7,8,9,11,12,13):
    f=row(736,i)
    pi,sp,sn=map(float,f[4:7])
    eq(min(sp,sn)-pi,float(f[8]));oldgaps.append(float(f[8]))
print('Prior 9 min guaranteed margin',min(oldgaps))
for k in allk:
    m=metrics[k]
    z=P[k];a=m['da'];u=m['u'];v=m['v']
    eq(a+v,z['W2']+u)
    lower=min(m['sp'],m['sn'])-m['pi']
    out('DT',k,'min_margin Sfixed_vs_N6_lo hi W1_over_posX DA_given_A',lower,a-u,a+v,z['W1']/(z['W1']+SS[k]['h_S_mm']),a/m['pi0'])
    out('DT',k,'CminusS_lo CGminusS_lo (endpoints only); bestS-vs-C after OFF oracle',*[arms[k][arm]['A95'][0]-CI[k]['W1'][1] for arm in nine[:2]],z['W1']+u)
m=metrics['joint'];z=P['joint']
out('DT same-origin X positive and calibrated W1/Hc weak lower',z['W1']+SS['joint']['h_S_mm'],z['W1']/(100*d-z['B']))
out('DT +S +N6 increment-vs-C-or-other policy oracle',SS['joint']['p_mm'],SS['joint']['cost_improve_mm'])
out('DT W2 per eligible pooled, S and N6 gains per eligible',*[z[tag]*5858/3247 for tag in ('W2','W1','W4')])
pts=[P[k]['W2'] for k in K];mar=4.302652729749462*stat.stdev(pts)/math.sqrt(3)
out('DT W2 three-fit descriptive t2 only',mean(pts)-mar,mean(pts)+mar)
out('Checks',len(resid),'largest numerical discrepancy, incl. old rounded tables',format(max(resid),'.4g'))

print('Post hoc diagnostic. Ex-post C,N6,S chooser (locked S, no other actions). Compare to two fixed-form residual arms on identical baseline and support.')
for k in allk:
    s=SS[k];a=arms[k];z=P[k]
    xl=z['W1']+s['h_S_mm'];yl=z['W4']+s['h_N_mm']
    oracle=yl+s['p_mm']
    eq(oracle,xl+s['cost_improve_mm'])
    assert a['C|F0']['point']>oracle and a['CG|F0']['point']>oracle
    out(k,'pos_S pos_N maxCNS C_minus_max CG_minus_max CG_vs_native C(F0)_vs_native_minus_H',
        xl,yl,oracle,a['C|F0']['point']-oracle,a['CG|F0']['point']-oracle,a['CG|F0']['point']+z['B'],a['C|F0']['point']+z['B']-(H[k] if k in H else mean(H.values())))
print('Final',len(resid),'max_error',format(max(resid),'.4g'))
