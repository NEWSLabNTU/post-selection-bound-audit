"""No data access, use only released two lines of distribution summaries.
Rounding is upward in mm. First k order statistics bounded by each ceiling.
All-switch distances >10, no still distance >10, P90 and median below use linear quantiles as in producer.
"""
from decimal import Decimal as D, ROUND_CEILING
from hashlib import sha256
from pathlib import Path
from json import loads
p=Path('cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_readwb_01.txt')
def check(label,obs,exp):
    print(label,'observed',obs,'expected',exp)
    assert obs==exp
raw=p.read_bytes()
check('source',sha256(raw).hexdigest(),'a4addc0c3bd052247a8aecd96a954311cd625b227556ee05e20c0df764850732')
q={}
for i in [25,29,31,32,35]:
    _,k,data=raw.splitlines()[i-1].decode().split(' ',2)
    q[k]=loads(data,parse_float=D)
m=q['window_max_without_switched_mm']
g=q['window_max_all_mm']
u=q['not_switched_mm']
s=q['switched_mm']
check('sample and switches',(m['n'],g['n'],q['windows_with_switch'],s['n'],s['over_10mm'],u['over_10mm']),(100,100,8,22,22,0))
check('same menu or no switch upper',m['max'],u['max'])
check('rank constraints',(100-g['over_1mm'],100-g['over_10mm'],100-g['over_100mm'],100-m['over_1mm']),(85,92,95,90))
def upper(name,rows):
    i=0
    last=D(0)
    tot=D(0)
    print(name)
    for k,x in rows:
        check('monotone ranks and caps',i<k<=100 and x>=last,True)
        tot+=(k-i)*x
        print('ranks',i+1,k,'ceiling',x,'partial',tot)
        i=k
        last=x
    check('end',i,100)
    avg=tot/100
    print('upper, unweighted mean over 100 timing windows, mm',avg,'rounded upward',avg.quantize(D('.001'),rounding=ROUND_CEILING))
    return avg
small=upper('fixed menu retaining unswitched + native',[(50,m['median']),(90,m['p90']),(100,m['max'])])
large=upper('original full menu and native',[(50,g['median']),(85,D(1)),(90,g['p90']),(92,m['max']),(95,D(100)),(99,g['p99']),(100,g['max'])])
check('order of two conservative bounds',small<large,True)
# Algebra checks. H, Hcut, Hprime, Hprime_cut share native anchor and identical switch set.
for h,h0,alt,alt0,d in [(30,1,45,1,0),(30,1,15,1,0),(30,30,41,30,0),(30,30,30,30,0),(2,1,0,0,1)]:
    check('H difference versus menu losses and residual',h-alt,(h-h0)-(alt-alt0)+(h0-alt0))
    check('one-sided bound H-Hprime under shared anchor and action set',h-alt<=(h-h0)+d,True)
print('PASS. Bounds for this fixed finite menu only. Not confidence bounds, not full development evaluation.')