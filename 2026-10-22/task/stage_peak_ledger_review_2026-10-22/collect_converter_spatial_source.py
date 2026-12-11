"""Collect exact converter/spatial helper source without accessing data."""
import base64,json,pathlib,shlex,subprocess,sys,zlib
remote=r'''
import ast,hashlib,json,pathlib
p=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/src/ScenarioNet/scenarionet/converter/nuplan/utils.py')
text=p.read_text();lines=text.splitlines();tree=ast.parse(text)
defs={n.name:n for n in tree.body if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef))}
root=defs['convert_nuplan_scenario'];names=set()
for n in ast.walk(root):
 if isinstance(n,ast.Call):
  if isinstance(n.func,ast.Name):names.add(n.func.id)
  elif isinstance(n.func,ast.Attribute):names.add(n.func.attr)
selected=['convert_nuplan_scenario']+sorted(x for x in names if x in defs)
def src(n):
 q=defs[n];return '\n'.join(lines[q.lineno-1:q.end_lineno])
imports=['\n'.join(lines[n.lineno-1:n.end_lineno]) for n in tree.body if isinstance(n,(ast.Import,ast.ImportFrom))]
print(json.dumps({'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'selected_functions':selected,'direct_call_names':sorted(names),'imports':imports,'sources':{n:src(n) for n in selected}},sort_keys=True))
'''
enc=base64.urlsafe_b64encode(zlib.compress(remote.encode(),9)).decode();boot=f"import base64,zlib;exec(zlib.decompress(base64.urlsafe_b64decode('{enc}')).decode())"
cmd=' '.join(shlex.quote(x) for x in ['nice','-n','19','ionice','-c3','python3','-B','-c',boot])
cp=subprocess.run(['ssh.exe','-o','BatchMode=yes','-o','ConnectTimeout=15','-i',r'C:\Users\12254\.ssh\id_ed25519','thsxw@10.4.42.243',cmd],text=True,capture_output=True,timeout=60)
if cp.returncode:sys.stderr.write(cp.stderr);raise SystemExit(cp.returncode)
path=pathlib.Path(__file__).with_name('CONVERTER_SPATIAL_SOURCE_2026-10-23.json');path.write_text(json.dumps(json.loads(cp.stdout),indent=2,sort_keys=True)+'\n',encoding='utf-8');print(path)
