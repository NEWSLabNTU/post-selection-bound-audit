"""Run with python -IB synthetic.py. All objects below are fabricated in memory."""
import hashlib
import json
import math
from dataclasses import replace
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anchor import Pins, Closed, Hold, pc_digest, match241


def raw(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, allow_nan=False).encode()


def sha(x):
    return hashlib.sha256(x).hexdigest()


def check(ok):
    if not ok:
        raise AssertionError("synthetic")


S = [20261006, 20261007, 20261008]
names = ["C_eval", "N6", "S", "W1", "W2", "W4"]
attempt = "DenseTNT-CL1330-T1-a01"
label = "3 of three registered seeds pass"
base = [1.0, -0.0, 0.0, -2.0, math.nextafter(1.0, 2.0), 5e-324]
bits = ["3ff0000000000000", "8000000000000000", "0000000000000000",
        "c000000000000000", "3ff0000000000001", "0000000000000001"]
complete, go, reader, config = [sha(x) for x in (b"fake complete", b"fake GO",
                                               b"fake reader", b"fake config")]


def fixture():
    main = dict(passing=S[:], rows=[])
    cols = [("B","B",0), ("W3","W3",None), ("B-W3","B_minus_W3",None),
            ("W4","W4",5), ("B+W4","N6_S0",1), ("W2","W2",4),
            ("W1","W1",3), ("B+W1","S_S0",2)]
    joint = dict(model="DenseTNT", n_passing=3, label=label, status="joint",
                 scope="T1 original input only. A04 noise and curves separated under T1-T4. No such reads here.",
                 gates=[{"pass":True} for _ in S], passing=S[:], per_seed={})
    for i, ids in enumerate([[S[0]], [S[1]], [S[2]], S[:]]):
        values = base[i:] + base[:i]
        kind = "seed" if i < 3 else "joint"
        view = {n:dict(point=x) for n,x in zip(names,values)}
        if i == 3:
            joint["views"] = {"F0-29":view}
        else:
            joint["per_seed"][str(ids[0])] = dict(views={"F0-29":view})
        for display, tag, k in cols:
            value = values[k] if k is not None else 0.0
            main["rows"].append([display, ["DenseTNT",label,"F0-29","mm",kind,ids,
                0.0 if i==3 else None,tag,value,[-3.0,3.0],0,
                "A" if i==3 and tag in ("W1","W2","W3","W4") else None,"available"]])
    returned = dict(stage="241", receipt=complete, release=False, parent=17)
    obj = dict(status="closed", returned=returned, exit=dict(pid=17,rc=0,returned=sha(raw(returned))),
               detach=dict(pid=17,go=go,reader=reader),
               paper=dict(primary=main,supplement={"synthetic_placeholder":True}))
    pins = Pins(sha(raw(obj)), complete, go, reader, config)
    summary = json.loads(raw(joint))
    seeds = [raw(dict(seed=s, model="DenseTNT", scope="T1", binding=config, gate={"pass":True}))
             for s in S]
    joint["receipts"] = {str(s):sha(b) for s,b in zip(S,seeds)}
    closed = [Closed(attempt,reader,config,"closed-"+str(s),sha(b),True) for s,b in zip(S,seeds)]
    return obj,pins,summary,joint,seeds,closed


def reference(pins):
    rows = [["seed" if i<3 else "joint", [S[i]] if i<3 else S, bits[i:]+bits[:i]]
            for i in range(4)]
    obj = ["DT-T1-six-v1",attempt,[pins.receipt,complete,go,reader,config],
           "DenseTNT","F0-29","mm",names,rows]
    return sha(json.dumps(obj,separators=(",",":")).encode("ascii"))


def reject(field, fn, *args):
    global failures
    try:
        fn(*args)
    except Hold as exc:
        check(exc.args == (field,))
        failures += 1
        return
    raise AssertionError("accepted mismatch")


def tests():
    pc,p,h,j,seeds,c = fixture()
    d = pc_digest(raw(pc),p)
    check(reference(p)==d)
    check(match241(d,p,raw(h),raw(j),seeds,c) is True)
    reject("receipt",pc_digest,raw(pc)+b" ",p)
    for key in ("go","complete","reader"):
        reject("returned" if key=="complete" else "detach",pc_digest,
               raw(pc),replace(p,**{key:sha(b"other")}))
    for kind in ("status","release","missing","swap","scope","nonfloat","dup","passing"):
        pc,p,h,j,seeds,c = fixture()
        m=pc["paper"]["primary"]
        rows=m["rows"]
        field="row_identity"
        if kind=="status":pc["status"]="failed";field="exit"
        if kind=="release":pc["returned"]["release"]=True;field="returned"
        if kind=="missing":rows.pop();field="rows"
        if kind=="swap":rows[1],rows[3]=rows[3],rows[1]
        if kind=="scope":rows[0][1][2]="F0-36-weight6"
        if kind=="nonfloat":rows[0][1][8]=True;field="C_eval"
        if kind=="dup":rows[-1]=rows[0]
        if kind=="passing":m["passing"].reverse();field="passing"
        reject(field,pc_digest,raw(pc),replace(p,receipt=sha(raw(pc))))
    for i in range(4):
        for f in names:
            pc,p,h,j,seeds,c = fixture()
            def view(x):
                return (x if i==3 else x["per_seed"][str(S[i])])["views"]["F0-29"][f]
            x=view(h)["point"]
            view(h)["point"]=-x if x==0.0 else math.nextafter(x,math.inf)
            reject(f,match241,d,p,raw(h),raw(j),seeds,c)
            view(j)["point"]=view(h)["point"]
            reject("six_sha256",match241,d,p,raw(h),raw(j),seeds,c)
    for i in range(3):
        pc,p,h,j,seeds,c=fixture()
        for key,value in (("done",False),("done",1),("config",sha(b"x")),
                          ("grant",sha(b"x")),("attempt","other"),("stage","reserve-"+str(S[i])),
                          ("body",sha(b"x"))):
            bad=c[:]
            bad[i]=replace(c[i],**{key:value})
            reject("seed_sha256" if key=="body" else "closed_identity",match241,
                   d,p,raw(h),raw(j),seeds,bad)
        j["receipts"][str(S[i])]=sha(b"x")
        reject("seed_sha256",match241,d,p,raw(h),raw(j),seeds,c)
        seeds[i]=seeds[i]+b" "
        j["receipts"][str(S[i])]=sha(seeds[i])
        reject("seed_sha256",match241,d,p,raw(h),raw(j),seeds,c)
    pc,p,h,j,seeds,c=fixture()
    reject("count",match241,d,p,raw(h),raw(j),seeds,c[:2])
    reject("seed_sha256",match241,d,p,raw(h),raw(j),seeds[::-1],c)
    reject("six_sha256",match241,sha(b"not PC"),p,raw(h),raw(j),seeds,c)
    h["gates"][1]["pass"]=False
    reject("passing",match241,d,p,raw(h),raw(j),seeds,c)
    pc,p,h,j,seeds,c=fixture()
    reject("joint",match241,d,p,raw(h),b'{"model":"DenseTNT",'+raw(j)[1:],seeds,c)
    for key,value in (("scope","E9"),("seed",S[1]),("model","other"),("binding",go)):
        pc,p,h,j,seeds,c=fixture()
        doc=json.loads(seeds[0])
        doc[key]=value
        seeds[0]=raw(doc)
        j["receipts"][str(S[0])]=sha(seeds[0])
        c[0]=replace(c[0],body=sha(seeds[0]))
        reject("seed_identity",match241,d,p,raw(h),raw(j),seeds,c)
    print("SYNTHETIC_ONLY positive=1 reference=match groups=4 values=24 rejected=%d"%failures)


if __name__=="__main__":
    failures=0
    tests()
