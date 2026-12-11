from pathlib import Path
import json,hashlib
workspace=Path(__file__).absolute().parents[1];here=workspace/'outputs/training_budget_ablation';previous=workspace/'outputs/objective_ablation/results_local_cpu'
plan=dict(version=1,date='2026-10-09',models=['SF','WF'],seeds=[20261006,20261007,20261008],folds=5,
    checkpoints=[50,100,250,500,1000],updates=1000,continuous_trajectories=30,
    formal_config=str(workspace/'outputs/cross_backbone_validation/config.server.json'),reference_run=str(previous),run_root=str(here/'results'),
    feature184_unchanged=True,architecture='LayerNorm184_Linear64_SiLU_Linear32_SiLU_Linear1',parameters=14321,
    loss='2BCE+RankNet',optimizer='AdamW',lr=.001,weight_decay=.0001,clip=5,pairs=512,eps=1e-5,
    normalization='LayerNorm184_only',native_K={'SF':18,'WF':19},scene_weighting='equal_80_training_scenes',
    no_op_rule='max_score_gt0_argmax_else_noop',CUDA_VISIBLE_DEVICES='',CPU=True,threads_per_worker=4,workers=3,
    OOF_role='diagnosis_only_never_checkpoint_selection',final_checkpoint='fixed1000_last_not_claimed_optimal',
    LR_schedule='unchanged_constant_no_decay',bootstrap=dict(draws=5000,seed=20261020,unit='matched_scene_after_within_scene_seed_and_training_fold_averages'),
    catastrophic_thresholds_m=[.1,.5],tail_fractions=[.05,.1],SF_exploratory_noninferiority_margin_m=.001,
    train_aggregation='each_scene_mean_of_4_in_sample_folds_x_3_seeds_then_mean100scenes',
    OOF_aggregation='each_scene_mean_of_3_outer_test_seeds_then_mean100scenes',
    diagnostic_contrasts=[[100,250],[100,500],[100,1000],[500,1000]],
    no_best_OOF_checkpoint=True,no_hyperparameter_tuning=True,no_new_features_loss_architecture_gates=True,
    baseline_source_sha256=hashlib.sha256((workspace/'outputs/cross_backbone_validation/cross_backbone/train.py').read_bytes()).hexdigest(),
    uncertainty='Conditional on fitted models, repeated Val100 exploratory learning-curve diagnosis; no independent validation or universal relevance claim.')
(here/'plan.json').write_text(json.dumps(plan,indent=2),encoding='utf-8')
print('LOCKED_30_CONTINUOUS_TRAJECTORIES_5_CHECKPOINTS')
