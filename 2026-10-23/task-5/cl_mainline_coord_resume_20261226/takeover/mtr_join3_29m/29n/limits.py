"""Offline arithmetic only. Inputs are numbers, not paths. No network or data reader.

Each available volume is already deduplicated and quota-clipped by the caller.
29M planning estimates are illustrative. A case without an 08 reservation does
not reclaim occupied space. Do not specify an 08 charge already in --current.
"""
from argparse import ArgumentParser
from itertools import product
from types import SimpleNamespace
from contextlib import redirect_stdout
from io import StringIO

GBI = 1 << 30
N = 6
unit = (64 * 30 * 2 + 64) * 4 + 7


def cli():
    spec = ArgumentParser(description=__doc__)
    spec.add_argument("--old", nargs=2, type=int, default=(194055577600, 166962868224))
    spec.add_argument("--current", nargs=2, type=int)
    spec.add_argument("--other", nargs=2, type=int, default=(0, 0), help="other pending bytes excluding dev08")
    spec.add_argument("--dev08", nargs=2, type=int, default=(46000000000, 46000000000))
    spec.add_argument("--out", nargs=2, type=int, default=(32 * GBI, 0), help="outputs, private data and scratch")
    spec.add_argument("--margin", nargs=2, type=int, default=(6 * GBI, 6 * GBI))
    spec.add_argument("--block", nargs=2, type=int, default=(4096, 4096))
    spec.add_argument("--directory", nargs=2, type=int, default=(4096, 4096))
    spec.add_argument("--sides", nargs=3, type=int, default=(3 * GBI - (8 << 20), 1 << 20, 7 << 20))
    spec.add_argument("--actions", type=int, default=4975485)
    spec.add_argument("--free-inodes", nargs=2, type=int, help="after all non-cache commitments")
    spec.add_argument("--bodies", nargs=6, type=int, help="six measured payloads in seed order, formal then certificate per seed")
    p = spec.parse_args()
    for k, seq in vars(p).items():
        if seq is None:
            continue
        if k == "actions":
            seq = (seq,)
        if min(seq) < (1 if k in {"actions","block","directory","sides","bodies"} else 0):
            spec.error(k)
    if p.bodies and max(p.bodies) > p.actions * unit:
        spec.error("oversized body or wrong action count")
    return p


def ceil_b(x,b):
    return -(-x // b)*b


def floor_b(x,b):
    return x // b * b


def solve(p, free, charge):
    raw = p.actions * unit
    sides = [sum(ceil_b(x,b) for x in (*p.sides, p.directory[i])) for i,b in enumerate(p.block)]
    overhead = [p.other[i] + p.out[i] + p.margin[i] + charge[i] for i in (0,1)]
    cap = [free[i] - overhead[i] for i in (0,1)]
    rawledger = [ceil_b(raw,b) + sides[i] for i,b in enumerate(p.block)]
    print("disk", free, "additional-08", charge, "fixed", overhead, "stage capacity", cap,
          "per-ledger side+dir", sides, "allocated raw ledger", rawledger, "cache inodes per ledger",5)
    cases = []
    for n in range(N+1):
        k = [n,N-n]
        avail = [floor_b(cap[i]-k[i]*sides[i], b) for i,b in enumerate(p.block)]
        lim = [floor_b(avail[i]//k[i], b) if k[i] else 0 for i,b in enumerate(p.block)]
        inode_ok = not p.free_inodes or all(5*k[i] <= p.free_inodes[i] for i in (0,1))
        valid = inode_ok and all(avail[i] >= k[i]*p.block[i] for i in (0,1))
        equal = min([raw]+[lim[i] for i in (0,1) if k[i]]) if valid else 0
        total = sum(min(k[i]*raw,avail[i]) for i in (0,1)) if valid else 0
        need = [overhead[i]+k[i]*rawledger[i] for i in (0,1)]
        cases.append((equal,total,n))
        print("split",k,"body pools",avail,"equal per side",lim,"equal all",equal,
              "input fraction %.7f%%"%(100*equal/raw),"raw needs",need,
              "extra for raw", [max(need[i]-free[i],0) for i in (0,1)],
              "new inodes", [5*x for x in k], "inode gate",inode_ok if p.free_inodes else "unknown")
    maxeq, _, eqsplit = max(cases)
    maxsum = max(x[1] for x in cases)
    print("equal-limit",maxeq,"home/evo",eqsplit,N-eqsplit, "ratio %.7f%%"%(100*maxeq/raw),
          "pooled necessary only",maxsum, "ratio %.7f%%"%(100*maxsum/(N*raw)),
          "raw additional bytes lower bound",max(0, N*min(rawledger)-sum(cap)))
    print("at least two of three formal bodies together: sum of smallest two allocations <= ",
          max(floor_b(cap[i]-2*sides[i],p.block[i]) for i in (0,1)))
    if p.bodies:
        fits = []
        for plan in product((0,1),repeat=N):
            used = [overhead[i]+sum(sides[i]+ceil_b(p.bodies[j],p.block[i])
                    for j,v in enumerate(plan) if v==i) for i in (0,1)]
            if all(used[i]<=free[i] and (not p.free_inodes or plan.count(i)*5<=p.free_inodes[i]) for i in (0,1)):
                fits.append((plan, used))
        print("whole plans within supplied limits",len(fits),"example",fits[:1])
    return maxeq, eqsplit


def edge_test():
    # Constructed one-block case: six equal ledgers with three side files and a directory.
    # A payload of 1 byte rounds up to 4. Total 20 per ledger. Deduct 1 byte at the left edge.
    dummy = SimpleNamespace(actions=1,block=(4,4),directory=(4,4),sides=(1,1,1),margin=(0,0),
                            other=(0,0),out=(0,0),free_inodes=(15,15),bodies=None)
    with redirect_stdout(StringIO()):
        exact = solve(dummy,(60,60),(0,0))[0]
        short = solve(dummy,(59,60),(0,0))[0]
    for label,want,got in (("round",4,ceil_b(1,4)),("equal",4,exact),("short",0,short)):
        print(label, "observed",got,"expected",want)
        if got != want:
            raise ArithmeticError(label)


if __name__=="__main__":
    p=cli()
    print("parameters", vars(p))
    edge_test()
    print("raw logical",unit,unit*p.actions,unit*p.actions*N)
    for label,free in (("old", p.old),("current",p.current)):
        if free is None:
            print(label,"not supplied")
            continue
        for dev in (p.dev08,(0,0)):
            print("case",label)
            solve(p,free,dev)
