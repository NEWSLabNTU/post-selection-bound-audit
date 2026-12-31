nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
umask 077
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IB -c 'from pathlib import Path
import sys,json,hashlib,os,subprocess
def enc(z):return (json.dumps(z,separators=('"'"','"'"','"'"':'"'"'),sort_keys=True,ensure_ascii=False)+'"'"'\n'"'"').encode()
def sha(b):return hashlib.sha256(b).hexdigest()
def get(p,ref):
 b=Path(p).read_bytes()
 if sha(b)!=ref:raise SystemExit('"'"'DIGEST_MISMATCH '"'"'+Path(p).name)
 return b
def put(p,b):
 with p.open('"'"'xb'"'"') as f:f.write(b)
 return sha(b)
req=json.load(sys.stdin)
stage=req['"'"'stage'"'"']
base=Path('"'"'/home/thsxw/cl829_mtr_policy'"'"')
rt=base/'"'"'mtr_nuplan_policy31_rehearsal_r1/runtime'"'"'
rtsha=req['"'"'runtime'"'"']
manifest={line[66:]:line[:64] for line in get(rt/'"'"'RUNTIME_SHA256.txt'"'"',rtsha).decode().splitlines()}
ex=rt/'"'"'policy31/cl1012_r1'"'"'/('"'"'wrap_'"'"'+stage+'"'"'_241_r2.sh'"'"')
get(ex,manifest[ex.relative_to(rt).as_posix()])
out=base/'"'"'mtr_nuplan_policy31_formal_a01'"'"'
run=base/('"'"'mtr_nuplan_policy31_'"'"'+stage+'"'"'_31'"'"')
work=Path('"'"'/home/thsxw/cl829_mtr_scoring/delta_mtr_dev_31'"'"')
dl=work/'"'"'DELTA_MTR.json'"'"'
lock=json.loads(get(dl,req['"'"'pin'"'"']))
pfile=work/'"'"'profile.json'"'"'
alog=work/(stage+'"'"'.access.jsonl'"'"')
auth=work/(stage+'"'"'.auth.json'"'"')
if stage=='"'"'convert'"'"':
 froot=Path('"'"'/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211'"'"')
 f=froot/'"'"'features'"'"'
 fm=json.loads(get(f/'"'"'MANIFEST.json'"'"',req['"'"'features'"'"']))
 p=dict(model='"'"'mtr-nuplan'"'"',kind='"'"'real'"'"',device='"'"'cuda'"'"',gpu_uuid=req['"'"'card'"'"'],output_root=str(out),
    features=str(f),features_sha256=req['"'"'features'"'"'],columns_sha256=fm['"'"'columns_v1_0.csv'"'"']['"'"'sha256'"'"'],folds=str(froot/'"'"'folds.csv'"'"'),folds_sha256=req['"'"'folds'"'"'],
    matched=str(rt/'"'"'inputs/development_v2_matched_recordings.csv'"'"'),matched_sha256=manifest['"'"'inputs/development_v2_matched_recordings.csv'"'"'],
    stat_inference=str(rt/'"'"'inputs/stat_inference.py'"'"'),stats_sha256=manifest['"'"'inputs/stat_inference.py'"'"'],
    cache=req['"'"'cache'"'"'],cache_sha256=req['"'"'cache_sha256'"'"'],expected_counts=req['"'"'counts'"'"'],seeds=[],
    delta_lock=str(dl),delta_lock_sha256=req['"'"'pin'"'"'],delta_mm=lock['"'"'delta_mtr_mm'"'"'],batch=8192,budgets='"'"'1000,3000,10000'"'"',rank_pairs=512,rank_windows=64,replicates=10000,threads=8)
 for e in json.loads(get(work/'"'"'CONFIG.json'"'"',lock['"'"'inputs'"'"']['"'"'config'"'"']['"'"'sha256'"'"']))['"'"'seeds'"'"']:
  s=lock['"'"'seeds'"'"'][str(e['"'"'seed'"'"'])]
  assert s['"'"'formal_sha256'"'"']==e['"'"'formal_sha256'"'"'] and s['"'"'receipt'"'"']==e['"'"'receipt'"'"']
  p['"'"'seeds'"'"'].append(dict(seed=e['"'"'seed'"'"'],ledger=e['"'"'index'"'"'],ledger_sha256=e['"'"'formal_sha256'"'"'],scores=str(Path(e['"'"'receipt'"'"']['"'"'path'"'"']).parent),receipt_sha256=e['"'"'receipt'"'"']['"'"'sha256'"'"']))
 assert not out.exists() and not run.exists()
 pp=put(pfile,enc(p))
elif stage=='"'"'fit'"'"':
 pp=req['"'"'profile'"'"']
 p=json.loads(get(pfile,pp))
 assert p['"'"'delta_lock_sha256'"'"']==req['"'"'pin'"'"']
 table=json.loads(get(out/'"'"'CONVERSION_RECEIPT.json'"'"',req['"'"'receipt'"'"']))
 sl=[sha((out/f'"'"'slice_{seed}/HEADER.json'"'"').read_bytes()) for seed in (20261006,20261007,20261008)]
 assert sl==table['"'"'slice_header_sha256'"'"'] and sha((out/'"'"'labels/HEADER.json'"'"').read_bytes())==table['"'"'label_header_sha256'"'"']

prev=run
job=json.loads((prev/'"'"'EXIT.json'"'"').read_bytes())
assert job['"'"'returncode'"'"']==1 and not any((out/'"'"'fits'"'"').iterdir())
events=(prev/'"'"'stdout.ts.log'"'"').read_text()
assert '"'"'configured GPU1 UUID differs'"'"' in events and '"'"'WF31_MODE_START'"'"' not in events
run=base/'"'"'mtr_nuplan_policy31_fit_31c'"'"'
alog=work/'"'"'fit31c.access.jsonl'"'"'
auth=work/'"'"'fit31c.auth.json'"'"'
pfile=work/'"'"'profile31c.json'"'"'
assert stage=='"'"'fit'"'"' and p['"'"'gpu_uuid'"'"']==req['"'"'card'"'"']
rows=subprocess.check_output(['"'"'nvidia-smi'"'"','"'"'--query-gpu=index,uuid,name,memory.free'"'"','"'"'--format=csv,noheader,nounits'"'"'],text=True).strip().splitlines()
k,uid,name,free=map(str.strip,rows[0].split('"'"','"'"'))
assert len(rows)==1 and k=='"'"'0'"'"' and name=='"'"'NVIDIA GeForce RTX 5090'"'"' and uid.startswith('"'"'GPU-'"'"') and uid!=req['"'"'card'"'"']
print('"'"'SINGLE_DEVICE'"'"',name,free,flush=True)
oldrt=rt
rt=base/'"'"'mtr_nuplan_policy31_fit_31c_runtime'"'"'
rt.mkdir(mode=0o700)
revised=[]
for name,want in manifest.items():
 raw=get(oldrt/name,want)
 if name in ['"'"'policy31/cl1012_r1/stage_wrapper.py'"'"','"'"'policy31/cl1012_r1/stage_wrapper_r2.py'"'"']:
  code=raw.decode('"'"'utf-8'"'"')
  assert "r[0]=='"'"'1'"'"'" in code and req['"'"'card'"'"'] in code
  code=code.replace("r[0]=='"'"'1'"'"'","r[0]=='"'"'0'"'"'").replace(req['"'"'card'"'"'],uid).replace('"'"'GPU1'"'"','"'"'GPU0'"'"').replace('"'"'never spill to GPU0'"'"','"'"'never spill to another card'"'"')
  raw=code.encode('"'"'utf8'"'"')
 dest=rt/name
 dest.parent.mkdir(parents=True,mode=0o700,exist_ok=True)
 revised.append(put(dest,raw)+'"'"'  '"'"'+name+'"'"'\n'"'"')
rtsha=put(rt/'"'"'RUNTIME_SHA256.txt'"'"','"'"''"'"'.join(revised).encode())
ex=rt/'"'"'policy31/cl1012_r1/wrap_fit_241_r2.sh'"'"'
p['"'"'gpu_uuid'"'"']=uid
pp=put(pfile,enc(p))
(out/'"'"'fits'"'"').rename(out/'"'"'fits_preopen_31'"'"')
print('"'"'GPU_BINDING_31C'"'"',rtsha,flush=True)

authz=dict(profile_sha256=pp,approved=True,stage=stage,access_snapshot_sha256=put(alog,req['"'"'access'"'"'].encode('"'"'utf8'"'"')),access_reservations=req['"'"'ranges'"'"'],scope='"'"'MTR-dev-20261006-08'"'"',decision=req['"'"'decision'"'"'])
if stage=='"'"'fit'"'"':
 unlock=work/'"'"'fit31c.unlock.json'"'"'
 uh=put(unlock,enc(dict(format='"'"'cl162-real-label-unlock-v1'"'"',accept_real_labels=True,**table)))
 authz.update(mode='"'"'all'"'"',label_header_sha256=table['"'"'label_header_sha256'"'"'],unlock=str(unlock),unlock_sha256=uh)
ah=put(auth,enc(authz))
args=['"'"'bash'"'"',str(ex),'"'"'--profile'"'"',str(pfile),'"'"'--profile-sha256'"'"',pp,'"'"'--authority'"'"',str(auth),'"'"'--authority-sha256'"'"',ah,'"'"'--manifest-sha256'"'"',rtsha,'"'"'--pc-log'"'"',str(alog),'"'"'--log-sha256'"'"',authz['"'"'access_snapshot_sha256'"'"'],'"'"'--run-dir'"'"',str(run)]
with (work/(stage+'"'"'31c.start.log'"'"')).open('"'"'xb'"'"') as log:
 r=subprocess.run(args,cwd=rt,stdout=log,stderr=subprocess.STDOUT)
print('"'"'LAUNCH'"'"',stage,r.returncode,pp,flush=True)
raise SystemExit(r.returncode)' <<'STAGE_CFG'
{"decision":"01a2cb57-d794-7092-84fc-5c098d2d9319","stage":"fit","features":"47ec83ae4e6a2d404ac578602cd0dce7d8091ed8341fc0dc32e1dec6c4633267","folds":"7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf","cache":"/home/thsxw/cl788/full01_20261130_s05/full/cache","cache_sha256":"7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d","counts":{"deletion_rows":59365,"evaluation_windows":2915,"replaceable_windows":1915,"replacement_rows":2484681},"runtime":"2cdc5143b1cf11ec429b34fe8611bdcd57eb499642cbe0b3e5905f92550064e9","card":"GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581","pin":"07e36260d5e547134e7e9067d927fbdf0125cbb67fd54e602fdf55821ed1b625","receipt":"030ee938b2f1be06e8c0484ab7b66483b79e53ffb91de6306b6ad4099ed8124f","profile":"fbbec03547b44862590f681b622a32286b0d5ba8fdd2dd089c030f1b6149bdfe","access":"{\"dataset\":\"MTR nuPlan dev\",\"event\":\"reserved_before_open\",\"lock_sha256\":\"07e36260d5e547134e7e9067d927fbdf0125cbb67fd54e602fdf55821ed1b625\",\"owner\":\"01a2cb57-d794-7092-84fc-5c098d2d9319\",\"section\":\"4.1\",\"source\":\"formal scored development only\",\"stage\":\"fit\",\"timestamp\":\"2026-12-31T18:14:02+08:00\",\"unit\":\"own\"}\n{\"dataset\":\"MTR nuPlan dev\",\"event\":\"reserved_before_open\",\"lock_sha256\":\"07e36260d5e547134e7e9067d927fbdf0125cbb67fd54e602fdf55821ed1b625\",\"owner\":\"01a2cb57-d794-7092-84fc-5c098d2d9319\",\"section\":\"4.1\",\"source\":\"formal scored development only\",\"stage\":\"fit\",\"timestamp\":\"2026-12-31T18:14:02+08:00\",\"unit\":\"additive\"}\n{\"dataset\":\"MTR nuPlan dev\",\"event\":\"reserved_before_open\",\"lock_sha256\":\"07e36260d5e547134e7e9067d927fbdf0125cbb67fd54e602fdf55821ed1b625\",\"owner\":\"01a2cb57-d794-7092-84fc-5c098d2d9319\",\"section\":\"4.1\",\"source\":\"formal scored development only\",\"stage\":\"fit\",\"timestamp\":\"2026-12-31T18:14:02+08:00\",\"unit\":\"loso_mean\"}\n","ranges":{"own":{"byte_offset":0,"byte_count":313,"record_sha256":"cec17d94a9251c7dfd42f78471483bf23465d7c54cf1e07995511ab7175697de"},"additive":{"byte_offset":313,"byte_count":318,"record_sha256":"75c96abb16186c1b8c177225041dbafae8e2c80898e98f0e784e2b3909fb12a5"},"loso_mean":{"byte_offset":631,"byte_count":319,"record_sha256":"8d796cf0346e260090e30b4566d0cc253101768c524996f348d3fa15c7dbfc61"}}}
STAGE_CFG
