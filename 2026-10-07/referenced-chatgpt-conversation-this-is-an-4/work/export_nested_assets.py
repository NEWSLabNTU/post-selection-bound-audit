from pathlib import Path
import json,zipfile,hashlib
r=Path('/root/autodl-tmp/skill_context_selector_workspace_v2');formal=Path('/root/autodl-tmp/cross_backbone_selector_workspace_v2')
p=json.loads((r/'protocol.json').read_text());files=[(r/'protocol.json','motion_protocol.json')]
for sid in [e['scene_id'] for e in p['entries']]:
    for name in ('inputs.npz','targets.npz'):files.append((r/'prepared'/sid/name,'prepared/'+sid+'/'+name))
    for suffix in ('.npz','.json'):files.append((formal/'native_inputs/WF'/(sid+suffix),'native_inputs/WF/'+sid+suffix))
for key,name in [('vae_weights','vae_weights.pt'),('z_stats','z_stats.pt')]:files.append((Path(p['model'][key]),name))
for f in range(5):
    for name in ['splits.json']+['motion_inner_'+str(k)+'.json' for k in range(4)]:
        q=r/'folds'/str(f)/name
        if q.exists():files.append((q,'donors/'+str(f)+'/'+name))
print('DONOR_METADATA',[(f,len(list((r/'folds'/str(f)).glob('motion_inner_*.json'))),len(list((r/'folds'/str(f)).glob('motion_inner_*.pt')))) for f in range(5)])
archive=Path('/root/autodl-tmp/nested_selector_frozen_assets.zip');checks={}
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
    for path,name in files:
        data=path.read_bytes();checks[name]=hashlib.sha256(data).hexdigest();z.writestr(name,data)
    z.writestr('SHA256_MANIFEST.json',json.dumps(checks,indent=2))
print('ASSETS_ARCHIVE_BYTES',archive.stat().st_size,'FILES',len(checks))
