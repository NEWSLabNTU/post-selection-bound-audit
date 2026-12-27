"""Wayformer v0.6. Summary-only functions. No raw inputs or launch rights.
Caller has already checked identity, supports, R, V, data integrity and
the original signed Addendum 04 bytes. None denotes an expected missing cell.
"""
from math import isfinite
from numbers import Real
from hashlib import sha256

SEEDS = (20261006,20261007,20261008)
W = "73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff"
SEARCH = ("N1","N1b")
SECOND = tuple((k,100) for k in SEARCH) + (("N2",10),("N2",100))
THIRD = tuple((k,mm) for k in SEARCH for mm in (300,1000,3000))

def require(ok):
    if not ok: raise ValueError("inconsistent summary")

def fixed_lines(raw):
    require(sha256(raw).hexdigest()==W)
    lines=raw.decode("utf-8-sig").splitlines()
    return {n:lines[n-1].split("> ",1)[1].strip() for n in
            (244,248,252,284,286,290,294,298)}

def complete(m):
    require(set(m)==set(SEEDS) and all(type(x) is bool for x in m.values()))
    return all(m.values())

def finite(x):
    if x is None:return False
    require(isinstance(x,Real) and not isinstance(x,bool))
    return isfinite(x)

def bands(values,methods):
    required=[(s,k) for s in SEEDS for k in methods]
    require(set(values)<=set(required))
    result={}
    for key in required:
        pair=values.get(key)
        a,b=(None,None) if pair is None else pair
        lo,hi=finite(a),finite(b)
        if lo and hi:require(a<=b)
        result[key]=(a if lo else None,b if hi else None)
    return result

def decide(raw,passed,search100,zero_v,r10,r100,normalized100):
    # x-axis in millimetres, normalized100 is (S, S-prime), not T or R.
    if not complete(passed):return ("not_applicable",()),("not_applicable",())
    lines=fixed_lines(raw)
    b=bands(search100,SEARCH)
    if any(None in v for v in b.values()):nine=("numbers_missing",())
    else:
        high=[k for k in SEARCH if all(b[s,k][0]>.5 for s in SEEDS)]
        if high:
            text=tuple(lines[244].replace("14L","31L").replace(
                "[single-object / all-object]",name) for k,name in
                zip(SEARCH,("single-object","all-object")) if k in high)
            if high==["N1b"]:text+=(lines[248].replace("√14","√31"),)
            nine=("high",text)
        elif all(hi<=.2 for lo,hi in b.values()):nine=("low",(lines[252],))
        else:nine=("numbers",())
    require(set(r10)<=set(SEEDS) and set(r100)<=set(SEEDS))
    if not complete(zero_v) or not all(
            finite(r10.get(s)) and finite(r100.get(s)) and r10[s]>=r100[s] for s in SEEDS):
        return nine,("investigate_prerequisite",())
    b=bands(normalized100,("S","Sprime"))
    witnesses=tuple(lines[284 if k=="S" else 286].replace("{B}",str(s))
                    for (s,k),(lo,hi) in b.items() if hi is not None and hi<0)
    if witnesses:return nine,("investigate_negative",witnesses)
    if any(None in v for v in b.values()):return nine,("numbers_missing",())
    for line,test in ((290,lambda a,b:a>=.8),(294,lambda a,b:a>=.5),
                      (298,lambda a,b:a<=0<=b<=.2)):
        if all(test(*v) for v in b.values()):return nine,("W"+str(line),(lines[line],))
    return nine,("numbers",())

def curve(seed,main_support,second_receipt,third_receipt):
    # Per-seed already authenticated reductions only. No 100mm repetition.
    require(seed in SEEDS and isinstance(main_support,str) and len(main_support)==64
            and all(x in "0123456789abcdef" for x in main_support))
    result=[]
    for receipt,stage,items in [(second_receipt,2,SECOND),(third_receipt,3,THIRD)]:
        require((receipt.seed,receipt.stage,receipt.support)==(seed,stage,main_support))
        require(set(receipt.summary)==set(items))
        result.extend((k,mm,receipt.summary[k,mm]) for k,mm in items if k in SEARCH)
    return tuple(sorted(result))
