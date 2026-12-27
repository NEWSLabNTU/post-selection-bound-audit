from cost28 import *
m=t(B/'dense/measure28.txt')
assert h(B/'dense/measure28.txt')=='42bf18d42e80761c49718cc2a468373a50ea4ecf1b8dcbe800ee1909eea67bab'
for part in m.split('\nthreads ')[1:]:
 x=[ast.literal_eval(l.split('seconds/fit ')[1].split(' output')[0])[1] for l in part.splitlines() if l.startswith('paired')]
 assert len(x)==3
 assert [l for l in part.splitlines() if l.startswith('ADE equal')]==[l for l in t(DC/'compare28.txt').splitlines() if l.startswith('ADE equal')]
 for f,rest in ((min(x),min(cols)),(max(x),max(cols))):
  total=f*9+rest*144+other+37.17+dist+ref
  print('threads',part[0],'main',f*6,'K1',f*3,'G',total,'hours',(math.ceil(i+133.5*total)+7200)/3600,'left',(165600-i)/133.5-total)
print('extra hr per 100s',13350/3600)
print('no K1 with numpy',[(f[1]*6+rest*144+other+37.17+dist+ref) for f,rest in ((fits[0],min(cols)),(fits[2],max(cols)))])
