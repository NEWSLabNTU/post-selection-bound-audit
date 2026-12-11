"""Inspect bounded metadata fields needed to map pilot output back to source anchors."""
import base64, json, pathlib, shlex, subprocess, sys

remote=r'''
import json,pathlib
from scenarionet.common_utils import read_dataset_summary
root=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1/data/cache/gate_s_pilot_v0_1/published')
out=[]
for rec in sorted(p for p in root.iterdir() if p.is_dir()):
    summary,names,mapping=read_dataset_summary(str(rec))
    samples=[]
    for name in names[:2]:
        x=summary[name]
        samples.append({'name':name,'keys':sorted(map(str,x.keys())),'selected':{str(k):repr(v)[:500] for k,v in x.items() if any(q in str(k).lower() for q in ('token','time','id','log','scenario'))}})
    out.append({'recording_id':rec.name,'names_first':list(names[:3]),'mapping_type':type(mapping).__name__,'mapping_repr':repr(mapping)[:1000],'samples':samples})
print(json.dumps(out,sort_keys=True))
'''
enc=base64.urlsafe_b64encode(remote.encode()).decode()
boot=f"import base64;exec(base64.urlsafe_b64decode('{enc}').decode())"
cmd=' '.join(shlex.quote(x) for x in ['nice','-n','19','ionice','-c3','/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python','-B','-c',boot])
cp=subprocess.run(['ssh.exe','-o','BatchMode=yes','-o','ConnectTimeout=15','-i',r'C:\Users\12254\.ssh\id_ed25519','thsxw@10.4.42.243',cmd],text=True,capture_output=True,timeout=120)
if cp.returncode:
    sys.stderr.write(cp.stderr); raise SystemExit(cp.returncode)
path=pathlib.Path(__file__).with_name('PILOT_ANCHOR_FIELD_INSPECTION_2026-10-23.json')
path.write_text(json.dumps(json.loads(cp.stdout),indent=2,sort_keys=True)+'\n',encoding='utf-8')
print(path)
