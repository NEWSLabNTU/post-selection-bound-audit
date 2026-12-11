"""Recover final evidence from the closed SSH receipt and verify native writer hashes."""
import base64,gzip,hashlib,json
from pathlib import Path
w=Path(__file__).parent
source=w/'records/finish_recovery_118_r4.txt';out=w/'final_evidence_r4'
manifest=[]
for line in source.read_text(encoding='utf-8').splitlines():
    if line.startswith('FILE '):
        r=json.loads(line[5:]);raw=gzip.decompress(base64.b64decode(r['gzip_b64']));observed=hashlib.sha256(raw).hexdigest()
        assert observed==r['sha256']
        p=out/r['name'];p.parent.mkdir(parents=True,exist_ok=True)
        with p.open('xb') as f:f.write(raw)
        manifest.append(dict(name=r['name'],sha256=observed,bytes=len(raw)))
    elif line.startswith(('SHARED_ARCHIVE_READBACK ','DELIVERED_CODE ')):print(line)
for model in ('ndpnet','densetnt','tie_ndpnet','tie_densetnt'):
    r=json.loads((out/model/'receipt.json').read_text())
    observed=hashlib.sha256((out/model/'predictions.sqlite').read_bytes()).hexdigest()
    assert observed==r['prediction_sha256']
    print('MODEL_READBACK',model,'expected='+r['prediction_sha256'],'observed='+observed)
summary=json.loads((out/'native/readback_118_r3_summary.json').read_text());print('FULL_READBACK',json.dumps(summary))
manifest.append(dict(name='summary',value=summary))
(out/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
