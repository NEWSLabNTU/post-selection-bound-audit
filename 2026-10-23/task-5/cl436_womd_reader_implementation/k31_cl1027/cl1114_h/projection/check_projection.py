"""PC only. CL1114 H-2. Every scene, trajectory, donor and gate here is synthetic."""
import hashlib
import json
from pathlib import Path
import sys
import numpy as np
import projected as P

C = P.C
N = 8
IDS = ["synthetic-%02d"%j for j in range(N)]
M = P.draws.build_matrix(N)


def check(key, actual, expected):
    print(key,"observed",actual,"expected",expected,flush=True)
    if actual != expected:
        raise AssertionError(key)


def reject(key,fn):
    try:
        fn()
    except ValueError as e:
        return str(e)
    return "did not reject "+key


def fixture(name,sidx):
    seed = C.SEEDS[sidx]
    rows,actions = [],[]
    y = np.zeros((N,30,2))
    pools = P.PS.load_core().ref.C.donor_pools([0]*N,list(range(N)),np.full(N,1000.),IDS)
    for i,w in enumerate(IDS):
        n,L = (31,2) if i<N-1 else (2,0)
        menu = [["S0",-1,-1]] + [["D",j+1,-1] for j in range(n)]
        menu += [["R",j+1,k] for j in range(n) for k in range(L)]
        menu += [["O",j+1,-1] for j in range(n)]
        xy = np.zeros((len(menu),6,30,2))
        xy[...,0] = 1.
        xy[1:n+1,:,:,0] = 1.25
        winner = None
        if L:
            xy[n+1:n+1+n*L,:,:,0] = 1.125
            xy[n+1+sidx,:,:,0] = .75
            winner = [1+sidx//L,sidx%L]
        rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261118,12,sidx,i])))
        pool = np.asarray(pools[i],int)
        donors = pool[rng.integers(0,len(pool),size=20)]
        active = 1+n+n*L
        rows.append(dict(id=w,slots=list(range(n+1)),outside=["z","a"][:L],fold=C.fold_of(w),
                         winner=winner,abstain=not L,actions=menu,top1=[3]*len(menu),
                         action_ade=(xy[:,3,0,0]*1000.).tolist(),donor_indices=donors.tolist()))
        actions.append(dict(Y=xy[:active,3],M6=xy[0],k0=3,kind=np.r_[0,np.ones(n,int),np.full(n*L,2,int)],
                            deletion6=xy[1:n+1],replacement6=lambda xy=xy,n=n,end=active:xy[n+1:end]))
    sha = C.donor_sequence_sha256(IDS,[r["donor_indices"] for r in rows])
    doc = P.seed(name,seed,rows,actions,y,[0]*N,donor_sha=sha)
    check(name+str(seed)+" hook",(doc["status"],doc["failure"]),("complete",None))
    check("S5/S6 site and draws",(doc["site_index"],len(doc["replicates"]),doc["donor_sequence"]["hook_sha256"]),
          ({"DenseTNT":6,"NDPNet":5}[name],1000,sha))
    q = doc["point"]["primary"]
    check("K4 all deletions, L K p",(q["losses"],q["L"],q["K"],q["p"]),((N-1)*31+2,1.,1.,1.))
    check("K5 companion all groups",len(doc["companion"]["min6"]),3)
    if not sidx:
        bad = P.seed(name,seed,rows,actions,y,[0]*N,donor_sha="0"*64)
        check("one-field incorrect digest",(bad["status"],bad["failure"]["category"]),
              ("failed","donor_sequence_mismatch"))
    return dict(model=name,seed=seed,gate={"pass":True},scenes=rows,donor_sha=sha,projection=doc,
                summary=dict(E={"mean":1000.},H={"mean":250.*(N-1)/N},Hdel={"mean":0.}),
                ordered_ids_sha256=C.ids_digest(IDS),bootstrap={"sha":P.draws.matrix_digest(M)})


def run(name):
    products = [fixture(name,i) for i in range(3)]
    out = P.joint(name,products,matrix=M)
    json.dumps(out,allow_nan=False)
    check("K5 site",out["projection"]["status"],"complete")
    site = out["projection"]["site"]
    check("K5 tier and sentence",(site["tier"],name in site["reading_text"]),("L>=0.80",True))
    check("pair count",len(out["pairs"]),3)
    for key,p in out["pairs"].items():
        check(key+" recon",(p["cl168"]["recon"]["ok"],p["cl176"]["recon"]["ok"]),(True,True))
        check("item11 replaceable exact span",(p["item11"]["support"],p["item11"]["partial"]),(N-1,None))
        means = [v["value"] for v in p["cl168"]["tables"] if v["table"]==3 and "oracle-action" in v["item"]]
        check("K3a transfer signed with empty-menu zero",means,[-125.*(N-1)/N]*2)
    for b,entry in out["ordinary"].items():
        check(b+" K3b T and A98",entry["T"],{"point":-.5,"A98":[-.5,-.5]})
    small = products[:2]+[dict(products[2],gate={"pass":False})]
    few = P.joint(name,small,matrix=M)
    check("two passers and T unavailable",(len(few["missing_pairs"]),few["ordinary"]["20261007"]["T"]["point"],
          few["projection"]["site"]["label"]),(2,None,"two of three registered seeds passed the usability gate"))
    wrong = products[:2]+[dict(products[2],scenes=products[2]["scenes"][:-1])]
    check("one-field missing scene",reject("roster",lambda:P.joint(name,wrong,M)),"joint roster")
    wrongrow = dict(products[1]["scenes"][0],winner=[1,0])
    wrong = [products[0],dict(products[1],scenes=[wrongrow]+products[1]["scenes"][1:]),products[2]]
    check("one-field different winner",reject("winner",lambda:P.joint(name,wrong,M)),"saved original winner")
    bad = products[:2]+[dict(products[2],projection=dict(products[2]["projection"],site_index=9))]
    invalid = P.site(name,bad,IDS,list(C.SEEDS))
    check("one-field site",invalid["analysis_status"]["20261008"]["category"],"projection_identity")


if __name__=="__main__":
    print("python",sys.version,"numpy",np.__version__,flush=True)
    for path in (Path(__file__),Path(P.__file__)):
        print(path.name,hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)
    for model in ("DenseTNT","NDPNet"):
        run(model)
    print("RESULT: PASS")
