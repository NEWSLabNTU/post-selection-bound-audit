"""Extra nested donors needed only for checkpoint selection inside calibration60."""
from common import *
import argparse,itertools,time
sys.path.insert(0,str(ROOT/'vendor'))
from skill_context_selector_v2.motion import fit,predict
from skill_context_selector_v2.core import digest
from cross_backbone.features import build184
from cross_backbone.legacy_core import future_features,cv_predictions
ASSET=ROOT/'assets'
def config():
    c=read(ASSET/'motion_protocol.json');original=c['signature']
    c['model']['vae_weights']=str(ASSET/'vae_weights.pt');c['model']['z_stats']=str(ASSET/'z_stats.pt')
    assert sha(c['model']['vae_weights'])==c['vae_sha256'] and sha(c['model']['z_stats'])==c['z_stats_sha256']
    c['signature']=digest(dict(original_protocol=original,runtime='torch2.7.1CPU',protocol=c['protocol']))
    return c
def native(sid,desc):
    sf=npz(ASSET/'prepared'/sid/'inputs.npz');wf=npz(ASSET/'native_inputs/WF'/(sid+'.npz'))
    t=read(ASSET/'native_inputs/WF'/(sid+'.json'));wd=future_features(wf,cv_predictions(wf));lookup={x:i for i,x in enumerate(t['original_SF_tokens'])}
    for j,token in enumerate(t['native_tokens']):
        if token in lookup:wd[j]=desc[lookup[token]]
        else:assert not wf['skill_eligible'][j]
    return [('SF',sf,desc,18),('WF',wf,wd.astype(np.float32),19)]
def donors(worker):
    torch.set_num_threads(1);torch.use_deterministic_algorithms(True);c=config()
    for f in range(5):
        for k in range(4):
            if (f*4+k)%3!=worker:continue
            ids=groups(f)[k];pred=[s for j,g in enumerate(groups(f)) if j!=k for s in g]
            out=RESULT/'motion20'/str(f)/str(k)
            if (out/'complete.json').exists():verify(out/'complete.json');continue
            q=out/'model.pt';bundle=fit(ASSET,c,ids,q,'cpu');files=[q,q.with_suffix('.json')]
            for sid in pred:
                inp=npz(ASSET/'prepared'/sid/'inputs.npz');desc=future_features(inp,predict(bundle,inp)).astype(np.float32)
                q=out/'descriptors'/(sid+'.npz');save_npz(q,future16=desc);files.append(q)
            commit(out/'complete.json',files,train_ids=ids,predict_ids=pred,fold=f,group=k)
            print('MOTION20_COMPLETE',f,k,flush=True)
def features():
    proofs=[]
    for f in range(5):
        gs=groups(f)
        for k,l in itertools.combinations(range(4),2):
            excluded=set(gs[k]+gs[l]);fitids=set(PANEL['splits'][str(f)]['outer_train'])-excluded
            for own,g in enumerate(gs):
                if own in (k,l):
                    domain=sorted(fitids);donor=ROOT/'existing_motion'/('subcrossfit_'+str(f)+'_'+str(k)+'_'+str(l))
                    meta=read(donor/'model.json');assert set(meta['contract']['train_ids'])==fitids
                    descpath=donor/'descriptors';part='val'
                else:
                    remaining=next(j for j in range(4) if j not in (k,l,own));donor=RESULT/'motion20'/str(f)/str(remaining)
                    meta=verify(donor/'complete.json');domain=meta['train_ids'];descpath=donor/'descriptors';part='train'
                assert not excluded&set(domain) and len(domain)==(40 if part=='val' else 20)
                for sid in g:
                    assert sid not in domain
                    desc=npz(descpath/(sid+'.npz'))['future16']
                    for model,inp,dd,budget in native(sid,desc):
                        q=RESULT/'deep_features'/model/str(f)/(str(k)+'_'+str(l))/part/(sid+'.npz')
                        x=build184(inp,dd,budget);save_npz(q,X=x)
                        old=npz(INPUT/'outer_features'/model/str(f)/'train'/(sid+'.npz'))['X']
                        assert np.array_equal(x[:,:120],old[:,:120])
                        proofs.append(dict(model=model,fold=f,pair=[k,l],part=part,scene_id=sid,donor_train_ids=domain,file=str(q.relative_to(ROOT)),sha256=sha(q)))
        print('DEEP_FEATURE_FOLD',f,flush=True)
    write(RESULT/'feature_provenance.json',dict(passed=True,proof=proofs,unchanged_shared120=True,new_feature_family=False))
    print('DEEP_FEATURES_COMPLETE',len(proofs),flush=True)
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--worker',type=int);args=a.parse_args()
    if args.worker is not None:donors(args.worker)
    else:features()
