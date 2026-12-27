from c14 import *
from progress import sshcheck
from math import sqrt
f=T/'cl1314_hp_origin'
a=j(f/'HP-M-CL1314-a01.exit.json')
assert a['basis']==h(f/'basis.tsv') and a['exit']==a['wrapper_exit']==0 and a['status']=='MATCH' and not a['retry']
assert a['counts']=={str(i):4817 for i in range(20261006,20261009)}
assert sshcheck(a['ssh'],241,f/'only_m.sh').strip()=='MATCH 4817 4817 4817 41478758'
m=a['maximum_bytes']
assert m==41478758
n=m//7233
x=max(i for i in range(15,n+1,14))
assert 2*x<=3020881
per=(4817*6+4081)*480+4081*288+728*x+480*x
print(a['start'],a['end'],'HP-M three directories, count per seed',4817,'max B',m,'cap',n,'aligned',x)
print('single 2M',2*m,'triple stress',6*m,'child partial',per,'all three',3*per)
for k,r in [(9649,101251608576),(9650,102230257664)]:
 assert str(r) in sshcheck(k,241,W/('check241b.sh' if k==9649 else 'limits241.sh'))
 print(k,'snapshot',r,'after base, three partial and one or three buffer pairs, B',*[r-74832956439-3*per-q*m for q in (2,6)])
print('PC arithmetic only')
u,v,w=[list(map(float,l.split()[6:])) for l in t(z(29)).splitlines()[3:6]]
assert abs(v[2]+v[4]-v[5])<1e-9
print('W1 ceiling rounded inputs',.125723+u[0]-v[0],'W2 ceiling',.125723+u[0]-v[0]-v[2],'W4 / W1',v[2]/v[5])
print('min loss abstaining one', (sqrt(80**2+40**2)-40)/1000,'uniform bound',.5*(sqrt(157.8**2+40**2)-40))
print('S minus N6',v[4],'N6 vs native signal minus blank',v[3]-u[3],'S vs C signal minus broken',v[5]-w[5])
