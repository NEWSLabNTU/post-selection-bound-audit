from pathlib import Path
from hashlib import sha256
from decimal import Decimal as D
import re
def compare(k,x,r):
    print('check',k,'observed',x,'expected',r)
    if x!=r:raise ValueError(k)
def take(p,h):
    b=Path(p).read_bytes()
    compare(p,sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def row(t,i):return [v.strip() for v in t[i-1].strip(' |').split('|')]
def first(text):return D(text.split()[0].replace('−','-'))
r=take(*["cl1329_keyan11/b2_1226/deliv/B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md","c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9"])
z=take(*["cl1329_keyan11/deep_1225/deliv/DELIV_DEEPEN_B1_20261225_r2.md","8697b91d81cda55430df8358894a3c4fd7c68e27e8fc25acf2460b8d3f284463"])
for k,name in enumerate(('NDPNet','AutoBot','Wayformer')):
    triple=row(z,126+k)
    compare(name+' table1',triple[0],name)
    C=D(triple[2])
    HH={};row_s={};F=[]
    for i in range(132+k*6,138+k*6):
        item=row(z,i)
        compare(str(i),item[0],name)
        src,dst=item[1].split('→')
        HH[dst]=D(item[2]);row_s.setdefault(src,[]).append(first(item[3]))
        F.append(first(item[3]))
    compare('3 seeds',(len(HH),len(row_s),len(F)),(3,3,6))
    H=sum(HH.values())/3
    meanF=sum(F)/6
    rows={s:(HH[s]+sum(row_s[s]))/3 for s in row_s}
    Q=max(rows.values())
    print('BEST SOURCE',name,'H Q C H-C C-Q (C-Q)/(H-Q) 2C-H-Q marginAfterDisplayAllowance',H,Q,C,H-C,C-Q,(C-Q)/(H-Q),2*C-H-Q,2*C-H-Q-D('.004'))
    print('percent full headroom for fixed, common, transferred',100*Q/H,100*C/H,100*meanF/H)
    for group in (0,1):
        e=row(r,143+2*k+group)
        compare('tableE',e[0],name)
        u=first(e[6])
        print('UNIFORM',name,e[1],'mean Ppos perfectVeto m3',u,first(e[7]),first(e[2]),first(e[3]))
        if k==2:continue
        d=row(r,132+2*k+group)
        compare('tableD',d[:2],e[:2])
        s,o,v=map(first,d[2:5])
        gate=v-u
        out=o-v
        inc=s-o
        compare('add',gate+out+inc,s-u)
        print('ORDER',name,e[1],'proposal outgoing uniformGate uniformAll',s,o,v,u,'net gate out in within gate/total modified-minus-perfectly-vetoed-single-random',s-u,gate,out,inc,s-v,gate/(s-u),s-first(e[2]))
print('RESULT: PASS')