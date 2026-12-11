import json
from pathlib import Path

here=Path(__file__).resolve().parent
rows=json.loads((here/'remote_raw_hash_verification.json').read_text())
manifest=[{k:row[k] for k in ('path','expected','expected_bytes')} for row in rows]
program='''import hashlib,json,pathlib
manifest=MANIFEST
results=[]
for row in manifest:
    p=pathlib.Path(row['path'])
    h=hashlib.sha256()
    with p.open('rb') as f:
        for block in iter(lambda:f.read(8388608),b''): h.update(block)
    actual=h.hexdigest()
    result=dict(row,actual=actual,bytes=p.stat().st_size)
    result['match']=actual==row['expected'] and result['bytes']==row['expected_bytes']
    results.append(result)
    assert result['match'],str(p)
target=pathlib.Path('/mnt/evo/thsxw/womd_probe/raw_hash_verification_supp01.json')
with target.open('x') as f: json.dump(results,f,indent=2)
print('FULL_RAW_VERIFY_JSON '+json.dumps(results))
print('FULL_RAW_VERIFY_PASS',len(results),sum(r['bytes'] for r in results))
'''.replace('MANIFEST',repr(manifest))
shell="nvidia-smi\nset -eu\nexport CUDA_VISIBLE_DEVICES=''\nnice -n 19 python3 -B - <<'CL196PY'\n"+program+"CL196PY\ndf -B1 /mnt/evo\n"
(here/'verify_all_raw_supp01_241.sh').write_bytes(shell.encode())
