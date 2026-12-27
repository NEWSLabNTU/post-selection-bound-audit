"""Approved aggregate only. One use of each summary row. No fitting, resampling or individual data."""
from pathlib import Path
from hashlib import sha256
from math import sqrt,fsum
import sys
def check(key, got, expect):
    print(key,'observed',got,'expected',expect)
    if got!=expect:raise SystemExit(2)
print('Python',sys.version.split()[0],'descriptive arithmetic; no new statistical intervals.')
src=Path(r'cl1329_keyan11/b2_1226/look_item4b_02_done.txt').read_bytes()
check('B3 sha256',sha256(src).hexdigest(),'ae4b29480ec46af141fa3a8c0179d3d61c23d87440cb7292b2d8a93fbf63f42b')
ls=src.decode('utf-8-sig').splitlines()
def fields(i):return dict(s.split('=',1) for s in ls[i-1].split() if '=' in s)
def col(i,c):
    ts=ls[i-1].split()
    t=next(j for j,s in enumerate(ts) if s.startswith(c+'='))
    l,h=ts[t+1].split('=')[1].split(',')
    assert ts[t+1].startswith('A95=')
    return float(ts[t].split('=')[1]),float(l),float(h)
names={'S':'inc:S|F0','CG':'inc:CG|F0','F':'inc:C|F0','N6':'inc:N6|F0','M1':'inc:M1','lead':'S-CG|F0'}
low=range(3)
mid=range(3,7)
high=range(7,10)
rest=range(3,10)
allk=range(10)
two=[low,rest]
ten=[[k] for k in allk]
five=['C','CG','F','N6','M1']
three=['C','CG','N6']
for m,ln,cnt,total,want in [('AutoBot',650,253,4972,[-1.113,-8.893,1.696,-3.276]),('NDPNet',640,243,3247,[1.022,-.175,-.165,.134])]:
    n=list(map(int,fields(cnt)['counts'].split(',')))
    e=list(map(int,fields(cnt)['replaceable_counts'].split(',')))
    check(m+' scene,eligible counts',(sum(n),sum(e)),(5858,total))
    f=[]
    for k in allk:
        check(m+' layer '+str(k),ls[ln+k-1].split()[:4],['I4B_LAYER',m,'v'+str(k),'n='+str(n[k])])
        r={u:col(ln+k,c) for u,c in names.items()}
        r['C']=(0.,0.,0.)
        b=col(ln+k,'B')
        r['P']=(-b[0],-b[2],-b[1])
        if abs(r['S'][0]-r['CG'][0]-r['lead'][0])>1e-10:raise SystemExit(2)
        f.append(r)
    def count(g):return sum(n[k] for k in g)
    def amt(g,a):return fsum(n[k]*f[k][a][0] for k in g)
    def choice(groups,arms):
        win=[max(arms,key=lambda a:amt(g,a)) for g in groups]
        return (amt(allk,'S')-fsum(amt(g,a) for g,a in zip(groups,win)))/sum(n),win
    vals={}
    for num,grp in [(1,[allk]),(2,two),(3,[low,mid,high]),(10,ten)]:
        for arms in [three,five,five+['P']]:
            v,win=choice(grp,arms)
            vals[num,len(arms)]=v
            print('%s groups=%d arms=%d S-minus-best per-all %+.9f'%(m,num,len(arms),v),'per-eligible',(round(v*sum(n)/sum(e),9) if len(arms)<6 else 'NA'),','.join(win))
    check('nested partitions monotone for 3,5,6', all(vals[x,r]>=vals[y,r]-1e-10 for x,y in [(1,2),(2,3),(3,10)] for r in [3,5,6]),True)
    a=vals[1,5];b=vals[2,5];c=vals[10,5]
    print(m,'S loss changing policy 1->2 %.9f 2->10 %.9f share from 2->10 %.4f%%'%(a-b,b-c,(b-c)/(a-c)*100))
    print(m,'fallback C/CG per all and per eligible', (amt(allk,'S')-amt(rest,'CG'))/sum(n),(amt(allk,'S')-amt(rest,'CG'))/sum(e))
    diff=[];floor=[];ceiling=[]
    for k,r in enumerate(f):
        winner=max(five,key=lambda a:r[a][0])
        diff.append(r['S'][0]-r[winner][0])
        lower=min(r['lead'][1],r['S'][1]-max(r[u][2] for u in five if u!='CG'))
        upper=min(r['lead'][2],r['S'][2]-max(r[u][1] for u in five if u!='CG'))
        floor.append(lower);ceiling.append(upper)
        print('%s v%d winner=%s S-best %+.8f endpoint envelope [%.8f,%.8f] original S-C [%.6f,%.6f] S-CG [%.6f,%.6f]'%(m,k,winner,diff[k],lower,upper,*r['S'][1:],*r['lead'][1:]))
    def wavg(x,g):return fsum(n[k]*x[k] for k in g)/count(g)
    for gname,g,target in zip(['low','mid','high','all'],[low,mid,high,allk],want):
        check(m+' '+gname+' S-best vs rounded incoming',round(wavg(diff,g),3),target)
        print('%s %s n=%d eligible=%d S-best %+.9f conditional rectangle [%.9f,%.9f] all-input-intervals-assumed no coverage statement'%(m,gname,count(g),sum(e[k] for k in g),wavg(diff,g),wavg(floor,g),wavg(ceiling,g)))
        print(m,gname,' '.join('%s %+.9f'%(u,amt(g,u)/count(g)) for u in ['F','CG','N6','M1','S','lead','P']))
    if m=='AutoBot':
        for u in ['N6','M1','CG']:
            for k in low:
                v,l,h=f[k][u]
                sd=(h-l)*sqrt(n[k])/3.92
                print('AB v%d %s mean %+.8f implied SD* %.8f opposing-side ceiling IF moments %.8f'%(k,u,v,sd,(sqrt(v*v+sd*sd)-abs(v))/2))
        d=amt(high,'lead')/count(high)
        h=sqrt(fsum((n[k]*(f[k]['lead'][2]-f[k]['lead'][1])/2)**2 for k in high))/count(high)
        print('AB high Gaussian approx only',d-h,d+h)
# Identical scene means, same three seed means. Not an empirical microdata reconstruction.
base=[[-.075]*3,[-.075]*3]
opp=[[x+t*dx for x,dx in zip(b,[9,-9,0])] for t,b in zip([1,-1],base)]
avg=lambda t:[round(fsum(z)/len(z),9) for z in t]
print('Algebra-only example',opp)
check('scene averages',avg(opp),avg(base))
check('fit averages',avg(zip(*opp)),avg(zip(*base)))
for B,S,T,J in [(9,10,8,7),(10,9,8,8)]:
    print('hypothetical B S T J',B,S,T,J,'H',B-S,'I',T-J)
    check('identity H',(B-T)+(T-J)-(S-J),B-S)
print('All internal checks passed; no model output inferred.')
