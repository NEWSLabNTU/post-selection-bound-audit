"""Recompute lower bounds from approved aggregate columns only, floating values as printed."""
from pathlib import Path
import hashlib, statistics, sys
p=Path(__file__).resolve().parents[1] / 'cl_mainline_five_models_20261222\\COMPARE.txt'
b=p.read_bytes()
assert hashlib.sha256(b).hexdigest()=='53cfaa19494edb67897d4a04b54845b6a3676dbe24a718d750f6ae66ec6d61fc'
rows=b.decode('utf-8-sig').splitlines()
print('CPython',sys.version.split()[0], 'stdlib. Aggregates rounded to 1e-9 mm on input. No resampling.')
print('cell W4 W2 W1 x_pos x_neg y_pos y_neg Cplus p ca max_0_X_Y Xpos_minus_W4 cap_fraction')
for n,l in [(6,28),(10,31),(14,34)]:
    key,kind,gy,gx,gd,cp,cm,*res=rows[n-1].split()
    parts=rows[l-1].split()
    assert parts[0]==key and kind=='mean'
    w,d,s=map(float,parts[3:6])
    gy,gx,gd,cp,cm=map(float,(gy,gx,gd,cp,cm))
    xp,xm=(gx+s)/2,(gx-s)/2
    yp,ym=(gy+w)/2,(gy-w)/2
    p,ca=xp-cp,yp-cp
    best=xp+yp-cp
    assert min(xp,xm,yp,ym,p,ca,cp,cm)>0 and abs((gx+gy-gd)/2-cp-cm)<3e-9
    assert abs(s-w-d)<3e-9 and abs(p+ym-ca-xm-d)<3e-9
    assert abs((best-yp)-p)<3e-9 and abs((xp-w)-(d+xm))<3e-9
    print(key,*['%.10f'%a for a in (w,d,s,xp,xm,yp,ym,cp,p,ca,best,xp-w,s/xp)])
print('Toy, each window weight 1/2, observed S always abstains. H_C values permuted relative to Y.')
for name,H in [('same',(10,0)),('disjoint',(0,10))]:
    Y=(10,0)
    E=statistics.mean
    pos=lambda x:max(x,0.)
    o=E(pos(h-pos(y)) for h,y in zip(H,Y))
    q=E(pos(y-h) for h,y in zip(H,Y))
    miss=E(H)
    assert o-q-miss==-E(Y)
    print(name,'EH EY W2 omega direct_only missed',E(H),E(Y),-E(Y),o,q,miss)
