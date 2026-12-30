"""First 28H W05 acceptance. New symbols only. No old cases invoked."""
import hashlib
from pathlib import Path
from types import ModuleType
import traceback

D = Path(__file__).resolve().parent
PINS = (
    ("aw2", D.parent / "aux_aw2_pc28/aw2_keys.py", "d91fb670546d28cfce0341df2c1b45c74b8119dd40172b2f5c3cd4e39ddecfca"),
    ("index", D.parent / "aux_w05_index28/window_index.py", "e082079e714dc5f346e9460a1e7341c42a3a4ff4a84223e66fd9ec6dc9a55e9a"),
    ("entry", D / "symbolic_w05.py", "7b8e5b4a62cda53dd27e8445420e6a1fe927aafddb2b0df95cf7a4b74d296e3e"),
)


def check(name, expected, observed):
    good = expected == observed and type(expected) is type(observed)
    print(name, "expected", repr(expected), "observed", repr(observed),
          "MATCH" if good else "HOLD", file=out, flush=True)
    if not good:
        raise AssertionError(name)


def pinned(name, path, pin):
    source = path.read_bytes()
    check(name, pin, hashlib.sha256(source).hexdigest())
    mod = ModuleType(name)
    exec(compile(source, str(path), "exec"), mod.__dict__)
    return mod


# Independent hand layout. Seed, amplitude and stream order are not taken from the adapters.
SEEDS = ("paper-A", "paper-B", "paper-C")
PARTS = (("N1",0,"0.1"), ("N1",1,"0.3"), ("N1",2,"1.0"), ("N1",3,"3.0"),
         ("N1b",0,"0.1"), ("N1b",1,"0.3"), ("N1b",2,"1.0"), ("N1b",3,"3.0"),
         ("N2",0,"0.01"), ("N2",1,"0.1"))
SHAPE = ((1,0),(31,6),(0,0),(31,4),(2,0))
Q = ((1,0,0,0,128), (1,0,1,128,186), (3,1,0,0,124))
R = ((0,0,0,0,2), (1,1,0,0,128), (1,1,1,128,218), (2,2,0,0,1),
     (3,3,0,0,128), (3,3,1,128,156), (4,4,0,0,3))


def source(i):
    k, n = SHAPE[i]
    prefix = "paper-%s-" % i
    slots = (prefix+"self",) + tuple(prefix+"car%02d"%j for j in range(1,k+1))
    return ("paper-scene-"+str(i), "paper-"+"XABDY"[i], slots+(None,)*(32-len(slots)),
            tuple(prefix+"away%d"%j for j in range(n)))


FULL = tuple(source(i) for i in range(5))


def fixture(f, route):
    rows, blocks = [], []
    m = route[1]
    for i,(rec,key,slots,away) in enumerate(FULL):
        own = tuple(x for x in slots[1:] if x is not None)
        k, L = len(own), len(away)
        if m == "N2":
            keys = [("S0",-1,-1,None,None)]
            keys += [("D",o,-1,x,None) for o,x in enumerate(own,1)]
            keys += [("R",o,j,x,y) for o,x in enumerate(own,1) for j,y in enumerate(away)]
            raw = [dict(zip(("kind","slot","candidate","object_id","candidate_id"),a))
                   for a in keys]
            extent = k+L
        else:
            if L == 0:
                continue
            keys = list(range(k*L))
            raw = list(keys)
            extent = len(keys)*(k if m=="N1b" else 1)
        ranges = []
        for b,start in enumerate(range(0,len(raw),128)):
            piece = keys[start:start+128]
            ranges.append((start,start+len(piece)))
            tag = f.Stamp(route,i,rec,key,len(rows),b,"full" if m=="N2" else "xy30")
            blocks.append(f.Batch(tag,tuple(f.Symbol(tag,x) for x in piece)))
        rows.append(dict(window_id=key,keys=raw,occupancy=k,L=L,n_angles=extent,batches=ranges))
    return f.Delivery(route,route+(rows,),tuple(blocks))


def expected_trace(s, m):
    stream = []
    for method,a,tag in PARTS:
        if method != m:
            continue
        for i,row,b,lo,hi in (R if m=="N2" else Q):
            rec,wid = FULL[i][:2]
            stamp = ((s,m,a,tag),i,rec,wid,row,b,"full" if m=="N2" else "xy30")
            stream.append((m,stamp,lo,hi))
    return tuple(stream)


def act_ok(m, action, stamp, ordinal, b, loc, p):
    # Invert p independently. No call to index, _physical, _positions or the consumer.
    _,_,slots,away = FULL[ordinal]
    k,L = SHAPE[ordinal]
    if type(action).__name__ != dict(N1="Single",N1b="Joint",N2="Menu")[m]:
        return False
    if tuple(action.position) != (p,b,loc) or tuple(action.value.origin) != stamp:
        return False
    if m == "N1":
        group, offset = divmod(p,L)
        return (action.value.key, action.q, action.repeat, action.move) == (
            p,p,offset,(group+1,slots[group+1],p))
    if m == "N1b":
        base = 31*p
        return (action.value.key,action.q,action.moves) == (
            p,p,tuple((j,slots[j],base+j-1) for j in range(1,32)))
    if p == 0:
        target = ("S0",-1,-1,None,None)
    elif p <= k:
        target = ("D",p,-1,slots[p],None)
    else:
        slot, cand = divmod(p-k-1,L)
        target = ("R",slot+1,cand,slots[slot+1],away[cand])
    return action.value.key == target == action[2:]


def verify_full(result, log):
    check("seed order",SEEDS,tuple(seed.seed for seed in result))
    offset = 0
    for seed in result:
        s = seed.seed
        check(s+" routes",tuple((s,)+entry for entry in PARTS),tuple(p.route for p in seed.shares))
        for m,n_calls,n_actions in (("N1",12,1240),("N1b",12,1240),("N2",14,760)):
            target = expected_trace(s,m)
            actual = tuple(log[offset:offset+n_calls])
            check(s+" "+m+" exact invocation stream",(n_calls,True),(len(actual),actual==target))
            offset += n_calls
            shape_errors = []
            action_errors = []
            inspected = 0
            for part in seed.shares:
                if part.route[1]!=m:
                    continue
                if len(part.windows)!=5:
                    shape_errors.append(("windows",part.route))
                for i,w in enumerate(part.windows):
                    rec,wid,slots,away = FULL[i]
                    k,L = SHAPE[i]
                    row = i if m=="N2" else (None,0,None,1,None)[i]
                    table = ()
                    if m=="N2":
                        table = tuple(("native",o,slots[o],o-1) for o in range(1,k+1))
                        table += tuple(("candidate",j,y,k+j) for j,y in enumerate(away))
                    blocks = [t for t in target if t[1][0]==part.route and t[1][1]==i]
                    if w[:-1]!=(i,rec,wid,k,L,row,table) or len(w.calls)!=len(blocks):
                        shape_errors.append((part.route,i))
                    for call,(_,stamp,lo,hi) in zip(w.calls,blocks):
                        if call.stamp!=stamp or len(call.actions)!=hi-lo:
                            shape_errors.append((part.route,i,lo))
                        for j,a in enumerate(call.actions):
                            inspected += 1
                            if not act_ok(m,a,stamp,i,stamp[5],j,lo+j):
                                action_errors.append((part.route,i,lo+j))
            check(s+" "+m+" window/gap/batch layout",[],shape_errors[:1])
            check(s+" "+m+" complete typed actions",(n_actions,[]),(inspected,action_errors[:1]))
    check("no extra calls",114,len(log))

def acceptance():
    aw, idx, f = (pinned(*pin) for pin in PINS)

    class Trace(f.SymbolConsumer):
        def __init__(self):
            self.log = []

        def observe(self,m,b,g):
            self.log.append((m,tuple(b.stamp),g[0].position.index,g[-1].position.index+1))

        def n1(self,b,g):
            self.observe("N1",b,g)
            return super().n1(b,g)

        def n1b(self,b,g):
            self.observe("N1b",b,g)
            return super().n1b(b,g)

        def n2(self,b,g):
            self.observe("N2",b,g)
            return super().n2(b,g)

    incoming = tuple(fixture(f,(s,)+PARTS[j]) for j in (9,1,5,0,6,8,3,2,7,4)
                     for s in ("paper-C","paper-A","paper-B"))
    probe = Trace()
    result = probe.consume(FULL,incoming,aw,idx)
    verify_full(result,probe.log)

    def refuse(label, code, packets):
        tracer = Trace()
        try:
            tracer.consume(FULL,packets,aw,idx)
        except ValueError as exc:
            observed = str(exc)
        else:
            observed = "ACCEPTED"
        check(label,(code,0),(observed,len(tracer.log)))

    for s in SEEDS:
        route = (s,)+PARTS[9]
        refuse("omit "+s,"MISSING_SHARE",tuple(t for t in incoming if t.route!=route))
    refuse("repeat one complete share","DUPLICATE_SHARE",incoming+(incoming[0],))
    last = incoming[-1]
    prefix = incoming[:-1]
    def change(packet):
        return prefix+(packet,)
    def final_block(block):
        return change(last._replace(batches=last.batches[:-1]+(block,)))

    refuse("other seed raw","SHARE_ORIGIN",
           change(last._replace(share=("paper-C",)+last.share[1:])))
    lastblock = last.batches[-1]
    for name,field in (("compressed ordinal",dict(ordinal=1)),
                       ("same label wrong method",dict(route=("paper-B",)+PARTS[0])),
                       ("batch misplaced",dict(batch=1))):
        refuse(name,"BATCH_IDENTITY",final_block(lastblock._replace(
               stamp=lastblock.stamp._replace(**field))))
    refuse("missing terminal block","BATCH_COVERAGE",change(last._replace(batches=last.batches[:-1])))
    refuse("truncated block","ACTION_COVERAGE",final_block(lastblock._replace(values=lastblock.values[:-1])))
    # Swap just the symbol despite an intact destination, header, count and raw key sequence.
    foreign = incoming[-2].batches[-1].values[-1]
    refuse("same position different seed","VALUE_ORIGIN",final_block(
           lastblock._replace(values=lastblock.values[:-1]+(foreign,))))
    wrong = lastblock.values[-1]._replace(key=122)
    refuse("same count wrong action","VALUE_KEY",final_block(
           lastblock._replace(values=lastblock.values[:-1]+(wrong,))))

    # One-field diagnostics on the same accepted output. No repeat of the positive pass.
    stream = list(probe.log[:12])
    stream[0] = ("N1b",)+stream[0][1:]
    check("oracle wrong method at call 0",False,tuple(stream)==expected_trace("paper-A","N1"))
    gap = result[0].shares[0].windows[2]
    check("oracle removed gap identity",False,
          tuple(w.ordinal for w in result[0].shares[0].windows[:2]+(gap._replace(ordinal=1),)
                +result[0].shares[0].windows[3:])==tuple(range(5)))
    for m,piece,field in (("N1",0,dict(repeat=99)),("N1b",4,dict(moves=())),
                          ("N2",8,dict(candidate_id="paper-foreign"))):
        target = expected_trace("paper-A",m)
        step = next(t for t in target if t[1][1]==1 and t[2]==128)
        a = result[0].shares[piece].windows[1].calls[1].actions[0]
        check("oracle wrong "+m+" exit",False,act_ok(m,a._replace(**field),step[1],1,1,0,128))
    print("RESULT: PASS",file=out,flush=True)


if __name__=="__main__":
    with (D/"records"/"accept28h.txt").open("x",encoding="utf8",newline="\n") as out:
        try:
            acceptance()
        except BaseException:
            traceback.print_exc(file=out)
            raise
