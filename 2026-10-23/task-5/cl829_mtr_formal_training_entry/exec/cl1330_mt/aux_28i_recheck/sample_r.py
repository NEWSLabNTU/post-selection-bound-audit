"""A new toy population. No computed answers or original arrays."""
ORDER = ("rK","rA","rM","rD","rZ","rP","rB","rV","rT","rL","rQ","rW")
SEEDS = (20261006,20261007,20261008)
FOLD = (4,1,3,0,2,4,1,2,3,0,2,3)
LAYER = (6,0,8,2,7,3,9,4,1,5,6,7)
OWN = (0,1,2,3,4,5,7,11)
NEAR = (0,2,6,8)
CUTS = (23.,21.,25.,22.,24.)
A = (11,2,4,0,6,3,10,9,5,7,1,8)
B = (0,1,1,1,3,4,6,6,9,10,10,11)
Z = (9,10,10,9,9,9,10,9,10,9,10,9)
GAINS = {
    "C":  (3,-3, 2,-2, 1,-3,0, 5,0,0,0,-1),
    "CG": (0, 0, 3,-1, 0, 0,0, 2,0,0,0, 0),
    "S":  (1, 0, 2, 4,-1, 0,0,-2,0,0,0, 3),
    "N6": (1,-2, 0, 0, 3,-1,0, 1,0,0,0, 2),
    "Sdonor":(0,2,-2,1,-3,1,0,0,0,0,0,-1)
}
BITS = {"C":OWN, "CG":(2,3,5,7), "S":(0,1,2,3,4,7,11),
        "N6":(0,1,4,5,7,11),"Sdonor":(1,2,3,4,5,11)}


def toy(mode):
    n=len(ORDER)
    records=[]
    for scale,seed in enumerate(SEEDS[:1] if mode=="single" else SEEDS,1):
        base=[50+scale+2*j for j in range(n)]
        totals={"baseline":base}
        bits={}
        for k,g in GAINS.items():
            if mode=="single" and k=="Sdonor":
                continue
            totals[k]=[base[j]+scale*g[j] for j in range(n)]
            bits[k]=[j in BITS[k] and not (scale==2 and k=="S" and j==1) for j in range(n)]
        records.append((seed,totals,bits))
    return dict(order=ORDER,fold=FOLD,layer=LAYER,own=OWN,near=NEAR,cuts=CUTS,
                rows=records,draws=(Z,Z) if mode=="empty" else (A,B))
