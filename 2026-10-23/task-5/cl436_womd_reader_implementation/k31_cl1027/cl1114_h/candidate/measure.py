import fixture as fx
import sys,psutil,time,numpy as np
from fixture import l,r,h,seeds
root=h.H/"records"/sys.argv[1]
seed=seeds[0]
if sys.argv[2]=="build":
    root.mkdir()
    fx.build(root,100,True)
    print("files",fx.make(root,"DenseTNT",seed))
else:
    proc=psutil.Process()
    start=proc.memory_info().rss
    base=root/("DenseTNT"+str(seed))
    native=root/"native.jsonl";cache=root/"cache.jsonl"
    sql=base/"predictions.sqlite";receipt=base/"receipt.json"
    t=time.perf_counter()
    db,meta,N=l.open_db(sql,receipt,l.digest(receipt),native,"densetnt",seed,True)
    first=time.perf_counter()
    count=0
    for m in l.roster(native,cache).values():
        m.update(speed=10.,context=np.zeros(18))
        count+=len(r.prepare_scene(m,l.window(db,meta,m),r.MODELS["DenseTNT"])[0])
    db.close()
    end=time.perf_counter()
    print("N",N,"sqlite_bytes",sql.stat().st_size,"hash_schema_count_s",first-t,"stream_s",end-first,
          "stream_per100k_s",(end-first)*1e5/N,"total_per100k_s",(end-t)*1e5/N,
          "initial_RSS",start,"peak_working_set",proc.memory_info().peak_wset,"one_pass_3299254_s",(end-t)*3299254/N)
    fx.eq("H4 total via streamed rows",count,N)
    fx.eq("H4 generated count",N,100*(63+31*31))
