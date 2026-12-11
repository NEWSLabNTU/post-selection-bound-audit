import ast,base64,datetime,hashlib,json,subprocess,tarfile
from pathlib import Path
R=Path(__file__).resolve().parent;P=R/'package'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
# C package stays byte-for-byte frozen. D changes are a new deployment, not hot edits.
frozen=json.loads((P/'FILES.json').read_text())
assert all(sha(P/n)==h for n,h in frozen.items() if n.startswith('code/'))
for p in P.rglob('*.py'):ast.parse(p.read_bytes(),filename=str(p))
files={str(p.relative_to(P)).replace('\\','/'):sha(p) for p in P.rglob('*') if p.is_file()}
with (P/'RUN_FILES.json').open('x') as f:json.dump(files,f,indent=2)
with tarfile.open(R/'lifecycle_package.tar','w') as t:
 for p in sorted(P.rglob('*')):
  if p.is_file():t.add(p,arcname='lifecycle_package/'+str(p.relative_to(P)).replace('\\','/'))
data=(R/'lifecycle_package.tar').read_bytes()
SSH=['ssh','-i',r'C:\Users\12254\.ssh\id_ed25519','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o',r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts','-o','HostKeyAlgorithms=ssh-ed25519','-o','ConnectTimeout=15','thsxw@10.4.42.243']
code=r'''
import base64,hashlib,io,json,os,subprocess,tarfile,time
from pathlib import Path
gpu=subprocess.run(['nvidia-smi'],capture_output=True,text=True,check=True)
root=Path('/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d41_life_a1');pkg=root/'lifecycle_package'
assert not pkg.exists() and not (root/'regular').exists() and not (root/'reports/LIFECYCLE_LAUNCH.json').exists()
controls=json.loads((root/'reports/CONTROL_RESULT.json').read_text());assert controls['exit_code']==0 and json.loads(controls['stdout'])['status']=='PASS'
'''+"\ndata=base64.b64decode("+repr(base64.b64encode(data).decode())+")\nassert hashlib.sha256(data).hexdigest()=="+repr(hashlib.sha256(data).hexdigest())+r'''
with tarfile.open(fileobj=io.BytesIO(data)) as t:
 for m in t.getmembers():assert m.isfile() and m.name.startswith('lifecycle_package/') and '..' not in Path(m.name).parts
 t.extractall(root)
files=json.loads((pkg/'RUN_FILES.json').read_text())
assert all(hashlib.sha256((pkg/n).read_bytes()).hexdigest()==h for n,h in files.items())
env=dict(os.environ);env.update(CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')
py='/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python'
out=(root/'reports/lifecycle_controller.stdout').open('xb');err=(root/'reports/lifecycle_controller.stderr').open('xb')
argv=[py,'-B',str(pkg/'run_lifecycle.py')]
p=subprocess.Popen(argv,stdin=subprocess.DEVNULL,stdout=out,stderr=err,cwd=root/'work',env=env,start_new_session=True)
raw=Path('/proc',str(p.pid),'stat').read_text();fields=raw.rsplit(')',1)[1].split()
result={'pid':p.pid,'start_ticks':int(fields[19]),'parent_pid':int(fields[1]),'sid':int(fields[3]),'pgid':int(fields[2]),'tty_nr':int(fields[4]),'argv':argv,'started_ns':time.time_ns(),'code_manifest_sha256':hashlib.sha256((pkg/'RUN_FILES.json').read_bytes()).hexdigest(),'production_authorized':False}
with (root/'reports/LIFECYCLE_LAUNCH.json').open('x') as f:json.dump(result,f,indent=2)
print(json.dumps(result))
'''
q=subprocess.run(SSH+['/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python -B -'],input=code.encode(),capture_output=True,timeout=90)
for n,b in [('LIFECYCLE_LAUNCH_SSH.stdout',q.stdout),('LIFECYCLE_LAUNCH_SSH.stderr',q.stderr)]:
 with (R/n).open('xb') as f:f.write(b)
print(q.stdout.decode(errors='replace'));print(q.stderr.decode(errors='replace'));assert q.returncode==0
