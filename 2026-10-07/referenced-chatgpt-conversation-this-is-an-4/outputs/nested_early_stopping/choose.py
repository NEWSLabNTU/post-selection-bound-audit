"""Choose ten stopping times from only80 inner-validation scenes per model/fold."""
from bootstrap import *
import numpy as np
def main():
    plan=read(HERE/'plan.json');root=Path(plan['run_root']);p=read(SNAPSHOT/'panel.json');choices=[];diagnostics=[]
    for w in range(3):assert read(root/('selector_progress_'+str(w)+'.json'))['status']=='complete'
    for name in plan['models']:
        for f in range(5):
            rows=[]
            for k in range(4):
                for seed in plan['seeds']:rows+=read(root/'inner_training'/name/str(f)/str(k)/str(seed)/'validation_rows.json')
            curve=[]
            for update in plan['checkpoints']:
                r=[x for x in rows if x['step']==update];assert len(r)==240
                values=np.array([np.mean([x['U'] for x in r if x['scene_id']==sid]) for sid in p['splits'][str(f)]['outer_train']])
                assert len(values)==80;mean=float(values.mean());curve.append(dict(step=update,mean_U=mean))
                diagnostics.append(dict(model=name,outer_fold=f,step=update,mean_U=mean,
                    trimmed5pct_mean_U=float(np.sort(values)[4:-4].mean()),worst5pct_U=float(np.sort(values)[:4].mean()),
                    worst10pct_U=float(np.sort(values)[:8].mean()),not_used_for_choice=True))
            chosen=max(curve,key=lambda x:(x['mean_U'],-x['step']))
            choices.append(dict(model=name,outer_fold=f,step=chosen['step'],inner_val_mean_U=chosen['mean_U'],curve=curve))
    write(root/'selected_steps.json',dict(choices=choices,selection_rule='argmax_scene_equal_mean_U_3seed_average',
        outer_test_read=False,selection_unit='outer_fold_x_backbone',sensitivity_does_not_select=True))
    write(root/'inner_sensitivity.json',diagnostics);print('TEN_INDEPENDENT_STOPPING_TIMES_LOCKED',choices,flush=True)
if __name__=='__main__':main()
