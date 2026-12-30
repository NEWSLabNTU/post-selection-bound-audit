"""Forward error budget for the bounded synthetic pilot only. Not a validation on production records."""
from fractions import Fraction as F
from pathlib import Path
import re,hashlib
P=Path(__file__).resolve().parent
unit=F(1,2**53)
def gamma(m):return m*unit/(1-m*unit)
def budget(text,x,y):
    print(text, 'upper',float(x),'budget',float(y), 'ok?',x<y)
    assert x<y
def check(text,x,y):
    print(text,'observed',x,'expected',y)
    assert x==y
check('pilot matching source',hashlib.sha256((P/'matched.cs').read_bytes()).hexdigest(),'a3e1c9067383cf88e6c0353dc163cc27293fa3d70873963a01c6b5414981285b')
tiny=F(1,10**250)    # covers tiny omitted absolute errors (no unsafe modes allowed)
budget('squared norm of clipped direction: rounding against safety margin',gamma(4)*2+tiny,F('1e-14'))
# path lengths, 2 terms each scalar product, 30 frames, integer multiplicity, 64 and 128 subtotal groups, division
budget('Gram and moment, abs for any one entry',2*gamma(230)+tiny,F('1e-13'))
budget('z dot target; target norm; V upper + lower scalar errors',4096*gamma(245)+tiny,F('1e-8'))
budget('feasible objective: per-frame residual forward error plus summation',2*(1024+5*32768)*gamma(260)+tiny,F('5e-7'))
# 5x5; error of JH multiplication and row sums as well as true Gram uncertainty
k=10**8; p=5
ehat=gamma(20)*(1+3*p*k)+2*p*k*F('1e-13')+tiny
budget('error of inverse residual infinity check',ehat,F('.01'))
budget('dimensionless norm multiplier after inverse guard',F('1.01')/(1-F('.21')),2)
budget('correction vector bound relative to p*k*(max defect+charge)',F('1.415')*2*F('1.01'),5)
# only a positive raw bound matters and final error after division can be absorbed by additive slack
budget('final dual expression absolute including division (basis charges protected separately)',4096*gamma(24)+tiny,F('1e-8'))
budget('12 blocks and interpolation of K2 left (left terms <= 2*4096)',8192*gamma(150)+tiny,F('1e-8'))
budget('fixed upper, 8192 scenes + frame operations + interpolation',2*(2048+5*32768)*gamma(8700)+tiny,F('3e-6'))
for name,size in [('matched3247',3247),('matched4972',4972)]:
    lines=(P/'records'/(name+'.txt')).read_text(encoding='utf8').splitlines()
    def find(t):return next(ll for ll in lines if ll.startswith(t))
    check('2000 draws x 12 blocks '+str(size),'draws 2000 blocks 24000' in find('draws '),True)
    check('unresolved blocks',int(find('draws ').split('blocks_gap_gt_.001 ')[1].split()[0]),0)
    allq=find('q025 bracket').split('slack): ')[1].split(';')[0].split()
    tm=find('elapsed wall (s)').split()
    t1=float(tm[3]); t2=float(find('wall seconds additional').split()[-1])
    lf,uf=[float(x) for x in allq]
    ev=find('fixed family: K2').split()
    print('scale',size,'main + witness',t1,t2,'seconds sum',t1+t2,'quantile numerical width',uf-lf,'other: 61-witness minus lower',float(ev[7])-float(ev[4]))
    budget('quantile numerical width',uf-lf,.001)
stress=(P/'records'/'stress_r2.txt').read_text(encoding='utf8').splitlines()
rows=[s.split() for s in stress if re.fullmatch('[0-9 ]+.*',s) and len(s.split())==8 and not '-' in s.split()[0]]
check('known zero cases',len(rows),26)
check('false positive floors',sum(float(z[5])>0 for z in rows),0)
print('fallback cases',sum(int(z[4]) for z in rows),'unresolved to .001',sum(float(z[-1])>.001 for z in rows))
print('Under uniform per-column defect cap e in average norm units, to overturn a positive margin m, minimizing exposure sum |w| s must be at least m/e.')
for m in [.001,.01]:
    print('mm error',m,'maximum normalized positive defects and necessary exposure (mm)',[(e,m/e) for e in [1e-6,1e-10,1e-14]])
print('Done. Conditional on exact stored float inputs, no unsafe arithmetic and fixed grouped reduction tree.')
