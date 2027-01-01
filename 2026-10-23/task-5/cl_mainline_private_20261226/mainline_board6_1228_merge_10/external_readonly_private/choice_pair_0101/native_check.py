"""From T5 run python -IB -X utf8 cl_mainline_private_20261226/mainline_board6_1228_merge_10/external_readonly_private/choice_pair_0101/native_check.py
Two WOMD aggregate rows, no nuPlan experiment or raw scores. Pure stdlib, no draws.
"""
from pathlib import Path
import sys, re, hashlib
from decimal import Decimal as D
from fractions import Fraction as F

f=Path('cl1329_keyan11/b2_1226/look_item4_03_done.txt')
print('Python', sys.version.split()[0], 'no random numbers')
print(f,hashlib.sha256(f.read_bytes()).hexdigest())
src=f.read_text(encoding='utf-8-sig')
for model,n in [('AutoBot',4972),('NDPNet',3247)]:
    assert 'I4_CELL %s gates=111 own=%d '%(model,n) in src
    vals={}
    for domain in ['own','all']:
        triples=re.findall(r'^I4_IO '+model+' '+domain+r' (io_[coa])=(\S+) A95=([^,]+),(\S+) ',src,re.M)
        assert len(triples)==3
        vals[domain]={k:tuple(map(D,(g,l,h))) for k,g,l,h in triples}
    assert set(vals['own'])=={'io_c','io_o','io_a'}
    assert all(abs(float(t[0]*n/5858-vals['all'][k][0]))<1e-10 for k,t in vals['own'].items())
    (p,pl,ph),(r,rl,rh),(a,al,ah)=(vals['own'][k] for k in ('io_c','io_o','io_a'))
    out,inside=r-a,p-r
    assert out+inside==p-a
    print(model, n, 'native only. P R A',p,r,a)
    print('R-A',out, 'P-R',inside,'P-A',p-a)
    print('order-specific shares, %',float(100*out/(p-a)), float(100*inside/(p-a)))
    print('lower minus upper marginal endpoints only, not paired CIs',rl-ah,pl-rh,pl-ah)

print('Hand examples in artificial units, chosen pair is (0,0); same multiset on both menus')
for M in [[[3,1],[-6,2]],[[3,1],[2,-6]]]:
    p=F(M[0][0]);a=F(sum(map(sum,M)),4);r=F(sum(M[0]),2);c=F(M[0][0]+M[1][0],2)
    j=p-r-c+a
    assert sorted(M[0]+M[1])==[-6,1,2,3] and (p,r,a)==(3,2,0)
    assert p-a==(r-a)+(p-r)==(c-a)+(p-c)==(r-a)+(c-a)+j
    assert (r-a)-(p-r)==r-c-j and (p-c)-(c-a)==r-c+j
    print('P R A C J R-C',p,r,a,c,j,r-c)
    assert all(4-g>=0 for row in M for g in row)
for d,dm in [(-1,-4),(3,5)]:
    assert d+(r-d)+(p-r)==p
    assert (d-dm)+((r-d)-(a-dm))==r-a
    print('D Dmean deletion advantage, refill advantage, row advantage',d,dm,d-dm,(r-d)-(a-dm),r-a)
print('Same raw deletion errors for residuals +/-1. Translate each by +0.5')
print([abs(F(t)+F(1,2)) for t in (1,-1)])
