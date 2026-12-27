"""Arithmetic from the owner-authorized aggregate only. No new study read."""
from pathlib import Path
from math import fsum
import json,hashlib,sys
p=Path(__file__).parent/'WF_SUMMARY_ONLY.txt'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964'
a,b,c,d=p.read_text('ascii').splitlines()
assert b.startswith('OUTER 0 ') and c.startswith('WF_SUMMARY_ONLY ') and d.startswith('ssh_exit 0 ')
z=json.loads(c.split(' ',3)[3])
seeds,delta,ref,m,mu=z['threshold']
assert seeds==[20261006,20261007,20261008] and ref==20261007
groups=[(s,) for s in seeds]+[tuple(seeds)]
assert len(z['core'])==32 and len(z['commit_hwm_kib'])==5
err=[]
def eq(x,y):
 err.append(abs(x-y))
 assert err[-1]<1e-9
eq(m,mu/100)
A={}
for model,view,u,ss,k,x,l,h,status,t in z['core']:
 assert (model,view,u)==('WF','F0-36','mm') and l<=x<=h
 s=tuple(ss)
 assert s in groups and (s,k) not in A
 A[s,k]=x
 if len(s)>1:
  eq(t,delta)
  if k in ('W1','W2','W3','W4'):
   expected=('A' if x>=delta else 'B' if h>=delta else 'C') if l>0 else ('D' if h<delta else 'E')
   assert status==expected
  else:assert status is None
 else:assert t is None and status is None
for s in seeds:
 gate=z['gates'][str(s)]
 assert gate['pass'] and gate['n']==5858 and gate['high']<0
assert len(z['coverage'])==3 and all(x==[5841,17,108,0] for x in z['coverage'])
assert [s for s,x in z['support']]==seeds and all(sum(x)==5858 for s,x in z['support'])
assert all(y[2:4]==['ok',5858] for y in z['native'])
for k in ('B','W3','B_minus_W3','W4','N6_S0','W2','W1','S_S0'):
 eq(A[groups[-1],k],fsum(A[s,k] for s in groups[:3])/3)
for i,s in enumerate(groups):
 v=lambda k:A[s,k]
 eq(v('B_minus_W3'),v('B')-v('W3'))
 eq(v('N6_S0'),v('B')+v('W4'))
 eq(v('W1'),v('W4')+v('W2'))
 eq(v('S_S0'),v('B')+v('W1'))
 left=z['W2_side_mm'][i]; right=z['gain_appendix_mm'][i]
 assert left[:3]==right[:3]==['WF36',list(s),'mm']
 w,improve,avoid=left[3:]
 hs,hn,pos,neg,ci,ca,r=right[3:]
 for x,y in [(w,v('W2')),(w,improve+avoid),(avoid,hn-hs),(pos-ci,improve),(neg-ca,avoid),(r,w-hn),(r,improve-hs)]:eq(x,y)
 print(s,'W2 improved avoided R',w,improve,avoid,r)
for key in ('W2_side_mm','gain_appendix_mm'):
 for col in zip(*[r[3:] for r in z[key]]):eq(fsum(col[:3])/3,col[3])
native=z['native']
for k in range(2):
 for col in zip(*[r[4:] for r in native[k::2]]):eq(fsum(col[:3])/3,col[3])
print('native raw S0 minus raw chosen mm',*[a-b for a,b in zip(native[-2][4:],native[-1][4:])])
print('Python',sys.version.split()[0],len(err),'identities; max difference',max(err))
print('PASS aggregate checks only; no recomputation of window-level data, thresholds or interval estimation')
