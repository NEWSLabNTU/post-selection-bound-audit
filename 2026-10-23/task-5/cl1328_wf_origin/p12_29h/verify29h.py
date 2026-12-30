"""Single local in-memory contract exercise. Never run a historical reader."""
import dataclasses
import hashlib
import importlib.util
import io
import json
import math
from pathlib import Path
import sys
import traceback
import types
import zipfile

import numpy as np

D = Path(__file__).resolve().parent
R = D / "records"
SEEDS = ("20261006", "20261007", "20261008")
DIRS = tuple("/fiction/" + s + "/ledger" for s in SEEDS)
FULL = "z-造"
SPARSE = "a-demo"
MISS = "h-gap"
AXIS = (FULL, SPARSE)
SLOTS = ("target-z",) + tuple("peer%02d" % i for i in range(1,32))
POOL = ("01","09","100","車")
COUNTS = (3, 1, 2, 32, 124, 4)
INPUTS = ("obj_trajs","obj_trajs_mask","obj_trajs_pos","obj_trajs_last_pos")
MAPS = ("map_polylines","map_polylines_mask","track_index_to_predict")
P = (.125, .25, .25, .125, .125, .125)
NCOLS = ("mean_h01_last_x mean_h02_last_y mean_h03_vavg_x mean_h04_vavg_y mean_h05_dist_last "
         "mean_h06_dist_min mean_h07_dist_mean mean_h08_type_vehicle mean_h09_type_pedestrian "
         "mean_h10_type_cyclist mean_h11_speed_last2 mean_h12_path_rate mean_h13_heading_sin "
         "mean_h14_heading_cos mean_h15_valid_frac mean_h16_time_span ego_speed_last2 ego_path_len "
         "N_w_div_100 L_w_div_100 v0 s0_prob_0 s0_prob_1 s0_prob_2 s0_prob_3 s0_prob_4 s0_prob_5 "
         "s0_prob_gap s0_top1_x_1s s0_top1_y_1s s0_top1_x_2s s0_top1_y_2s s0_top1_x_3s s0_top1_y_3s "
         "s0_endpoint_sd_x s0_endpoint_sd_y").split()
UCOLS = ("m m m/s m/s m m m 1 1 1 m/s m/s 1 1 1 s m/s m 1 1 m/s 1 1 1 1 1 1 1 m m m m m m m m").split()
checks = 0


def check(label, expected, observed):
    global checks
    ok = expected == observed
    print(label, "expected", expected, "observed", observed, "MATCH" if ok else "HOLD", file=o, flush=True)
    if not ok:
        raise SystemExit(2)
    checks += 1


def load():
    package = types.ModuleType("p12_29h")
    package.__path__ = [str(D)]
    sys.modules[package.__name__] = package
    for name in ("wire29h","wf29h"):
        spec = importlib.util.spec_from_file_location("p12_29h."+name, D/(name+".py"))
        mod = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = mod
        spec.loader.exec_module(mod)
        setattr(package, name, mod)
    return package.wire29h, package.wf29h


def code(value, asc=False):
    return json.dumps(value, ensure_ascii=asc, sort_keys=True, separators=(",",":")).encode()


def h(b):
    return hashlib.sha256(b).hexdigest()


def tag(text):
    return h(("made-up|" + text).encode())


def arr(d):
    parts = []
    for name in sorted(d):
        a = d[name]
        parts += [code([name,a.dtype.str,list(a.shape)]),b"\n",a.tobytes()]
    return h(b"".join(parts))


def packed(d):
    z = io.BytesIO()
    np.savez_compressed(z, **d)
    return z.getvalue()


def history(full, fault):
    slots = list(SLOTS) if full else ["target-a","one"]+[None]*30
    out = list(POOL) if full else []
    if full and fault=="pad":
        slots[15] = None
    if full and fault=="overlap":
        out[2] = SLOTS[4]
    if full and fault=="order":
        out[2],out[3] = out[3],out[2]
    if not full and fault=="sparse-pool":
        out.append("two")
    def agents(n):
        return {k:np.zeros((n,)+dims, dtype=t) for k,dims,t in zip(INPUTS,
                ((21,39),(21,),(21,3),(3,)),(np.float32,np.bool_,np.float32,np.float32))}
    g, pool = agents(32), agents(len(out))
    g["obj_trajs_mask"][:(32 if full else 2), [18,20]] = True
    pool["obj_trajs_mask"][:,20] = True
    tr = g["obj_trajs"]
    tr[0,18,:2] = (6,8)
    tr[0,20,35:37] = (3,4)
    tr[1:,20,:2] = (3,4)
    tr[1:,20,6] = 1.
    tr[1:,20,34] = 1.
    tr[:,19,:2] = -700.0
    if full and fault=="anchor":
        g["obj_trajs_mask"][0,20] = False
    if full and fault=="width":
        g["obj_trajs"] = tr[:,:,:38].copy()
    if full and fault=="ctx":
        tr[3,20,33] = np.nan
    maps = dict(map_polylines=np.zeros((384,30,29),dtype=np.float32),
                map_polylines_mask=np.zeros((384,30),dtype=np.bool_),
                track_index_to_predict=np.array(0,dtype=np.int64))
    joined = {**{"s0/"+k:v for k,v in g.items()},**{"candidate/"+k:v for k,v in pool.items()},
              **{"map/"+k:v for k,v in maps.items()}}
    enc = {**{"s0_"+k:v for k,v in g.items()},**{"cand_"+k:v for k,v in pool.items()},**maps}
    if full and fault=="surplus":
        enc["extra_dummy"] = np.array(0)
    data = packed(enc)
    key = dict(recording_id=FULL if full else SPARSE, center_id=slots[0], anchor_us=321)
    member = dict(key=key,slot_ids=slots,candidate_ids=out,coverage="original",window_id=h(code(key)),
                  vehicle_day=key["recording_id"],shard_sha256=h(data),history_sha256=arr(joined))
    if full and fault=="history-hash":
        member["history_sha256"] = tag("damaged")
    if full and fault=="window-id":
        member["window_id"] = tag("unbound")
    first = h(code([slots,arr(g),arr(maps)]))
    return member,data,first


def outgoing(full):
    # Fixture generated independently from two known sizes, not the reader's indices.
    if not full:
        return [("S0",-1,-1,None,None),("D",1,-1,"one",None)]
    physical = [("S0",-1,-1,None,None)]
    physical.extend(("D",i,-1,SLOTS[i],None) for i in range(1,32))
    for i in range(124):
        s, c = divmod(i,4)
        physical.append(("R",1+s,c,SLOTS[s+1],POOL[c]))
    return physical


def forecast(n, base, fault):
    a = np.zeros((n,6,60,5),np.float32)
    p = np.zeros((n,6),np.float32)
    ix = np.arange(n)
    modes = (ix % 6).astype(np.int16)
    p[ix,modes] = 1
    p[0] = P
    modes[0] = 1
    u = (base+100*ix)[:,None,None] + 2*np.arange(6)[None,:,None] + np.arange(60)[None,None,:]
    a[:,:,:,0] = u
    a[:,:,:,1] = -2*u
    a[:,:,:,2:] = -888
    a[:,:,30:,:2] = 777
    if fault=="tie":
        modes[0] = 2
    if fault=="shape":
        a = a[:,:,:30,:]
    if fault=="dtype":
        modes = modes.astype(np.int32)
    if fault=="sum":
        p[1,1] = .9
    if fault=="nonfinite":
        a[1,2,56,4] = np.inf
    return packed(dict(trajectory=a,probability=p,top1=modes))


class Fixture:
    def __init__(self,w,fault=""):
        self.data,self.proof,self.used = {},{},[]
        self.fault = fault
        self.calls = []
        def put(role,name,data):
            self.data[name] = data
            self.proof[name] = (role, h(data))
            return h(data)
        def doc(role,name,value):
            return put(role,name,code(value)+b"\n")
        history_rows, hashes = [], {}
        for full in (False,True):
            item, raw, first = history(full,fault)
            name = "cache/"+item["window_id"]+".npz"
            put("history",name,raw)
            history_rows.append(item)
            hashes[item["vehicle_day"]] = first
        origin = {k+"_sha256":tag(k) for k in ["window_manifest","source","projection","h5"]}
        cache = dict(schema="cl787-history-v1", slots=32,K=31,bindings=origin,windows=history_rows)
        if fault=="cache-order":
            cache["windows"].reverse()
        ci = doc("history-index","cache/INDEX.json",cache)
        config = {}
        for j,seed in enumerate(SEEDS):
            model = dict(model="Wayformer",epoch=150,precision="float32/highest",deterministic=True,
                         device="artificial",torch="none",config_sha256=tag("config"),
                         source_sha256=tag("source"),checkpoint_sha256=tag(seed))
            head = dict(schema="cl787-ledger-v1", packing="formal",batch_size=128,model=model,
                        cache_sha256=ci,code_sha256=tag("code"),K=31,slots=32,store="full")
            if j==2 and fault=="header":
                head["packing"] = "certificate"
            path = seed+"/ledger/"
            hh = doc("ledger-header",path+"HEADER.json",head)
            rows = []
            for c in history_rows:
                full = c["vehicle_day"]==FULL
                fault_here = fault if j==2 and full else ""
                actions = [dict(kind=k,slot=s,candidate=i,object_id=v,candidate_id=u)
                           for k,s,i,v,u in outgoing(full)]
                if fault_here=="physical":
                    actions[36]["candidate"] = 2
                if fault_here=="false-zero":
                    actions[32]["candidate"] = False
                if fault_here=="identity":
                    actions[32]["candidate_id"] = POOL[2]
                if fault_here=="missing":
                    actions.pop()
                pins = [hashes[c["vehicle_day"]]]+[tag(str(i)) for i in range(1,len(actions))]
                batches = [[0,128],[128,156]] if full else [[0,2]]
                if fault_here=="cross":
                    pins[90] = tag("foreign")
                if full and fault=="s0":
                    pins[0] = tag("foreign-native")
                if fault_here=="batch":
                    batches[1][0] = 127
                raw = forecast(len(actions),j*1000+(0 if full else 500),fault_here)
                pn = path+c["window_id"]+".npz"
                ph = put("trajectory",pn,raw)
                if fault_here=="changed":
                    self.data[pn] += b"!"
                if fault_here=="deny":
                    del self.proof[pn]
                row = {k:c[k] for k in ("key","slot_ids","candidate_ids","window_id","vehicle_day")}
                row.update(actions=actions,batches=batches,input_sha256=pins,shard_sha256=ph)
                if fault_here=="ledger-pool":
                    row["candidate_ids"] = list(POOL[:-1])+["z-changed"]
                if fault_here=="extra-row":
                    row["other"] = "unused"
                rows.append(row)
            index = dict(header_sha256=tag("wrong") if j==1 and fault=="index" else hh, windows=rows)
            ih = doc("ledger-index",path+"INDEX.json",index)
            f = dict(path=DIRS[j][:-7],seed=int(seed),batch=128,cache=ci,code=tag("code"),model=model,
                     header={"ledger/INDEX.json":ih,"ledger/HEADER.json":hh})
            if j==0 and fault=="origin":
                f["path"] += "-other"
            if j==1 and fault=="seed":
                f["seed"] += 1
            if j==0 and fault=="model":
                f["model"]["epoch"] = 149
            config[seed] = f
        content = code(config)+b"\n"
        if fault=="duplicate":
            content = b'{"20261006":null,'+content[1:]
        fp = put("configuration","F.json",content)
        self.lock = h(code([fp,ci,dict(zip(SEEDS,DIRS))],True))
        pop = ((0,FULL,"target-z",20,False),(1,MISS,"gone",20,True),(2,SPARSE,"target-a",20,False))
        omitted = ((1,MISS),)
        if fault=="exclusion":
            omitted = ((1,SPARSE),)
        if fault=="rank":
            pop = ((1,FULL,"target-z",20,False),*pop[1:])
        if fault=="ego":
            pop = ((0,FULL,"other",20,False),*pop[1:])
        rp = h(code([AXIS,[0,2],[2,0],[1,0]],True))
        if fault=="roster":
            rp = h(code([AXIS,[0,2],[0,1],[1,0]],True))
        self.b = w.Bound(fp,ci,DIRS,pop,omitted,rp)

    def attest_originals(self,b):
        return b is self.b and self.fault!="source"

    def prove_member(self,role,key,pin):
        self.calls.append((role,key,pin))
        return self.proof.get(key)==(role,pin)

    def read_once(self,role,key,pin):
        if self.calls[-1] != (role,key,pin) or self.proof.get(key)!=(role,pin) or key in self.used:
            raise AssertionError("object read without proof, or repeated")
        self.used.append(key)
        return self.data[key]


def rejected(fn):
    try:
        fn()
    except W.Hold as e:
        return str(e)
    return "accepted"


def agree(f, value):
    check("output fields",["axis","cell","columns","seeds"],sorted(value))
    check("cell","Wayformer",value["cell"])
    check("population order",AXIS,value["axis"])
    check("feature schema",True,value["columns"] == tuple(zip(NCOLS,UCOLS)) and len(NCOLS)==len(UCOLS)==36)
    check("seed order",("06","07","08"),tuple(s for s,_ in value["seeds"]))
    check("only authorized objects",(16,16,True),(len(f.calls),len(f.used),set(f.used)==set(f.data)))
    for j,(label,block) in enumerate(value["seeds"]):
        check("rows "+label,True,type(block) is tuple and tuple(x["key"] for x in block)==AXIS)
        for i,r in enumerate(block):
            note = label+" row "+str(i)+" "
            check(note+"schema",["actions","fold","key","outside","slots","top_m","x"],sorted(r))
            sid = AXIS[i]
            num = int.from_bytes(hashlib.sha256(b"womd-fold-v1|"+sid.encode()).digest(),"big")%5
            check(note+"fold",(True,num),(type(r["fold"]) is int,r["fold"]))
            check(note+"IDs",True,r["slots"]==(SLOTS if not i else ("target-a","one")+(None,)*30)
                  and r["outside"]==(POOL if not i else ()))
            actions = r["actions"]
            seq = [("S0",None,None)]
            seq += [("D",s,None) for s in r["slots"][1:] if s is not None]
            seq += [("R",s,k) for s in r["slots"][1:] for k in r["outside"]]
            check(note+"every action",True,tuple(seq)==actions)
            n = (156,2)[i]
            top, x = r["top_m"],r["x"]
            check(note+"layout",((n,30,2),(36,),True,False,False),
                  (top.shape,x.shape,top.dtype==x.dtype==np.float64,top.flags.writeable,x.flags.writeable))
            base = 1000*j + i*500
            expected = np.empty((n,30,2))
            for a in range(n):
                for k in range(30):
                    e = base + 100*a + k + (2 if not a else 2*(a%6))
                    expected[a,k] = [e,-2*e]
            check(note+"all x,y metres",True,bool(np.array_equal(top,expected)))
            ctx = ([3,4,15,20,5,0,2.5,1,0,0,25,25,0,1,2/21,.2,50,10] if not i else [0]*18)
            stats = ([.35,.04,5] if not i else [.01,0,5])
            pts = [base+11,-2*(base+11),base+21,-2*(base+21),base+31,-2*(base+31)]
            spread = math.sqrt(35/3)
            reference = ctx + stats + list(P) + [0] + pts + [spread,2*spread]
            check(note+"36 hand columns at 1e-12",True,bool(np.allclose(reference,x,rtol=0,atol=1e-12)))


def run():
    global W
    W, M = load()
    f = Fixture(W)
    check("production refuses test authority","ORIGINAL_BINDING",rejected(lambda:M.assemble(f.b,f)))
    check("no bytes consumed by public rejection",[],f.used)
    good = M._cell(f.b,f,f.lock,COUNTS)
    agree(f,good)
    fail = {"source":"ORIGINAL_AUTHORITY", "rank":"IDENTITY_ROW", "exclusion":"EXCLUSIONS",
            "roster":"ORIGINAL_ORDER", "cache-order":"CACHE_ORDER", "window-id":"CACHE_ORDER", "ego":"EGO",
            "pad":"SLOTS", "overlap":"SLOTS","order":"POOL_ORDER","sparse-pool":"SLOTS",
            "origin":"F_ORIGIN","seed":"F_ORIGIN","model":"MODEL","header":"LEDGER_HEADER",
            "index":"INDEX_LINK","duplicate":"JSON_DUPLICATE","physical":"ACTION_ORDER",
            "false-zero":"ACTION_ORDER","identity":"ACTION_ORDER","missing":"ACTION_COUNT",
            "ledger-pool":"LEDGER_KEY","extra-row":"LEDGER_ROW","batch":"BATCH","cross":"SEED_INPUTS",
            "s0":"S0_HASH","history-hash":"HISTORY_HASH","anchor":"HISTORY_MASK","width":"HISTORY_SHAPE",
            "surplus":"NPZ_FIELDS","ctx":"FEATURES","changed":"MEMBER_DIGEST","deny":"WHOLE_MEMBER_DENIED",
            "shape":"TRAJECTORY_SHAPE","dtype":"TRAJECTORY_SHAPE","tie":"FIRST_MAX",
            "sum":"MODE_PROBABILITY","nonfinite":"TRAJECTORY_FINITE"}
    for fault, why in fail.items():
        sample = Fixture(W,fault)
        check(fault,why,rejected(lambda:M._cell(sample.b,sample,sample.lock,COUNTS)))
        if fault=="deny":
            check("denied object consumed",False,sample.calls[-1][1] in sample.used)
        if fault=="source":
            check("untrusted source read count",0,len(sample.used))
    other = Fixture(W)
    io_gate = W.Members(other.b,other,other.lock)
    check("undefined member id","MEMBER_ID",
          rejected(lambda:io_gate.document("configuration","fiction.json",other.b.f_pin)))
    check("undefined member proof calls",0,len(other.calls))
    io_gate.document("configuration","F.json",other.b.f_pin)
    check("repeat","MEMBER_REPEAT",rejected(lambda:io_gate.document("configuration","F.json",other.b.f_pin)))
    check("one reader call",1,len(other.used))
    check("mutations",38,len(fail))
    print("checks",checks,file=o)
    print("RESULT: PASS",file=o)


if __name__=="__main__":
    with (R/"verify29h.txt").open("x",encoding="utf8",newline="\n") as o:
        try:
            run()
        except Exception:
            traceback.print_exc(file=o)
            raise
