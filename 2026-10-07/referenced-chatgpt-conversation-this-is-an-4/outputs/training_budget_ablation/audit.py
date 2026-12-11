"""Independent data, state continuity, baseline, and no-selection audit."""
from bootstrap import *
import torch,numpy as np

def main():
    plan=read(HERE/'plan.json');root=Path(plan['run_root']);c=config(plan['formal_config']);p=panel(c);require_alignment(c)
    count=0;cpcount=0;models=[];initials={};scores100=0
    for worker,seed in enumerate(plan['seeds']):
        lock=read(root/('worker_'+str(worker)+'_lock.json'))
        assert lock['GPU_used'] is False and lock['torch']=='2.7.1+cpu' and lock['threads']==4
        for name in plan['models']:
            for fold in range(5):
                trajectory=root/'trajectories'/name/str(seed)/str(fold);cc=digest([lock['contract'],name,seed,fold])
                tr=verify_commit(trajectory/'complete.json',cc);assert tr['continuous'] and tr['updates']==1000
                count+=1;last=[];torch_rng=None
                initials[name,seed,fold]=tr['initialization']
                for step in plan['checkpoints']:
                    cp=trajectory/'checkpoints'/str(step);rec=verify_commit(cp/'complete.json',digest([cc,step]));cpcount+=1
                    assert rec['lr']==.001 and rec['scheduler'] is None and rec['loss']=='2BCE+RankNet' and rec['continuous_trajectory']
                    state=torch.load(cp/'training_state.pt',map_location='cpu',weights_only=True)
                    assert state['update']==step and sum(v.numel() for v in state['state_dict'].values())==14321
                    for group in state['optimizer']['param_groups']:assert group['lr']==.001 and group['weight_decay']==.0001
                    assert all(float(v['step'])==step for v in state['optimizer']['state'].values())
                    trace=read(cp/'continuation.json')['loss_curve']
                    assert len(trace)==step and [x['update'] for x in trace]==list(range(1,step+1)) and trace[:len(last)]==last
                    last=trace
                    if torch_rng is not None:assert torch.equal(torch_rng,state['torch_rng_state'])
                    torch_rng=state['torch_rng_state']
                    choice=read(cp/'decisions.json');assert len(choice['rows'])==100
                    assert not choice['heldout_labels_read'] and not choice['checkpoint_selected_by_OOF']
                    for row in choice['rows']:
                        part=row['part'];sid=row['scene_id'];key='outer_train' if part=='train' else 'outer_test'
                        assert sid in p['splits'][str(fold)][key] and len(row['selected_ranks'])==c['K'][name]
                        if step==100:
                            before=Path(plan['reference_run'])/'training/baseline'/name/str(seed)/str(fold)
                            previous=torch.load(before/'ranker.pt',map_location='cpu',weights_only=True)['state_dict']
                            assert all(torch.equal(v,previous[k]) for k,v in state['state_dict'].items())
                            s=load_npz(cp/'scores'/part/(sid+'.npz'))['scores'];old=load_npz(before/'scores'/part/(sid+'.npz'))['scores']
                            assert np.array_equal(s,old);scores100+=1
                if seed==20261006 and fold==0:
                    reference=Path(plan['reference_run'])/'probe'/name/'ranker_1000.pt'
                    old=torch.load(reference,map_location='cpu',weights_only=True)['state_dict']
                    assert all(torch.equal(v,old[k]) for k,v in state['state_dict'].items()),'Earlier1000-step train-only probe differs'
    for seed in plan['seeds']:
        for fold in range(5):assert initials['SF',seed,fold]==initials['WF',seed,fold]
    assert count==30 and cpcount==150 and scores100==3000
    for name in plan['models']:
        for sid in p['scene_order']:
            meta=read(Path(c['run_root'])/'gains'/name/(sid+'.json'))
            assert meta['K']==c['K'][name] and meta['model']==name and meta['checkpoint_sha256']==c['models'][name]['checkpoint_sha256'] and meta['independently_generated']
    summary=read(root/'tables/summary.json');assert not summary['OOF_checkpoint_selection_performed'] and summary['selected_final_model'] is None
    assert len(summary['curves'])==20
    write(root/'audit/final_protocol_audit.json',dict(passed=True,continuous_trajectories=30,checkpoints=150,
        baseline100_parameters_bitwise_equal=True,baseline100_scene_scores_bitwise_equal=3000,earlier2_train_only1000_probes_bitwise_equal=True,
        same_K=True,own_model_labels=True,original100_scenes_split=True,optimizer_and_RNG_states_saved=True,loss_trace_prefixes_identical=True,
        no_scheduler=True,lr_constant=.001,GPU_used=False,no_OOF_checkpoint_selection=True,no_architecture_feature_loss_decision_changes=True,
        checkpoint_terminal=1000,terminal_claimed_best=False))
    print('FINAL_BUDGET_PROTOCOL_AUDIT_PASSED',count,cpcount,scores100,flush=True)

if __name__=='__main__':main()
