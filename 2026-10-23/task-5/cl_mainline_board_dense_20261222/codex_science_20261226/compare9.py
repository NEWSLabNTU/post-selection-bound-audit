"""Local, published aggregate cells only. Python 3, standard library. No sampling."""
from pathlib import Path
import hashlib, sys, math
from collections import Counter
here=Path(__file__).resolve().parent
root=here.parents[1]
P={25: ('cl1332_mtr_nuplan_118\\exec\\REPORT_MTR_NUPLAN_DEV_PREP_20261225.md', '29b6448e70a2f15e63d5b03917f9922bb6342a7e0ead32ac74fb9d10ea43b1b3'), 26: ('cl1329_keyan11\\b2_1226\\deliv\\B2_BATCH1_NULL_SEC2_ANSWERS_20261226.md', 'b37f7d35c815eee92b291cdba9d053735224c3f2de0f3fe47ba6fa5ab6282dd1'), 27: ('cl1329_keyan11\\b2_1226\\deliv\\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md', 'c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9'), 28: ('cl1329_keyan11\\deep_1225\\sec4\\deliv\\DELIV_SEC4_20261226_r4.md', 'd89388875b31763a09f91fcb7fbbe91cd49a1a4342097dab4fbf200faef2e013')}
print('Python',sys.version.split()[0],'stdlib, no draws. python -IB -X utf8',Path(__file__).resolve().relative_to(root))
data={}
for k,(n,digest) in P.items():
    b=(root/n).read_bytes()
    assert hashlib.sha256(b).hexdigest()==digest
    data[k]=b.decode('utf-8-sig').splitlines()
    print(k,n,digest)
def cols(k,l):
    s=data[k][l-1].strip()
    assert s.startswith('|')
    return [x.strip() for x in s.strip('|').split('|')]
def f(x):
    return float(x.replace('−','-').replace(',','').split()[0].split('（')[0])
def v(k,l,c):
    return f(cols(k,l)[c])
def near(a,b,tol=.00151):
    assert abs(a-b)<tol, (a,b,tol)
names=('NDPNet','AutoBot','Wayformer')
print('A Point contrasts from C27 own replaceable windows. CG and C are distinct. kappa from full population.')
for j,m in enumerate(names):
    z=59+j*18
    assert cols(27,z)[0]=='S' and cols(27,z+11)[0]=='CG(F0)'
    w2,scg=v(27,z+8,4),v(27,z+11,4)
    s,n,cg=(v(27,z+i,2) for i in [0,8,11])
    near(s-n,w2)
    near(s-cg,scg)
    near(cg-n,w2-scg,.00201)
    k=(v(27,z+10,1)-v(27,113+2*j,4))/v(27,113+2*j,3)
    print(f'{m} S-N6={w2:.3f} S-CG={scg:.3f} CG-N6 from difference={w2-scg:.3f} kappa={k:.6%}')
a,b=(v(27,l,2) for l in (186,187))
x=v(27,88,4)
xA=25.96-25.12  # C01:185-186, two decimals, not a full precision paired estimate
xB=((a+b)*x-a*xA)/b
tolB=((a+b)*.0005+a*.01)/b
assert a+b==4972 and a==3247
print(f'AutoBot common CG-N6={v(27,186,6)-xA:.3f}, remaining S-CG={xB:.6f} with rounding +/-{tolB:.6f}, remaining CG-N6={v(27,187,6)-xB:.6f}')
print('B Fallback R: use N6 on F else S. mm, all groups zero extended. DI1=DA-(R-W4), DI2=W1-O-R.')
for j,m in enumerate(names):
    out=[]
    for ii,(l,r) in enumerate([(69+2*j,[174,177,180][j]),(70+2*j,[173,175,179][j])]):
        assert cols(26,l)[0].startswith(m) and cols(27,r)[0]==m and cols(27,r)[2]=='N6'
        N=v(26,l,2)
        da,o,w2=(v(26,l,k) for k in (3,4,5))
        R,s,n=(v(27,r,k) for k in (3,4,5))
        B=R-n
        di=da-B
        di2=s-o-R
        near(w2,s-n)
        near(w2,da+o)
        near(di,di2,.00251)
        near(B+di+o,w2)
        out.append([B,di,di2,o,R,s,n])
        print(f'{m} n={N:.0f} R={R:.3f} B={B:.3f} DI1={di:.3f} DI2={di2:.3f} O={o:.3f} R-S={R-s:.3f} R-max(S,N)={R-max(s,n):.3f} W2={w2:.3f}')
    for own,allv in zip(*out):
        near(own*v(26,69+2*j,2)/5858,allv,.00301)
for j in range(12):
    r=cols(28,130+j)
    assert f(r[3])==f(r[4]) and f(r[6])==0 and f(r[7])==0
print('C27+C26 flags crosscheck C28:130-141 exact and nonzero counts coincide for both arms in 2 models, Wayformer proxy only.')
print('C Tertile gradients and gap of W2 across bands. No paired intervals for these gradients.')
for j,m in enumerate(names):
    i=188+3*j
    assert sum(v(27,l,2) for l in [i,i+1,i+2])==v(26,69+2*j,2)
    for l in range(i,i+3):
        near(v(27,l,7),v(27,l,5)+v(27,l,6))
    h,w,d,s=[v(27,i+2,c)-v(27,i,c) for c in (4,5,6,7)]
    near(s,d+w,.00301)
    vals=' '.join(f'{v(27,l,6):.3f}' for l in range(i,i+3))
    print(f'{m} W2=({vals}); large minus small: H={h:.3f} W4={w:.3f} W2={d:.3f} W1={s:.3f}')
print('D Native, optional: H all, M max displacement, P seven geometric representatives plus stay, U_m random m plus stay.')
for j,m in enumerate(names):
    i=21+9*j
    H,M,P7=[v(26,l,4) for l in [i,i+3,i+6]]
    assert v(27,114+2*j,5)==H and cols(26,i)[0]==m
    r=144+2*j
    u1,u7,u15=[v(27,r,c) for c in (2,4,5)]
    assert 0<=u1<=u7<=u15<M<=P7<=H
    print(f'{m} H={H:.3f} M={M:.3f} M/H={M/H:.5%} P={P7:.3f} P/H={P7/H:.5%} U1={u1:.3f} U7={u7:.3f} U7/H={u7/H:.5%} U15={u15:.3f} P-U7={P7-u7:.3f} H-P={H-P7:.3f}')
    for k in range(3):
        H0,M0,P0=[v(26,l+k,3) for l in [i,i+3,i+6]]
        assert 0<=M0<=P0<=H0<H
        amt=M-M0
        rest=(H-M)-(H0-M0)
        near(H-H0,amt+rest,1e-10)
        print(f'  {cols(26,i+k)[2]} H-H0={H-H0:.3f} M-M0={amt:.3f} rest={rest:.3f} ratio={amt/(H-H0):.5%} P0/H0={P0/H0:.5%}')
    if j<2:
        switched,unchanged=(v(27,165+2*j,c) for c in (2,3))
        near(H,switched+unchanged)
        assert P7-u7-switched>0
        print(f'  switched H share={switched/H:.5%}; lower bound for P-U7 from windows whose full winner did not switch: {P7-u7-switched:.3f} (display precision)')
print('E AutoBot 15 folds. Recompute submitted inner winners among eight arms at table precision.')
tau=[]
wins=[]
margins=[]
for i in range(15):
    p,q=cols(27,204+i),cols(27,226+i)
    assert p[:2]==q[:2]
    ls,ts=p[2].split('，')
    lg,tg=p[3].split('，')
    assert float(ls)>float(lg)
    tau.append(float(ts) if ts!='NA' else None)
    vs=list(map(float,q[2:10]))
    o=sorted(vs,reverse=True)
    margins.append(o[0]-o[1])
    assert o[0]>o[1] and cols(27,224)[vs.index(o[0])+2]==q[11]
    wins.append(q[11])
print('S scale > CG scale 15/15. tau NA',tau.count(None),'tau<1',sum(x is not None and x<1 for x in tau),'max',max(x for x in tau if x is not None))
print('inner winners',dict(Counter(wins)), 'margins < 1',sum(x<1 for x in margins))
print('F Synthetic: e=5, x=2, d=1. gain x+d minus gain x; S scores at lambda=1 and 2 for b=1,d=1.6.')
print('stack',abs(5-2)-abs(5-2-1),'reverse',abs(5-2-1)-abs(5-2),'scores',*[round(k-abs(k-1.6),3) for k in (1,2)])
print('G Development ordering sensitivity. Bounds on equal-window averages, with common base. Input maxima rounded up conservatively.')
for l,token in [(146,'143,158'),(150,'22 个'),(151,'8 窗'),(152,'最大 4.6'),(153,'最大 394'),(154,'15 窗'),(155,'10 窗')]:
    assert token in data[25][l-1]
print(f'07: switches {22/143158:.6%} of actions. all <= {(8*395+7*4.7+85)/100:.3f} mm; non-switching menu <= {(10*4.7+90)/100:.3f} mm.')
print('PASS: published-cell arithmetic, signs, support crosschecks only. No raw rows, refitting, or interval reconstruction.')
