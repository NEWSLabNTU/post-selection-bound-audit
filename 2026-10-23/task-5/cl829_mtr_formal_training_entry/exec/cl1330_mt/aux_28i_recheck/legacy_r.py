"""Static account of the first hand table. Never import any 28I module."""
import ast,sys
from pathlib import Path
from intake_r import base,verify,bound,eq
def absorb():
    bound(Path(__file__),sys.argv[1])
    bound(base/"scalar_r.py","47143ab7745d119d770e78c3d03b59147669768e71d006d8b4ca7791ea553fdb")
    return ast.parse(verify(46).decode("utf-8-sig"))
source=absorb()
import scalar_r
def literal(name):
    return ast.literal_eval(next(x.value for x in ast.walk(source) if isinstance(x,ast.Assign)
                          and isinstance(x.targets[0],ast.Name) and x.targets[0].id==name))
def old(mode):
    # Static transcription of input literals and affine offsets in manual_i
    # lines 4-33. The baseline cancels on every integer in this table.
    pos=tuple(range(10))
    rows=[]
    for seed in literal("SEEDS")[:1] if mode=="single" else literal("SEEDS"):
        t=seed-20261007 if mode!="single" else 0
        x={"C":[-2+t,3,1,-3,5,2],"CG":[0,0,0,0,3+t,-1],
           "S":[4+t,0,-2,0,2,0],"N6":[0,1,-3,3,0,2]}
        bits={"C":range(6),"CG":(4,5),"S":(0,2,4) if seed==20261007 else (0,1,2,4),
              "N6":(1,2,3,5)}
        if mode!="single":
            x["Sdonor"]=[2,-1,0,0,1,0]
            bits["Sdonor"]=(0,1,4)
        totals={k:v+[0]*4 for k,v in x.items()}
        totals["baseline"]=[0]*10
        rows.append((seed,totals,{k:[i in b for i in pos] for k,b in bits.items()}))
    return dict(order=literal("KEYS"),fold=literal("FOLD"),layer=literal("LAYER"),own=pos[:6],
                near=(1,4,8),cuts=literal("CUTS"),rows=rows,
                draws=((6,)*10,)*2 if mode=="empty" else (pos,literal("B")))

def old_table(mode):
    # Expand the originally written table without invoking its functions.
    def cell(n,point,b,valid,reason=True):
        band=([0.,0.] if valid else None) if mode=="empty" else sorted((float(point),float(b)))
        item={"n":n,"point":float(point),"A95":band}
        if reason:item["missing"]="empty_draw" if band is None else None
        return item
    report={"stationary":{},"middle_high":{"unit":"mm",
           "seventh_cut_mps_by_fold":dict(zip("01234",literal("CUTS"))),
           "v3_v6":dict(cell(3,-2/3,-2/2,False),contribution_full_mm=-2/10),
           "v7_v9":dict(cell(4,0.,-2/4,False),contribution_full_mm=0.)}}
    for k,m,other,empty_side,pair,retreat in (
        ("P10","p10","p10b",0,(4/3-(-2/7),8/4-(-4/6)),(2/10,4/10)),
        ("near_stationary","near","nearb",1,(-1/3-3/7,-2/3-6/7),(5/10,10/10))):
        g={}
        for i,loc in enumerate(("low","rest")):
            a,b=literal(m)[i],literal(other)[i]
            g[loc]={col:cell(a[0],a[j]/a[0],b[j]/b[0],i==empty_side)
                    for j,col in enumerate(("C","CG","N6","S","D"+str(i)),1)}
            g[loc]["contribution"]=a[5]/10
        report["stationary"][k]=dict(groups=g,full_D=2/10,
                                        I=cell(10,*pair,False),R=cell(10,*retreat,True))
    if mode!="single":
        report["fallback"]={kind:{k:cell(n,v[0]/n,v[1]/b,kind=="all",False)
                                   for k,v in literal("sums").items()}
                            for kind,n,b in (("all",10,10),("own",6,5))}
        def fold(i,j,c,d):
            return dict(n_O=i,n_U=j,sum_C_F0_O_mm=float(c),sum_C_F0_U_mm=float(d))
        report["folds"]={str(s):{"0":fold(1,1,z,z),
                              "1":fold(1,0,3,0) if s==20261007 else fold(1,1,3,3),
                              "2":fold(1,1,1,1),"3":fold(1,0,-3,0),"4":fold(0,0,0,0)}
                              for s,z in zip(literal("SEEDS"),(-3,-2,-1))}
    return report

def flatten(z,key=""):
    if isinstance(z,dict):
        for k,v in z.items():
            yield from flatten(v,key+"/"+k)
    elif isinstance(z,list):
        for k,v in enumerate(z):
            yield from flatten(v,key+"/"+str(k))
    else:
        yield key,z

print("Old static discrepancy inventory only. Input source versus handwritten values. No subject run.")
for mode in ("joint","single","empty"):
    sample=old(mode)
    actual,cells,_=scalar_r.calc(sample)
    hand=old_table(mode)
    for key,label in (("mid","v3_v6"),("high","v7_v9")):
        for tick,(members,sums) in enumerate(cells[key]):
            counts=([3,3,2] if key=="mid" else [4,4,4]) if mode!="empty" else ([3,0,0] if key=="mid" else [4,0,0])
            print(mode,key,tick,"members",members,"observed count=",len(members),"expected hand=",counts[tick],
                  "numerator",sums["delta"])
    a=dict(flatten(actual))
    b=dict(flatten(hand))
    keys=sorted(set(a)|set(b))
    delta=[]
    for k in keys:
        u,v=a.get(k,"absent"),b.get(k,"absent")
        if u!=v or type(u)!=type(v):
            print(mode,"DIFFERENCE",k,"observed scalar=",u,"expected old hand=",v)
            delta.append(k)
    print(mode,"compared leaves",len(keys),"differences",len(delta))
print("Original acceptance remains failed. No repairs. No original process invoked.")
absorb()
