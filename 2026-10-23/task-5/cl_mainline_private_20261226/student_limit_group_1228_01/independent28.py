from pathlib import Path
import json,hashlib
refs=[["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\CLAIMS_HANDOFF_STUDENT_28C.txt","8aa1993f31c7694e78311f8883d9d9df994e6977994701e2bb19d064097b9c69"],["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\HANDOFF_STUDENT_28C.md","f5bfe271efb69412b6cd7d34485f1ea5668e77272fead6187f86b8aa55309975"]]
def read(p,h):
 b=Path(p).read_bytes()
 k=hashlib.sha256(b).hexdigest()
 print(p,'observed',k,'expected',h)
 assert k==h
 return b.decode('utf-8-sig')
from itertools import product
from math import isclose,sqrt
q=json.loads(read(*["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\records\\result28c.json","322cf54240a3fb12a97276fb3d66be2ad9f1799d1b63c48d660deac77601f2a3"]))
print('observed synthetic_only, control',q['synthetic_only'],q['control'],'expected True PASS')
assert q['synthetic_only'] and q['control']=='PASS'
for name,t in q['descriptions'].items():
 a,d,e,g,j,r=[t[k] for k in ['A','D','E','F_minus_V','J_minus_F','recovery']]
 print(name,'observed D, A-E',d,a-e,'observed F-V, D-(U-F)',g,d-j,'observed recovery and ratio',r,e/a)
 assert isclose(a-e,d,abs_tol=1e-12) and isclose(d-j,g,abs_tol=1e-12) and isclose(r,e/a,abs_tol=1e-12)
 print('recovery %, D, FV, F-U and paired intervals, MSE reduction %',100*r,d,g,-j,t['D_paired'],t['FV_paired'],100*t['mse_drop'])
 if name=='binary':
  print('formal check result',10*e>=9*a>0,'expected True')
  assert 10*e>=9*a>0
 if name=='continuous':
  frac=(g-d)/g
  print('share of F-V recovered by reweighting on this artificial set',frac, 'remaining share',d/g)
print('independent thought experiment. z=x1*x2 or independent coin. same evaluation, no query-only assumption')
for kind in ('prior','new'):
 data=[]
 for x1,x2,k,b in product((-1,1),repeat=4):
  z=x1*x2 if kind=='prior' else k
  data.append(((x1,x2),z,b))
 m={x:sum(z for i,z,b in data if i==x)/4 for x,_,_ in data}
 print(kind,'expected conditional bias norm',sum(abs(m[x]) for x,z,b in data)/16,'conditional variance',sum((z-m[x])**2 for x,z,b in data)/16)
 # K has horizontal actions, independent donor with common coefficient. A single donor (10,b) can carry (10,0) after adjusting direct.
 best=max(0,1)
 for l in (-.5,0,.2,1,3):
  r=sum(abs(z-l*b) for x,z,b in data)/16
  assert r>=best
 assert m=={x:(x[0]*x[1] if kind=='prior' else 0) for x,_,_ in data}
 print('expected same restricted min 1; observed average |z|',sum(abs(z) for x,z,b in data)/16)
# Test a strictly data-specific but signed proxy bound: predeclared competitors only
# c=min(U,F,L); C=min(U,F,B*). A witness H>=B* also gives h=min(U,F,H) and brackets both sides.
count=0
for v,u,f,l,b,h in product(range(5),repeat=6):
 if not l<=b<=h:continue
 low=min(u,f,l);actual=min(u,f,b);high=min(u,f,h)
 assert low-v<=actual-v<=high-v
 assert max(0,high-low)<=h-l
 for student in (f,u):
  assert 0<=student-high<=student-actual<=student-low
 count+=1
print('sandwich points observed',count,'expected 4375')
assert count==4375
# zero assumption-free deduction of simulated shortfall: same F-V and U-V when prior value differs.
print('illustration if someone discounted 1mm by simulation rate', 1-(1-q['descriptions']['continuous']['recovery'])*sqrt(101),'true prior recoverable can be 0 or 1')
print('counterexample against treating solver as covering mixtures with student: 1D target 1, actions 0 and 2, mixture 1. individual absolute errors 1,1; mixture 0')
print('MTR: implied CG vs donor gap, rounded point only',.5903-.1221)
print('RESULT: PASS')