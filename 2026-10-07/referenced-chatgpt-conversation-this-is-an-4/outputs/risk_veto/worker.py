from common import *
import argparse,itertools
def main():
    a=argparse.ArgumentParser();a.add_argument('--stage',choices=['deep','calibration','outer'],required=True);a.add_argument('--worker',type=int,required=True);args=a.parse_args()
    setup('cpu');torch.set_num_threads(2);seed=PLAN['seeds'][args.worker]
    choice=read(RESULT/'checkpoint_choices.json') if args.stage!='deep' else None
    for model in PLAN['models']:
        for f in range(5):
            s=PANEL['splits'][str(f)]
            if args.stage=='deep':
                for k,l in itertools.combinations(range(4),2):
                    val=groups(f)[k]+groups(f)[l];ids=[sid for sid in s['outer_train'] if sid not in set(val)]
                    prefix=RESULT/'deep_features'/model/str(f)/(str(k)+'_'+str(l))
                    tp=[(sid,prefix/'train'/(sid+'.npz')) for sid in ids];vp=[(sid,prefix/'val'/(sid+'.npz')) for sid in val]
                    assert len(ids)==40
                    for kind in ['B','risk']:train(kind,model,f,seed,tp,vp,PLAN['checkpoints'],RESULT/'deep'/kind/model/str(f)/(str(k)+'_'+str(l))/str(seed),dict(excluded_groups=[k,l],allow_validation_labels=True))
            elif args.stage=='calibration':
                for k in range(4):
                    val=groups(f)[k];ids=[sid for sid in s['outer_train'] if sid not in set(val)]
                    prefix=INPUT/'inner_features'/model/str(f)/str(k)
                    tp=[(sid,prefix/'train'/(sid+'.npz')) for sid in ids];vp=[(sid,prefix/'val'/(sid+'.npz')) for sid in val]
                    for kind in ['B','risk']:
                        step=next(r['step'] for r in choice['choices'] if (r['model'],r['fold'],r['calibration_group'],r['kind'])==(model,f,k,kind))
                        train(kind,model,f,seed,tp,vp,[step],RESULT/'calibration'/kind/model/str(f)/str(k)/str(seed),dict(calibration_group=k,checkpoint_selection_excluded_ids=val,allow_validation_labels=False))
            else:
                ids=s['outer_train'];val=s['outer_test'];prefix=INPUT/'outer_features'/model/str(f)
                tp=[(sid,prefix/'train'/(sid+'.npz')) for sid in ids];vp=[(sid,prefix/'test'/(sid+'.npz')) for sid in val]
                step=choice['outer_risk_steps'][model][str(f)]
                train('risk',model,f,seed,tp,vp,[step],RESULT/'outer/risk'/model/str(f)/str(seed),dict(allow_validation_labels=False,outer_test_gain_access=False))
if __name__=='__main__':main()
