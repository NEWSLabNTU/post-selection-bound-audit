"""Bounded read-only compatibility probe for the completed Gate S pilot."""
import base64
import json
import shlex
import subprocess

remote = r'''
import inspect,json,os,pathlib,pickle
project=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1')
repo=project/'repos/UniTraj'
runtime=project/'runtime/gate_s_pilot'
python=project/'env/miniforge3/envs/unitraj_cu128/bin/python'
import scenarionet.common_utils as cu

candidate=project/'data/cache/gate_s_pilot_v0_1/published/2021.09.30.19.04.00_veh-28'
if not candidate.is_dir(): candidate=None

out={
 'scenarionet_module':str(pathlib.Path(cu.__file__).resolve()),
 'read_dataset_summary_source':inspect.getsource(cu.read_dataset_summary),
 'read_scenario_source':inspect.getsource(cu.read_scenario),
 'candidate':None if candidate is None else str(candidate),
}
if candidate:
    summary_path, names, mapping=cu.read_dataset_summary(str(candidate))
    name=names[0]
    scenario=cu.read_scenario(str(candidate),mapping,name)
    md=scenario.get('metadata',{})
    info=mapping.get(name,{}) if isinstance(mapping,dict) else {}
    out['sample']={
      'summary_path':summary_path,'scenario_name':name,
      'mapping_entry':info,
      'metadata_keys':sorted(str(k) for k in md.keys()),
      'metadata_dataset':md.get('dataset','__MISSING__'),
      'metadata_metadrive_processed':md.get('metadrive_processed','__MISSING__'),
      'ts_len':len(md.get('ts',[])),
      'ts_first':list(md.get('ts',[])[:3]),
    }
print(json.dumps(out,default=str))
'''

encoded = base64.urlsafe_b64encode(remote.encode()).decode()
bootstrap = f"import base64;exec(base64.urlsafe_b64decode('{encoded}').decode())"
remote_cmd = " ".join(shlex.quote(x) for x in [
    "/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python",
    "-B", "-c", bootstrap,
])
cp = subprocess.run([
    "ssh.exe", "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=yes",
    "-o", "ConnectTimeout=15", "-i", r"C:\Users\12254\.ssh\id_ed25519",
    "thsxw@10.4.42.243", remote_cmd,
], capture_output=True, text=True, timeout=60)
print(cp.stdout)
print(cp.stderr, end="", file=__import__('sys').stderr)
raise SystemExit(cp.returncode)
