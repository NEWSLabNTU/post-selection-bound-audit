from pathlib import Path
import zipfile,json,hashlib,io
import numpy as np
ROOT=Path(__file__).absolute().parent;inp=ROOT/'inputs';inp.mkdir(exist_ok=True)
sha=lambda data:hashlib.sha256(data).hexdigest()
with zipfile.ZipFile(ROOT/'compact_inputs.zip') as z:
    manifest=json.loads(z.read('COMPACT_MANIFEST.json'))
    for name,h in manifest.items():assert sha(z.read(name))==h
    rows=json.loads(z.read('feature_mapping.json'));proof=json.loads(z.read('feature_provenance.json'));index={r['file']:r for r in proof['proof']};full={}
    for name,h in manifest.items():
        if name.startswith(('shared/','descriptors/')) or name in ('feature_mapping.json','feature_provenance.json'):continue
        q=inp/name;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(z.read(name));full[name]=h
    for r in rows:
        with np.load(io.BytesIO(z.read(r['head']))) as d:head=d['X']
        with np.load(io.BytesIO(z.read(r['descriptors']))) as d:f=d['f']
        o,i=np.meshgrid(np.arange(r['K']),np.arange(r['K'],r['N']),indexing='ij');o=o.ravel();i=i.ravel()
        x=np.column_stack([head,f[o],f[i],f[i]-f[o],np.abs(f[i]-f[o])])
        assert sha(x.tobytes())==r['array_sha256'] and list(x.shape)==r['shape']
        q=inp/r['file'];q.parent.mkdir(parents=True,exist_ok=True);np.savez_compressed(q,X=x);full[r['file']]=sha(q.read_bytes())
        if r['file'] in index:
            index[r['file']]['original_npz_sha256']=r['original_npz_sha256'];index[r['file']]['sha256']=full[r['file']]
            index[r['file']]['array_sha256']=r['array_sha256']
    q=inp/'feature_provenance.json';q.write_text(json.dumps(proof,indent=2));full[q.name]=sha(q.read_bytes())
    (inp/'SHA256_MANIFEST.json').write_text(json.dumps(full,indent=2))
    (inp/'HYDRATION_AUDIT.json').write_text(json.dumps(dict(passed=True,bitwise_X_matrices=len(rows),compact_payload_sha256=sha((ROOT/'compact_inputs.zip').read_bytes()),original_features_unchanged=True),indent=2))
print('FROZEN_X_BITWISE_RESTORED',len(rows),flush=True)
