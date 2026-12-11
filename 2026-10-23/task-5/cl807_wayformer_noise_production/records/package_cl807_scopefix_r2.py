"""Package the scope-process runner and its unchanged computation dependencies."""
import ast
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import tarfile

TASK=Path(__file__).resolve().parents[1]
PACK=TASK/'records/package_r4_a01'
DEST=TASK/'records/package_scopefix_r2'
OLD_ENTRY='bundle/cl807_wayformer_noise_production/code/run_cl807.py'
NEW_ENTRY='bundle/cl807_wayformer_noise_production/code/run_cl807_r2.py'
digest=lambda data:sha256(data).hexdigest()
canon=lambda doc:json.dumps(doc,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
original=(PACK/'cl807.tar.gz').read_bytes()
if digest(original)!='f964659bc4cb2ce91fcec16e1060edd7de181557df0255a484b7aa5dde02d7a9':
    raise ValueError('original archive differs')
with tarfile.open(fileobj=BytesIO(original),mode='r:gz') as tar:
    parts={p.name:tar.extractfile(p).read() for p in tar.getmembers()}
if len(parts)!=32 or digest(parts['BUNDLE_SHA256.txt'])!='76833ba60dfcea089346f73f8bd60f182b504f085f0f330d5e54d072f3b33f88':
    raise ValueError('original bundle identity differs')
for row in parts['BUNDLE_SHA256.txt'].decode().splitlines():
    sha,name=row.split('  ',1)
    if digest(parts['bundle/'+name])!=sha:
        raise ValueError('original member differs: '+name)
new=(TASK/'code/run_cl807_r2.py').read_bytes()
if digest(new)!='41dddca1cc74eca8e116aa0bfa19a36c2c4fe6e54bcbb756746e37c019c5bc32':
    raise ValueError('repaired entry differs from tested bytes')
parts[NEW_ENTRY]=new
files={k.removeprefix('bundle/'):data for k,data in parts.items() if k.startswith('bundle/')}
manifest=b''.join((digest(data)+'  '+name+'\n').encode() for name,data in sorted(files.items()))
wave=json.loads(parts['WAVE.json'])
wave['code_manifest_sha256']=digest(manifest)
wave['entrypoint']='cl807_wayformer_noise_production/code/run_cl807_r2.py'
parts['BUNDLE_SHA256.txt']=manifest
parts['WAVE.json']=canon(wave)+b'\n'
DEST.mkdir()
for name in ('BUNDLE_SHA256.txt','WAVE.json','B10_ORDERS.json'):
    with (DEST/name).open('xb') as out:
        out.write(parts[name])
stream=BytesIO()
with tarfile.open(fileobj=stream,mode='w:gz') as tar:
    for name,data in sorted(parts.items()):
        member=tarfile.TarInfo(name)
        member.size=len(data)
        tar.addfile(member,BytesIO(data))
archive=stream.getvalue()
with (DEST/'scopefix.tar.gz').open('xb') as out:
    out.write(archive)
pins={name:dict(sha256=digest(data),bytes=len(data)) for name,data in parts.items()}
with (DEST/'EXPECTED_MEMBERS.json').open('xb') as out:
    out.write(canon(pins)+b'\n')
print('CL807_SCOPE_PACKAGE',json.dumps(dict(archive_sha256=digest(archive),archive_bytes=len(archive),
      manifest_sha256=digest(manifest),wave_sha256=digest(parts['WAVE.json']),
      members=len(parts),code_members=len(files),entry_sha256=digest(new)),sort_keys=True))
