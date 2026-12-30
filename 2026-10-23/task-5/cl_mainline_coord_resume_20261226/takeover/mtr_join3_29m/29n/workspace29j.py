"""Local number-only conditional planning. No admission, copy or cleanup operation."""
from argparse import ArgumentParser
from itertools import product
from math import ceil

GB=10**9
ZERO=(0,0)
CONTROL=2**26
F3=2**28
BOTH=2*(2563170+2915)*4096
BACK=BOTH+F3
MAIN=BACK+2*2563170*2048
STEPS=('F306','score06','F307','score07')

def plus(*args):
    return tuple(map(sum,zip(*args)))

def gap(a,b):
    return tuple(x-y for x,y in zip(a,b))

def required(b,t):
    return max(100*GB,((3*b+10*GB-1)//(10*GB))*10*GB,b+(10*GB*max(t,23760)+3599)//3600)

def assess(free,billed,prev,budget,t):
    margin = gap(gap(free,plus(billed,prev,(CONTROL,0))),tuple(required(x,t) for x in budget))
    return margin

def self_check():
    # Exclusive new test: previous F3 and controller plus next score controller counted once.
    prev=(F3+CONTROL,F3)
    eq=(100*GB+F3+2*CONTROL,100*GB+F3)
    for deficit in [0,1]:
        got=assess(gap(eq,(0,deficit)),ZERO,prev,(MAIN,BACK),23760)
        want=(0,-deficit)
        print("next-step margin observed",got,"expected",want)
        if got!=want: raise ValueError("carried estimate")

def parse():
    parser=ArgumentParser(description=__doc__)
    for key,base in [('old',(194055577600,166962868224)),('now',None),('pending',ZERO),
                     ('extra',ZERO),('logs',ZERO),('dev08',(46000000000,46000000000))]:
        parser.add_argument('--'+key,nargs=2,type=int,default=base)
    parser.add_argument('--seconds',nargs=4,type=int,default=(23760,)*4)
    args=parser.parse_args()
    if any(min(row)<0 for row in vars(args).values() if row is not None) or min(args.seconds)==0:
        parser.error('invalid inputs')
    return args

def main():
    args=parse()
    print("inputs",vars(args),"amounts B, order home evo")
    self_check()
    print("F3 primary and backup",F3,"score primary",MAIN,"backup",BACK,"control per step",CONTROL)
    print("per-step thresholds (primary backup)",[tuple(required(x,sec) for x in ((MAIN,BACK) if i%2 else (F3,F3)))
           for i,sec in enumerate(args.seconds)])
    other=plus(args.pending,args.extra,args.logs)
    for tag,free in [('old',args.old),('now',args.now)]:
        if free is None:
            print("no new measurement supplied")
            continue
        print("snapshot",tag,"free net of other liabilities",gap(free,other))
        for release in ("keep","work_released","all_released"):
            for roles in product("HE",repeat=2):
                prev=ZERO
                lines=[]
                for i,(step,t) in enumerate(zip(STEPS,args.seconds)):
                    primary=roles[i//2]
                    cost=(F3,F3) if i%2==0 else ((MAIN,BACK) if primary=='H' else (BACK,MAIN))
                    slack=assess(free,other,prev,cost,t)
                    lines.append(slack)
                    if release=='keep': prev=plus(prev,cost,(CONTROL,0))
                    if release=='work_released': prev=plus(prev,(CONTROL,0))
                deferred_min=tuple(map(min,zip(*lines)))
                early=[gap(z,args.dev08) for z in lines]
                early_min=tuple(map(min,zip(*early)))
                first=next((STEPS[k] for k,z in enumerate(early) if min(z)<0),'none')
                deferred_free=gap(free,plus(other,prev,args.dev08))
                print(release,''.join(roles),'deferred margins',lines,'early margins',early)
                print('minima deferred',deferred_min,'early',early_min,'early shortfall',tuple(max(0,-v) for v in early_min),
                      'first early failure',first,'carry',prev,'after deferred 08',deferred_free)
                if release!='keep': break
    print('Conditional arithmetic. Always remeasure each step. No proof of actual charge, rate, capacity or release.')

if __name__=='__main__': main()
