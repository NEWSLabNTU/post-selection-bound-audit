"""Read-only first-failure diagnosis. No import of a test or implementation. No optimization or changed inputs."""
from pathlib import Path
import sys, math,hashlib
from collections import Counter
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
import examples04 as ex
for name in ['examples04.py','pending04.py','records/b3/acceptance.txt','records/b3/timing.txt']:
    print(name,hashlib.sha256((root/name).read_bytes()).hexdigest())
raw=(root/'records/b3/acceptance.txt').read_text('utf8').splitlines()
print('stop',raw[-1])
for row in raw:
    if 'END ' in row or 'BEGIN ' in row or 'observed value' in row or 'signed small' in row or 'negative omit' in row or '201 support' in row:
        print(row)
print('row labels',Counter(line.split(' observed')[0] for line in raw if line.startswith('43 ') and ' observed ' in line))
print('clock markers')
for row in (root/'records/b3/timing.txt').read_text('utf8').splitlines():
    if any(tag in row for tag in ('winner k','END seed','FULL COMPLETE','certificate max','point and draws','Q,R,D both J')):print(row)
def loss(t,action):
    return math.fsum(math.dist(u,v) for u,v in zip(t,action))/len(t)
def menu_loss(cloud,p,menu):
    return [math.fsum(loss(p+e,a) for e in cloud)/len(cloud) for a in menu]
def which(values):
    return values.index(min(values))
cases=ex.two()
print('fixture cases',len(cases))
vals=[]
for half in (cases[:201],cases[201:]):
    p,e,common,pool,menu,u,tau=half[0]
    print('center',p[0],'menu',menu[:,0],'tau',tau,'local frame 0 multiplicities',Counter(map(tuple,e[:,0])))
    print('Q, common, nearest costs')
    q=menu_loss(e,p,menu)
    c=menu_loss(common,p,menu)
    n=[loss(p,a) for a in menu]
    print(q,c,n,'winners',which(q),which(c),which(n))
    act=menu_loss(e,p,[0*p])[0]-min(q)>tau
    print('active',act)
    contribution=[loss(t,menu[which(c)])-loss(t,menu[which(q)]) if act else 0. for *_,t,_ in half]
    print('raw realized shape contributions',Counter(contribution))
    vals.extend(contribution)
print('scalar Euclidean shape',math.fsum(vals)/len(vals))
a,b=n
print('offset lengths',a,b)
print('shape expansion using perpendicular query displacement',(200*(math.hypot(1,a)-1)+a-b)/402)
print('linear expression implicit in generator',(a-b/201)/2)
print('first failure output',*[s for s in raw if s.startswith('50 signed display case 2')])

