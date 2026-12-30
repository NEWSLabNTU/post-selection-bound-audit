"""Increment using only a new external pair of free-byte readings.
Import the frozen planning formulae, never their default examples or self checks.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from contextlib import redirect_stdout
from io import StringIO
from types import SimpleNamespace
from workspace29j import parse, plus, gap, F3, CONTROL, MAIN, BACK, ZERO, assess, STEPS
from limits import solve, unit, ceil_b, floor_b

def latest():
    args=parse()
    if args.now is None or tuple(args.seconds)!=(23760,)*4:
        raise ValueError("requires explicit snapshot and 29J illustrative 6.6h assumptions")
    unpaid=plus(args.pending,args.extra,args.logs)
    G=1<<30
    p=SimpleNamespace(actions=4975485,block=(4096,4096),directory=(4096,4096),
         sides=(3*G-(8<<20),1<<20,7<<20),other=unpaid,margin=(6*G,6*G),out=(32*G,0),
         bodies=None,free_inodes=None)
    print("inputs",vars(args),"new snapshot",args.now,"heldout assumptions",vars(p))
    print("Disk order: home, evo. Early 08 is a scenario. No unseen allocation assumed recoverable.")
    for who in ("HH","HE","EH","EE","released_keep_controls","released_all"):
        carry=ZERO
        print("scenario",who)
        for i,step in enumerate(STEPS):
            H=who[i//2]!='E'
            costs=(F3,F3) if not i%2 else ((MAIN,BACK) if H else (BACK,MAIN))
            margin=assess(args.now,unpaid,carry,costs,args.seconds[i])
            early=gap(margin,args.dev08)
            print(step,"margin deferred",margin,"early",early,"shortfall",tuple(max(0,-s) for s in early))
            if len(who)==2: carry=plus(carry,costs,(CONTROL,0))
            if who=="released_keep_controls": carry=plus(carry,(CONTROL,0))
        print("carried dev work",carry)
        for dev in (ZERO,args.dev08):
            pending=plus(dev,carry)
            with redirect_stdout(StringIO()):
                eq,h=solve(p,args.now,pending)
            free_after=gap(args.now,plus(unpaid,pending))
            caps=gap(free_after,plus(p.margin,p.out))
            side=sum(p.sides)+4096
            body=sum(floor_b(c,4096) for c in caps)-6*side
            whole=ceil_b(p.actions*unit,4096)+side
            n=[max(0,c//whole) for c in caps]
            print("08 residual",dev,"free before heldout",free_after,"estimated stage room",caps,
                  "pooled necessary",body,"equal-size ceiling",eq,"equal split",h,6-h,
                  "whole raw counts",n,"third minimum incl 4GiB",max(0,6-sum(n))*whole+4*G if sum(n)<6 else 0)
    print("Conditional only. The four steps require separate fresh measurements.")

if __name__=="__main__": latest()
