"""Read committed artifacts and archive results; never changes models or decisions."""
from pathlib import Path
import hashlib
import json
import zipfile
import numpy as np

root = Path('/root/autodl-tmp/cross_backbone_selector_workspace_v2')
code = Path('/root/autodl-tmp/cross_backbone_validation_v2')
panel = json.loads((root/'panel.json').read_text())
output = {}
for model in ('SF','WF'):
    records = []
    for sid in panel['scene_order']:
        r = json.loads((root/'gains'/model/(sid+'.json')).read_text())
        with np.load(root/'gains'/model/(sid+'.npz'),allow_pickle=False) as data:
            assert np.isfinite(data['D']).all()
            assert data['D'].shape == (18 if model=='SF' else 19,panel['native_N'][model][sid]-(18 if model=='SF' else 19))
            records.append(dict(scene_id=sid,swaps=int(data['D'].size),origin=r.get('origin','new_exhaustive_native_forward'),recomputed=r['recomputed_exhaustively'],batch_size=r.get('actual_batch_size',1),parity_error=r.get('batch_singleton_max_error',r.get('native_replay_max_error',0))))
    weight_files = sorted((root/'training'/model).rglob('ranker.pt'))
    assert len(weight_files)==15
    decisions=0
    for d in sorted((root/'training'/model).rglob('decisions.json')):
        r=json.loads(d.read_text()); assert r['heldout_gain_read_for_selection'] is False
        assert len(r['rows'])==20
        decisions += len(r['rows'])
    output[model]=dict(scenes=100,swaps=sum(r['swaps'] for r in records),ranker_checkpoints=len(weight_files),OOF_decisions=decisions,max_gain_parity_error_m=max(r['parity_error'] for r in records),all_gains_recomputed=all(r['recomputed'] for r in records),rows=records)
audit=root/'audit/artifact_inventory.json'
audit.write_text(json.dumps(output,indent=2))

files=[]
for folder in ('gains','training','tables','audit'):
    files += [p for p in (root/folder).rglob('*') if p.is_file() and '.checkpoint.' not in p.name and not p.name.endswith('.partial')]
files += [root/'panel.json',root/'stage_progress.json']
manifest={str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
config=code/'config.server.json';manifest['config.server.json']=hashlib.sha256(config.read_bytes()).hexdigest()
archive=Path('/root/autodl-tmp/cross_backbone_selector_results_v2.zip')
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED) as z:
    for p in sorted(files): z.write(p,str(p.relative_to(root)))
    z.write(config,'config.server.json')
    z.writestr('SHA256_MANIFEST.json',json.dumps(manifest,indent=2))
    z.writestr('ARCHIVE_README.txt','Completed native-pool Val100 experiment: 100 scenes, five outer folds, three seeds per backbone. Includes 200 complete gain grids, 30 selector checkpoints, OOF scores/decisions, tables and audit. Excludes native datasets/checkpoints and cached cross-fit feature donors; original server paths and hashes remain recorded. Absolute provenance paths are intentional. No scene is excluded from the main results. See companion code package for the executable workflow.')
print(json.dumps({m:{k:v for k,v in r.items() if k!='rows'} for m,r in output.items()},indent=2))
print('archive_bytes',archive.stat().st_size,flush=True)
