"""Only two published cell summaries. Counts pooled over fits, estimates never treated as raw data."""
from pathlib import Path
from hashlib import sha256
from math import fsum
import sys
print('Python',sys.version,'stdlib. No random draws nor fitting. All effects in mm.')
def check(k,a,b,t=0):
    print(k,'observed',a,'expected',b,'tol',t)
    assert (a==b if t==0 else abs(a-b)<=t)
src=Path('cl1329_keyan11/b2_1226/look_item4b_02_done.txt').read_bytes()
check('summary sha256',sha256(src).hexdigest(),'ae4b29480ec46af141fa3a8c0179d3d61c23d87440cb7292b2d8a93fbf63f42b')
ls=src.decode('utf-8-sig').splitlines()
def row(n,pfx):
    s=ls[n-1].split()
    assert s[:len(pfx)]==pfx
    return {k:v for f in s if '=' in f for k,v in [f.split('=',1)] if k!='A95'}
for name,layer,act,own,first in [('AutoBot',253,222,459,650),('NDPNet',243,126,333,640)]:
    a=row(layer,['I4B_LAYERS',name])
    N=[int(x) for x in a['counts'].split(',')]
    R=[int(x) for x in a['replaceable_counts'].split(',')]
    M=sum(R); L=sum(R[:3]); W=sum(N[:3])
    check(name+' full support',sum(N),5858)
    S=[]
    print('Ranges by original S act flag or row. Fit, active, eligible, eligible low, min, max, min/max % over eligible low')
    for j in range(3):
        z=row(act+j,['I4_RATE',name,str(20261006+j)])
        check('own support',int(z['replaceable']),M)
        b=int(z['s_acting'])
        l=max(0,b-(M-L)); h=min(b,L)
        S.append((b,l,h))
        print(name,j+6,b,M,L,l,h,round(100*l/L,5),round(100*h/L,5))
    b,l,h=map(sum,zip(*S))
    check('own sact',b/(3*M),float(row(own,['I4_Q',name,'own'])['sact']),1e-12)
    print(name,'pool num bounds',l,h,'low eligible',3*L,'all low',3*W,'eligible low range',l/(3*L),h/(3*L),'whole low range',l/(3*W),h/(3*W))
    vs=[]
    for i in range(10):
        rec=row(first+i,['I4B_LAYER',name,'v'+str(i)])
        check('v'+str(i)+' counts',int(rec['n']),N[i])
        cg,s,y=[float(rec['inc:'+x+'|F0']) for x in ['CG','S','N6']]
        check('paired S-CG',s-cg,float(rec['S-CG|F0']),2e-12)
        vs.append((cg,s,s-cg,s-y))
    def parts(ix):
        n=sum(N[k] for k in ix);nr=sum(R[k] for k in ix)
        c=[fsum(N[k]*vs[k][i] for k in ix) for i in range(4)]
        print(name,ix,'n',n,'eligible',nr,'CG S S-CG S-N6')
        for scale,t in [('contribution',sum(N)),('conditional_all',n),('conditional_eligible_if_zero_elsewhere',nr)]:
            print(' ',scale,*(round(x/t,10) for x in c))
        return [x/sum(N) for x in c]
    low=parts(range(3));rest=parts(range(3,10));total=parts(range(10))
    for k in range(4):check('rejoin',low[k]+rest[k],total[k],1e-12)
    print(name,'low - rest conditional all S-N6',low[3]*sum(N)/W-rest[3]*sum(N)/(sum(N)-W))
    print(name,'S minus fixed CG with low switched off (all, eligible)',total[1]-rest[0],(total[1]-rest[0])*sum(N)/M)
    print(name,'S minus CG BOTH off low (all, eligible)',rest[2],rest[2]*sum(N)/M)
    print(name,'rest S-CG positive / negative by layer over full N',*(fsum(N[i]*v[2] for i,v in enumerate(vs) if i>=3 and v[2]*d>0)/sum(N) for d in (1,-1)))
    print(name,'v0-v2 raw increments CG S and bands')
    for k in range(3):
        toks=ls[first+k-1].split()
        print(k,*(toks[i]+' '+toks[i+1] for i,token in enumerate(toks) if token.startswith(('inc:S|','inc:CG|'))))
print('20 rows. No gate by speed joint records, no new interval, no comparisons on private files.')
