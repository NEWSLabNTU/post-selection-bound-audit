"""Local orchestrator for a bounded, server-read-only Gate S preflight."""
import base64, csv, json, shlex, subprocess, sys
from pathlib import Path

DATA = Path(r"D:\Codex\NewsLab RTX5090\数据集")
pilot = list(csv.DictReader((DATA / "pretraining_readiness_2026-10-21" / "cache_conversion_pilot_manifest.csv").open(encoding="utf-8-sig")))
allow = list(csv.DictReader((DATA / "split_registration_v2" / "splits" / "train_development_full_db_extraction_allowlist.csv").open(encoding="utf-8-sig")))
ids = {row["recording_id"] for row in pilot}
members = [{"p": row["member_path"], "n": int(row["uncompressed_db_bytes"])} for row in allow if row["recording_id"] in ids]
payload = base64.urlsafe_b64encode(json.dumps(members, separators=(",", ":")).encode()).decode()
remote = r'''
import base64, json, os, pathlib, shutil, subprocess, sys
project=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1').resolve()
extract=(project/'data/extracted/nuplan_v1.1_split_v2').resolve()
rows=json.loads(base64.urlsafe_b64decode(sys.argv[1]).decode())
ok=0; bad=[]; total=0
for row in rows:
 p=(extract/row['p']).resolve()
 if extract not in p.parents or not p.is_file() or p.is_symlink(): bad.append({'path':str(p),'reason':'missing_escape_or_nonregular'}); continue
 st=p.stat()
 if st.st_size!=row['n']: bad.append({'path':str(p),'reason':'size','actual':st.st_size,'expected':row['n']}); continue
 ok+=1; total+=st.st_size
maps_base=project/'data/raw/nuplan/maps'
maps=[]
if maps_base.is_dir():
 for root, dirs, files in os.walk(maps_base):
  rel=pathlib.Path(root).relative_to(maps_base)
  if len(rel.parts)>=3: dirs[:]=[]
  maps.append({'path':str(pathlib.Path(root)),'dirs':sorted(dirs),'files':sorted(files)})
python=project/'env/miniforge3/envs/unitraj_cu128/bin/python'
probe="""import importlib.metadata as m,importlib.util as u,json,sys
names=['nuplan','scenarionet','metadrive','hydra','geopandas','shapely','numpy']
out={'python':sys.version,'executable':sys.executable,'packages':{}}
for n in names:
 s=u.find_spec(n); v=None
 for q in ([n,'nuplan-devkit'] if n=='nuplan' else [n]):
  try:v=m.version(q);break
  except m.PackageNotFoundError:pass
 out['packages'][n]={'found':s is not None,'origin':None if s is None else s.origin,'version':v}
print(json.dumps(out))"""
dep={'python_exists':python.is_file() and os.access(python,os.X_OK)}
if dep['python_exists']:
 cp=subprocess.run([str(python),'-B','-c',probe],text=True,capture_output=True,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','CUDA_VISIBLE_DEVICES':''})
 dep.update({'returncode':cp.returncode,'stdout':cp.stdout.strip(),'stderr':cp.stderr.strip()})
stat=os.statvfs(project); free=stat.f_bavail*stat.f_frsize
ionice=shutil.which('ionice')
ionice_probe=None
if ionice:
 cp=subprocess.run([ionice,'-c3','true'],text=True,capture_output=True); ionice_probe={'returncode':cp.returncode,'stderr':cp.stderr.strip()}
print(json.dumps({'hostname':os.uname().nodename,'uid':os.getuid(),'project':str(project),'project_owner':project.stat().st_uid,'shards_ok':ok,'shards_expected':len(rows),'bytes_ok':total,'bad':bad[:20],'maps':maps,'dependency_probe':dep,'free_bytes':free,'loadavg':os.getloadavg(),'ionice_path':ionice,'ionice_idle_probe':ionice_probe},sort_keys=True))
'''
code = base64.urlsafe_b64encode(remote.encode()).decode()
bootstrap = "import base64;exec(base64.urlsafe_b64decode('" + code + "').decode())"
remote_command = " ".join(shlex.quote(x) for x in ["/usr/bin/python3", "-B", "-c", bootstrap, payload])
ssh = ["ssh.exe", "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=yes", "-o", "ConnectTimeout=15", "-i", r"C:\Users\12254\.ssh\id_ed25519", "thsxw@10.4.42.243", remote_command]
cp = subprocess.run(ssh, text=True, capture_output=True, timeout=60)
sys.stdout.write(cp.stdout)
sys.stderr.write(cp.stderr)
raise SystemExit(cp.returncode)
