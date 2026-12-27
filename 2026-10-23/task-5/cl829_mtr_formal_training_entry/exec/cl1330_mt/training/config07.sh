set -eu
date -Is
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
/usr/bin/python3 -IBS - <<'PY'
from pathlib import Path
import os,json,hashlib,stat
entry=Path('/home/thsxw/mtr_formal_241/evo_nas_s07_a0008/entry_evo')
p=entry.parent/'MTR_WOMD_S20261007_NAS.json'
assert p.resolve(strict=True)==p and p.is_file()
a=p.lstat()
raw=p.read_bytes()
assert a==p.lstat() or (os.path.samestat(a,p.lstat()) and p.lstat().st_mtime_ns==a.st_mtime_ns)
h=hashlib.sha256(raw).hexdigest()
assert h=='d9edd545fd9221aefc9dddcf1c26357ffecdb98706e9e92a9f910c15d998a56a'
cfg=json.loads(raw)
m=cfg['mtr']; v={k:i['value'] for k,i in cfg['fields'].items()}
assert v['run_identity']=='cl829-mtr-womd-s20261007-a0008' and v['seed']==20261007
assert v['interpreter_path']=='/home/thsxw/cl870_mtr_5090_short/venv/bin/python'
assert m['order']['sha256']=='af0bbd69bb9519280d571288065073ba24edaeaa9e7279a113291bed973e994f'
files={}
for base,k in [(entry,'entry_code_sha256'),(Path(v['unitraj_root']),'bound_source_sha256')]:
 for n,f in v[k].items():files[str(base/n)]=f
for f in [m['anchors'],v['method_yaml'],v['upstream_config_yaml']]:
 assert files.get(f['path'],f['sha256'])==f['sha256']
 files[f['path']]=f['sha256']
pin=hashlib.sha256((json.dumps(files,sort_keys=True,separators=(',',':'))+'\n').encode()).hexdigest()
print('07 config',h,'bindings',len(files),pin,flush=True)
assert len(files)==117 and pin=='bc07af18999194f9357605f4bc925b7642d93201de9cfa178e9dd4c292aeef94'
assert v['required_process_env']['PYTHONHASHSEED']=='20261007'
print('07 SAME_BOUND_CODE')
PY
date -Is
