"""Recompute from the pinned local manifests and aggregate receipts. No connection or model run."""
import csv
import hashlib
import json
import re
from pathlib import Path

out = Path(__file__).resolve().parent
t = out.parent
b = t / "cl829_mtr_formal_training_entry/exec"
mt = b / "cl1330_mt"
r = mt / "link08prod"
pc = t / "cl1330_keyan10"
logs = t / "cl131_post_seed2_tools/phase_b/ssh_log"
env = b / "cl1311_mtr139_r2"
train = mt / "training"
data = lambda p: json.loads(p.read_bytes())
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
lines = lambda p: p.read_text(encoding="utf-8").splitlines()
readtable = lambda p: list(csv.DictReader(lines(p), delimiter="\t"))

def require(test):
    if not test:
        raise RuntimeError("source or coverage mismatch")

def compare():
    x139 = data(r/"split139_0047.out")
    x241 = logs/"10407_10.4.42.241"
    require(sha(x241/"stdout.txt")==data(x241/"meta.json")["stdout_sha256"])
    measurements = {k:json.loads(v) for k,v in (line.split(" ",1)
                    for line in lines(x241/"stdout.txt") if " {" in line)}
    h=measurements["host"]
    print("139 GPU0 model / UUID / driver / total / used / free / utilization",x139["gpu0"])
    print("241 GPU0",measurements["GPU"],"idle cores averaged",h["logical"]*h["idle_pct"]/100)
    print("241 tick growth",[(name,measurements[name]["delta"]) for name in ("T1","j1","j2","j3")])
    print("139,241 available GiB",x139["available_bytes"]/2**30,h["effective_bytes"]/2**30)
    files={p:d for line in lines(env/"env.sha256") for d,p in [line.split(maxsplit=1)]}
    require(len(files)==len(lines(env/"env.sha256")))
    root="/var/tmp/thsxw_mtr_womd07_139_20261210/"
    remap=[("/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/",root+"runtime/"),
           ("/home/thsxw/cl870_mtr_5090_short/src/",root+"shared/src/")]
    def matching(rows,rules):
        mapped={}
        for path,digest in rows.items():
            for left,right in rules:
                if path.startswith(left):
                    target=right+path[len(left):]
                    require(path not in mapped and files[target]==digest)
                    mapped[path]=target
        require(len(set(mapped.values()))==len(mapped))
        return mapped
    lib=data(train/"libraries.json")
    hits=matching(lib,remap)
    missing=set(lib)-hits.keys()
    require(len(missing)==30 and not {Path(k).name for k in missing} & {Path(k).name for k in files})
    print("241 training libraries",len(lib),"aligned",len(hits),"by root",
          [sum(k.startswith(left) for k in hits) for left,_ in remap],"unpaired",len(missing))
    print("binary groups", {k:sum(Path(p).name.startswith(k) for p in hits)
          for k in ("libcublas","libcudnn","libtorch_cpu","libtorch_cuda","attention_cuda","knn_cuda")})
    require(json.loads(lines(logs/"9630_10.4.42.241/stdout.txt")[2])["binary_sha256"]==files[root+"runtime/bin/python"])
    require(sha(env/"BINDINGS.tsv")==sha(b/"cl1309_mt_a02_bound/code/BINDINGS.tsv"))
    rows={row["seed"][-2:]:row for row in readtable(env/"BINDINGS.tsv")}
    print("python matches; binding table",sha(env/"BINDINGS.tsv"))
    for seed,attempt in [("07","a0008"),("08","a0004")]:
        rec=rows[seed]
        require(rec["epoch"]=="40" and rec["checkpoint_sha256"]==files[rec["formal_ledger_path"]])
        require(any(s.startswith(rec["checkpoint_sha256"]) and rec["run_identity"] in s
                    for s in lines(b/"cl1138_gpu1/records/ssh241_08_s0708_files.txt")))
        m=data(train/("p"+seed+".grant.json"))["model"]
        require(m["libraries"]==lib and m["files"]==data(train/("candidate"+seed+".json")))
        rules=remap+[(f"/home/thsxw/mtr_formal_241/evo_nas_s{seed}_{attempt}/entry_evo/",root+"shared/entry_evo/"),
                     ("/home/thsxw/mtr_formal_241/cluster_v1/",root+"shared/")]
        listed=matching(m["files"],rules)
        require(len(listed)==len(m["files"])==117 and len(hits.keys() & listed.keys())==2)
        print(seed,rec["checkpoint_sha256"],"files",len(listed),"overlap",len(hits.keys() & listed.keys()),
              "unique aligned files with lib",len(hits.keys() | listed.keys()))
    cf=data(r/"order139_family07.out")
    print("07 old/current",cf["family"],cf["same"])
    counts=data(r/"order139_env08proj.out")
    print("08 startup mapped same / reported",
          sum(v["count"] for k,v in counts.items() if k.endswith(".same")),sum(v["count"] for v in counts.values()))
    old=data(b/"cl1118_inputs/copies/139__s08_formal__HEADER.json")
    print("earlier 08 formal batch, precision",old["batch_size"],old["model"]["matmul_precision"])
    segs=[]
    for lo,hi in [(4500,5250),(5250,5858)]:
        seg=data(t/f"cl1234_mtr08_r_diagnostics/SEG_VERIFIED_s08_{lo}_{hi}.json")
        require(seg["checkpoint_sha256"]==rows["08"]["checkpoint_sha256"] and seg["range"]==[lo,hi])
        require(seg["hosts"]==["newslab-server-241"] and seg["totals"]["V_windows_bitwise_equal"]==hi-lo)
        print("V segment",lo,hi,seg["totals"]["V_actions"],"R",seg["R_registered"])
        segs.append(seg)
    print("V windows, V actions, R windows, failed R windows",
          *[sum(s["totals"][key] for s in segs) for key in ["V_windows_bitwise_equal","V_actions","R_windows"]],
          sum(s["R"]["windows_not_passed"] for s in segs))
    print("same-host pair, windows, actions, >1mm, top1 changes, kept changes, max coordinate diff mm")
    rr=readtable(b/"cl1266_mtr139_highest/summary.tsv")
    for row in rr:
        if row["seed"]=="both" and row["group"]=="all":
            for key in ["windows","actions","gt1000um","flips","kept"]:
                require(int(row[key])==sum(int(v[key]) for v in rr
                        if v["seed"]=="both" and v["group"] in ("fixed","random") and v["pair"]==row["pair"]))
            print(*(row[k] for k in ("pair","windows","actions","gt1000um","flips","kept")),float(row["peak_um"])/1000)
    val=re.findall(r"layer \d mm ([0-9.]+) -> ([0-9.]+)",(pc/"records/primary30_evidence.txt").read_text(encoding="utf-8"))
    require(len(val)==6)
    print("six cases (mm)",min(float(x) for x,_ in val),max(float(x) for x,_ in val),max(float(y) for _,y in val))
    idx=pc/"records/primary30_high06.json"
    require(sha(idx)=="0ce8f9c054010a1bd930ce7c625985f1c409ac127b57dae03251544241fae0ec")
    require([data(idx)[k] for k in ("release","precision","seed","epoch","host")]==[False,"highest",20261006,40,"241"])
    for seed in ("07","08"):
        where=mt/("order139s"+seed)
        signed={f:d for line in lines(where/"FILES") for d,f in [line.split(maxsplit=1)]}
        for f in ["supervisor.py","concurrent139.py"]+(["peer07.py"] if seed=="07" else []):
            require(sha(where/f)==signed[f])
    print("06 high precision index",[(name,len(data(idx)[name]["pins"])) for name in ("O","O_CERT")])

if __name__=="__main__":
    compare()
