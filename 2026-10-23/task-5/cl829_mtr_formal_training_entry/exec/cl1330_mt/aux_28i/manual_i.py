"""Synthetic ledger and independently tabulated totals. Does not import the reducer."""
import numpy as np

KEYS = ("toy0","toy1","toy2","toy3","toy4","toy5","toy6","toy7","toy8","toy9")
FOLD = (0,1,2,3,4,0,1,2,3,4)
LAYER = (0,1,3,6,7,8,2,4,9,5)
CUTS = (11.,12.,13.,14.,15.)
A = tuple(range(10))
B = (0,0,2,4,4,6,6,7,8,9)
Z = (6,)*10
SEEDS = (20261006,20261007,20261008)


def inputs(Partition,Record,single=False,empty=False):
    def bit(*col):
        return np.array([j in col for j in A])
    p = Partition(KEYS,np.array(FOLD),bit(0,1,2,3,4,5),np.array(LAYER),bit(1,4,8),CUTS)
    rows=[]
    for seed in SEEDS[:1] if single else SEEDS:
        t=0 if single else seed-SEEDS[1]
        base=np.arange(100.,110.)
        spec={
            "C|F0":([-2+t,3,1,-3,5,2],bit(0,1,2,3,4,5)),
            "S|F0":([4+t,0,-2,0,2,0],bit(0,2,4) if seed==SEEDS[1] else bit(0,1,2,4)),
            "N6|F0":([0,1,-3,3,0,2],bit(1,2,3,5)),
            "CG|F0":([0,0,0,0,3+t,-1],bit(4,5))
        }
        if not single:
            spec["Sdonor|F0"]=([2,-1,0,0,1,0],bit(0,1,4))
        totals={k:base+np.array(g+[0]*4) for k,(g,b) in spec.items()}
        rows.append(Record(seed,KEYS,dict(totals,baseline=base),{k:b for k,(g,b) in spec.items()}))
    m=np.array([Z,Z] if empty else [A,B],dtype="<i2")
    draws=np.tile(m,(10000,1))
    draws.flags.writeable=False
    return p,tuple(rows),draws


def expected(single=False,empty=False):
    # Tuple order is n, C, CG, N6, S, S-CG. Each column below was counted
    # by hand on the toy ledger, including non-replaceable positions.
    p10=((3,1,0,1,4,4),(7,5,2,2,0,-2))
    p10b=((4,-4,0,0,8,8),(6,11,6,-3,2,-4))
    near=((3,8,3,1,2,-1),(7,-2,-1,2,2,3))
    nearb=((3,10,6,0,4,-2),(7,-3,0,-3,6,6))

    def cell(n,a,b,z,tag=True):
        band=([0.,0.] if z else None) if empty else sorted([float(a),float(b)])
        v={"point":float(a),"n":n,"A95":band}
        if tag:
            v["missing"]="empty_draw" if band is None else None
        return v

    def block(point,other,i0,i1,r0,r1,zerogroup):
        out={}
        for i,group in enumerate(("low","rest")):
            u,w=point[i],other[i]
            names=("C","CG","N6","S","D"+str(i))
            out[group]={k:cell(u[0],u[j]/u[0],w[j]/w[0],i==zerogroup) for j,k in enumerate(names,1)}
            out[group]["contribution"]=u[5]/10
        return dict(groups=out,full_D=2/10,I=cell(10,i0,i1,False),R=cell(10,r0,r1,True))

    res=dict(stationary={
         "P10":block(p10,p10b,4/3-(-2/7),8/4-(-4/6),2/10,4/10,0),
         "near_stationary":block(near,nearb,-1/3-3/7,-2/3-6/7,5/10,10/10,1)},
         middle_high={"unit":"mm","seventh_cut_mps_by_fold":dict(zip("01234",CUTS)),
                      "v3_v6":dict(cell(3,-2/3,-2/2,False),contribution_full_mm=-2/10),
                      "v7_v9":dict(cell(4,0.,-2/4,False),contribution_full_mm=0.)})
    if single:
        return res
    # Independent signed totals A and B. The zero S gain at slot 1 is an
    # actual selection for 06 and 08, so the same-window contribution is -2.
    sums={"minus_CG":(2,6),"minus_donor_fill":(1,2),"minus_N6_fill":(1,9),
          "minus_S":(0,2),"same_windows_S_minus_C_F0":(1,9)}
    res["fallback"]={"all":{k:cell(10,a/10,b/10,True,False) for k,(a,b) in sums.items()},
                     "own":{k:cell(6,a/6,b/5,False,False) for k,(a,b) in sums.items()}}
    def row(o,u,c,d):
        return dict(n_O=o,n_U=u,sum_C_F0_O_mm=float(c),sum_C_F0_U_mm=float(d))
    common={"2":row(1,1,1,1),"3":row(1,0,-3,0),"4":row(0,0,0,0)}
    res["folds"]={
        "20261006":{**common,"0":row(1,1,-3,-3),"1":row(1,1,3,3)},
        "20261007":{**common,"0":row(1,1,-2,-2),"1":row(1,0,3,0)},
        "20261008":{**common,"0":row(1,1,-1,-1),"1":row(1,1,3,3)}}
    return res
