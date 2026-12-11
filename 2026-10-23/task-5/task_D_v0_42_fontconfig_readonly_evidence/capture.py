"""Read only exact traceback dependency files and current executable resolution.

Never imports matplotlib or executes fc-list. No server files are written.
"""
import base64,datetime,hashlib,json,subprocess
from pathlib import Path
R=Path(__file__).resolve().parent
SSH=['ssh','-i',r'C:\Users\12254\.ssh\id_ed25519','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o',r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts','-o','HostKeyAlgorithms=ssh-ed25519','-o','ConnectTimeout=15','thsxw@10.4.42.243']
code=r'''
import base64,hashlib,json,os,shutil,subprocess,sys
from pathlib import Path
gpu=subprocess.run(['nvidia-smi'],capture_output=True,text=True,check=True)
envroot=Path('/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan')
relative=['lib/python3.9/site-packages/matplotlib/font_manager.py','lib/python3.9/subprocess.py','lib/python3.9/os.py',
 'src/nuplan-devkit/nuplan/planning/scenario_builder/abstract_scenario.py',
 'src/nuplan-devkit/nuplan/planning/simulation/observation/observation_type.py',
 'src/nuplan-devkit/nuplan/database/utils/pointclouds/lidar.py']
out={'date':subprocess.check_output(['date','--iso-8601=ns'],text=True).strip(),'nvidia_smi':gpu.stdout,'files':[],'fc_list_executed':False,'matplotlib_imported':False,'server_files_written':False}
for rel in relative:
 p=envroot/rel;b=p.read_bytes();out['files'].append({'relative_path':rel,'server_path':str(p),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'base64':base64.b64encode(b).decode()})
exe=shutil.which('fc-list');out['resolution']={'current_readonly_session_only':True,'which':exe,'search_directories':os.get_exec_path(),'original_failed_worker_PATH_recorded':False,'executed':False}
if exe:
 p=Path(exe);st=p.stat();out['resolution'].update(realpath=str(p.resolve()),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),size=st.st_size,mode=oct(st.st_mode),uid=st.st_uid,gid=st.st_gid)
print(json.dumps(out))
'''
q=subprocess.run(SSH+['/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python -B -'],input=code.encode(),capture_output=True,timeout=90)
with (R/'SSH.stderr').open('xb') as f:f.write(q.stderr)
assert q.returncode==0,q.stderr.decode();doc=json.loads(q.stdout);folder=R/'source';folder.mkdir()
for item in doc['files']:
 b=base64.b64decode(item.pop('base64'));assert hashlib.sha256(b).hexdigest()==item['sha256']
 p=folder/Path(item['relative_path']).name
 with p.open('xb') as f:f.write(b)
 item['local_file']=p.relative_to(R).as_posix()
doc['local_capture_time']=datetime.datetime.now().astimezone().isoformat()
with (R/'SOURCE_MANIFEST.json').open('x',encoding='utf-8') as f:json.dump(doc,f,indent=2)
doc.pop('nvidia_smi');print(json.dumps(doc,indent=2))
