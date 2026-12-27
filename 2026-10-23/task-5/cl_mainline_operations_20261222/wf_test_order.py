"""The same local synthetic run under two Python hash orders, no real files or labels."""
import sys, os, hashlib, json, subprocess
from pathlib import Path
r=Path(__file__).resolve().parents[1]/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/audit22'
src="""import sys,runpy,json,contextlib,io
sys.path[:]=json.loads(sys.argv[2])
with contextlib.redirect_stdout(io.StringIO()): c=runpy.run_path(sys.argv[1])
print(json.dumps(c['z'],ensure_ascii=True,allow_nan=False))"""
def sha(data):return hashlib.sha256(data).hexdigest()
def files():
    return {k:sha((r/(k+'.py')).read_bytes()) for k in ['integration','join22','points','strata','fullpass','wording']}
before=files()
print('PC synthetic only',before)
v=[]
for seed in ('10','11'):
    p=subprocess.run([sys.executable,'-B','-X','utf8','-c',src,str(r/'integration.py'),json.dumps(sys.path)],env={**os.environ,'PYTHONHASHSEED':seed},check=True,stdout=subprocess.PIPE,cwd=r)
    payload=p.stdout.strip()
    a=json.loads(payload)
    v.append(a)
    print('hash order',seed,'default',sha(payload),'sorted',sha(json.dumps(a,ensure_ascii=True,allow_nan=False,sort_keys=True).encode()))
    if before!=files():raise RuntimeError('different sources')
print('same_content',v[0]==v[1])
for k in v[0]:
    if v[0][k]!=v[1][k]:print('different_value',k)
