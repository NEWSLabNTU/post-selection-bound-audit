"""Server-only meaningful preflight: weighting, gradient identity, leakage, old baselines."""
from core import *
from weights import distribution
import itertools
def main():
    setup('cpu');torch.set_num_threads(2)
    assert torch.__version__=='2.7.1+cpu' and not torch.cuda.is_available()
    for n in [0,1,3,10,19,100,1001]:
        score=np.arange(n,dtype=np.float32)
        for arm in PLAN['arms']:
            q,ix=distribution(n,arm,score,'WF',2,['a','b'],'a',123)
            assert len(q)==n and (not n or np.isclose(q.sum(),1))
            q2,ix2=distribution(n,arm,score,'WF',2,['b','a'],'a',123);assert np.array_equal(q,q2) and np.array_equal(ix,ix2)
            if arm=='R1' and n:assert np.array_equal(ix,np.argsort(-score,kind='stable')[:max(1,int(np.ceil(.1*n)))])
    # Uniform exact weights yield original risk BCE and gradients, including empty scenes.
    raw=torch.tensor([[.1,-.7,2.],[1.,2.,3.],[.4,1.2,-2.]],requires_grad=True);mask=torch.tensor([[1,1,1],[0,0,0],[1,0,0]],dtype=torch.bool);y=torch.tensor([[1.,0.,0.],[0.,0.,0.],[1.,0.,0.]])
    loss=F.binary_cross_entropy_with_logits(raw,y,reduction='none',pos_weight=torch.tensor(20.))
    original=((loss*mask).sum(1)/mask.sum(1).clamp_min(1)).mean();q=mask.float()/mask.sum(1).clamp_min(1)[:,None];weighted=(loss*q).sum(1).mean()
    assert torch.allclose(original,weighted,atol=1e-7);a=torch.autograd.grad(original,raw,retain_graph=True)[0];b=torch.autograd.grad(weighted,raw)[0];assert torch.allclose(a,b,atol=1e-7)
    for f in range(5):
        s=PANEL['splits'][str(f)];gs=groups(f)
        assert len(set(s['outer_train']))==80 and len(set(s['outer_test']))==20 and not set(s['outer_train'])&set(s['outer_test'])
        assert sorted(sum(gs,[]))==sorted(s['outer_train'])
    manifest=read(INPUT/'SHA256_MANIFEST.json')
    for n,h in manifest.items():assert sha(INPUT/n)==h
    featureproof=read(INPUT/'feature_provenance.json');assert featureproof['passed']
    for r in featureproof['proof']:
        domain=set(r['donor_train_ids']);s=PANEL['splits'][str(r['fold'])];assert r['scene_id'] not in domain and not domain&set(s['outer_test'])
        if r['inner'] is not None:assert not domain&set(s['inner'][r['inner']]['predict_ids'])
    deep_proof=read(PREV/'results/feature_provenance.json');assert deep_proof['passed']
    for r in deep_proof['proof']:
        domain=set(r['donor_train_ids']);f=r['fold'];k,l=r['pair'];assert r['scene_id'] not in domain and not domain&set(groups(f)[k]+groups(f)[l]) and not domain&set(PANEL['splits'][str(f)]['outer_test']);assert sha(PREV/r['file'])==r['sha256']
    for model in PLAN['models']:
        for sid in PANEL['scene_order']:
            d=gain(model,sid);assert np.array_equal(d<-.5,d.astype(np.float32)<-.5)
    replay=0
    for model in PLAN['models']:
        for f in range(5):
            for seed in PLAN['seeds']:
                root=BASE/'results/refit/B'/model/str(f)/'all'/str(seed);meta=old.e.verify(root/'complete.json');step=meta['continuous_updates'];state=torch.load(root/str(step)/'ranker.pt',weights_only=True,map_location='cpu');m=ranker();m.load_state_dict(state['state_dict']);m.eval()
                paths=[(sid,INPUT/'outer_features'/model/str(f)/'test'/(sid+'.npz')) for sid in PANEL['splits'][str(f)]['outer_test']];batch=SceneBatch(paths,model,'cpu')
                for sid,v in batch.arrays(m).items():
                    saved=npz(root/str(step)/'scores'/(sid+'.npz'))['scores'];assert np.allclose(v,saved,atol=1e-6,rtol=1e-6)
                    assert subset(v,PANEL['native_N'][model][sid],OLD['K'][model])==subset(saved,PANEL['native_N'][model][sid],OLD['K'][model]);replay+=1
                p=risksource('R0','outer',model,f,seed);om=old.verify(p/'complete.json');rs=max(om.get('checkpoint_steps',[int(v.name) for v in p.iterdir() if v.is_dir() and v.name.isdigit()]));state=torch.load(p/str(rs)/'model.pt',weights_only=True,map_location='cpu')
                if state['constant_logit'] is None:m=ranker();m.load_state_dict(state['state_dict']);m.eval();values=batch.arrays(m)
                else:values={sid:np.full(n,state['constant_logit'],np.float32) for sid,n in zip(batch.ids,batch.lengths)}
                for sid,v in values.items():assert np.allclose(v,npz(p/str(rs)/'val'/(sid+'.npz'))['scores'],atol=1e-6,rtol=1e-6)
    write(RESULT/'preflight.json',dict(passed=True,contract=contract(),original_input_files=len(manifest),original_feature_domains=len(featureproof['proof']),B_decisions_replayed=replay,R0_checkpoints_replayed=30,weights_label_independent=True,uniform_gradient_identity=True,empty_action_handled=True,CPU=True,GPU=False));print('PREFLIGHT_PASS',replay,flush=True)
if __name__=='__main__':main()
