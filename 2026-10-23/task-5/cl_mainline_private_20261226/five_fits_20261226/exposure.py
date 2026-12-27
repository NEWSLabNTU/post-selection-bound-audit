"""Pooled slot accounting and conditional interpretation, not a new read or a paired interval."""
from pathlib import Path
from hashlib import sha256
from math import fsum
import sys
print('Python',sys.version,'stdlib. Units mm or counts. Original three fits, no random draws.')
def check(k,a,b,t=0):
    print(k,'observed',a,'expected',b,'tol',t)
    assert (a==b if t==0 else abs(a-b)<=t)
src=Path('cl1329_keyan11/b2_1226/look_item4b_02_done.txt').read_bytes()
check('summary sha256',sha256(src).hexdigest(),'ae4b29480ec46af141fa3a8c0179d3d61c23d87440cb7292b2d8a93fbf63f42b')
ls=src.decode('utf-8-sig').splitlines()
def fields(n):
    return dict(t.split('=',1) for t in ls[n-1].split() if '=' in t)
for name,layer,act,own,first in [('AutoBot',253,222,459,650),('NDPNet',243,126,333,640)]:
    z=fields(layer)
    nlow=sum(map(int,z['counts'].split(',')[:3]))
    R=list(map(int,z['replaceable_counts'].split(',')))
    L=sum(R[:3]); H=sum(R[3:])
    acts=[int(fields(act+k)['s_acting']) for k in range(3)]
    l=sum(max(0,v-H) for v in acts)
    h=sum(min(L,v) for v in acts)
    print(name,'capacity low outside low, per fit acts, low S min max',L,H,acts,l,h)
    net={}
    for arm in ('S','CG'):
        def total(ix):return fsum(int(fields(k)['n'])*float(fields(k)['inc:'+arm+'|F0']) for k in ix)*3
        net[arm]=total(range(first,first+3))
        own_inc=[float(t.split('inc_vs_cal=')[1].split()[0]) for t in ls if t.startswith('I4_ARM '+name+' own '+arm+'|F0 ')]
        check(name+' '+arm+' own row unique',len(own_inc),1)
        check(name+' '+arm+' all / own sum',total(range(first,first+10)),own_inc[0]*3*(L+H),1e-6)
    x=net['S'];y=net['CG']
    print('low total S CG, S net/act bounds, CG net/all, CG net/eligible',x,y,sorted((x/l,x/h)),y/(3*nlow),y/(3*L))
    if y<x<0:
        for c in (3*nlow,3*L):
            print('cap',c,'S fewer net losses per execution at least',x/l-y/c,'ratio at most',x/l/(y/c))
            print('equal amount per execution needs S count <=',c*x/y,'actual minimum',l)
            print('algebraic S-rate first term F_S*(mu_S-mu_CG), full denominator, lower bound', (x-l*y/c)/(3*5858),'fraction of low total difference at least',(x-l*y/c)/(x-y))
            print('symmetric mixture first term [(pS+pG)/2]*(muS-muG) over low diff at least using r=l/c',((1+c/l)*x-(1+l/c)*y)/2/(x-y))
print('These are marginal means over each own selected set. Do not read as a contrast on matched windows.')
