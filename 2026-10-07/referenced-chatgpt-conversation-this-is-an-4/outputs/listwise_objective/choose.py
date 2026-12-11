from engine import *
def main():
    plan=read(ROOT/'plan.json');p=read(INPUT/'panel.json');choices=[];sensitivity=[]
    for w in range(3):assert read(RESULT/('inner_progress_'+str(w)+'.json'))['status']=='complete'
    for objective in plan['objectives']:
        for name in plan['models']:
            for f in range(5):
                rows=[]
                for k in range(4):
                    for seed in plan['seeds']:
                        out=RESULT/'inner'/objective/name/str(f)/str(k)/str(seed);verify(out/'complete.json');rows+=read(out/'decisions.json')['rows']
                curve=[]
                for update in plan['checkpoints']:
                    vv=[np.mean([r['U'] for r in rows if r['step']==update and r['scene_id']==sid]) for sid in p['splits'][str(f)]['outer_train']]
                    assert len(vv)==80 and len([r for r in rows if r['step']==update])==240
                    mean=float(np.mean(vv));curve.append(dict(step=update,mean_U=mean))
                    sensitivity.append(dict(objective=objective,model=name,fold=f,step=update,mean_U=mean,trimmed5pct_U=float(np.sort(vv)[4:-4].mean()),worst5pct_U=float(np.sort(vv)[:4].mean()),not_used_for_choice=True))
                best=max(curve,key=lambda x:(x['mean_U'],-x['step']));choices.append(dict(objective=objective,model=name,outer_fold=f,step=best['step'],inner_U=best['mean_U'],curve=curve))
    write(RESULT/'selected_steps.json',dict(choices=choices,outer_test_read=False,criterion_only_raw_mean_U=True,hyperparameter_search=False))
    write(RESULT/'inner_sensitivity.json',sensitivity);print('30_STOPPING_TIMES_SEALED',flush=True)
if __name__=='__main__':main()
