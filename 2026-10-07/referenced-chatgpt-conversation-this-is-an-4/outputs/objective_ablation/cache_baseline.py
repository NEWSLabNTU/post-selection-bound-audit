"""Memoize unchanged formal baselines; no new objective outputs are borrowed."""
import os
os.environ['CUDA_VISIBLE_DEVICES']=''
from pathlib import Path
import shutil
import sys
import numpy as np
import torch
sys.path.insert(0,'/root/autodl-tmp/cross_backbone_validation_v2')
from cross_backbone.common import config,read,write,sha,digest,commit,verify_commit,load_npz
from cross_backbone.panel import panel
from cross_backbone.frontend import feature
from cross_backbone.gains import verified_gain
from cross_backbone.train import ranker
from losses import tail_recall

plan=read('plan.json');root=Path(plan['run_root']);c=config(plan['formal_config']);p=panel(c)
torch.set_num_threads(4);torch.use_deterministic_algorithms(True)
audit=[]
for name in ('SF','WF'):
    lock=read(root/('lock_'+name+'.json'))
    for fold in range(5):
        for seed in plan['seeds']:
            out=root/'training/baseline'/name/str(seed)/str(fold)
            cc=digest([lock['contract'],'baseline',name,seed,fold])
            if (out/'complete.json').exists():
                verify_commit(out/'complete.json',cc);continue
            original=Path(c['run_root'])/'training'/name/str(seed)/str(fold)
            old=read(original/'complete.json');verify_commit(original/'complete.json',old['contract'])
            assert old['runtime']['device']=='cpu' and old['runtime']['threads']==4
            assert old['runtime']['torch']==torch.__version__ and old['runtime']['numpy']==np.__version__
            out.mkdir(parents=True,exist_ok=True)
            torch.manual_seed(seed+fold);m=ranker()
            initial=digest({k:v.numpy().tolist() for k,v in m.state_dict().items()})
            original_state=torch.load(original/'ranker.pt',map_location='cpu',weights_only=True)
            assert original_state['training']==c['training'] and original_state['K']==c['K'][name]
            assert original_state['architecture']=='LayerNorm184/64/32/1_SiLU'
            m.load_state_dict(original_state['state_dict']);m.eval();files=[];fh={};gh={};tr={str(t):dict(count=0,suppressed=0) for t in (.1,.5)};train_choices=[]
            state=out/'ranker.pt';torch.save(dict(state_dict=m.state_dict(),contract=cc,loss='baseline',K=c['K'][name],plan=plan),state);files.append(state)
            for part,key in [('train','outer_train'),('test','outer_test')]:
                for sid in p['splits'][str(fold)][key]:
                    x=feature(c,name,fold,part,sid)
                    with torch.inference_mode():s=m(torch.from_numpy(x)).numpy()
                    src=original/'scores'/(sid+'.npz') if part=='test' else Path('/root/autodl-tmp/wf_selector_diagnostics_v1/scores')/name/str(seed)/str(fold)/'train'/(sid+'.npz')
                    previous=load_npz(src)['scores'];assert np.array_equal(s,previous),'Original baseline scores changed'
                    target=out/'scores'/part/(sid+'.npz');target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,target);files.append(target)
                    fh[part+'/'+sid]=sha(Path(c['run_root'])/'features'/name/str(fold)/part/(sid+'.npz'))
                    if part=='train':
                        g=verified_gain(c,name,sid)['D'].ravel();gh[sid]=sha(Path(c['run_root'])/'gains'/name/(sid+'.npz'))
                        assert gh[sid]==old['train_gain_files'][sid]
                        ix=int(s.argmax()) if len(s) and s.max()>0 else None
                        train_choices.append(dict(scene_id=sid,action_index=ix,max_score=float(s.max()) if len(s) else None,selected_U=0. if ix is None else float(g[ix])))
                        for t in (.1,.5):
                            r=tail_recall(s,g,t);tr[str(t)]['count']+=r['count'];tr[str(t)]['suppressed']+=r['suppressed']
            for r in tr.values():r['recall']=r['suppressed']/r['count'] if r['count'] else None
            choice=read(original/'decisions.json');assert choice['heldout_gain_read_for_selection'] is False
            path=out/'decisions.json';write(path,dict(contract=cc,rows=choice['rows'],heldout_gain_read_for_selection=False,origin='verified_original_baseline_reference'));files.append(path)
            curve=out/'training_curve.json';write(curve,[dict(update=100,loss=None,tail=tr,mean_selected_U=sum(r['selected_U'] for r in train_choices)/80,rows=train_choices,origin='post_training_original_checkpoint',earlier_training_curve_unavailable=True)]);files.append(curve)
            commit(out/'complete.json',cc,files,loss='baseline',model=name,seed=seed,fold=fold,
                   baseline_reproduction_exact=True,train_gain_files=gh,feature_files=fh,initialization=initial,updates=100,CPU=True,
                   training_seconds=0.,training_updates_reexecuted=0,origin='verified_original_baseline_reference',
                   source_ranker_sha256=sha(original/'ranker.pt'),source_complete_sha256=sha(original/'complete.json'))
            audit.append(dict(model=name,seed=seed,fold=fold,train_and_OOF_scores_exact=True,source_ranker_sha256=sha(original/'ranker.pt')))
            print('BASELINE_REFERENCE',name,seed,fold,'VERIFIED',flush=True)
write(root/'baseline_reference_audit.json',dict(rows=audit,borrowed_new_objective_outputs=False,
    reason='Identical original100-update baselines under frozen training/data protocol; current fold0 replicas and source-gradient tests matched exactly'))
print('BASELINE_REFERENCE_CACHE_COMPLETE',flush=True)
