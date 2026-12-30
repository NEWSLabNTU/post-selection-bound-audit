"""Stage one. Independent scalar hand table vs explicit positions and terms."""
from fractions import Fraction
from pathlib import Path
import json,sys
from intake_r import eq,base,bound,verify
def fixed():
    bound(Path(__file__),sys.argv[1])
    bound(base/"sample_r.py","a2ce2a41712d5227787eaac9b034ec44a58ea3a546072e806220787d2c6ade78")
    bound(base/"scalar_r.py","47143ab7745d119d770e78c3d03b59147669768e71d006d8b4ca7791ea553fdb")
    for k in (61,62,12,13,14,15,34):
        verify(k)
    plan=bound(base/"TABLE_PROTOCOL_R.md",sys.argv[2])
    log=bound(base/"CLAIMS_TABLE_PROTOCOL_R.txt",sys.argv[3]).decode("utf-8-sig").splitlines()
    eq("table protocol",log[-1],"RESULT: PASS")
    eq("table binding","draft sha256 after fill: "+sys.argv[2] in log,True)
fixed()
import sample_r,scalar_r

# A separate by-hand unit row for every position. C,G,N,S,D,retreat-P,
# retreat-near,minus-G,minus-donor-fill,minus-N-fill,minus-S,same.
# Row 1 last column is zero on the second seed only.
T=[
 (3,0,1,1,1,1,1, 1,1,0,0,-2),
 (-3,0,-2,0,0,0,0, 0,-2,2,0,3),
 (2,3,0,2,-1,-1,2, 0,0,0,1,0),
 (-2,-1,0,4,5,4,5, 0,0,0,-5,0),
 (1,0,3,-1,-1,-1,-1, -1,2,-4,0,-2),
 (-3,0,-1,0,0,0,0, 0,0,0,0,0),
 (0,)*12,
 (5,2,1,-2,-4,-4,-4, 0,0,0,4,0),
 (0,)*12,(0,)*12,(0,)*12,
 (-1,0,2,3,3,3,3, 3,4,1,0,4)]
fields=("C","CG","N6","S","delta","retreatP10","retreatnear_stationary",
        "minus_CG","minus_donor_fill","minus_N6_fill","minus_S","same_windows_S_minus_C_F0")
levels=((1,),(8,),(3,),(5,),(7,),(9,),(0,10),(4,11),(2,),(6,))
groups={"all":tuple(range(12)), "own":(0,1,2,3,4,5,7,11),
        "P10":(1,3,8), "mid":(0,5,7,9,10), "high":(2,4,6,11),
        "P10_rest":(0,2,4,5,6,7,9,10,11), "near_stationary":(0,2,6,8),
        "near_stationary_rest":(1,3,4,5,7,9,10,11)}
once=(1,)*12
other=(1,3,0,1,1,0,2,0,0,1,2,1)
empty=(0,)*9+(7,5,0)
denominators={"all":(12,12,12),"own":(8,7,0),"P10":(3,4,0),"mid":(5,4,12),
              "high":(4,4,0),"P10_rest":(9,8,12),"near_stationary":(4,3,0),
              "near_stationary_rest":(8,9,12)}
eq("key roster",len(set(sample_r.ORDER)),12)
eq("fold slots",tuple(tuple(i for i,a in enumerate(sample_r.FOLD) if a==k) for k in range(5)),
    ((3,9),(1,6),(4,7,10),(2,8,11),(0,5)))
for index,want in enumerate(levels):
    eq("level "+str(index),tuple(i for i,l in enumerate(sample_r.LAYER) if l==index),want)
book={}
for mode in ("joint","single","empty"):
    spec=sample_r.toy(mode)
    out,cells,records=scalar_r.calc(spec)
    seeds=(20261006,) if mode=="single" else (20261006,20261007,20261008)
    eq(mode+" seeds",list(records),list(map(str,seeds)))
    keys=fields[:7] if mode=="single" else fields
    ref=[]
    for scale,seed in enumerate(seeds,1):
        rows=[]
        for i,v in enumerate(T):
            row={k:scale*val for k,val in zip(keys,v)}
            if len(keys)==12 and scale==2 and i==1:row[keys[-1]]=0
            eq(f"{mode} {seed} slot {i} terms",records[str(seed)][i],row)
            rows.append(row)
        ref.append(rows)
        if mode!="single":
            for f,unit in enumerate((None, -3,1,-1,3)):
                u=unit is not None and (f!=1 or scale!=2)
                expect=dict(n_O=int(unit is not None),n_U=int(u),sum_C_F0_O_mm=float((unit or 0)*scale),
                            sum_C_F0_U_mm=float(unit*scale if u else 0))
                eq(f"{mode} fold {seed}/{f}",out["folds"][str(seed)][str(f)],expect)
    eq(mode+" supports",set(cells)==set(groups),True)
    pattern=(0,2,2) if mode=="empty" else (0,0,1)
    for tick,z in enumerate(pattern):
        weight=(once,other,empty)[z]
        for name,indices in groups.items():
            got,sums=cells[name][tick]
            locations=[i for i in indices for _ in range(weight[i])]
            prefix=f"{mode} {tick} {name}"
            eq(prefix+" positions",sorted(got),locations)
            eq(prefix+" mass",len(got),denominators[name][z])
            terms={k:Fraction(sum(r[i][k]*weight[i] for r in ref for i in indices),len(seeds)) for k in keys}
            eq(prefix+" signed sums",sums,terms)
        for names in (("P10","mid","high"),("P10","P10_rest"),("near_stationary","near_stationary_rest")):
            eq(mode+" closure "+str(tick)+" "+str(names),
               {k:sum(cells[name][tick][1][k] for name in names) for k in keys},cells["all"][tick][1])
        for name in ("P10","near_stationary"):
            left,right=cells[name][tick],cells[name+"_rest"][tick]
            eq(mode+" retreat "+str(tick)+name,cells["all"][tick][1]["retreat"+name],
               left[1]["S"]+right[1]["delta"])
    for arm in ("P10","near_stationary"):
        g=out["stationary"][arm]
        eq(mode+" full denominator "+arm,g["full_D"],float(cells["all"][0][1]["delta"]/12))
        for side,m in [("low",arm),("rest",arm+"_rest")]:
            eq(mode+" full contribution "+m,g["groups"][side]["contribution"],
               float(cells[m][0][1]["delta"]/12))
    for k,m in (("v3_v6","mid"),("v7_v9","high")):
        eq(mode+" segment count "+m,out["middle_high"][k]["n"],denominators[m][0])
        eq(mode+" segment contribution "+m,out["middle_high"][k]["contribution_full_mm"],
           float(cells[m][0][1]["delta"]/12))
    book[mode]=out
fixed()
target=base/"records/reference_r.json"
eq("fresh table",target.exists(),False)
with target.open("x",encoding="utf-8") as f:
    json.dump(book,f,sort_keys=True,indent=1,allow_nan=False)
print("REFERENCE CHECKED. No subject program imported.")
