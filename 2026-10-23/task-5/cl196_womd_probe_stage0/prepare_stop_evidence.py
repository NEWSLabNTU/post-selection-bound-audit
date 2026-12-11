"""Prepare a read-only inventory/hash check and fetch only small environment logs."""
import json
from pathlib import Path

here = Path(__file__).resolve().parent
checks = json.loads((here / 'local_hash_verification.json').read_text())[4:]
manifest = []
for item in checks:
    name = Path(item['file']).name
    suffix = 'validation/' if name != 'causal_labels.tfrecord' else ''
    manifest.append(dict(path='/mnt/evo/thsxw/womd_probe/raw/' + suffix + name,
                         expected=item['actual'], expected_bytes=item['bytes']))
body = '''import base64,hashlib,json,pathlib
manifest = MANIFEST_PLACEHOLDER
results=[]
for item in manifest:
    p=pathlib.Path(item['path'])
    row=dict(item,exists=p.exists())
    if p.exists():
        h=hashlib.sha256()
        with p.open('rb') as f:
            for b in iter(lambda:f.read(8388608),b''): h.update(b)
        row.update(bytes=p.stat().st_size,actual=h.hexdigest())
        row['match']=row['bytes']==row['expected_bytes'] and row['actual']==row['expected']
    results.append(row)
print('REMOTE_RAW_JSON '+json.dumps(results))
code=pathlib.Path('/home/thsxw/cl131/cl196_womd_stage0')
for name in ['conda_create.log','pip_tensorflow.log','pip_freeze.txt','pip_freeze_after_conda.txt']:
    data=(code/name).read_bytes()
    print('SMALL_FILE_JSON '+json.dumps(dict(name=name,sha256=hashlib.sha256(data).hexdigest(),base64=base64.b64encode(data).decode())))
'''.replace('MANIFEST_PLACEHOLDER', repr(manifest))
shell = "nvidia-smi\nset -eu\nexport CUDA_VISIBLE_DEVICES=''\nnice -n 19 python3 -B - <<'CL196PY'\n" + body + "CL196PY\ndf -B1 /mnt/evo\n"
(here / 'collect_stop_evidence_241.sh').write_bytes(shell.encode('utf-8'))
