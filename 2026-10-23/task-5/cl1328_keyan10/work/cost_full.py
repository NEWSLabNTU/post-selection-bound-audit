from cost28 import *
local=B/'dense'
e=[json.loads(l)['full'] for l in t(local/'input28.txt').splitlines()[1:]]
cv=[list(map(float,l.split()[1:3])) for l in t(local/'columns28.txt').splitlines()[1:]]
oldcol=[x[0] for x in cv]
newcol=[x[1] for x in cv[1:]]
cc=t(local/'measure28.txt').split('threads 1\n')[1].split('threads 4\n')[0]
one=[ast.literal_eval(l.split('seconds/fit ')[1].split(' output')[0])[1] for l in cc.splitlines() if l.startswith('paired')]
extra=sum(1 for _ in range(3))*2*3*(1+3+9)
print('profile columns under full support',extra)
assert extra==234
for f in (min,max):
 # Include component-wise ranges, not necessarily realized together.
 pos=[f(j) for j in zip(*e)]
 sc=pos[0]+pos[5]
 r=f(one)
 # One cache each for 3 seeds and a separate one in joint; no independent verification is credited with shared storage.
 origpro=f(oldcol)*234
 warmpro=3*cv[0][1]+f(newcol)*231
 warmjoint=cv[0][1]+f(newcol)*143
 print(f.__name__,'read and pack',sc,'ADE',pos[1:5],'profile',origpro,warmpro,'joint',warmjoint)
 for name,fit,ade,refit,profile,joint in (
       ('pre trim excluding training',f(w[0] for w in fits),pos[1]+pos[3],10.563969045*150,origpro,f(cols)*144),
       ('NumPy+trim',f(w[1] for w in fits),pos[1]+pos[3],dist,origpro,f(cols)*144),
       ('SIMD+world+local+trim',r,pos[2]+pos[4],dist,warmpro,warmjoint)):
  tap=37.17
  if name.startswith('pre'):tap*=9.592930777/6.750467665
  total=fit*9+ade+sc+refit+ref+tap+profile+joint+other
  print(name,'G',total,'budget h',(math.ceil(i+133.5*total)+7200)/3600,'margin G',(165600-i)/133.5-total)
print('aggregate optimizer',sum(min(x)*615 for x in s.values()),sum(max(x)*750 for x in s.values()))
print('full row counts',3*3299254,3*3299254*6,(14430+14895+15360)*6)
