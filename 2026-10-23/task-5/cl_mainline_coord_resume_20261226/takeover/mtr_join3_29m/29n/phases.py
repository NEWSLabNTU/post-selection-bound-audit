"""Pure arithmetic. Each numeric pair is home then evo. All supplied liabilities
are the unpaid amount relative to the same sample, never total historical spend.
Use --tmp06/07 to replace the hypothetical one-pair cache test for each seed.
"""
from argparse import ArgumentParser
from itertools import product

G = 2**30
U = 64*(30*2+1)*4+7
Z = (0,0)

def add(*pairs):
    return tuple(map(sum,zip(*pairs)))

def less(x,y):
    return tuple(a-b for a,b in zip(x,y))

def round_up(n,b):
    return ((n+b-1)//b)*b

def case(tmp06,tmp07,extra,saved,retain):
    a,b,c=saved
    t1,t2=(tmp06,tmp07) if retain else (Z,Z)
    return (add(a,tmp06),add(a,b,t1,tmp07),add(a,b,c,t1,t2,extra),add(a,b,c,t1,t2))

def check():
    # Three chronological writes with persistent additions and exclusive scratch.
    for keep,want in ((False,((19,0),(13,0),(13,0),(6,0))),
                      (True,((19,0),(31,0),(41,0),(34,0)))):
        obs=case((18,0),(10,0),(7,0),((1,0),(2,0),(3,0)),keep)
        print("retain",keep,"observed",obs,"expected",want)
        if obs!=want: raise ArithmeticError("incorrect chronology")

def budgets(free,baseline,reserved08,phase,holdout,side,blocks):
    caps=less(free,add(baseline,reserved08))
    slack=[less(caps,x) for x in phase[:3]]
    rem=less(caps,add(phase[3],holdout))
    def limit(n):
        return min(((avail//k-overhead)//b)*b for avail,k,overhead,b in zip(rem,(n,6-n),side,blocks) if k)
    best=max((limit(n),n) for n in range(7)) if min(rem)>=0 else (0,0)
    return slack, rem, (max(best[0],0),best[1],6-best[1])

def main():
    a=ArgumentParser(description=__doc__)
    for opt,default in dict(old=(194055577600,166962868224),current=None,block=(4096,4096),
            margin=(6*G,6*G),other=Z,dev08=(46000000000,46000000000),
            pin06=Z,pin07=Z,pin08=Z,tmp06=None,tmp07=None,tmp08=Z,holdout=(32*G,0),
            side=(3*G+4096,3*G+4096)).items():
        a.add_argument('--'+opt,nargs=2,type=int,default=default)
    q=a.parse_args()
    if any(v is not None and min(v)<0 for v in vars(q).values()) or not min(q.block):
        a.error('nonnegative inputs and positive blocks required')
    check()
    side=tuple(round_up(s,b) for s,b in zip(q.side,q.block))
    unit=2563170*U
    dev=tuple(round_up(unit,b)+s for s,b in zip(side,q.block))
    print('inputs',vars(q))
    print('if staging both packings of a single dev seed, one per disk: raw body each',unit,'allocated pair',dev,'sum',sum(dev))
    print('old and current are independent snapshots, no automatic credits for occupied space')
    for stage,free in [('old',q.old),('current',q.current)]:
        if free is None:
            print('no current measurement')
            continue
        for pending,retain in product((q.dev08,Z),(False,True)):
            plan=case(q.tmp06 or dev,q.tmp07 or dev,q.tmp08,(q.pin06,q.pin07,q.pin08),retain)
            slack,rem,best=budgets(free,add(q.other,q.margin),pending,plan,q.holdout,side,q.block)
            print(stage,'dev08 extra',pending,'retain06and07',retain)
            print('increments 06 / 07 / 08 / carry to heldout',plan)
            print('slack 06 / 07 / 08',slack,'all nonnegative',min(map(min,slack))>=0)
            print('heldout budget after carry and outputs',rem,'common allocated body ceiling, home count, evo count',best)

if __name__=='__main__': main()
