"""Byte-preserving frozen feature snapshot for a bounded same-version CPU check."""
from pathlib import Path
import json
import hashlib
import zipfile

formal=Path('/root/autodl-tmp/cross_backbone_selector_workspace_v2')
panel=json.loads((formal/'panel.json').read_text())
files=[];checks={}
for name in ('SF','WF'):
    for fold in range(5):
        for part,key in [('train','outer_train'),('test','outer_test')]:
            for sid in panel['splits'][str(fold)][key]:
                p=formal/'features'/name/str(fold)/part/(sid+'.npz')
                meta=json.loads(p.with_suffix('.json').read_text());h=hashlib.sha256(p.read_bytes()).hexdigest()
                assert meta['files'][str(p)]==h
                relative=str(p.relative_to(formal));files.append((p,relative));checks[relative]=h
archive=Path('/root/autodl-tmp/objective_cpu_features_snapshot.zip')
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_STORED) as z:
    for p,relative in files:z.write(p,relative)
    z.writestr('panel.json',json.dumps(panel))
    z.writestr('SHA256_MANIFEST.json',json.dumps(checks,indent=2))
    z.writestr('PROVENANCE.json',json.dumps(dict(formal_contract=panel['contract'],unchanged_features=True,
        future_frontend='original frozen crossfit184D',normalization='LayerNorm184_only',features=len(files))))
print('VERIFIED_FROZEN_FEATURES',len(files),'ARCHIVE_BYTES',archive.stat().st_size,flush=True)
