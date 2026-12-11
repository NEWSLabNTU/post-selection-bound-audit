import sys,json
from pathlib import Path
import numpy as np,torch
sys.path.insert(0,'/root/autodl-tmp/cross_backbone_validation_v2/legacy');sys.path.insert(0,'/root/autodl-tmp/cross_backbone_validation_v2')
from skill_context_selector_v2.motion import load,predict
from cross_backbone.legacy_core import future_features
from cross_backbone.features import recover_future16
torch.set_num_threads(2);r=Path('/root/autodl-tmp/skill_context_selector_workspace_v2');c=json.loads((r/'protocol.json').read_text())
for f in (3,4):
    src=next((r/'folds'/str(f)/'features/train').glob('*.npz'));sid=src.stem
    with np.load(r/'prepared'/sid/'inputs.npz') as z:inp={k:z[k] for k in z.files}
    with np.load(src) as z:desc=recover_future16(z['X'],len(inp['pool']))
    result=[]
    for path in (r/'folds').glob('*/motion_*.pt'):
        m=load(path,c,'cpu');error=float(np.abs(future_features(inp,predict(m,inp))-desc).max())
        ids=json.loads(path.with_suffix('.json').read_text())['contract']['train_ids']
        result.append(dict(donor=str(path.relative_to(r)),error=error,scene_seen=sid in ids))
    print('ALL_DONORS',f,sid,sorted(result,key=lambda x:x['error'])[:3],flush=True)
