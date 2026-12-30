from math import dist,fsum
from itertools import product
import sys
print('Python',sys.version,'one-frame mm. No draws.')
def go(n,m,a,b,u,thr):
    k={201:80,101:40,200:80}[n]
    Q=[(m[0],z) for z in [-2]*k+[0]*(n-2*k)+[2]*k]
    j=lambda d: fsum(dist(t,d) for t in Q)/n
    g=lambda d: dist((0.,0.),u)-dist(u,d)
    print('J',n,'threshold',thr,'center',m,'d_m=',a,'d_Q=',b)
    print('J zero, point, chosen',j((0,0)),j(a),j(b))
    sc=lambda d: j((0.,0.))-j(d)
    print('scores point, chosen',sc(a),sc(b),'gains point,chosen',g(a),g(b))
    print('fixed-mask gain vs score-rechecked point',g(b)-g(a),g(b))
    print('expected point closer, only chosen passes, fixed positive, rechecked negative. observed',dist(a,m)<dist(b,m),sc(a)<=thr<sc(b),g(b)>g(a),g(b)<0)
    assert dist(a,m)<dist(b,m) and sc(a)<=thr<sc(b) and g(a)<g(b)<0
go(200,(1,0),(1.9,0),(1.,1.2),(0.,.3),.1)
for n in [201,101]:go(n,(1,0),(2.1,0),(1.,1.5),(0.,.3),0.)
b=0.3865670427753788-0.20398009950248752
g=dist((1.,0.),(0.,.8))
print('expected realized over model ratio can exceed one',g,b,g/b)
assert g/b>1
count=0
for point,adv,tau,x,y in product((-2.,0.,.1,1.),(0.,1.,2.),(-2.,-.5,0.,.1,2.,float('-inf'),float('inf')),(-1.,0.,1.),(-1.,0.,1.)):
    Q=point+adv
    A=int(Q>tau);B=int(point>tau)
    assert B<=A
    assert A*y-B*x==B*(y-x)+(A-B)*y
    assert A*(y-x)==B*(y-x)+(A-B)*(y-x)
    count+=1
print('both identities and containment with strict sign including ties observed',count,'expected',4*3*7*3*3)
print('PASS')