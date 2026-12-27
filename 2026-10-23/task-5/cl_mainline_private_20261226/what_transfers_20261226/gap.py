from pathlib import Path
from hashlib import sha256
from itertools import product
from fractions import Fraction as Q
import sys
print(sys.version)
r=Path(__file__).resolve().parent
def lines(p,expected):
 data=p.read_bytes()
 h=sha256(data).hexdigest()
 print(p.name,"observed",h,"expected",expected,flush=True)
 if h!=expected:raise SystemExit(2)
 return data.decode('utf-8-sig').splitlines()
t=lines(r/'records'/'projection_r2.txt','cd26b2f6cafda2fb41e1363bf34e86d62127b0ffa047d1c39e2a8fd341fe2477')
u=lines(r.parent/'transfer_review_20261226'/'records'/'science.txt','b4ebde821ace15a57c9cb8cffcf21b0b94dbdd623cf2b925a813138bcdf63c46')
# exhaustive signed-gain illustration: no raw outcome needed
cnt=0
for gi,gj in product(product(range(-2,3),repeat=2),repeat=2):
 on=max(gi)>0
 mj=max(gj)
 hj=max(0,mj)
 f=gj[gi.index(max(gi))] if on else 0
 for k in [0,1]:
  p=gj[k] if on else 0
  missed=(not on)*hj
  forced=on*max(0,-mj)
  choice=on*(mj-f)
  assert missed+forced+choice==hj-f
  assert choice>=p-f
  assert missed+forced==abs(mj)*(on!=(mj>0))
  cnt+=1
print('exhaustive signed toy pairs x chosen key observed',cnt,'expected',5**4*2)
for name,i,g,a in [('AutoBot',42,84,107),('Wayformer',49,151,172),('NDPNet',56,216,242)]:
 h,f,d,p=map(float,t[i-1].split()[8:12])
 # use high precision prior paired arithmetic for display; compare to independent means
 w=list(map(float,u[g-1].split(')/2 ')[-1].split()))
 lower,frac=w[2:4]
 diff=max(abs((p-f)-lower),abs((p-f)/(h-f)-frac))
 print(name,'agreement observed',diff,'expected <1e-6',flush=True)
 assert diff<1e-6
 s,donor,cg,n6,prop,cg_minus,n6_minus=map(float,u[a-1].split('N6-donor ')[-1].split())
 print('net gap conditional on retaining original activation: F rank-loss >= P-F, min share, common missed+forced <= H-P',lower,frac*100,h-p)
 print('S-donor = S-N6 + N6-donor',s-donor,s-n6,n6_minus,'share from residual N6-donor (signed descriptive)',n6_minus/(s-donor))
 print('S-donor = S-CG + CG-donor',s-donor,s-cg,cg_minus)
 print('difference observed',abs((s-donor)-((s-n6)+n6_minus)),'expected <1e-10')
 assert abs(n6-donor-n6_minus)<1e-10 and abs(cg-donor-cg_minus)<1e-10
print('AB paired interval projection using published endpoints rounded outward','lower',Q('4.918')-Q('3.071'),'upper',Q('8.500')+Q('.574'))
