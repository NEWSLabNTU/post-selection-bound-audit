"""Independent verification of returned mathematical claims against pre-existing rounded tables, no new reads of experiments."""
from pathlib import Path
import hashlib, sys, json, itertools, math, re
from decimal import Decimal as D
root=Path(__file__).resolve().parents[2]
pins={"uans":["cl_mainline_private_20261226/transfer_scale_20261226/ANSWER.md","8ff70ff545fbc0a90c2650bf89b850a03b69f8cf5a4bc3448b7faa2b66f37b2b"],"uuse":["cl_mainline_private_20261226/transfer_scale_20261226/records/usage.json","e146e7c1557bcc6be0d1577db4e008a4620c9c155dbfede17f692fb56210bdff"],"ucall":["cl_mainline_private_20261226/transfer_scale_20261226/records/call01.txt","0b8fe96d444b577dfc1f9e87f52c8b896c5988df881e8189522232b25237cdac"],"uqu":["cl_mainline_private_20261226/transfer_scale_20261226/QUESTION.md","959a0419771b9c567c5e8e9c69bbbc47cb6de2dedfde97b1cf04c16d48ecbb20"],"ureq":["cl_mainline_private_20261226/transfer_scale_20261226/records/request.json","37dc93cb2f182944add27e8156b5827c0da0edc200714b05ac6954c49301e2f3"],"dp1":["cl1329_keyan11/deep_1225/deliv/DELIV_DEEPEN_B1_20261225_r2.md","8697b91d81cda55430df8358894a3c4fd7c68e27e8fc25acf2460b8d3f284463"],"b2a":["cl1329_keyan11/b2_1226/deliv/B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md","c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9"],"ucrosspy":["cl1329_keyan11/b2_1226/b2_sec2_01.py","91014508b0067aa1f3616b367db0b20c947aeaab8a25c98002dc0655bc3923b4"],"u2cross":["cl1329_keyan11/b2_1226/deliv/B2_BATCH1_NULL_SEC2_ANSWERS_20261226.md","b37f7d35c815eee92b291cdba9d053735224c3f2de0f3fe47ba6fa5ab6282dd1"],"B":["cl_mainline_board_dense_20261222/codex_science_20261226/MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"],"upr":["cl_mainline_private_20261226/transfer_scale_20261226/PRIOR.md","6833fb073a2a9b669a277d9ca03644c0dab112c0e72ba5b7ea57298be09b4ffd"],"uprs":["cl_mainline_private_20261226/transfer_scale_20261226/records/prior_seal.txt","3dc555264ea40f32bcc0e35b78316c248434a49c255850deea9335617fc6f335"]}
print(sys.version)
def ck(t,a,b):
    print(t,'observed',a,'expected',b)
    if a!=b:raise ValueError(t)
d={}
for k,(f,h) in pins.items():
    p=(root/f).read_bytes()
    ck(k,hashlib.sha256(p).hexdigest(),h)
    d[k]=p.decode('utf-8-sig')
a,b=json.loads(d['uuse']),json.loads(d['ureq'])
for p in (a,b):
    ck('model',p['model'],'gpt-6.3-astra')
    ck('limit',p['max_output_tokens'],120000)
    ck('effort',p['reasoning']['effort'],'max')
ck('request text identity',b['input']==d['uqu'],True)
ck('final state',a['status'],'completed')
ck('outgoing attempts logged',d['ucall'].count('written one_request.lock'),1)
ck('receipt',d['ucall'].count('HTTP 200'),1)
print('usage',a['usage'])
def line(k,i):return d[k].splitlines()[i-1]
def cols(k,i):return [x.strip() for x in line(k,i).replace('−','-').split('|')[1:-1]]
def first(s):return D(re.findall(r'[+-]?\d+(?:\.\d+)?',s)[0])
e=D('.0005')
for name,l0,ln,lv,la,ls,lb in [('AutoBot',127,138,145,148,134,26),('Wayformer',128,144,147,149,0,27),('NDPNet',126,132,143,150,132,29)]:
    C=D(cols('dp1',l0)[2])
    M={}
    for i in range(ln,ln+6):
        l=cols('dp1',i)
        x,y=map(int,re.findall(r'\d+',l[1]))
        M[x,y],M[y,y]=first(l[3]),D(l[2])
    val=cols('b2a',lv)
    V,V3,V7,U=map(first,(val[2],val[3],val[4],val[6]))
    I=(6,7,8)
    F=sum(v for (i,j),v in M.items() if i!=j)/6
    J=[];ratio=[];wins=0;price=[]
    for i in I:
        h=M[i,i]
        L=3*C-sum(M[j,j] for j in I if j!=i)
        J.append(L)
        conservative=L-5*e
        ratio.append(conservative/(h+e))
        a=sorted(M[j,i] for j in I if j!=i)
        wins+=int(conservative>a[-1]+e)
        price.append([D(0),a[0]-e,a[1]-e])
        print('fit',name,i,'L',L,'safe',conservative,'safe share',round(ratio[-1],7),'best incoming',a[-1],'min excess',conservative-a[-1]-e)
    ck(name+' Astra three L',J,[D(v) for v in cols('uans',la)[1:]])
    ck('positive',min(J)-5*e>0,True)
    print('certainly above best singleton incoming each target (sufficient count)',wins)
    # To cover k of the two incoming transfers to a given target, V_target costs at least kth smallest.
    bounds=[min(sum(price[i][v[i]] for i in range(3)) for v in itertools.product(range(3),repeat=3) if sum(v)==k) for k in range(7)]
    cost=3*(V+e)
    best=max(i for i,p in enumerate(bounds) if p<=cost)
    print('V budget upper, min cost per number covered, min number above V',name,cost,bounds,6-best)
    print('raw transfer minus random1, random3, random7, 2*V, 3*V',name,F-V,F-V3,F-V7,F-2*V,F-3*V)
    if ls:
        Y=first(cols('b2a',ls)[2])
        w1=first(cols('B',lb)[4])
        print('fixed proposal interaction W1-Y, random V-Y, break-even a for b=0 and b for a=1',name,w1-Y,V-Y,Y/V,(V-Y)/(V-U))
ck('pair denominator','rt(q[\'gsumK\'], q[\'hbK\'])' in line('ucrosspy',423),True)
ck('same numerator, separate full denominator',"rt(z['common'], z['sep'])" in line('ucrosspy',438),True)
K=[D(0)]*3
N=['NDPNet','AutoBot','Wayformer']
ret=[]
for i in (113,115,117):
    l=cols('u2cross',i);a,b=l[0].split(' → ')
    K[N.index(a)]+=D(l[3]);K[N.index(b)]+=D(l[4])
    ret.extend([first(l[2]),first(cols('u2cross',i+1)[2])])
line120=line('u2cross',120)
nom=[D(v) for v in re.findall('0[.]\\d+',line120)]
print('3way ratios read',nom,'K',K)
b,a,rounded_repeat,*r=nom
ck('3 weights',len(r),3)
# Allow one unit of last displayed digit as error even if rounding by truncation.
d3=D('.001');d4=D('.0001')
base=min(2*(b-d4)*(ri-d3)/(ki+2*d3) for ki,ri in zip(K,r))
# Bound the pair denominator by the affine majorant joining AutoBot and Wayformer.
slope=(K[2]-K[1])/(r[2]-r[1])
lineK=lambda x:K[1]+slope*(x-r[1])
ck('majorant slack nonnegative',all(lineK(x)>=y-D('1e-20') for x,y in zip(r,K)),True)
kcap=lineK((a+d4)/(b-d4)+d3)+2*d3
bound=2*(a-d4)/kcap
verts=[]
for edge in [(a-d4)/(b+d4)-d3,(a+d4)/(b-d4)+d3]:
    for i,j in itertools.combinations(range(3),2):
        u=(edge-r[j])/(r[i]-r[j])
        if 0<=u<=1:verts.append(u*K[i]+(1-u)*K[j]+2*d3)
verts += [k+2*d3 for k,v in zip(K,r) if (a-d4)/(b+d4)-d3<=v<=(a+d4)/(b-d4)+d3]
ck('affine maximum matches vertex enumeration to 1e-20',abs(max(verts)-kcap)<D('1e-20'),True)
print('aggregate lower even without ratio_full',base,'using ratio_full as well',bound,'denominator cap',kcap,'slope',slope,'direction upper',max(ret)+d3)
# Independent counterexample of the reviewer, lines 337-363. Analytic first/second moment bounds.
N=304;d=D('.4');c=D('.8')
m1=(1+2*d+c+300*D('.3'))/N
m2=(1+2*d+c+100*D('.9'))/N
ck('equal V U',m1,m2)
mu=D(100)**3/N**2
print('random relabeling, dispersed upper',D('.6')+D('.4')*12/N,'concentrated lower',D('.9')*mu/(1+mu),'observed',c,'V=U=',m1)
ck('strict opposite sides',D('.6')+D('.4')*12/N<c<D('.9')*mu/(1+mu),True)
print('RESULT: PASS')