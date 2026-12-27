"""CL1053 planted paths; inputs only, never load label files."""
import hashlib
import numpy as np

WINDOWS=5858
MASTER=10532026
SPEEDS=(2.,5.)
BIAS={2.:.250,5.:.300}
AMPLITUDES={"P1a":.50,"P1b":1.00}
NOISE=.005
# Exact Top-1 shifts in metres for eight legal replacements, with duplicate
# shifts in the remaining slots. Group identity remains fixed across cases.
SHIFTS=(.28,-.28,1.72,1.88,-1.72,-1.88,.34,-.34)

def roster(fold_of, seed):
    counts=[0]*5
    for k in range(WINDOWS):
        wid=f"cl1053-synthetic-{k:05d}"
        f=fold_of(wid); j=counts[f]; counts[f]+=1
        speed=SPEEDS[(j//8)%2]
        sign=1 if j%2==0 else -1
        # Two paired windows per 8-window block get the menu signal.
        retain=(j%8)<2
        context=np.zeros(18)
        context[:3]=sign,float(retain),sign*float(retain)
        phase=seed%100
        origin=np.array([4000.+phase,-900.])
        xy0=origin+np.column_stack((speed*np.arange(1,31)/10,np.zeros(30)))
        yield dict(id=wid,index_number=3*k+2,fold=f,slots=list(range(32)),outside=[100],
                   checkpoint=f"CL1053-synthetic-{seed}",speed=speed,
                   origin=origin,heading=0.,context=context,cv=xy0+[.8,0.],xy0=xy0)
 
def path(meta,key):
    kind,i,j=key
    delta=SHIFTS[(i-1)%len(SHIFTS)] if kind=="R" else (.70 if kind=="D" else 0.)
    return meta["xy0"]+[delta,0.]

def raw_predictions(meta, menu, spec, log=False):
    score=np.array([.8,.05,.04,.03,.02,.01])
    if log:
        score=np.log(score)
    cache={}
    for key in menu(meta["slots"],meta["outside"],spec):
        signature=(key[0],(key[1]-1)%len(SHIFTS) if key[0]=="R" else 0)
        if signature not in cache:
            cache[signature]=path(meta,key)+np.array([[0,0],[0,.2],[0,.4],[0,.6],[0,.8],[0,1.]])[:,None,:]
        yield key,cache[signature],score,0

def implant(meta,s0,case,seed):
    """Only F0 context/speed and own unlabelled Top-1 geometry are used."""
    rng_seed=int.from_bytes(hashlib.sha256(f"{MASTER}|{seed}|{meta['id']}".encode()).digest()[:8],"little")
    rng=np.random.default_rng(rng_seed)
    noise=rng.uniform(-NOISE,NOISE,(30,2))
    bit=int(rng.integers(2))
    sign=int(np.sign(meta["context"][0]))
    deterministic=s0+[0.,BIAS[meta["speed"]]]
    chosen=None
    if case in AMPLITUDES:
        deterministic=deterministic+[0.,sign*AMPLITUDES[case]]
    elif case=="P2" and meta["context"][1]>0:
        slot=(3 if sign>0 else 5)+bit
        chosen=("R",slot,0)
        deterministic=path(meta,chosen)
    elif case not in ("P0","P2"):
        raise ValueError(case)
    return deterministic+noise,deterministic,chosen
