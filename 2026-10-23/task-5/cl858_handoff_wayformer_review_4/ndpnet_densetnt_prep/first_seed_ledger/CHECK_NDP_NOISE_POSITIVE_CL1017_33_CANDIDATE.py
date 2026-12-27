"""CL1017-33 candidate: verify positive segment product keys and receipt."""
import argparse
import hashlib
import json
import sqlite3
from pathlib import Path

p=argparse.ArgumentParser()
for key in ("index","windows","segment"):
    p.add_argument("--"+key,type=Path,required=True)
p.add_argument("--seed",type=int,required=True)
p.add_argument("--checkpoint-sha",required=True)
p.add_argument("--entry-sha",required=True)
a=p.parse_args()
def file_sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for b in iter(lambda:f.read(8*1024*1024),b""):
            h.update(b)
    return h.hexdigest()
receipt=json.loads((a.segment/"receipt.json").read_text())
ids=a.windows.read_text().splitlines()
assert ids and len(set(ids))==len(ids)==receipt["windows"]
assert (receipt["model"],receipt["seed"],receipt["predictor"],receipt["n0_sha256"])==("ndpnet",a.seed,"model",a.entry_sha)
table={w["window_id"]:w for w in map(json.loads,a.index.read_text().splitlines())}
assert len(table)==5858
arms={"N1_0.1":("N1",.1),"N1b_0.1":("N1b",.1),"N2_0.01":("N2",.01),"N2_0.1":("N2",.1)}
assert set(receipt["arms"])==set(arms)
rows={}
for name,(product,amp) in arms.items():
    path=a.segment/(name+".sqlite")
    con=sqlite3.connect(path.resolve().as_uri()+"?mode=ro",uri=True)
    con.execute("PRAGMA query_only=ON")
    meta={k:json.loads(v) for k,v in con.execute("SELECT key,value FROM metadata")}
    for field,value in dict(model="ndpnet",seed=a.seed,checkpoint_sha256=a.checkpoint_sha,n0_sha256=a.entry_sha,
                            product=product,amplitude=amp,xy_shape=[6,30,2]).items():
        assert meta[field]==value,(name,field)
    assert con.execute("PRAGMA page_size").fetchone()[0]==65536
    count=landed=0
    for wid in ids:
        w=table[wid]
        n,l=len(w["roster"])-1,len(w["outside"])
        if product=="N1":
            expected={f"N1:{i}:{j}" for i in range(1,n+1) for j in range(l)}
        elif product=="N1b":
            expected={f"N1b:{j}" for j in range(n*l)}
        else:
            expected={"S0"}|{f"D:{i}" for i in range(1,n+1)}|{f"R:{i}:{j}" for i in range(1,n+1) for j in range(l)}
        got={key for key,top,xy,sc in con.execute(
            "SELECT key,top_index,length(xy30),length(scores) FROM rows WHERE window_id=?",(wid,)) if
            0<=top<6 and xy==2880 and sc==48}
        assert got==expected,(wid,name,"rows")
        expected_l={"N2:window"} if product=="N2" else expected
        objects=(n+l if product=="N2" else n if product=="N1b" else 1)
        got_l={key for key,o,xy in con.execute(
            "SELECT key,length(objects),length(dxy) FROM landed WHERE window_id=?",(wid,)) if
            o==objects*8 and xy==objects*21*2*4}
        assert got_l==expected_l,(wid,name,"landed")
        count+=len(expected);landed+=len(expected_l)
    arm=receipt["arms"][name]
    assert con.execute("SELECT COUNT(*) FROM rows").fetchone()[0]==count==arm["rows"]
    assert con.execute("SELECT COUNT(*) FROM landed").fetchone()[0]==landed==arm["landed_rows"]
    assert path.stat().st_size==arm["sqlite_bytes"] and file_sha(path)==arm["sha256"]
    con.close()
    rows[name]=count
print(json.dumps(dict(status="PASS",seed=a.seed,windows=len(ids),rows=rows),sort_keys=True))

