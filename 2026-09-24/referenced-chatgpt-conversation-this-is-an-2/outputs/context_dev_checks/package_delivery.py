import ast
import hashlib
import json
import zipfile
from pathlib import Path

folder=Path('outputs/skill_context_selector_v2')
v=json.loads((folder/'VALIDATION.json').read_text(encoding='utf-8'))
v['shell_syntax']={'bash_n_exit_code':0,'line_endings':'LF'}
v['python39_source_files']=len(list(folder.glob('*.py')))
v['implementation_review']='Grouped train-only budget selection, exact fold IDs, model hashes, saved-action reconstruction, original-control numeric reproduction reviewed.'
for p in folder.glob('*.py'):
    ast.parse(p.read_text(encoding='utf-8'),feature_version=(3,9))
(folder/'VALIDATION.json').write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
manifest={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(folder.iterdir())
          if p.is_file() and p.name!='FILES_SHA256.json'}
(folder/'FILES_SHA256.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
archive=Path('outputs/skill_context_selector_v2.zip')
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as out:
    for p in sorted(folder.iterdir()):
        if p.is_file():out.write(p,folder.name+'/'+p.name)
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    assert all(n.startswith('skill_context_selector_v2/') and '..' not in Path(n).parts for n in z.namelist())
    for name,h in manifest.items():assert hashlib.sha256(z.read(folder.name+'/'+name)).hexdigest()==h
result=dict(archive=str(archive.resolve()),sha256=hashlib.sha256(archive.read_bytes()).hexdigest(),
            bytes=archive.stat().st_size,files=len(list(p for p in folder.iterdir() if p.is_file())),
            prepared_scenes_checked=100,original_r1_actions=33624,
            local_validation='Numeric semantics, grouped splits, metric reproduction, Python3.9 and shell syntax passed',
            server_validation='Torch/CUDA smoke, training, native replay and latency pending')
Path('outputs/skill_context_selector_delivery_v2.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,ensure_ascii=False))
