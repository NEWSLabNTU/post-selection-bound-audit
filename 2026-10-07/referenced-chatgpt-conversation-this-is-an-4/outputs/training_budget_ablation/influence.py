"""Full-cohort paired deltas and a fixed-scene influence check; no exclusions."""
from bootstrap import *
import csv,numpy as np
def main():
    plan=read(HERE/'plan.json');root=Path(plan['run_root']);p=panel(config(plan['formal_config']))
    with (root/'tables/per_scene_averaged.csv').open(encoding='utf-8-sig') as f:rows=list(csv.DictReader(f))
    comparisons=[];changes=[];fixed='aefc75dc572356d4__0'
    for name in plan['models']:
        for part in ('train','test'):
            before={x['scene_id']:float(x['U']) for x in rows if x['model']==name and x['part']==part and int(x['step'])==100}
            after={x['scene_id']:float(x['U']) for x in rows if x['model']==name and x['part']==part and int(x['step'])==1000}
            assert set(before)==set(after)==set(p['scene_order'])
            delta=np.array([after[sid]-before[sid] for sid in p['scene_order']]);ext=after[fixed]-before[fixed]
            comparisons.append(dict(model=name,part=part,before=100,after=1000,full100_delta_U=float(delta.mean()),
                median_scene_delta_U=float(np.median(delta)),positive_scenes=int((delta>1e-5).sum()),neutral_scenes=int((abs(delta)<=1e-5).sum()),
                negative_scenes=int((delta<-1e-5).sum()),fixed_extreme_scene= fixed,fixed_extreme_delta_U=ext,
                fixed_extreme_contribution_to_full100_mean=ext/100,
                other99_before_U=float(np.mean([v for sid,v in before.items() if sid!=fixed])),
                other99_after_U=float(np.mean([v for sid,v in after.items() if sid!=fixed])),
                other99_delta_U=float((delta.sum()-ext)/99),scene_excluded_from_main_results=False))
            for sid in p['scene_order']:changes.append(dict(model=name,part=part,scene_id=sid,U100=before[sid],U1000=after[sid],delta_U=after[sid]-before[sid]))
    write_csv(root/'tables/fixed100_1000_scene_influence.csv',comparisons)
    write_csv(root/'tables/fixed100_1000_scene_deltas.csv',changes)
    print('FULL100_PAIRED_SCENE_INFLUENCE_COMPLETE')
if __name__=='__main__':main()
