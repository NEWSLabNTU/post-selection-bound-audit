"""Incremental synthetic cache comparison only. Never invokes either prior test driver."""
import sys
import subprocess
from pathlib import Path
import numpy as np
import hashlib
import json

HERE = Path(__file__).resolve().parent
DEST = HERE / "records" / "bridge_fixture"
sys.path.insert(0,str(HERE))
import join3 as j
from cache_join import stage_memory, run_statistics, cache
sys.path.pop(0)

def check(name, obs, want):
    print(name, "observed",obs,"expected",want, flush=True)
    if obs != want:
        raise AssertionError(name)

def refuse(name, f, why):
    try:
        f()
    except ValueError as ex:
        check(name,str(ex),why)
    else:
        raise AssertionError(name)

def fresh_source(s,pack):
    root = DEST / f"generated-{s}-{pack}"
    index = root / "index"
    index.mkdir(parents=True)
    (root/"w").mkdir()
    head = dict(schema="cl829-mtr-index-v1",packing=pack,batch_size=j.ledger.PACKINGS[pack],
                store="full",model={"seed":s},K=31,slots=32,queries=64)
    j.storage.json_new(index/"HEADER.json",head)
    rows = []
    for e,(occupancy,count) in enumerate(((31,4),(31,1),(0,0))):
        rec = f"SYNTH-BRIDGE-{e}"
        key = dict(recording_id=rec,anchor_us=500001+e,center_id="ego")
        wid = j.storage.digest(j.storage.canonical(key))
        slots = ["ego"]+[f"o{k}" for k in range(occupancy)]+[None]*(31-occupancy)
        outside = [f"i{i}" for i in range(count)]
        acts = j.ledger.action_rows(slots,outside)
        n = len(acts)
        rng = np.random.default_rng([20261229,s,e])
        t = rng.normal(size=(n,64,30,2)).astype("f4")
        t[0,0,0,0] = -0.
        prob = np.zeros((n,64),dtype="f4")
        prob[:,51],prob[:,60] = .75,.25
        prob[0,0],prob[0,51],prob[0,60] = .5,.5,0.
        prob[:,18] = 2.**-24
        kept = np.tile(np.array([60,51,1,2,13,5],dtype="i2"),(n,1))
        if pack == "certificate":
            t[:,51,29,1] += np.float32(.125)
            prob[0,0],prob[0,51] = .125,.875
        pred = dict(traj=t,probs=prob,top1=np.argmax(prob,axis=1).astype("i8"),
            kept_ids=kept,kept_traj=t[np.arange(n)[:,None],kept],
            a_type=np.array([{"S0":0,"D":1,"R":2}[a["kind"]] for a in acts],dtype="i2"),
            o_slot=np.array([a["slot"] for a in acts]),i_index=np.array([a["candidate"] for a in acts]))
        name="w/"+wid[:24]+".npz"
        j.storage.npz_new(root/name,pred)
        rows.append(dict(file=name,shard_sha256=j.storage.file_sha(root/name),
            key=key,window_id=wid,actions=acts,vehicle_day=f"day{e}",slot_ids=slots,candidate_ids=outside,
            input_sha256=[j.digest(j.encoded([wid,a])) for a in acts],
            batches=[list(x) for x in j.ledger.batch_slices(n,pack)]))
    j.storage.json_new(index/"INDEX.json",dict(header_sha256=j.storage.file_sha(index/"HEADER.json"),windows=rows))
    return index,j.storage.file_sha(index/"INDEX.json")

def prepare():
    DEST.mkdir()
    src,local = ({p:{} for p in j.PACKINGS} for _ in range(2))
    for s in j.SYSTEMS:
        base=None
        for pack in j.PACKINGS:
            ix,h = fresh_source(s,pack)
            to = DEST / f"cache-{s}-{pack}"
            receipt = cache.stage(ix,h,s,pack,to,220*cache.UNIT,base)
            item = cache.CachedLedger(to,receipt,h,s,pack,base)
            src[pack][s] = j.ledger.Ledger(ix,h)
            local[pack][s] = item
            if pack == "formal":
                base = item
            check(f"B1 {s} {pack} metadata",item.windows==src[pack][s].windows,True)
    windows = []
    for i,m in enumerate(src["formal"][j.SYSTEMS[0]].windows):
        k=m["key"]
        rec=k["recording_id"]
        windows.append(dict(window_id=m["window_id"],city="singapore",vehicle_day=m["vehicle_day"],
            recording=rec,vehicle=f"v{i}",date=f"d{i}",label_key=f"{rec}|{k['anchor_us']}|ego"))
    return windows,src,local

def freeze(loaded):
    out = {}
    for s in j.SYSTEMS:
        r = [j.j2.top1(p) for p in loaded["formal"][s].predictions]
        P = np.stack([rows[0] for rows in r])
        C = P - np.array([.25,-.375],np.float64)
        step = np.broadcast_to(np.array([-.5,.25]),C.shape).copy()
        n6 = C.copy()
        n6[0] -= step[0]
        swap = C.copy()
        swap[0] = r[0][155]-(P[0]-C[0])
        a=out[s]=dict(S0=P,C_med=C,N6=n6,N6_step=step,N6_acted=np.array([True,False,False]),
             S=swap,S_acted=np.array([True,False,False]),S_best=np.array([155,32,-1],np.int64),
             menu_rows=np.array([32,155],np.int64),menu_offsets=np.array([0,2,2,2],np.int64),
             M1=C.copy(),M2=n6.copy(),N6_1se=n6.copy(),P_del=np.array([1,-1,-1],np.int64),
             G_direct=np.array([155,32,-1],np.int64))
        for flag in ("WN6_system","WN6_recording","WS_system","WS_recording"):
            a[flag]=np.array([True,False,False])
        for v in a.values():
            v.flags.writeable=False
    return out

def one(name,windows,loaded,arms):
    y=np.random.default_rng(291229).normal(size=(3,30,2)).astype("f4")
    labels=j.SyntheticLabels([w["label_key"] for w in windows],y,np.ones((3,30),bool))
    speeds={w["window_id"]:2. for w in windows}
    sink=j.MemoryReceipt()
    out=j.synthetic_join(windows,arms,loaded,labels,speeds,sink)
    check("B2 "+name+" single synthetic consumption",labels.opens,1)
    check("B2 "+name+" no missing",out["missing"],{})
    check("B2 "+name+" supplemental records",len(out["items"]),18*(8+4)+16)
    check("B2 "+name+" draw count",sum(len(r["draw"]) for k,r in out["items"].items()
          if k.endswith("/donor")),18*20)
    check("B2 "+name+" strict rows",sum(len(r) for k,r in out["items"].items()
          if k.endswith("/bounds")),6*220)
    check("B2 "+name+" retained R values",sum(len(r["gain_mm"]) for k,r in out["items"].items()
          if k.endswith("/n6_start")),6*155)
    worker=subprocess.run([sys.executable,"-IB","-X","utf8",str(Path(__file__).resolve()),"--mock-stats"],
                        input=sink.data["formal"],capture_output=True,timeout=90)
    if worker.returncode or worker.stderr:
        print(worker.stderr.decode("utf8",errors="replace"))
    check("B3 "+name+" original stats rc/err",(worker.returncode,len(worker.stderr)),(0,0))
    check("B3 "+name+" primary keys",len(json.loads(worker.stdout)["tables"]),16)
    return sink.data,worker.stdout

def negative(local,windows):
    saved=local["certificate"][j.SYSTEMS[2]]
    x,y=saved.windows[:2]
    bad=dict(x,window_id=y["window_id"])
    refuse("B4 swapped existing key",lambda:saved.read_predictions(bad),"metadata mismatch")
    bad=dict(x,input_sha256=["a"*64]+x["input_sha256"][1:])
    refuse("B4 altered binding",lambda:saved.read_predictions(bad),"metadata mismatch")
    refuse("B4 order",lambda:stage_memory(local,list(reversed(windows))),"synthetic key")
    target=DEST/"broken-copy"
    target.mkdir()
    for name in ("receipt.json","INDEX.json","HEADER.json","blocks.bin"):
        b=(saved.directory/name).read_bytes()
        if name=="blocks.bin":
            b=b[:-1]+bytes([b[-1]^1])
        with (target/name).open("xb") as f:
            f.write(b)
    refuse("B4 one flipped payload bit",lambda:cache.CachedLedger(target,saved.digest,saved.sha256,
           j.SYSTEMS[2],"certificate",saved.base),"packed digest")

def compare():
    pins={HERE/"join3.py":"2a5e1e082a8d8d2ce0b0584e3b572938d4297af0bbb97959066b2afccb6487a9",
        HERE.parent/"mtr_cache_29m/accept.py":"8459377ef22f8d741691b3674db82e7e70fbc447c686e42e1905f87f979aacee"}
    for path,pin in pins.items():
        check("B0 "+path.name,j.digest(path.read_bytes()),pin)
    print("Bridge synthetic only",sys.version,np.__version__)
    windows,src,local=prepare()
    direct,restored=stage_memory(src,windows),stage_memory(local,windows)
    for p in j.PACKINGS:
        for s in j.SYSTEMS:
            n=0
            for a,b in zip(direct[p][s].predictions,restored[p][s].predictions):
                for x,y in zip((*a,a.kept),(*b,b.kept)):
                    n+=int((x.shape,x.dtype.str,x.tobytes())==(y.shape,y.dtype.str,y.tobytes()))
            check(f"B1 {s} {p} exact fields",n,12)
    arms=freeze(direct)
    a,xa=one("direct",windows,direct,arms)
    b,xb=one("cached",windows,restored,arms)
    check("B3 same keys",set(a)==set(b),True)
    check("B3 exact score/supplement payloads",sum(a[k]==b[k] for k in a),235)
    check("B3 original stats exact",xa==xb,True)
    print("B3 main score envelope",j.digest(a["SCORES"]),"statistics",j.digest(xa))
    print("B3 all supplement bytes",j.digest(b"".join(a[k] for k in sorted(a) if "/" in k)))
    negative(local,windows)
    print("RESULT: PASS")

if __name__=="__main__":
    if sys.argv[1:]==["--mock-stats"]:
        sys.stdout.buffer.write(run_statistics(sys.stdin.buffer.read()))
    elif len(sys.argv)==1:
        compare()
    else:
        raise SystemExit(2)
