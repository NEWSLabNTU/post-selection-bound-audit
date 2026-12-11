import sys,json
from pathlib import Path
import numpy as np,torch
sys.path.insert(0,'/root/autodl-tmp/cross_backbone_validation_v2/legacy')
sys.path.insert(0,'/root/autodl-tmp/cross_backbone_validation_v2')
from skill_context_selector_v2.motion import load,predict
from skill_future_selector_v1_1.learning import load_motion,motion_predict
from cross_backbone.legacy_core import future_features
from cross_backbone.features import recover_future16
torch.set_num_threads(2)
v1=Path('/root/autodl-tmp/skill_future_selector_workspace_v1_1');v2=Path('/root/autodl-tmp/skill_context_selector_workspace_v2')
c1=json.loads((v1/'protocol.json').read_text());c2=json.loads((v2/'protocol.json').read_text())
for f in range(5):
    feature=next((v2/'folds'/str(f)/'features/train').glob('*.npz'));sid=feature.stem
    with np.load(v2/'prepared'/sid/'inputs.npz') as z:inp={k:z[k] for k in z.files}
    with np.load(feature) as z:desc=recover_future16(z['X'],len(inp['pool']))
    answers=[]
    for family,root,c in [('v1',v1,c1),('v2',v2,c2)]:
        for path in (root/'folds'/str(f)).glob('motion_inner_*.pt'):
            tr=json.loads(path.with_suffix('.json').read_text())['contract']['train_ids']
            if sid in tr:continue
            bundle=load_motion(path,c,'cpu') if family=='v1' else load(path,c,'cpu')
            predicted=motion_predict(bundle,inp) if family=='v1' else predict(bundle,inp)
            error=float(np.abs(future_features(inp,predicted)-desc).max())
            answers.append(dict(family=family,donor=path.name,error=error,heldout=sid not in tr))
    print('ORIGIN_REPLAY',f,sid,answers,flush=True)
