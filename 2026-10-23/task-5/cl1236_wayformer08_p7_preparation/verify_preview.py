"""PC-only byte review. Read source and recreate the two scripts in memory without importing the package."""
from pathlib import Path as P
import tarfile,io,json,hashlib
T=P(__file__).resolve().parents[1]
R=T/r'cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1204'
D=R.parent
C=D/'code/cl1162_home'
h=lambda b:hashlib.sha256(b).hexdigest()
get=lambda p:json.loads(p.read_bytes())
index=R/'PREVIEW_SHA256.txt'
assert h(index.read_bytes())=='53e58a4ea4bc6c8ae8115593f764d6750064faaa96e92d423ac0ff1e00fb80aa'
ls=index.read_text().splitlines()
assert len(ls)==34 and len(set(ls[::2]))==17
for p,d in zip(ls[::2],ls[1::2]):
 assert R in P(p).parents and h(P(p).read_bytes())==d
pins=get(R/'inputs.json')
for p,d in pins.items():assert h((T/p).read_bytes())==d
print('PREVIEW',len(ls)//2,'PINS',len(pins))
site=get(T/'cl1204_wf_womd_s08_p6_p7_supplement/SITE_S08.json')
des=[r.split('\t')[0] for r in (R/'destinations.tsv').read_text().splitlines()[1:]]
assert len(set(des))==len(des)==13 and all(a.startswith(site['sets']+'/s08_') for a in des)
deps=[r.split('\t') for r in (R/'dependencies.tsv').read_text().splitlines()[1:]]
assert len(set(r[3] for r in deps))==len(deps)
n=u=0
for g,p,d,z,x,y in deps:
 assert g=='241' and x==y=='PENDING'
 if P(p).is_absolute():
  assert T in P(p).parents and h(P(p).read_bytes())==d
  n+=1
 elif p=='M.SITE':assert d in (C/'make_main_first.py').read_text()
 elif p=='06 reference config':
  a=get(D/'release_seg1x_T22928/RELEASE_P7_S06_X.json')['segments'][0]
  assert (d,z)==(a['cache_sha256'],a['cache'])
 else:
  assert d=='UNVERIFIED'
  u+=1
print('DESTINATIONS',len(des),'DEPENDENCIES',len(deps),'PC_FILES',n,'REFERENCE_PINS',len(deps)-n-u,'UNVERIFIED',u)
W='/mnt/evo/thsxw/womd_eval/wf_p7_cl1020'
py='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
a=site['chain_release']+'.held_for_s08'
I=R/'independent'
for key in ('1_pause','3_resume'):
 name='s08_main_first_'+key
 work=W+'/'+name
 pkg=work+'_package'
 ses='wfp7_'+name
 extra=dict(after=0,exact=False) if key=='1_pause' else dict(before=W+'/s08_main_first_2_start')
 cfg=json.dumps(dict(extra,step=key[2:],work=work,poll_seconds=5,max_polls=None,chain=site['chain'],release=site['chain_release'],aside=a),indent=1,sort_keys=True).encode()
 files=[('card_step.py',(C/'card_step.py').read_bytes()),('STEP.json',cfg)]
 buf=io.BytesIO()
 with tarfile.open(fileobj=buf,mode='w:xz') as t:
  for k,b in files:
   f=tarfile.TarInfo(k)
   f.size=len(b)
   f.mode=0o444
   t.addfile(f,io.BytesIO(b))
 sums=''.join(h(b)+'  '+k+'\n' for k,b in files)
 refused=' '.join([work,pkg]+([a] if key=='1_pause' else []))
 script=f"""# {name}: one step of dispatch CL1038, only after the coordinator's release; refuses existing paths, sends no signal, deletes nothing
set -u
export LC_ALL=C.UTF-8
nvidia-smi
date '+%F %T %z'
for x in {refused}; do if [ -e $x ]; then echo "STOP exists: $x"; exit 2; fi; done
mkdir {pkg}
{py} -I -B - <<'PY'
import io, tarfile
tarfile.open(fileobj=io.BytesIO(bytes.fromhex('{buf.getvalue().hex()}'))).extractall('{pkg}')
PY
( cd {pkg} && sha256sum -c <<'SUMS'
{sums}SUMS
) || {{ echo "STOP package differs"; exit 2; }}
if tmux has-session -t '={ses}' 2>/dev/null; then echo "STOP tmux session exists"; exit 2; fi
tmux new-session -d -s {ses} "exec env TMPDIR=/tmp PYTHONDONTWRITEBYTECODE=1 nice -n 10 {py} -B -s {pkg}/card_step.py {pkg}/STEP.json {h(cfg)}"
sleep 5
cat {work}/events.jsonl
date '+%F %T %z'
""".encode()
 assert cfg==(I/('STEP_'+key.upper()+'.json')).read_bytes()
 assert script==(I/('step_'+key+'_241.sh')).read_bytes()
 print('REBUILT',key,h(script),h(cfg))
arm=get(I/'STEP_REARM_CHAIN.json')
assert arm['next'] is None and arm['chain']==W+'/waiter_s08_later'
print('REARM_NEXT_NONE','PC_STATIC_ONLY')
