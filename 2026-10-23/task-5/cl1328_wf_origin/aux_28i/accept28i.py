"""One scheduled local acceptance. Only constructed fields and the four pinned sources."""
import hashlib
import sys
from pathlib import Path
from types import ModuleType
import numpy as np

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[1]
SOURCES = [["cl1328_wf_origin/aux_aw2_pc28/aw2_keys.py","d91fb670546d28cfce0341df2c1b45c74b8119dd40172b2f5c3cd4e39ddecfca"],["cl1328_wf_origin/aux_w05_index28/window_index.py","e082079e714dc5f346e9460a1e7341c42a3a4ff4a84223e66fd9ec6dc9a55e9a"],["cl1328_wf_origin/aux_W05_28h/symbolic_w05.py","7b8e5b4a62cda53dd27e8445420e6a1fe927aafddb2b0df95cf7a4b74d296e3e"],["cl1328_wf_origin/aux_28i/consume28i.py","7f794ab5ccfbacbb79ca403f575b9524d3c91be4a1658856c7c66f40676cd9e2"]]
ONE = ("N1", 0, "0.1")
BOTH = ("N1b", 0, "0.1")
LOW = ("N2", 0, "0.01")
HIGH = ("N2", 1, "0.1")
SHORT = (ONE, BOTH, LOW, HIGH)
CURVE = (("N1",1,"0.3"), ("N1b",1,"0.3"), ("N1",2,"1.0"),
         ("N1b",2,"1.0"), ("N1",3,"3.0"), ("N1b",3,"3.0"))
A, B = "paper-small", "paper-curve"
CUT = ((A, SHORT), (B, CURVE))
IDS = ("paper-A", "paper-B", "paper-C")
ALL = (True, True, True)


def check(what, expected, actual):
    ok = expected == actual
    print(what, "expected", repr(expected), "observed", repr(actual),
          "MATCH" if ok else "HOLD", file=out, flush=True)
    if not ok:
        raise AssertionError(what)


def module(name, ref):
    file, h = ref
    src = (T5/file).read_bytes()
    check("source "+name, h, hashlib.sha256(src).hexdigest())
    mod = ModuleType(name)
    exec(compile(src, file, "exec"), mod.__dict__)
    return mod


def full():
    def scene(name, win, k, n):
        slots = ("paper-ego",) + tuple("paper-in%02d"%i for i in range(1, k+1)) + (None,)*(31-k)
        other = tuple("paper-out%d"%i for i in range(n))
        return ("paper-"+name, "paper-"+win, slots, other)
    return (scene("a","Z",1,0),scene("b","A",31,5),scene("c","M",31,1))


def physical(i):
    # Hand table uses a single row, then two rectangular menus.
    out = [("S0",-1,-1,None,None)]
    out += [("D",s,-1,"paper-in%02d"%s,None) for s in range(1,(1,31,31)[i]+1)]
    for z in range((0,155,31)[i]):
        row, c = divmod(z, (0,5,1)[i])
        out.append(("R",row+1,c,"paper-in%02d"%(row+1),"paper-out%d"%c))
    return tuple(out)


def xy(i):
    y = np.zeros((30,2), dtype=np.float64)
    y[:,0] = np.arange(30) + i
    y[:,1] = -i
    return y


def six(i, amps, special, large):
    # 15 frames of (3u,4u) and 15 of (0,-u) give a 3u metre ADE.
    # Channels beyond the xy30 prefix have a deliberate unrelated sentinel.
    n = len(amps)
    t = np.full((n,6,60,5) if large else (n,6,30,2), -1000, dtype=np.float32)
    u = np.array(amps)[:,None,None] + np.array([-1,2,0,4,6,8])[None,:,None]
    t[:,:,:30,:2] = xy(i)
    t[:,:,:15,0] += 3*u
    t[:,:,:15,1] += 4*u
    t[:,:,15:30,1] -= u
    p = np.tile(np.array([.125,.125,.375,.375,0,0],np.float32),(n,1))
    k = np.full(n,2,np.int16)
    if special is not None:
        p[special] = [0,0,0,0,.75,.25]
        k[special] = 4
    return m.Tensor(t,p,k)


def views(label):
    return tuple(m.Target(label,f,xy(i)) for i,f in enumerate(FRAMES))


def source(ctx, s, sel):
    method, a, tag = sel
    physical_route = method == "N2"
    route = (ctx.seed,method,a,tag)
    rows, blocks, data = [],[],[]
    for i,f in enumerate(FRAMES):
        if not i and not physical_route:
            continue
        k, n = ((1,0),(31,5),(31,1))[i]
        if physical_route:
            keys = physical(i)
            raw = [dict(zip(("kind","slot","candidate","object_id","candidate_id"),v)) for v in keys]
            angles = (1,36,32)[i]
            u = [55]*len(keys)
            u[0],u[1] = 20+2*s+a,1
            if i == 1:
                u[127],u[128] = 11,22+2*s+a
            if i == 2:
                u[62] = 14
        else:
            keys = tuple(range((0,155,31)[i]))
            raw = list(keys)
            angles = len(keys)*(31 if method == "N1b" else 1)
            u = [50+q for q in keys]
            shift = a + (3 if method == "N1b" else 0)
            if i == 1:
                u[127],u[128] = 25+a,8+shift
            if i == 2:
                u[30] = 30+shift
        spans = ((0,128),(128,len(keys))) if i == 1 else ((0,len(keys)),)
        for b,(start,stop) in enumerate(spans):
            stamp = h.Stamp(route,i,f.recording_id,f.window_id,len(rows),b,
                            "full" if physical_route else "xy30")
            part = keys[start:stop]
            blocks.append(h.Batch(stamp,tuple(h.Symbol(stamp,x) for x in part)))
            tensor = six(i,u[start:stop],0 if start==128 else None,physical_route)
            data.append(m.Chunk(ctx,stamp,part,tensor))
        rows.append(dict(window_id=f.window_id,keys=raw,occupancy=k,L=n,n_angles=angles,batches=spans))
    delivery = h.Delivery(route,route+(tuple(rows),),tuple(blocks))
    return m.Parcel(ctx,delivery,tuple(data))


def payload(label, keys, passed):
    result = []
    for s,(seed,allowed) in enumerate(zip(IDS,passed)):
        if not allowed:
            continue
        ctx = m.Context(label,seed,"paper-weights%d"%s,"paper-gates%d"%s)
        refs = []
        for i,f in enumerate(FRAMES):
            menu, winner, clean = None,None,None
            if any(v[0] == "N2" for v in keys):
                menu = physical(i)
                j = (0,128,62)[i]
                winner = m.Winner(j,menu[j])
            if any(v[0] != "N2" for v in keys):
                clean = six(i,[40+2*s],None,True)
            refs.append(m.Reference(ctx,f,menu,clean,winner))
        result.append(m.Seed(ctx,tuple(refs),tuple(source(ctx,s,k) for k in reversed(keys))))
    return tuple(result)


def consumer(passed=ALL, split=CUT):
    mods = tuple(m.Model(v,"paper-weights%d"%s,"paper-gates%d"%s,passed[s])
                 for s,v in enumerate(IDS))
    return m.Consumer(aw2=aw,index=idx,symbolic=h,full=FULL,models=mods,partition=split)


def mm(*v):
    return tuple(3000*x for x in v)


def expect(key,s):
    method,a,_ = key
    ref = 20+2*s+a if method=="N2" else 40+2*s
    base = mm(ref,ref+1.625,ref-1)
    if method=="N2":
        e1,e2 = 9+2*s+a,6+2*s+a
        return base, mm(e1,e1,e1), mm(e2,e2,e2)
    shift = a + (3 if method=="N1b" else 0)
    e1,e2 = 26+2*s-shift,10+2*s-shift
    return base, mm(e1,e1+1.125,e1+6), mm(e2,e2,e2)


def verify(r,label,keys,active):
    check(label+" group+seed support",(label,tuple(IDS[i] for i in active),
          tuple(v for j,v in enumerate(IDS) if j not in active)),
          (r.group,tuple(x.context.seed for x in r.seeds),r.missing))
    for s,res in zip(active,r.seeds):
        check("columns "+IDS[s],keys,tuple(x.route[1:] for x in res.parts))
        for part,key in zip(res.parts,keys):
            u,v,w = part.windows
            kind = key[0]
            base,p,q = expect(key,s)
            n2 = kind=="N2"
            p0 = (0.,0.,0.)
            tag = str(part.route)
            expected = (((0,0,2),(1,1,187),(2,2,63)) if n2 else
                        ((0,None,0),(1,0,155),(2,1,31)))
            actual = tuple((x.frame.ordinal,x.share_row,len(x.actions)) for x in part.windows)
            check(tag+" visits",expected,actual)
            check(tag+" S0 and envelopes",(base,p0,p,q),
                  (tuple(v.baseline),tuple(u.peak),tuple(v.peak),tuple(w.peak)))
            i,j = v.actions[127:129]
            check(tag+" absolute / batch / mode",((127,0,127),2,(128,1,0),4),
                  (tuple(i.entry.position),i.mode,tuple(j.entry.position),j.mode))
            if n2:
                check(tag+" original winner",
                     (("R",20,1,"paper-in20","paper-out1"),mm(-8,-6.875,-2),62),
                     (tuple(v.fixed.entry[1:]),tuple(v.fixed.gain),w.fixed.entry.position.index))
                check(tag+" inactive/all deletes",(0,0,3000*(19+2*s+key[1])),
                      (u.fixed.gain.top1,u.hdel.top1,u.hdelall.top1))
            elif kind=="N1":
                check(tag+" repeat",(128,3,27,"paper-in27",128),
                      (j.entry.q,j.entry.repeat,*j.entry.moves[0]))
            else:
                check(tag+" joint",(128,None,31,3968,3998),
                      (j.entry.q,j.entry.repeat,len(j.entry.moves),j.entry.moves[0].direction,
                       j.entry.moves[-1].direction))
    if len(active)<2:
        check(label+" no pooling",None,r.combined)
        return
    # Cases use all three or endpoints A,C, both with hand midpoint s=1.
    for key,c in zip(keys,r.combined):
        _,p,q = expect(key,1)
        mean = tuple((x+y)/3 for x,y in zip(p,q))
        fixed = (1000*key[1],1125+1000*key[1],6000+1000*key[1]) if key[0]=="N2" else None
        check(str(key)+" equal seeds then equal windows",
              (key,tuple(IDS[i] for i in active),p,q,mean,fixed),
              (c.selector,c.seeds,tuple(c.by_frame[1][1]),tuple(c.by_frame[2][1]),
               tuple(c.mean_peak),None if c.mean_fixed is None else tuple(c.mean_fixed)))


def reject(label, expected, f):
    try:
        f()
    except ValueError as e:
        check(label,expected,str(e))
    else:
        check(label,expected,"not rejected")


def replace_one(seq,i,item):
    return seq[:i]+(item,)+seq[i+1:]


def run():
    global aw,idx,h,m,FULL,FRAMES
    print("Local synthetic arrays only",sys.version.split()[0],"numpy",np.__version__,file=out)
    aw,idx,h,m = [module(n,r) for n,r in zip(("aw","idx","h","m"),SOURCES)]
    FULL=full()
    FRAMES=tuple(m.Frame(i,s,w) for i,(s,w,_,_) in enumerate(FULL))
    seq=consumer()
    # Only the curve packets exist when that call is verified.
    verify(seq.consume(B,views(B),payload(B,CURVE,ALL)),B,CURVE,(0,1,2))
    ok=payload(A,SHORT,ALL)
    verify(seq.consume(A,views(A),ok),A,SHORT,(0,1,2))
    reject("same group again","SPENT",lambda:seq.consume(A,views(A),ok))
    separate=((A,(LOW,HIGH)),(B,(ONE,BOTH)+CURVE))
    for gates,act in (((True,False,True),(0,2)), ((False,True,False),(1,))):
        r=consumer(gates,separate).consume(A,views(A),payload(A,(LOW,HIGH),gates))
        verify(r,A,(LOW,HIGH),act)
    r=consumer((False,)*3).consume(A,(),())
    check("no eligible data",((),IDS,None),(r.seeds,r.missing,r.combined))
    reject("share assigned twice","OVERLAP",lambda:consumer(split=((A,SHORT),(B,CURVE+(LOW,)))))
    reject("missing curve level","UNCOVERED",lambda:consumer(split=((A,SHORT),(B,CURVE[:-1]))))
    reject("missing gate member","SEED_GATE",lambda:consumer().consume(A,views(A),ok[:-1]))
    reject("target order","TARGET_ORDER",lambda:consumer().consume(A,views(A)[::-1],ok))
    s=ok[0]
    def seed(change):
        return (change,)+ok[1:]
    def parcel(change):
        return seed(s._replace(parcels=replace_one(s.parcels,0,change)))
    # The first arriving parcel is HIGH, physical record 1 has block positions 1 and 2.
    x=s.parcels[0]
    def change(block):
        return parcel(x._replace(chunks=replace_one(x.chunks,2,block)))
    b=x.chunks[2]
    def bad(name, expected, incoming):
        reject(name,expected,lambda:consumer().consume(A,views(A),incoming))
    bad("same shape another group","CHUNK_SOURCE",change(b._replace(context=b.context._replace(group=B))))
    bad("same shape wrong weight","CHUNK_SOURCE",change(b._replace(context=b.context._replace(weight="paper-weights2"))))
    bad("same seed wrong zero","CHUNK_SOURCE",change(b._replace(context=b.context._replace(zero="paper-gates1"))))
    bad("other amp","CHUNK_STAMP",change(b._replace(stamp=s.parcels[1].chunks[2].stamp)))
    bad("batch number","CHUNK_STAMP",change(b._replace(stamp=b.stamp._replace(batch=0))))
    bad("same count physical","CHUNK_KEYS",change(b._replace(keys=(b.keys[1],)+b.keys[1:])))
    q=s.parcels[-1]
    wrong=s._replace(parcels=s.parcels[:-1]+(q._replace(chunks=(q.chunks[0],
         q.chunks[1]._replace(keys=(0,)+q.chunks[1].keys[1:]),q.chunks[2])),))
    bad("q reset","CHUNK_KEYS",seed(wrong))
    y=s.references[1]
    bad("winner at wrong position","WINNER",seed(s._replace(references=replace_one(
        s.references,1,y._replace(winner=y.winner._replace(position=127))))))
    bad("extra curve parcel","OUTSIDE_GROUP",parcel(source(s.context,0,CURVE[0])))
    bad("missing local share","INCOMPLETE",seed(s._replace(parcels=s.parcels[:-1])))
    cp=b.tensor.probability.copy()
    cp[1,1]=0
    bad("weights do not sum","WEIGHT",change(b._replace(tensor=b.tensor._replace(probability=cp))))
    top=b.tensor.top1.copy()
    top[1]=3
    bad("wrong tie winner","TOP1",change(b._replace(tensor=b.tensor._replace(top1=top))))
    bad("storage width","SHAPE",change(b._replace(tensor=b.tensor._replace(
        trajectory=b.tensor.trajectory[:,:,:30,:2]))))
    spent=consumer()
    reject("consume malformed","CHUNKS",lambda:spent.consume(A,views(A),parcel(x._replace(chunks=x.chunks[:-1]))))
    reject("cannot reuse failed group","SPENT",lambda:spent.consume(A,views(A),ok))
    print("RESULT: PASS",file=out,flush=True)


if __name__=="__main__":
    with (HERE/"records"/"accept28i.txt").open("x",encoding="utf8",newline="\n") as out:
        run()
