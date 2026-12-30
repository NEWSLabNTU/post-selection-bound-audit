"""Scalar reference independent of the tested NumPy implementation.
Only two deterministic equiprobable draws are used in this hand calculation.
"""
from fractions import Fraction


def mean(x):
    return sum(x,Fraction(0))/len(x)


def rat(s,n):
    return float(Fraction(s,n)) if n else None


def calc(sample):
    n=len(sample["order"])
    own=set(sample["own"])
    ticks=(tuple(range(n)),*sample["draws"])
    near=set(sample["near"])
    layer=sample["layer"]
    pos={
        "all":set(range(n)), "own":own,
        "P10":{i for i,l in enumerate(layer) if l in (0,1,2)},
        "mid":{i for i,l in enumerate(layer) if l in (3,4,5,6)},
        "high":{i for i,l in enumerate(layer) if l in (7,8,9)},
        "near_stationary":near}
    for name in ("near_stationary","P10"):
        pos[name+"_rest"]=pos["all"]-pos[name]
    # Each row is a single source position. Draws are walked by index, so a
    # repetition is counted once per occurrence regardless of which gate fired.
    records=sample["rows"]
    formal=len(records)==3
    names=("C","CG","N6","S","delta","retreatP10","retreatnear_stationary")
    diff=("minus_CG","minus_donor_fill","minus_N6_fill","minus_S","same_windows_S_minus_C_F0")
    columns=names+diff if formal else names
    by_seed={}
    fold_book={}
    for seed,total,bits in records:
        rows=[]
        book={str(f):dict(n_O=0,n_U=0,sum_C_F0_O_mm=0.,sum_C_F0_U_mm=0.) for f in range(5)}
        for i in range(n):
            base=total["baseline"][i]
            data={k:total[k][i]-base for k in bits}
            s,g=data["S"],data["CG"]
            v={k:data[k] for k in names[:4]}
            v["delta"]=s-g
            for name in ("P10","near_stationary"):
                v["retreat"+name]=s-(0 if i in pos[name] else g)
            if formal:
                take=bits["CG"][i]
                picked=g if take else s
                ref=(g,g if take else data["Sdonor"],g if take else data["N6"],s)
                for k,a in zip(diff[:4],ref):
                    v[k]=picked-a
                closed=i in own and not take
                same=closed and bits["S"][i]
                v[diff[4]]=total["S"][i]-total["C"][i] if same else 0
                line=book[str(sample["fold"][i])]
                for group,yes in (("O",closed),("U",same)):
                    if yes:
                        line["n_"+group]+=1
                        line["sum_C_F0_"+group+"_mm"]+=data["C"]
            rows.append(v)
        by_seed[str(seed)]=rows
        if formal:
            fold_book[str(seed)]=book
    # Keep rational totals until the prescribed conversion to a mean.
    joint=[{k:mean([v[i][k] for v in by_seed.values()]) for k in columns} for i in range(n)]
    cells={}
    for key,mask in pos.items():
        groups=[]
        for draw in ticks:
            ii=[i for i in draw if i in mask]
            sums={k:sum((joint[i][k] for i in ii),Fraction(0)) for k in columns}
            groups.append((ii,sums))
        cells[key]=groups

    def effect(m,vals,tag=True):
        valid=all(x is not None for x in vals)
        # Each draw is repeated ten thousand times. The two percentiles
        # land entirely inside their respective constant blocks.
        z={"n":m,"point":vals[0],"A95":sorted(vals[1:]) if valid else None}
        if tag:
            z["missing"]=None if valid else ("empty_support" if not m else "empty_draw")
        return z

    def series(mask,k):
        return [rat(s[k],len(ii)) for ii,s in cells[mask]]

    def item(mask,k,tag=True):
        return effect(len(pos[mask]),series(mask,k),tag)

    def contribution(mask):
        return rat(cells[mask][0][1]["delta"],n)

    out={"stationary":{},"middle_high":dict(unit="mm",
         seventh_cut_mps_by_fold={str(i):v for i,v in enumerate(sample["cuts"])})}
    for name in ("P10","near_stationary"):
        rest=name+"_rest"
        groups={}
        for loc,mask,dname in (("low",name,"D0"),("rest",rest,"D1")):
            parts={k:item(mask,k) for k in names[:4]}
            parts[dname]=item(mask,"delta")
            parts["contribution"]=contribution(mask)
            groups[loc]=parts
        # Subtract paired binary64 conditional means before the quantiles.
        paired=[a-b if a is not None and b is not None else None
                for a,b in zip(series(name,"delta"),series(rest,"delta"))]
        out["stationary"][name]=dict(groups=groups,full_D=contribution("all"),
              I=effect(n if paired[0] is not None else 0,paired),R=item("all","retreat"+name))
    for key,mask in (("v3_v6","mid"),("v7_v9","high")):
        out["middle_high"][key]=dict(item(mask,"delta"),contribution_full_mm=contribution(mask))
    if formal:
        out["fallback"]={s:{k:item(s,k,False) for k in diff} for s in ("all","own")}
        out["folds"]=fold_book
    return out,cells,by_seed
