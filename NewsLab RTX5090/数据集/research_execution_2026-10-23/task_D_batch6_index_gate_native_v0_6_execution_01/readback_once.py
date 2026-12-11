"""One read-only SSH readback; no server mutation, signal or worker launch."""
import base64,hashlib,json,subprocess,sys,time
from pathlib import Path
H=Path(__file__).resolve().parent
ROOT='/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_D_batch6_index_gate_native_v0_6_attempt1'
SSH=['ssh','-i',r'C:\Users\12254\.ssh\id_ed25519','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o',r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts','-o','HostKeyAlgorithms=ssh-ed25519','-o','ConnectTimeout=15','thsxw@10.4.42.243']
BODY=r'''
import base64,hashlib,json,subprocess,time
from pathlib import Path
root=Path(__ROOT__)
gpu=subprocess.run(['nvidia-smi'],stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=30)
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def identity(pid):
 try:
  a=Path('/proc',str(pid),'stat').read_text().rsplit(')',1)[1].split()
  return {'pid':pid,'start_ticks':int(a[19]),'ppid':int(a[1]),'pgid':int(a[2]),'sid':int(a[3]),'tty_nr':int(a[4]),'state':a[0]}
 except FileNotFoundError:return None
files={};skipped=[];identities={}
paths=list(root.glob('*.json'))+list(root.glob('*.stdout'))+list(root.glob('*.stderr'))
if (root/'reports').exists():paths+=list((root/'reports').rglob('*'))
if (root/'autobot_sample').exists():paths+=list((root/'autobot_sample').rglob('*.json'))
for p in sorted(set(paths)):
 if not p.is_file() or p.is_symlink():continue
 if p.stat().st_size>16777216:
  skipped.append({'path':str(p),'size':p.stat().st_size});continue
 b=p.read_bytes();rel=p.relative_to(root).as_posix()
 files[rel]={'base64':base64.b64encode(b).decode(),'sha256':hashlib.sha256(b).hexdigest(),'size':len(b),'mtime_ns':p.stat().st_mtime_ns}
 if p.name.endswith('.launch.json') or p.name in ('LAUNCH.json','CONTROLLER_LAUNCH.json'):
  try:
   d=json.loads(b);i=d.get('identity',d)
   if i and 'pid' in i:identities[rel]={'recorded':i,'current':identity(i['pid'])}
  except (ValueError,KeyError):pass
index=[]
if (root/'reports/CONTROLLER_EXIT.json').exists() or (root/'CONTROLLER_EXIT.json').exists():
 if (root/'artifact/index').exists():
  for p in sorted((root/'artifact/index').iterdir()):
   if p.is_file() and not p.is_symlink():
    s=p.stat();index.append({'path':str(p),'logical_bytes':s.st_size,'allocated_bytes':s.st_blocks*512,'sha256':sha(p),'mtime_ns':s.st_mtime_ns})
print(json.dumps({'server_ns':time.time_ns(),'root':str(root),'nvidia':{'exit_code':gpu.returncode,'stdout':gpu.stdout,'stderr':gpu.stderr},'files':files,'skipped_large_files':skipped,'processes':identities,'index_files':index}))
'''
def main():
 tag=sys.argv[1]
 assert tag.isalnum() or tag.replace('_','').isalnum()
 out=H/tag
 if out.exists():raise RuntimeError('readback output exists')
 out.mkdir()
 start=time.time_ns()
 p=subprocess.run(SSH+['/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python -B -'],input=BODY.replace('__ROOT__',repr(ROOT)).encode(),stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=180)
 (out/'ssh.stdout').write_bytes(p.stdout);(out/'ssh.stderr').write_bytes(p.stderr)
 receipt={'start_local_ns':start,'finish_local_ns':time.time_ns(),'ssh_exit_code':p.returncode,'remote_read_only':True}
 (out/'PROCESS.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
 if p.returncode:print(json.dumps(receipt));return p.returncode
 d=json.loads(p.stdout);manifest={}
 for rel,f in d['files'].items():
  path=out/'files'/rel
  assert path.resolve().is_relative_to((out/'files').resolve())
  path.parent.mkdir(parents=True,exist_ok=True)
  b=base64.b64decode(f['base64']);assert hashlib.sha256(b).hexdigest()==f['sha256']
  path.write_bytes(b);manifest[rel]={k:v for k,v in f.items() if k!='base64'}
 (out/'FILES.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
 d.pop('files');d['copied_files']=len(manifest);d['sha256_verified']=True
 (out/'READBACK.json').write_text(json.dumps(d,indent=2),encoding='utf-8')
 summary={'process':receipt,'server_ns':d['server_ns'],'files':len(manifest),'processes':d['processes'],'index_files':d['index_files']}
 for n in ('reports/FINAL.json','CONTROLLER_EXIT.json','reports/INDEX_COMPLETE.json'):
  if n in manifest:
   data=json.loads((out/'files'/n).read_bytes())
   summary[n]=data if n!='reports/INDEX_COMPLETE.json' else {'status':data['result'].get('status'),'committed_bytes':data['result'].get('committed_bytes')}
 print(json.dumps(summary,ensure_ascii=False))
 return 0
if __name__=='__main__':raise SystemExit(main())
