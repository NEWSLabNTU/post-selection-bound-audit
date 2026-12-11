from pathlib import Path
import zipfile,json,hashlib
r=Path('/root/autodl-tmp/skill_context_selector_workspace_v2');out=Path('/root/autodl-tmp/nested_parent_donors.zip');checks={}
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
    for f in range(3):
        for p in (r/'folds'/str(f)).glob('motion_*.pt'):
            for q in (p,p.with_suffix('.json')):
                name='parent_weights/'+str(f)+'/'+q.name;data=q.read_bytes();checks[name]=hashlib.sha256(data).hexdigest();z.writestr(name,data)
    z.writestr('SHA256_MANIFEST.json',json.dumps(checks,indent=2))
print('FROZEN_PARENT_DONORS_BYTES',out.stat().st_size)
