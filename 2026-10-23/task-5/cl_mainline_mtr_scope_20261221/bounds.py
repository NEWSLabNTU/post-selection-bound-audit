"""A priori, post-design algebraic bounds on fixed-action, fixed-additive-correction contrasts.
No loading of any model, action arrays, outcome, private summaries, or new server query.
The float calculations are on released scientific / administrative summaries.
"""
from pathlib import Path
from hashlib import sha256
from math import sqrt,ceil,fsum
import json,sys
p=Path(__file__).resolve().parent
t=p.parent
k=t/'cl1330_keyan10'
m=t/'cl829_mtr_formal_training_entry/exec/cl1330_mt'
L=t/'cl131_post_seed2_tools/phase_b/ssh_log'
out=[]
def log(*z):out.append(' '.join(map(str,z)))
def read(f,digest=None):
 b=f.read_bytes();h=sha256(b).hexdigest()
 if digest:assert h==digest
 log('IN',f.relative_to(t),h)
 return b.decode('utf-8-sig')
def load(f,digest):return json.loads(read(f,digest).splitlines()[1])
log('Python',sys.version.split()[0],'Real-valued inequalities from rounded stored summaries; does not certify numerical score error radii.')
orig=read(t/'cl_mainline_review_k6_20261219/live241.txt','9ddd0c5b546e9a7e7bd218dc2dbc9b42006153cc878ca925b90d41c8ddecba02')
f=[x for x in orig.splitlines() if x.startswith('FULL_COMPARISON ')]
assert len(f)==1
m6=json.loads(f[0].split(' ',1)[1])['all_windows']
c6=load(L/'10116_10.4.42.241/stdout.txt','b50a63f8f3c5f470fd64c230e327f2ca8de63cddc470073deb7f81f1cf02336a')['aggregate']
r7=load(m/'final07b/receipt07b13.out','af41d276c08396080a46a56eff52dc62ce8eccec7cdd9de3f2e60b2674f5303e')
a7=load(m/'final07b/aggregate07b.out','9f08a3de75ece16b35ca0d23f937128e157fb46ec84fbb6d2ab861dd3e2feea0')
assert a7['receipt']==r7['receipt'] and r7['state']=='SEALED' and r7['release']==False
c7=a7['aggregate'];m7=r7['metrics']
assert c7['C_exit']==1 and c7['C_end']=='UNKNOWN'
assert all(c7[k]==v for k,v in r7['census'].items())
assert (t/'cl1286_mtr06_highest_certificate/produce86.py').read_text(encoding='utf-8').split('def compare(x,y):',1)[1].split('def outliers',1)[0].strip()==(m/'final07b/exception30/metrics.py').read_text(encoding='utf-8').split('def compare(x,y):',1)[1].split('def outliers',1)[0].strip()
for a in ('exception30/aggregate30.py','final07b/exception30/aggregate30.py'):
 f=read(m/a)
 assert "pos=r%128" in f and "x['a_type'][0]==s0" in f
for name,h in [('staged','mt/primary30/staged.py'),('fit29.native','../cl1329_keyan11/da29/r2/collect_01/fit29/native.py')]:
 u=(k/'records/primary30_staged.txt').read_text()
 b=(k/h).read_bytes();assert name+' '+sha256(b).hexdigest() in u
 log('staged synthetic linkage',name,sha256(b).hexdigest())
def calc(seed,c,g):
 n,h=c['windows'],c['replaceable_windows'];N=c['actions']
 assert (n,h,N)==(5858,3247,3150786) and g['windows']==n and g['actions']==N
 assert c['columns'][1]=='winner' and not c['hold_N4']
 rows=[c['counts']['position.'+str(i)] for i in range(128)]
 assert list(map(sum,zip(*rows)))==c['counts']['all']
 assert [g[k][3] for k in ('winner','ordered','all64')]==c['counts']['all'][1:4]
 assert g['winner_changes']==c['counts']['all'][4]
 assert g['winner'][0]==N
 pos0=rows[0]
 assert pos0[1]==0 and pos0[4]==0 and pos0[0]>=n
 # Each S0 belongs to position.0. At most t actions in (0.1,1] mm. Every S0 has coordinate peak <=1 mm.
 # For the three W1,W2,W4 differences, on all L=0 windows both decision rules have zero increment by design.
 t=g['winner'][2]-g['winner'][3]
 assert 0<=t<h
 u=sqrt(2.)*(.1*h+.9*t)/n
 v=sqrt(2.)*(.1*n+.9*t)/n
 w=g['W_mm']
 log('SEED',seed,'all',n,'with replacements',h,'Top-1 count above 0.1 and 1mm',g['winner'][2:],'position0 count, >1mm and flips',pos0[0],pos0[1],pos0[4])
 log('A',g['A_mm'],'W',w,'2W',2*w,'nontrivial max t',t,'basebound_act',u,'basebound_all',v)
 # min(w,universal bound) is valid since e0<=Wmax. Bound per-action distance by the within-window maximum.
 u,v=min(w,u),min(w,v)
 out={'W1':w+u,'W2':w+u,'W4':2*u,'W3':2*v,'S0_or_B_CTrain_mean':v,'Delta_if_same_passers_and_rescaled':v*.01}
 log('bounds mm',out)
 log('upwards mm to 4 decimals',[(k,ceil(x*10000)/10000) for k,x in out.items()])
 return out
a=calc('06',c6,m6);b=calc('07',c7,m7)
log('Two-seed arithmetic illustration only (no declared passing status)',{k:(v+b[k])/2 for k,v in a.items()})
log('08 pending. 2W applies before checking position0. Tight version requires position0 winner count of exceedances at 1mm = 0 and checks as above.')
log('These are abs(F - C) bounds for mean point effects, fixed choices and support. Not pass criteria or bounds for refit or interval endpoints.')
log('Counterexample to first-moment control of percentile changes: same mass n*0.3 concentrated in one scenario: 0 with prob',(1-1/5858)**5858,'1 with prob',(1-1/5858)**5857,'if all equal bootstrap movement 0.3 always.')
d=('\n'.join(out)+'\n').encode()
target=p/'BOUNDS.txt'
if target.exists():assert d==target.read_bytes()
else:target.write_bytes(d)
print(sha256(d).hexdigest());print('\n'.join(out[-12:]))
