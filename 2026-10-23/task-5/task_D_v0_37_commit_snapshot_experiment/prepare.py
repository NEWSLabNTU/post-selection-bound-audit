import ast,hashlib,json,tarfile
from pathlib import Path
root=Path(__file__).resolve().parent
names=['observer_tools.py','observer_adapter.py','run_test.py']
files={}
for name in names:
    p=root/name;ast.parse(p.read_text(encoding='utf-8'),filename=name)
    files[name]=hashlib.sha256(p.read_bytes()).hexdigest()
with (root/'FILES.json').open('x',encoding='utf-8') as f:json.dump(files,f,indent=2,sort_keys=True);f.write('\n')
with tarfile.open(root/'package.tar','x') as t:
    for name in names+['FILES.json']:t.add(root/name,arcname='package/'+name)
print(json.dumps({'files':files,'archive_sha256':hashlib.sha256((root/'package.tar').read_bytes()).hexdigest(),'syntax':'PASS'},indent=2))
