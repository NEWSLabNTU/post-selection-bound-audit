"""NDPNet only. One calibration background. No file containing outcomes is accepted."""
import hashlib
import math
import numpy as np

SEEDS = (20261006, 20261007, 20261008)
GROUP = "cal.1.P0.0.0"
PLAN = dict(model="NDPNet", site="S5", group=GROUP, scope="E9", units="mm",
            entropy=[125705, 1268, 1, 1, "seed_index", "lexical"],
            tier=[0.5, 5.0], noise=[-5.,5.], longitudinal=[-20.,0.,20.],
            eps_mm=1e-6, windows=5858, eligible=3247, actions=3299254,
            purpose="timing_only", training=False, grant_K6=False)
ROW = np.dtype([("ordinal","<u4"), ("top","u1"), ("xy","<f8",(6,30,2)), ("scores","<f8",6)])
U = np.array([t / 30 for t in range(1,31)])

def need(x):
    if not x:
        raise ValueError("S5 source mismatch")

def background(m, seed, paths, winner):
    i = SEEDS.index(seed)
    lex = int(m["lexical"])
    need(0 <= lex < PLAN["windows"] and 0 <= winner < 6)
    c,s = math.cos(m["heading"]),math.sin(m["heading"])
    rot = np.array([[c,-s],[s,c]])
    base = (paths[winner]-m["origin"]) @ rot
    tier = int(m["speed"] >= 0.5) + int(m["speed"] >= 5.)
    p = np.random.SeedSequence([125705,1268,1,1,i,lex])
    noise = np.random.Generator(np.random.PCG64(p)).choice([-5.,5.],size=(30,2))
    noise[:,0] += U * (-20.,0.,20.)[tier]
    world = (base + noise/1000) @ rot.T + m["origin"]
    need(world.shape == (30,2) and np.isfinite(world).all())
    world.setflags(write=False)
    return world

def records(raw, m, first, pin):
    # Decode a separate verified byte stream. Do not consume reader windows or fitted arrays.
    n,l = len(m["slots"])-1, len(m["outside"])
    keys = [("S0",-1,-1)] + [("D",i,-1) for i in range(1,n+1)]
    keys.extend(("R",i,j) for i in range(1,n+1) for j in range(l))
    keys.extend(("O",i,-1) for i in range(1,n+1))
    need(len(raw)==len(keys)*2933 and hashlib.sha256(raw).hexdigest()==pin)
    a = np.frombuffer(raw,ROW)
    need(np.array_equal(a["ordinal"],np.arange(first,first+len(keys))))
    need(np.array_equal(a["scores"].argmax(1),a["top"]))
    return list(zip(keys,a["xy"],a["scores"],a["top"]))

class Target:
    synthetic = True
    def __init__(self, seed):
        self.seed, self.y = seed, {}
    def read(self,seed,w):
        need(seed == self.seed and w in self.y)
        return seed,w,np.ones(30,dtype=bool),self.y.pop(w)

class Runtime:
    scope = "E9"
    def __init__(self, main, config, receipt, ordered, dbs, mark):
        self.main, self.config, self.receipt = main, config, receipt
        self.pin = main.identity(config)
        self.ordered, self.dbs, self.mark = ordered, dbs, mark
        self.targets = {}
        need(tuple(dbs) == SEEDS and len(ordered) == PLAN["windows"])
        lexical = sorted(m["id"] for m in ordered)
        need(all(lexical[m["lexical"]] == m["id"] for m in ordered))
        need(sum(bool(m["outside"]) for m in ordered) == PLAN["eligible"])
        need(main.identity([[m["id"],m["index_number"],m["lexical"]] for m in ordered]) == config["order_sha"])
    def verify(self,pin,config):
        return (self.pin == pin == self.main.identity(config) and config["plant"] == PLAN
                and config["clearance"] == self.receipt["authorization"] and self.receipt["config"] == pin)
    def audited_inputs(self,pin):
        need(self.verify(pin,self.config))
        return self.receipt
    def verified_evidence(self,pin,config,stage):
        return (stage == "plan" and self.verify(pin,config) and
                config["scientific_approval"] == self.main.identity(PLAN) == config["positive_control"])
    def reference_windows(self,pin,seed):
        need(self.pin == pin and seed == SEEDS[len(self.targets)])
        self.mark("reference", seed)
        db,_ = self.dbs[seed]
        target = self.targets[seed] = Target(seed)
        with db.path.open("rb") as f:
            for m in self.ordered:
                w = m["id"]
                start,n,_,h = db.index[w]
                need(w not in target.y and n == m["actions"])
                f.seek(2933*start)
                rec = records(f.read(n*2933),m,start,h)
                _,paths,_,winner = rec[0]
                world = target.y[w] = background(m,seed,paths,winner)
                yield m,rec,world
    def source_matches(self,pin,seed,provider,kind):
        return (pin == self.pin and kind == "synthetic_only" and
                provider is self.targets[seed] and len(provider.y) == len(self.ordered))

def run(main,boundary,oracle,adapter,cfg,evidence,ordered,dbs,mark):
    host = Runtime(main,cfg,evidence,ordered,dbs,mark)
    v = adapter.S5(main,boundary,oracle,host,cfg,host.pin,eps=PLAN["eps_mm"])
    need(v.commit_inputs_and_reference(host.pin,v.receipt) is True)
    products, parts = [], {}
    for seed,(db,meta) in dbs.items():
        mark("seed",seed)
        status = cfg["training_status"][str(seed)]
        b = dict(meta,training_status=status,training_profile=boundary.consume_training(
            host,host.pin,seed,db.checkpoint,host.scope))
        p,z = v.seed(seed,ordered,db,b,host.targets[seed])
        need(not host.targets[seed].y and p["checked"] == PLAN["actions"])
        need(p["projection"]["status"] == "complete")
        for row in p["scenes"]:
            row.pop("top1")
        products.append(p)
        parts[seed] = z
        mark("seed_checked",seed)
    mark("joint",None)
    result = v.joint(products,parts)
    need(v.finished and result["extension"]["projection"]["status"] != "failed")
    # Do not export the gate roster, predictions, values or intervals.
    return dict(checked_views=len(v.checked),outer_pairs=5*len(v.checked),
                windows=len(ordered),seeds=len(products),joint_checked=True,
                pooled_branch_checked=result["n_passing"]>=2)
