"""In T5, run python -IB cl_mainline_next_keyan11_20261218/bounds.py .
Only approved cell summaries, no sampling, no training, no studentized tests.
Signed full-weight contributions, mm. A is S's actual action flag in each seed.
R_A is a descriptive algebraic bound, never read as a measured column.
"""
from pathlib import Path
import csv, hashlib, io, json, sys
from math import isclose, fsum

T=Path(__file__).resolve().parents[1]
def txt(p):
    b=(T/p).read_bytes()
    print('source',p,hashlib.sha256(b).hexdigest())
    return b.decode('utf-8-sig')
def tsv(p):
    return list(csv.reader(io.StringIO(txt(p)),delimiter='\t'))[1:]
def same(a,b):
    assert isclose(a,b,rel_tol=0.,abs_tol=1.e-9),(a,b)
def fmt(*v):
    return ' '.join('%.9f'%x for x in v)
print('Python',sys.version.split()[0],'stdlib only. No randomness.')
ab=json.loads(txt('cl1323_arm241/RECEIPT_9679.json'))
wf=json.loads(txt('cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt').splitlines()[2].split(' ',3)[3])
dis=tsv('cl1303_keyan10_mainlines/paper/DISPLACEMENT.tsv')
bands=tsv('cl1303_keyan10_mainlines/paper/BANDS.tsv')
controls=tsv('cl1304_keyan10_execution/paper/CONTROL.tsv')
order=tsv('cl1329_keyan11/supp_w2/r2/W2_ORDERING_WOMD.tsv')
def DA(domain,key):
    v=[float(r[9]) for r in dis if r[:3]==[domain,key,'S-N6']]
    assert v and len(set(v))==1
    return v[0]
# Verify identities directly for all strict orderings, all ties, and S-off cases.
for x in (-4.,-1.,0.,2.,3.):
    for y in (-4.,-1.,0.,2.,3.):
        for active in ((0,1) if x==0 else (1,)):
            p=max(0,x-max(y,0))
            q=max(0,min(x,0)-y)
            hs=max(0,-x);hn=max(0,-y)
            a=max(0,x)-max(0,y);b=hn-hs
            same(p+q,max(x-y,0))
            same(hn-q,min(hs,hn))
            same(active*(x-max(0,y)),active*(x-y)-active*hn)
            same(active*(x-max(0,y)),(x-max(0,y))+(1-active)*max(y,0))
            same(active*a,a+(1-active)*max(y,0))
            same(active*b,b-(1-active)*hn)
            assert active*(x-max(0,y))<=p-hs
            assert active*(x-max(0,y))<=active*(x-y)-(hn-q)
print('WOMD seed D_A_lo D_A_hi a_A_lo a_A_hi b_A_lo b_A_hi R_A_lo R_A_upper_bound p-hS shared_damage')
for j,o in enumerate((ab,wf)):
    vals=[]
    for k,(v,g) in enumerate(zip(o['W2_side_mm'],o['gain_appendix_mm'])):
        w,a,b=v[3:]
        hs,hn,p,q,ca,cb,r=g[3:]
        assert v[:3]==g[:3]
        same(p-ca,a);same(q-cb,b);same(w,a+b);same(r,w-hn)
        sid=str(v[1][0]) if len(v[1])==1 else 'pool'
        z=order[4*j+k]
        assert z[:2]==[['AutoBot','Wayformer'][j],sid if k!=3 else 'mean']
        assert len(z)==16
        for x,y in zip((w,hs,hn,p,q,b,a,p,ca,q,cb,p+q,ca+cb,r),z[2:]):same(x,float(y))
        # u,vv are Y+ and Y- on S-off windows, respectively.
        # 0<=u<=p-a, 0<=vv<=q, Doff=vv-u. No division by action rate.
        if j==0:
            lo=hi=DA('WOMD',sid)
            off=w-lo
            ul,uh=max(0,-off),min(ca,q-off)
            vl,vh=ul+off,uh+off
        else:
            lo,hi=w-q,w+ca
            ul,uh=0,ca
            vl,vh=0,q
        assert min(uh-ul,vh-vl)>=-1.e-9
        same(r+uh,min(p-hs,hi-(hn-q)))
        numbers=[lo,hi,a+ul,a+uh,b-vh,b-vl,r+ul,r+uh,p-hs,hn-q]
        print(z[0],z[1],fmt(*numbers))
        vals.append(numbers)
    print('mean of seed-wise bounds (all three pass)',fmt(*(fsum(c)/3 for c in zip(*vals[:3]))))
print('nuPlan original 3-level weights. S-C, N_A-C, U-C, S-U, S-N_A, N_A-U, N off vs C, minimum S lead over fixed random mixtures of {C,N_A,U}')
ans=[]
for row in controls:
    if row[0]!='S-A-S':continue
    s,=[float(x[3]) for x in bands if x[:3]==['nuPlan held-out',row[1],'S-C-med']]
    d,=[float(x[3]) for x in bands if x[:3]==['nuPlan held-out',row[1],'S-N6']]
    da=DA('nuPlan held-out',row[1])
    su=float(row[2])
    u=s-su
    na=s-da
    same(na-u,su-da)
    same(s-d,na+(da-d))
    values=[s,na,u,su,da,na-u,da-d,min(s,su,da)]
    print(row[1],fmt(*values))
    ans.append(values)
assert len(ans)==4
for c in zip(*ans):same(fsum(c[:3])/3,c[3])
print('I 615.419642186 only an old-run proxy. Ceiling G in seconds from 64h quote with 2h close and 133.5 multiplier',fmt((62*3600-615.419642186)/133.5))
print('Identities and published aggregate comparisons OK.')
