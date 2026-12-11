"""Train only allowed motion domains; never supply their heldout targets."""
from bootstrap import *
import torch,argparse,time,numpy as np
from cross_backbone.legacy_core import future_features
def tag(j):return j['kind']+'_'+str(j['fold'])+'_'+('_'.join(map(str,j['excluded'])) or 'all')
def main():
    a=argparse.ArgumentParser();a.add_argument('--worker',type=int,required=True);args=a.parse_args()
    plan=read(HERE/'plan.json');root=Path(plan['run_root']);c=motion_config();p=read(SNAPSHOT/'panel.json')
    torch.set_num_threads(1);torch.use_deterministic_algorithms(True);assert not torch.cuda.is_available()
    done=[]
    for number,j in enumerate(plan['motion_training_jobs']):
        if number%3!=args.worker:continue
        name=tag(j);modelpath=root/'motion'/name/'model.pt';meta=modelpath.with_suffix('.json')
        assert not set(j['train_ids'])&set(j['predict_ids']) and not set(j['train_ids'])&set(p['splits'][str(j['fold'])]['outer_test'])
        bundle=fit(ASSETS,c,j['train_ids'],modelpath,'cpu')
        record=read(meta);assert record['contract']['train_ids']==sorted(j['train_ids'])
        files=[modelpath,meta]
        for sid in j['predict_ids']:
            inp=load_npz(ASSETS/'prepared'/sid/'inputs.npz');d=future_features(inp,predict(bundle,inp)).astype(np.float32)
            q=root/'motion'/name/'descriptors'/(sid+'.npz');save_npz(q,future16=d);files.append(q)
        commit(root/'motion'/name/'complete.json',digest([plan,j,c['signature']]),files,training_ids=j['train_ids'],predict_ids=j['predict_ids'],
            CPU=True,threads=1,inner_validation_or_outer_test_targets_supplied=False)
        done.append(name);write(root/('motion_progress_'+str(args.worker)+'.json'),dict(status='running',completed=done))
        print('MOTION_DOMAIN_COMPLETE',name,'budget',record['selected_updates'],'seconds',record['elapsed_s'],flush=True)
    write(root/('motion_progress_'+str(args.worker)+'.json'),dict(status='complete',completed=done));print('MOTION_WORKER_COMPLETE',args.worker,flush=True)
if __name__=='__main__':main()
