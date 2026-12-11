"""Run native CLI as __main__, then create a real spawn child under that main-module identity."""
from pathlib import Path
import json
import os
import subprocess
import sys
root=Path(__file__).resolve().parent
from p14_common import approval, install_io_guard
install_io_guard(root)
approval()
if root.name!='F4main' or root.parent.name!='cases':
    raise ValueError('incorrect synthetic main case')
bundle=root.parent.parent
if bundle!=Path(os.environ['CL286_P14_BUNDLE']).resolve():
    raise ValueError('case and current bundle roots differ')
src=root/'amendment04'
for name in ('manifest.json','config.json'):
    if not (src/name).resolve().is_relative_to(root):
        raise ValueError('authentication metadata escaped case')
manifest=json.loads((src/'manifest.json').read_bytes())
cfg=json.loads((src/'config.json').read_bytes())
def inside(path,area):
    if not path.resolve().is_relative_to(area):
        raise ValueError('authentication dependency outside synthetic root: '+str(path))
for rel in list(manifest)+list(cfg['documents']):
    if Path(rel).is_absolute() or '..' in Path(rel).parts:
        raise ValueError('invalid case member')
    inside(src/rel,src)
for path in cfg['dependencies']:
    inside(Path(path),bundle)
for name in ('PREPARED.json','CODE_FREEZE_CL286_AMENDMENT_04.md','fixture_bindings.json','amendment04_deploy.tar'):
    inside(root/name,root)
code="import sys; sys.path.insert(0,"+repr(str(root))+"); import f4_main_auth; f4_main_auth.parent("+repr(str(root))+")\n"
env=dict(os.environ,HOME=str(root))
p=subprocess.run([sys.executable,'-B','-i',str(root/'amendment04/cl286_truth.py'),'--help'],input=code.encode(),capture_output=True,env=env,timeout=100)
sys.stderr.buffer.write(p.stderr);sys.stdout.buffer.write(p.stdout);sys.stdout.flush()
assert p.returncode==0
answers=[l for l in p.stdout.splitlines() if l.startswith(b'MAIN_MODULE_PASS ')]
assert len(answers)==1,'main/child positive witness absent'
from check_main import verify, negative
record=json.loads(answers[0].split(b' ',1)[1])
verify(root,record)
negative(root,record)
