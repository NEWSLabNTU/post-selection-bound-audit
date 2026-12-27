"""CL1084. Label-free K31 format. No provider, scores or access log."""
from pathlib import Path
import hashlib, json, re, sqlite3, struct, gzip
import numpy as np

SCHEMA = ("CREATE TABLE metadata (key TEXT PRIMARY KEY,value TEXT)",
          "CREATE TABLE predictions (model TEXT,seed INTEGER,checkpoint_sha256 TEXT,window_id TEXT,sdc_id INTEGER,anchor INTEGER,action TEXT,consumed_ids TEXT,outgoing INTEGER,incoming INTEGER,top_index INTEGER,xy60 BLOB,scores BLOB,PRIMARY KEY(window_id,action)) WITHOUT ROWID")
FIXED = dict(frame="WOMD world xy metres",xy_dtype="<f8",xy_shape=[6,60,2],scores_dtype="<f8",
             mode_order="native unchanged; zero-based; top_index=argmax(scores)",comparison="xy60[:, :30, :]")
HASHES = ("checkpoint_sha256","action_table_sha256","adapter_sha256","action_code_sha256")
K = 31

def need(condition, reason):
    if not condition:
        raise ValueError(reason)

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for b in iter(lambda:stream.read(1024*1024),b""):
            h.update(b)
    return h.hexdigest()

def roster(native, cache):
    with cache.open(encoding="utf8") as f:
        c = [json.loads(x) for x in f]
    by = {m["window_id"]:m for m in c}
    with native.open(encoding="utf8") as f:
        a = [json.loads(x) for x in f]
    need(len(by)==len(c)==len(a)==len(set(x["window_id"] for x in a))>0, "coverage")
    out = {}
    for row in a:
        w = row["window_id"]
        m = by[w]
        need(row["scenario_id"]==m["scenario_id"]==w and m["status"]=="cached", "cache join")
        slots, outside = row["roster"],row["outside"]
        n,L = len(slots)-1,len(outside)
        need(K==31 and 0<=n<=K and (not L or n==K) and row["actions"]==1+2*n+K*L, "K31")
        need(row["sdc_id"]==slots[0] and row["anchor"]==20 and len(set(slots+outside))==1+n+L
             and all(type(i) is int for i in slots+outside), "physical identity")
        need(len(row["pose"])==3 and np.isfinite(row["pose"]).all(), "pose")
        idx = m["superset_index"]
        need(type(idx) is int and idx>=0, "index")
        out[w]=dict(id=w,index_number=idx,slots=slots,outside=outside,origin=row["pose"][:2],
                    heading=row["pose"][2],actions=row["actions"])
    need(len(set(x["index_number"] for x in out.values()))==len(out), "duplicate index")
    for u,w in enumerate(sorted(out,key=lambda x:x.encode())):
        out[w]["lexical"]=u
    return out

def metadata(db, binding):
    tables=dict(db.execute("SELECT name,sql FROM sqlite_master WHERE type='table'"))
    need(tables==dict(zip(("metadata","predictions"),SCHEMA)), "schema")
    raw = dict(db.execute("SELECT key,value FROM metadata"))
    m = {k:json.loads(v) for k,v in raw.items()}
    need(set(m)==set(FIXED)|set(HASHES)|{"model","seed","checkpoint","rehearsal"}, "metadata keys")
    need(all(m[k]==v for k,v in FIXED.items()) and m["model"] in ("ndpnet","densetnt")
         and m["seed"] in (20261006,20261007,20261008) and type(m["rehearsal"]) is bool, "metadata")
    need(all(re.fullmatch("[0-9a-f]{64}",m[k]) for k in HASHES), "hash format")
    need(m==binding, "receipt metadata")
    return m

def open_db(path, receipt, pinned_receipt, native, model, seed, rehearsal):
    need(digest(receipt)==pinned_receipt, "receipt sha")
    b = json.loads(receipt.read_bytes())
    n = b.pop("predictions")
    need(b.pop("sqlite_bytes")==path.stat().st_size and b.pop("prediction_sha256")==digest(path), "file")
    need((b["model"],b["seed"],b["rehearsal"])==(model,seed,rehearsal) and
         b["action_table_sha256"]==digest(native), "source")
    db=sqlite3.connect(path.resolve().as_uri()+"?mode=ro&immutable=1",uri=True)
    try:
        m=metadata(db,b)
        need(db.execute("SELECT count(*) FROM predictions").fetchone()[0]==n, "receipt count")
        return db,m,n
    except Exception:
        db.close()
        raise

def physical(r):
    slots, outside = r["slots"],r["outside"]
    yield ("S0",-1,-1),"S0",slots,None,None
    for kind in ("D","R","O"):
        for i in range(1,len(slots)):
            prefix=slots[:i]+slots[i+1:]
            if kind=="R":
                for j,actor in enumerate(outside):
                    yield (kind,i,j),f"R:{i}:{j}",prefix+[actor],slots[i],actor
            elif kind=="D":
                yield (kind,i,-1),f"D:{i}",prefix,slots[i],None
            else:
                yield (kind,i,-1),f"O:{i}",prefix+[slots[i]],slots[i],slots[i]

def decode(row, meta, r, expected):
    model,seed,ck,w,sdc,anchor,action,ids,old,new,k,xy,scores=row
    key,label,used,o,i=expected
    need((model,seed,ck,w,sdc,anchor)==(meta["model"],meta["seed"],meta["checkpoint_sha256"],
                                           r["id"],r["slots"][0],20), "source identity")
    need((action,json.loads(ids),old,new)==(label,used,o,i), "physical action")
    need(isinstance(xy,bytes) and len(xy)==5760 and isinstance(scores,bytes) and len(scores)==48, "blob length")
    paths=np.frombuffer(xy,"<f8").reshape(6,60,2)
    s=np.frombuffer(scores,"<f8")
    need(np.isfinite(paths).all() and np.isfinite(s).all(), "finite")
    need(type(k) is int and k==int(np.argmax(s)), "first maximum")
    return key,paths[:,:30],s,k

def window(db,meta,r,s0=False):
    rows={row[6]:row for row in db.execute("SELECT * FROM predictions WHERE window_id=?",(r["id"],))}
    n,L=len(r["slots"])-1,len(r["outside"])
    need(K==31 and len(rows)==(1 if s0 else 1+2*n+K*L), "window count")
    for expected in physical(r):
        need(expected[1] in rows,"missing action")
        yield decode(rows.pop(expected[1]),meta,r,expected)
        if s0: break
    need(not rows,"extra action")

def extraction(path, metadata_file, receipt, roster_map, native, seed):
    """CL1087. Check only bound S0 bytes in memory via the same schema and decoder."""
    log=receipt.read_text("utf-8-sig").splitlines()
    header=next(l for l in log if l.startswith("METADATA "))
    bound={k:json.loads(v) for k,v in json.loads(header[9:]).items()}
    need(bound["seed"]==seed and bound["model"]=="densetnt" and bound["rehearsal"] is False
         and bound["action_table_sha256"]==digest(native),"source")
    exitline=next(l for l in log if l.startswith("EXIT 0 "))
    need(log[-1]=="RESULT OK" and "HOST newslab-server133 SEED "+str(seed) in "\n".join(log)
         and Path(exitline.split(" LOCAL ")[1].split(" BYTES ")[0])==path.resolve(),"provenance")
    expect=exitline.split(" SHA256 ")[1]
    actual=digest(path)
    print(seed,"compressed SHA observed",actual,"expected",expect)
    need(actual==expect,"gzip")
    db=sqlite3.connect(":memory:")
    try:
        db.execute("PRAGMA temp_store=MEMORY")
        for ddl in SCHEMA: db.execute(ddl)
        db.executemany("INSERT INTO metadata VALUES (?,?)",
                       [(k,json.dumps(v)) for k,v in json.loads(metadata_file.read_bytes()).items()])
        meta=metadata(db,bound)
        h=hashlib.sha256()
        n=0
        with gzip.open(path,"rb") as src:
            while True:
                hdr=src.read(12)
                if not hdr: break
                a,b,c=struct.unpack("<III",hdr)
                need(0<a<65536 and (b,c)==(5760,48),"record size")
                payload=src.read(a+b+c)
                need(len(payload)==a+b+c,"truncated")
                h.update(hdr+payload)
                fields=json.loads(payload[:a])
                need(len(fields)==11 and fields[6]=="S0", "only S0")
                db.execute("INSERT INTO predictions VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
                           (*fields,payload[a:a+b],payload[a+b:]))
                n+=1
        target=next(l for l in log if l.startswith("LOCAL_STREAM ")).split()[-1]
        print(seed,"stream SHA observed",h.hexdigest(),"expected",target)
        need(h.hexdigest()==target and f"ROWS {n} STREAM_SHA256 {target} WINDOWS {n} ZERO_ROW_WINDOWS 0" in log,"stream")
        need(n==len(roster_map)==5858,"row count")
        checked=sum(1 for r in roster_map.values() for _ in window(db,meta,r,True))
        print(seed,"format/finite/first maximum observed",checked,"expected",5858,flush=True)
        need(checked==5858,"checked count")
    finally:
        db.close()
