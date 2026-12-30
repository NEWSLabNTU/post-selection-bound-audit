
import sys,json,glob,hashlib
from itertools import combinations
import numpy as np
T='/mnt/user-data/folders/task-5/'
K=T+'cl1329_keyan11/four_tables_28f/'
for f in('table2.py','extensions.py'): print('KERNEL',f,hashlib.sha256(open(K+f,'rb').read()).hexdigest())
print('[1] common-window AutoBot menu')
tot=round(471.5004022526*4972); lo=(tot-(1724*238+14))/3247; hi=(tot-(1724*14+238))/3247
h=np.log2; s=2.2689038194; print(' total',tot,'mean between %.4f and %.4f'%(lo,hi),' charge pp %.3f to %.3f'%(s*h(922.8395441946/hi),s*h(922.8395441946/lo)))
print(' smallest common menus: NDPNet/Wayformer 31, AutoBot 252 (table H) -> shorter menu per window is at least 31, so 15 draws are always inside it')
print('[2] Codex new example')
z=np.array([1.413675003,1.3130406834,2.318780089,.6597285732,.3821155767,2.3183067218,-1.065613856,.9971389261,.2397186236,.544940042]);t=np.array([.8313892961,.2546997875,1.6605169429])
C=np.array([[112,116,80,125,17,128,86,51,106,85,114,113],[107,109,107,86,16,109,106,35,73,107,107,109],[103,106,135,54,15,95,130,19,44,133,105,104]])
ix=np.array([0,1,2,3,3,4,5,6,6,7,8,9]);cl=np.repeat([0,1,2],4)
end=np.array([2.4781641214,2.230200008,4.7083533955,.6204315033,-.0636100921,4.7071870135,-3.6308319566,1.4518144685,-.4144778115,.337591251]);mid=np.array([-.7252517303,-.5549351888,-2.4826989848,.7410195705,1.2940130458,-2.5496002875,4.1598304232,.0707906249,1.5786814208,.9577353416])
Y=np.stack([end,mid,end]);T10=np.stack([C[:,ix==k].sum(1) for k in range(10)],1);n=T10.sum(1)
x=np.outer(n,T10.sum(0))/3247;V=np.sqrt(((T10-x)**2/x).sum()/3247/2)
print(' tier means',np.round((T10*Y).sum(1)/n,4),'layer means max err %.1e'%np.abs((T10*Y).sum(0)/T10.sum(0)-z).max(),'V %.5f min cell %d'%(V,T10.min()))
q=np.array([[C[i][cl==j]@Y[i][ix][cl==j]/C[i][cl==j].sum() for j in range(3)] for i in range(3)]);p=np.array([C[:,cl==j].sum() for j in range(3)])
print(' coarse',np.round(q[2]-q[0],3),'standardised %.3f'%(p@(q[2]-q[0])/3247))
e=T10.sum(0);sd=lambda v:np.sqrt(e@(v-e@v/3247)**2/3247)
print(' price: spread over layers, published means %.2f mm, his two ends %.2f mm (x%.2f), his middle %.2f mm; middle minus ends per layer'%(sd(z),sd(end),sd(end)/sd(z),sd(mid)),np.round(mid-end,1))
pl,ph=n[0]/3247,n[2]/3247;gap=t[2]-t[0]
print(' general trade-off, both ends equal in every layer: V x spread of the end values >= %.4f mm'%(gap/np.sqrt(2*(1/pl+1/ph))),'; his V x spread = %.4f'%(V*sd(end)))
for v in (.25,.125,.06,.03): print('   V %.3f needs spread >= %.1f mm'%(v,gap/np.sqrt(2*(1/pl+1/ph))/v))
w=e/3247;infl=lambda M:np.sqrt((w**2*(1/M[0]+1/M[2])).sum()/(1/n[0]+1/n[2]))
print('[3] cost of ten layers in band width, equal variance: his V=0.125 table x%.3f'%infl(T10))
print('[4] independent check of the 28F table-2 kernel on synthetic data')
sys.path.insert(0,K);import table2 as t2,extensions as ex
r=np.random.default_rng(20261228);Mo=t2.MODELS;S=t2.SEEDS;N=9;ids=tuple('w%d'%i for i in range(N));folds=tuple(int(i%5) for i in range(N))
legal={};elig={}
for m in Mo:
    L=[]
    for i in range(N):
        a,b=int(r.integers(1,4)),(0 if (m,i) in (('AutoBot',2),('Wayformer',5)) else int(r.integers(1,5)));L.append(tuple(('s%d'%x,'o%d'%y) for x in range(a) for y in range(b)))
    legal[m]=tuple(L);elig[m]=tuple(bool(k) for k in L)
gates=dict(zip(Mo,((True,True,True),(True,True,False),(True,False,True))))
com=tuple(k for i,k in enumerate(ids) if all(elig[m][i] for m in Mo));ref=t2.Reference(ids,folds,gates,legal,elig,com)
MM=r.integers(0,N,(40,N));pin=t2.draw_pin(MM);raw={};B={}
for m in Mo:
    bl=[]
    for j,sn in enumerate(S):
        rows=[]
        for i in range(N):
            E=float(r.uniform(50,300));er=tuple(float(max(0,E+v)) for v in r.normal(3,40,len(legal[m][i])));raw[m,j,i]=(E,er);rows.append(t2.Row(ids[i],folds[i],elig[m][i],legal[m][i],E,er))
        if not(m=='NDPNet' and j==0): rows=[rows[k] for k in r.permutation(N)]
        bl.append(t2.Seed(m,sn,gates[m][j],tuple(rows),pin if m=='NDPNet' else None))
    B[m]=tuple(bl)
got=json.loads(t2._overall(ref,B,MM,pin,True))
def best(g,b):
    g=np.maximum(0,np.array(g));b=min(b,len(g));return np.mean([max(c) for c in combinations(g,b)])
U=[i for i in range(N) if all(elig[m][i] for m in Mo)]
def val(m,i,b):
    o=[]
    for j in range(3):
        if gates[m][j]:
            E,er=raw[m,j,i];g=[E-v for v in er];o.append((E,best(g,len(g) if b is None else b)))
    return np.mean(o,0)
D=0
def cmp(o,num,den,sg=None):
    global D
    ser=[];ra=[]
    for idx in [U]+[[k for k in row if k in U] for row in MM.tolist()]:
        a=np.mean([num[k] for k in idx]);c=np.mean([den[k] for k in idx]);ser.append(a);ra.append(a/c)
    return np.array(ser),np.array(ra)
def chk(o,s):
    global D
    for k,v in(('mm',s[0]),('fraction_E',s[1])): D=max(D,abs(o[k]['point']-v[0]),*np.abs(np.array(o[k]['A95'])-np.quantile(v[1:],[.025,.975])))
cols={}
for m in Mo:
    en={i:val(m,i,None)[0] for i in U}
    for lab,b in(('H',None),('rm1',1),('rm3',3),('rm7',7),('rm15',15)):
        s=cmp(None,{i:val(m,i,b)[1] for i in U},en);cols[m,lab]=s;chk(got['models'][m][lab],s)
for a in Mo:
    for b in Mo:
        if a==b: continue
        g=got['pairs'][a+'-'+b]
        side=[cmp(None,{i:val(m,i,min(len(legal[a][i]),len(legal[b][i])))[1] for i in U},{i:val(m,i,None)[0] for i in U}) for m in(a,b)]
        chk(g['equal_budget']['left'],side[0]);chk(g['equal_budget']['delta'],(side[0][0]-side[1][0],side[0][1]-side[1][1]))
        for lab in('H','rm15'): chk(g['delta'][lab],(cols[a,lab][0]-cols[b,lab][0],cols[a,lab][1]-cols[b,lab][1]))
print(' common windows',len(U),'of',N,' largest absolute difference over points and bands %.2e'%D)
print('[5] independent check of the adjusted difference (tables 3 and 4)')
N=3000;n_=r.integers(32,90,N);st=r.integers(0,10,N);X=r.normal(0,5,(N,6))+np.outer(st,np.ones(6))*.1;mk=r.random(N)<.9;MM=r.integers(0,N,(60,N))
g=ex.evaluate(mk,n_,st,10,MM,X);tg=mk;f=np.bincount(st[tg],minlength=10)/tg.sum()
def con(idx):
    return sum(f[k]*(X[idx][(st[idx]==k)&(n_[idx]>=65)&mk[idx]].mean(0)-X[idx][(st[idx]==k)&(n_[idx]<=44)&mk[idx]].mean(0)) for k in range(10))
pt=con(np.arange(N));bt=np.array([con(row) for row in MM]);d=0
for i,m in enumerate(Mo):
    for j,a in enumerate(ex.CONTROLS): d=max(d,abs(g['by_model'][m][a]['point']-pt[2*i+j]),*np.abs(np.array(g['by_model'][m][a]['A95'])-np.quantile(bt[:,2*i+j],[.025,.975])))
for j,a in enumerate(ex.CONTROLS): d=max(d,abs(g['equal'][a]['point']-pt[[j,2+j,4+j]].mean()),*np.abs(np.array(g['equal'][a]['A95'])-np.quantile(bt[:,[j,2+j,4+j]].mean(1),[.025,.975])))
print(' largest absolute difference %.2e'%d)
