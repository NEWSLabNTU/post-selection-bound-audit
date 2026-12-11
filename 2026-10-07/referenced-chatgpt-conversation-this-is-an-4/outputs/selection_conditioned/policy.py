"""Isolated B ranking side channels. Fixed-step B20 only where deeper data scarce."""
from core import *
import argparse,itertools
sys.path.insert(0,str(PREV/'vendor'))
from skill_context_selector_v2.motion import fit,predict
from cross_backbone.features import build184
from cross_backbone.legacy_core import future_features
import motion_features as mf
def halves(f,g):return [sorted(groups(f)[g])[:10],sorted(groups(f)[g])[10:]]
def donors(worker):
    setup('cpu');torch.set_num_threads(1);c=mf.config()
    for f in range(5):
        for g in range(4):
            for h in range(2):
                if (f*8+g*2+h)%3!=worker:continue
                hs=halves(f,g);ids=hs[h];pred=hs[1-h];out=RESULT/'motion10'/str(f)/str(g)/str(h)
                if (out/'complete.json').exists():verify(out/'complete.json');continue
                q=out/'model.pt';bundle=fit(mf.ASSET,c,ids,q,'cpu');files=[q,q.with_suffix('.json')]
                for sid in pred:
                    inp=npz(mf.ASSET/'prepared'/sid/'inputs.npz');dd=future_features(inp,predict(bundle,inp)).astype(np.float32)
                    q=out/'descriptors'/(sid+'.npz');save_npz(q,future16=dd);files.append(q)
                assert len(ids)==len(pred)==10 and not set(ids)&set(pred)
                commit(out/'complete.json',files,train_ids=ids,predict_ids=pred,fold=f,group=g,half=h)
                print('MOTION10',f,g,h,flush=True)
def feature_paths(f,g,model):
    tp=[];vp=[];proof=[]
    for h,ss in enumerate(halves(f,g)):
        donor=RESULT/'motion10'/str(f)/str(g)/str(1-h);meta=verify(donor/'complete.json')
        for sid in ss:
            dd=npz(donor/'descriptors'/(sid+'.npz'))['future16']
            inp,desc,budget=next((a,b,k) for m,a,b,k in mf.native(sid,dd) if m==model)
            x=build184(inp,desc,budget);q=RESULT/'policy_features'/model/str(f)/str(g)/'train'/(sid+'.npz')
            oldx=npz(INPUT/'outer_features'/model/str(f)/'train'/(sid+'.npz'))['X'];assert np.array_equal(x[:,:120],oldx[:,:120])
            if q.exists():assert np.array_equal(npz(q)['X'],x)
            else:save_npz(q,X=x)
            assert sid not in meta['train_ids'];tp.append((sid,q));proof.append(dict(scene_id=sid,donor_train_ids=meta['train_ids'],part='train',file=str(q.relative_to(ROOT)),sha256=sha(q)))
    donor=PREV/'results/motion20'/str(f)/str(g);meta=old.verify(donor/'complete.json');assert set(meta['train_ids'])==set(groups(f)[g])
    for own,ss in enumerate(groups(f)):
        if own==g:continue
        for sid in ss:
            dd=npz(donor/'descriptors'/(sid+'.npz'))['future16'];inp,desc,budget=next((a,b,k) for m,a,b,k in mf.native(sid,dd) if m==model)
            x=build184(inp,desc,budget);q=RESULT/'policy_features'/model/str(f)/str(g)/'val'/(sid+'.npz')
            if q.exists():assert np.array_equal(npz(q)['X'],x)
            else:save_npz(q,X=x)
            assert sid not in meta['train_ids'];vp.append((sid,q));proof.append(dict(scene_id=sid,donor_train_ids=meta['train_ids'],part='val',file=str(q.relative_to(ROOT)),sha256=sha(q)))
    assert len(tp)==20 and len(vp)==60
    return tp,vp,proof
def policies(worker):
    setup('cpu');torch.set_num_threads(2);seed=PLAN['seeds'][worker]
    for model in PLAN['models']:
        for f in range(5):
            for g in range(4):
                out=RESULT/'B20'/model/str(f)/str(g)/str(seed)
                if (out/'complete.json').exists():verify(out/'complete.json');continue
                tp,vp,proof=feature_paths(f,g,model);tb=SceneBatch(tp,model,'cpu',[s for s,_ in tp],OLD);vb=SceneBatch(vp,model,'cpu')
                m,opt,rng=initialize(seed,f,'cpu',OLD)
                for _ in range(PLAN['deep_policy_fixed_step']):
                    m.train();opt.zero_grad();v=tb.loss(m,'B',None,OLD);v.backward();torch.nn.utils.clip_grad_norm_(m.parameters(),OLD['clip']);opt.step()
                m.eval();q=out/'model.pt';q.parent.mkdir(parents=True,exist_ok=True);torch.save(dict(state_dict=m.state_dict(),fixed_step=PLAN['deep_policy_fixed_step']),q);files=[q]
                for sid,score in vb.arrays(m).items():q=out/'scores'/(sid+'.npz');save_npz(q,scores=score);files.append(q)
                q=out/'feature_provenance.json';write(q,proof);files.append(q)
                commit(out/'complete.json',files,train_ids=tb.ids,predict_ids=vb.ids,checkpoint_selection_ids=[],fixed_step=PLAN['deep_policy_fixed_step'],model=model,fold=f,seed=seed,group=g,validation_gain_access=False)
                print('B20',model,f,g,seed,flush=True)
def features():
    for model in PLAN['models']:
        for f in range(5):
            for g in range(4):feature_paths(f,g,model)
    print('B20_FEATURES_READY',flush=True)
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--stage',choices=['donors','features','policies'],required=True);a.add_argument('--worker',type=int,default=0);x=a.parse_args()
    if x.stage=='features':features()
    else:(donors if x.stage=='donors' else policies)(x.worker)
