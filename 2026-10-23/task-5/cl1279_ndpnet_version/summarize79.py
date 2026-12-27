"""Offline extraction, only recorded evidence listed below. Run from the T5 root."""
import csv, json, math, re, hashlib, datetime as dt
from pathlib import Path
out=Path(__file__).resolve().parent
evidence={
 "7": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1167_ndp_repeat243\\outputs\\TABLES_243_01.txt",
  "4760b0710e22c323082309edce3f982721dd90a1f6ec3e58d9900def66fc6b33"
 ],
 "19": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\9411_10.4.42.243\\stdout.txt",
  "81988ef1fdccd0e03a86f3d34e288949cada33423a52f790329d29d77f7ba39b"
 ],
 "22": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\9412_10.4.42.243\\stdout.txt",
  "599e592f48bc5a7de03fef3459de77a705ec3b49f29184e9da9068ffcfc34817"
 ],
 "29": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\9414_10.4.42.243\\stdout.txt",
  "ac92280c094ea89d60a249d32610c401a38ea5c72dfdb206c9da9b36c797e9d7"
 ],
 "30": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\9414_10.4.42.243\\meta.json",
  "6f4f7cba5c065eb27eedf9f67c8f80e6b62a65a3808ff728480a9ad167eab08d"
 ]
}
def read(i):
    p,h=evidence[str(i)]
    b=Path(p).read_bytes()
    if hashlib.sha256(b).hexdigest()!=h: raise ValueError(p)
    return b.decode("utf-8-sig")
def lines(i): return read(i).splitlines()
def obj(i): return json.loads(read(i))
def tsv(i): return list(csv.DictReader(lines(i),delimiter="\t"))
def export(name,columns,data):
    with (out/name).open("x", encoding="utf-8", newline="") as f:
        w=csv.writer(f,delimiter="\t",lineterminator="\n")
        w.writerow(columns.split())
        w.writerows(data)
trace=lines(29)
assert obj(30)['rc']==0 and obj(30)['stdout_sha256']==evidence['29'][1]
baseline={a[2]:float(a[12])*1000 for a in (l.split() for l in lines(7)[:3])}
pins=[]
for n,l in enumerate(trace,1):
    if l.startswith('MATCH '):
        flag,path,expected,actual=l.split()
        assert expected==actual
        pins.append([n,'243',path,expected,actual,flag])
rows=[]
for i in range(3):
    seed=str(20261006+i)
    where=[(n,l.split()) for n,l in enumerate(trace,1) if l.startswith('S0 '+seed+' ')]
    assert [int(z[2]) for _,z in where]==list(range(8))
    X=[z for _,z in where]
    first,last=where[0][0],where[-1][0]
    ver=trace[first-2].split()
    assert ver[0]=='RUNTIME' and trace[last].startswith('DONE '+seed)
    sums=[sum(int(x[j]) for x in X) for j in (3,4,5)]
    peak=max(float(x[6]) for x in X)*1000
    mean=math.fsum(float(x[8])*1000 for x in X)/len(X) if sums[2]==0 else None
    ref=baseline[seed[-2:]]
    rows.append([seed,len(X),*sums,peak,ref,peak<=ref,max(float(x[7]) for x in X),mean,mean,*ver[2:],trace[last].split()[-1],f'#9414:{first-1}-{last+1}',f'TABLES_243_01.txt:{i+1}'])
meta=[]
for n in [8,9,10,12,16,18]:
    path,size,t,c,*_=lines(19)[n-1].split()
    def stamp(ns):return dt.datetime.fromtimestamp(int(ns)//10**9,dt.timezone(dt.timedelta(hours=8))).isoformat()
    meta.append([n,Path(path).name,'venv' if n<=12 else 'system',stamp(t),stamp(c),t,c])
for n in (27,28):print(lines(22)[n-1])
print(len(pins),trace[-1],meta[0:1])
for row in rows: print(*row)
export("S0_CL1279.tsv","seed windows xy30_equal score_equal top_changes max_xy30_mm past_max_mm within_observation max_score_gap action_avg_top_mm window_avg_max_top_mm Torch CUDA cuDNN NumPy matmul cudnn_deterministic deterministic_algorithms benchmark seconds receipt baseline",rows)
export("DEPLOYMENT_CL1279.tsv","line host path expected actual match",pins)
export("PACKAGE_CL1279.tsv","line file scope mtime_plus8 ctime_plus8 mtime_ns ctime_ns",meta)
