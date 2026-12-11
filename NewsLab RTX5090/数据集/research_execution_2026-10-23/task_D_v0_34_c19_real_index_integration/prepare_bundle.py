import ast,hashlib,json,tarfile
from pathlib import Path
ROOT=Path(__file__).resolve().parent
pkg=ROOT/'package'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
official=Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_C_v1_9')
manifest=json.loads((official/'VERSION_MANIFEST.json').read_text())
for row in manifest['files']:
    if row['path'].startswith('code/'):
        p=pkg/'C'/Path(row['path']).name
        assert sha(p)==row['sha256']
h=hashlib.sha256()
for p in sorted((pkg/'C').glob('*.py')):
    h.update(('code/'+p.name).encode()+b'\0'+p.read_bytes())
assert h.hexdigest()=='ebe386883d7b7c87cf9f2f15a1cc49c9f8b59582a128ceb2149661fcb1ebeb2f'
for p in pkg.rglob('*.py'):ast.parse(p.read_text(encoding='utf-8'),filename=str(p))
files={p.relative_to(pkg).as_posix():sha(p) for p in sorted(pkg.rglob('*')) if p.is_file()}
with (pkg/'FILES.json').open('x',encoding='utf-8') as f:json.dump(files,f,indent=2,sort_keys=True);f.write('\n')
with tarfile.open(ROOT/'package.tar','x') as tar:tar.add(pkg,arcname='package',recursive=True)
with (ROOT/'config/DEPLOYMENT.json').open('x',encoding='utf-8') as f:
    json.dump({'code_package_sha256':h.hexdigest(),'tar_sha256':sha(ROOT/'package.tar'),'files':files,
       'remote_root':'/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d34_idx_a1',
       'production_operations':False,'C_files_unmodified':True},f,indent=2,sort_keys=True)
print(json.dumps({'files':len(files),'tar_sha256':sha(ROOT/'package.tar'),'syntax':'PASS','C_code_hash':'PASS'}))
