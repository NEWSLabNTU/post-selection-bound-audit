"""Lock clean nested domains and the user-approved parent cache repair."""
from bootstrap import *
from itertools import combinations
def main():
    p=read(SNAPSHOT/'panel.json');groups={f:[i['predict_ids'] for i in p['splits'][str(f)]['inner']] for f in range(5)}
    original=read(ASSETS/'motion_protocol.json');jobs=[]
    for f in range(5):
        for a,b in combinations(range(4),2):
            tr=sorted(set(p['splits'][str(f)]['outer_train'])-set(groups[f][a])-set(groups[f][b]));assert len(tr)==40
            jobs.append(dict(kind='subcrossfit',fold=f,excluded=[a,b],train_ids=tr,predict_ids=sorted(groups[f][a]+groups[f][b])))
        if f in (3,4):
            for k in range(4):jobs.append(dict(kind='parent60',fold=f,excluded=[k],train_ids=sorted(p['splits'][str(f)]['inner'][k]['train_ids']),predict_ids=groups[f][k]))
            jobs.append(dict(kind='parent80',fold=f,excluded=[],train_ids=p['splits'][str(f)]['outer_train'],predict_ids=p['splits'][str(f)]['outer_test']))
    plan=dict(date='2026-10-09',models=['SF','WF'],seeds=[20261006,20261007,20261008],checkpoints=[50,100,250,500,1000],
        outer_folds=5,inner_folds=4,inner_sizes=[60,20],stage='strict_nested_inner_validation',run_root=str(HERE/'results'),
        formal_config=str(WORKSPACE/'outputs/cross_backbone_validation/config.server.json'),
        baseline_reference=str(WORKSPACE/'outputs/training_budget_ablation/results'),
        choice_unit='each_outer_fold_and_each_backbone_independent',selection='scene_equal_inner_val_mean_U_averaged3seeds',
        tiebreak='earliest_exact_tied_step',trimmed_or_tail_used_for_selection=False,outer_test_used_for_selection=False,
        inner_train_feature_donor='trained40_excluding_inner_val20_and_predicted_group20',
        inner_val_feature_donor='trained60_excluding_inner_val20',
        outer_refit_train_features='crossfit60within80',outer_test_features='donor80_excluding_outer_test20',
        repair_folds=[3,4],repair_approved_by_user=True,old_artifacts_overwritten=False,
        same_repaired_outer_features_all_variants=True,native_K={'SF':18,'WF':19},
        motion_architecture=original['protocol'],motion_training_jobs=jobs,donors_shared_SF_WF=True,
        selector_architecture='LayerNorm184_64_SiLU_32_SiLU_1',loss='2BCE+RankNet',lr=.001,WD=.0001,clip=5,pairs=512,
        normalization='LayerNorm184_only',no_op='maxscore_gt0_argmax_else_noop',bootstrap_draws=5000,
        interpretation='Exploratory already developedVal100. Parent folds3/4repaired before matched controls; cannot mix old cache metrics as stopping-only effect.')
    write(HERE/'plan.json',plan);print('STRICT_NESTED_DOMAINS_LOCKED',len(jobs))
if __name__=='__main__':main()
