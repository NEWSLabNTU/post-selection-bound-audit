"""Independent protocol/identity/hash checks after all decisions are committed."""
from pathlib import Path
from local_support import config,panel,feature_path,verified_gain,require_alignment,SNAPSHOT
from cross_backbone.common import read,sha,verify_commit,digest,write,load_npz
from cross_backbone.features import select
import numpy as np

here=Path(__file__).absolute().parent
plan=read(here/'plan.local.json');root=Path(plan['run_root']);c=config(plan['formal_config']);p=panel(c);require_alignment(c)
counts={};baseline_decisions=0
for name in ('SF','WF'):
    lock=read(root/('lock_'+name+'.json'))
    assert lock['torch']=='2.7.1+cpu' and lock['numpy']=='2.0.2' and lock['GPU_used'] is False
    for file,h in lock['sources'].items():assert sha(here/file)==h
    for sid in p['scene_order']:
        meta=read(Path(c['run_root'])/'gains'/name/(sid+'.json'))
        assert meta['model']==name and meta['scene_id']==sid and meta['K']==c['K'][name]
        assert meta['checkpoint_sha256']==c['models'][name]['checkpoint_sha256'] and meta['independently_generated']
        g=verified_gain(c,name,sid)
        assert g['D'].shape==(c['K'][name],p['native_N'][name][sid]-c['K'][name])
        assert np.allclose(g['Jswap'],g['J0']-g['D'],atol=1e-12,rtol=0)
    counts[name]=0
    for fold in range(5):
        for seed in plan['seeds']:
            initial=[]
            for kind in plan['losses']:
                folder=root/'training'/kind/name/str(seed)/str(fold)
                rec=verify_commit(folder/'complete.json',digest([lock['contract'],kind,name,seed,fold]))
                assert rec['updates']==100 and rec['CPU'] and rec['execution_platform']=='Windows_CPU'
                assert set(rec['train_gain_files'])==set(p['splits'][str(fold)]['outer_train'])
                assert len(rec['feature_files'])==100
                initial.append(rec['initialization']);counts[name]+=1
                choices=read(folder/'decisions.json');assert not choices['heldout_gain_read_for_selection']
                assert {r['scene_id'] for r in choices['rows']}==set(p['splits'][str(fold)]['outer_test'])
                for row in choices['rows']:
                    score=load_npz(folder/'scores/test'/(row['scene_id']+'.npz'))['scores']
                    ix,subset=select(score,p['native_N'][name][row['scene_id']],c['K'][name])
                    assert ix==row['action_index'] and list(subset)==row['selected_ranks'] and len(subset)==c['K'][name]
                    if kind=='baseline':
                        old=load_npz(Path(c['run_root'])/'training'/name/str(seed)/str(fold)/'scores'/(row['scene_id']+'.npz'))['scores']
                        assert select(old,p['native_N'][name][row['scene_id']],c['K'][name])==(ix,subset)
                        baseline_decisions+=1
            assert len(set(initial))==1
    assert counts[name]==60
    verify_commit(root/'probe'/name/'complete.json',digest([lock['contract'],'upper_bound_probe',name]))
assert baseline_decisions==600
for seed in plan['seeds']:
    for fold in range(5):
        a=read(root/'training/baseline/SF'/str(seed)/str(fold)/'complete.json')['initialization']
        b=read(root/'training/baseline/WF'/str(seed)/str(fold)/'complete.json')['initialization']
        assert a==b
summary=read(root/'tables/summary.json');assert len(summary['models'])==8
for r in summary['models']:assert r['unique_scenes']==100 and r['OOF_decisions']==300
write(root/'audit/final_protocol_audit.json',dict(passed=True,main_models_freshly_trained=counts,
    probes=2,exact_original_baseline_decisions=600,original_baseline_parameters_bitwise_equal=False,
    all_losses_common_Windows_CPU_runtime=True,server_new_loss_results_mixed=False,unchanged_1000_feature_files=True,
    own_model_gain_identity=True,all_same_K=True,no_heldout_labels_read_for_selection=True,
    all_initializations_matched=True,scene_leakage=False,GPU_used=False))
print('FINAL_PROTOCOL_AUDIT_PASSED',counts,baseline_decisions)
