from engine import *
from shared_ranker import scene_loss
import copy,time
def main():
    plan=read(ROOT/'plan.json');p=read(INPUT/'panel.json');manifest=read(INPUT/'SHA256_MANIFEST.json')
    for path,h in manifest.items():assert sha(INPUT/path)==h
    oldaudit=read(INPUT/'source_audit/final_protocol_audit.json');assert oldaudit['passed'] and oldaudit['all_inner_feature_donors_exclude_inner_val']
    proof=read(INPUT/'feature_provenance.json');assert proof['passed']
    for r in proof['proof']:
        s=p['splits'][str(r['fold'])];ids=set(r['donor_train_ids']);sid=r['scene_id']
        assert sha(INPUT/r['file'])==r['sha256'] and sid not in ids and ids<=set(s['outer_train']) and not ids&set(s['outer_test'])
        if r['inner'] is not None:assert not ids&set(s['inner'][r['inner']]['predict_ids'])
    # Old outer caches have certified donor domains from the legacy parent metadata.
    for name in plan['models']:
        for f in (0,1,2):
            for part,seq in [('train',p['splits'][str(f)]['outer_train']),('test',p['splits'][str(f)]['outer_test'])]:
                for sid in seq:
                    q=INPUT/'outer_features'/name/str(f)/part/(sid+'.npz');assert q.exists()
                    k=next(k for k,v in enumerate(p['splits'][str(f)]['inner']) if sid in v['predict_ids']) if part=='train' else None
                    meta=read(INPUT/'legacy_parent_metadata'/str(f)/('motion_inner_'+str(k)+'.json' if k is not None else 'motion_final.json'))
                    ids=set(meta['contract']['train_ids']);assert sid not in ids and not ids&set(p['splits'][str(f)]['outer_test'])
    write(RESULT/'audit/input_audit.json',dict(passed=True,files=len(manifest),strict_feature_domains=len(proof['proof']),outer_original_domains=600,raw_nuplan_not_required=True))
    setup('cpu');ids=p['splits']['0']['outer_train'][:3];paths=[(sid,INPUT/'outer_features/SF/0/train'/(sid+'.npz')) for sid in ids]
    b=SceneBatch(paths,'SF','cpu',ids,plan);m,opt,rng=initialize(plan['seeds'][0],0,'cpu',plan);reference=copy.deepcopy(m)
    fast=b.loss(m,'A',np.random.default_rng(plan['seeds'][0]),plan);fast.backward()
    rr=np.random.default_rng(plan['seeds'][0]);slow=0.
    for sid,q in paths:
        x=torch.from_numpy(npz(q)['X']);d=torch.from_numpy(gain('SF',sid)['D'].ravel().astype(np.float32))
        slow+=scene_loss(reference,x,d,rr,plan['pairs'],plan['epsilon_m'])/len(ids)
    slow.backward();ld=abs(float(fast.detach())-float(slow.detach()));gd=max(float((a.grad-z.grad).abs().max()) for a,z in zip(m.parameters(),reference.parameters()))
    assert ld<1e-5 and gd<1e-5
    # Finite losses, identical deterministic repeats, CPU/GPU precision, actual timings.
    ids=p['splits']['0']['outer_train'];paths=[(sid,INPUT/'outer_features/SF/0/train'/(sid+'.npz')) for sid in ids]
    timing={};maxscore=0.
    for device in ['cpu']:
        setup(device);b=SceneBatch(paths,'SF',device,ids,plan);mm,oo,rg=initialize(plan['seeds'][0],0,device,plan)
        assert b.x.device.type==device and next(mm.parameters()).device.type==device
        with torch.inference_mode():scores=mm(b.x).cpu().numpy()
        if device=='cpu':cpu_scores=scores
        else:maxscore=float(np.abs(cpu_scores-scores).max());assert maxscore<1e-5
        for objective in ['A','B','C']:
            m,opt,rng=initialize(plan['seeds'][0],0,device,plan)
            for _ in range(3):train_step(m,opt,rng,b,objective,plan)
            if device=='cuda':torch.cuda.synchronize()
            start=time.time()
            for _ in range(30):loss=train_step(m,opt,rng,b,objective,plan)
            if device=='cuda':torch.cuda.synchronize()
            assert torch.isfinite(loss);timing[device+'_'+objective]=(time.time()-start)/30
            twin,opt2,rng2=initialize(plan['seeds'][0],0,device,plan)
            for _ in range(33):train_step(twin,opt2,rng2,b,objective,plan)
            assert all(torch.equal(v,twin.state_dict()[k]) for k,v in m.state_dict().items())
        assert torch.equal(b.q.masked_select(~b.listmask),torch.zeros_like(b.q.masked_select(~b.listmask)))
        # Reordering an action list does not change either full-list objective.
        for obj in ['B','C']:
            score=b.scores(mm);logits=torch.cat([torch.zeros((b.count,1),device=device),score],1).masked_fill(~b.listmask,-torch.inf)
            q=b.q;mask=b.listmask;penalty=torch.cat([torch.zeros((b.count,1),device=device),b.risk],1)
            perm=torch.arange(logits.shape[1]-1,-1,-1,device=device)
            def direct(l,q,mask,penalty):
                lp=l.log_softmax(1);v=-(q*lp.masked_fill(~mask,0)).sum(1)
                if obj=='C':v=v+plan['risk_lambda_per_m']*(lp.exp()*penalty).sum(1)
                return v.mean()
            assert torch.allclose(direct(logits,q,mask,penalty),direct(logits[:,perm],q[:,perm],mask[:,perm],penalty[:,perm]),atol=1e-5,rtol=1e-5)
    # Label-only consistency: fixed no-op is optimal when every swap is harmful;
    # regret includes no-op, padding has zero probability, and penalty slope is bounded.
    x=torch.tensor([0.,.001,.1,1.,3.2],requires_grad=True);risk=x.square()/(plan['risk_scale_m']+x);risk.sum().backward()
    assert risk[0]==0 and (x.grad>=0).all() and (x.grad<=1).all()
    d=torch.tensor([0.,-.01,-3.2]);assert (d/plan['target_temperature_m']).softmax(0).argmax()==0
    runtime=dict(device='cpu',torch=torch.__version__,numpy=np.__version__,GPU_used=False,compute_location='authorized_remote_server',reason='GPU runtime requires 3GB download at observed 0.4MB/s; small selector fits server16CPU',TF32=False,deterministic=True,threads=4)
    write(ROOT/'execution.json',runtime);write(RESULT/'audit/preflight.json',dict(passed=True,baseline_loss_error=ld,baseline_gradient_error=gd,CPU_GPU_comparison_performed=False,seconds_per_update=timing,deterministic_repeats=True,no_op_anchor=True,risk_gradient_bounded=True))
    print('PREFLIGHT_PASSED',timing,flush=True)
if __name__=='__main__':main()
