"""Read-only review of numeric motion artifacts. No attached code or pickle executes."""
from pathlib import Path
import json
import hashlib
import numpy as np

OUT = Path(__file__).resolve().parent
NEW = OUT / 'received' / 'skill_future_selector_workspace_v1_1'
OLD = OUT.parent / 'skill_future_selector_analysis_v1' / 'received' / 'skill_future_selector_workspace_v1'
SEED = 20261005

def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))

def numeric_npz(path):
    with np.load(path, allow_pickle=False) as z:
        return {k: z[k] for k in z.files}

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def describe(v, draws):
    v = np.asarray(v, dtype=float)
    samples = v[draws].mean(1)
    return dict(n=len(v), mean=float(v.mean()), median=float(np.median(v)),
                descriptive_ci95=np.quantile(samples, [.025, .975]).tolist(),
                min=float(v.min()), max=float(v.max()))

new = read(NEW / 'tables' / 'motion_per_scene.json')
old = read(OLD / 'tables' / 'motion_per_scene.json')
new_map = {r['scene_id']:r for r in new}
old_map = {r['scene_id']:r for r in old}
assert len(new_map) == len(old_map) == 100 and new_map.keys() == old_map.keys()
complete_rows = [r for r in new if 'VAE_reconstruction_ADE' in r]
assert len(complete_rows) == 99
draws = np.random.default_rng(SEED).integers(0, len(complete_rows), (2000, len(complete_rows)))
coverage = dict(scenes=100, visible_scenes=0, complete_scenes=0,
    current_vehicles=0, visible_vehicles=0, complete_vehicles=0,
    visible_points=0, complete_points=0)
audit = dict(common_motion_rows_exact=0, common_motion_fields_exact=0,
    common_motion_fields_total=0, largest_common_field_difference=0.,
    reconstruction_fields_exact=0, heldout_prediction_npz_sha256_equal=0,
    heldout_prediction_arrays_exact=0, targets_npz_sha256_equal=0,
    targets_arrays_exact=0, motion_inputs_arrays_exact=0,
    recomputed_metric_max_difference_m=0.)
selection = {r['scene_id']:r for r in read(NEW / 'selected_actions.json')}
for sid, r in new_map.items():
    common = new_map[sid].keys() & old_map[sid].keys()
    same = True
    for k in common:
        a,b = new_map[sid][k], old_map[sid][k]
        audit['common_motion_fields_total'] += 1
        eq = a == b
        audit['common_motion_fields_exact'] += int(eq)
        same = same and eq
        if isinstance(a, (int,float)):
            audit['largest_common_field_difference'] = max(audit['largest_common_field_difference'], abs(a-b))
    audit['common_motion_rows_exact'] += int(same)
    if 'VAE_reconstruction_ADE' in r:
        audit['reconstruction_fields_exact'] += int(r['VAE_reconstruction_ADE'] == old_map[sid]['VAE_reconstruction_ADE'])
    inp = numeric_npz(NEW/'prepared'/sid/'inputs.npz')
    old_inp = numeric_npz(OLD/'prepared'/sid/'inputs.npz')
    assert np.array_equal(inp['present'], old_inp['present'])
    audit['motion_inputs_arrays_exact'] += int(np.array_equal(inp['motion'], old_inp['motion']))
    tp=NEW/'prepared'/sid/'targets.npz'; op=OLD/'prepared'/sid/'targets.npz'
    t=numeric_npz(tp); ot=numeric_npz(op)
    audit['targets_npz_sha256_equal'] += int(sha(tp) == sha(op))
    audit['targets_arrays_exact'] += int(t.keys() == ot.keys() and all(np.array_equal(t[k], ot[k]) for k in t))
    fold=selection[sid]['fold']
    pp=NEW/'folds'/str(fold)/'heldout_motion'/(sid+'.npz')
    po=OLD/'folds'/str(fold)/'heldout_motion'/(sid+'.npz')
    pred=numeric_npz(pp)['predicted']; old_pred=numeric_npz(po)['predicted']
    audit['heldout_prediction_npz_sha256_equal'] += int(sha(pp) == sha(po))
    audit['heldout_prediction_arrays_exact'] += int(np.array_equal(pred, old_pred))
    p=inp['present']; eligible=inp['skill_eligible']; visible=t['visible'] & eligible[:,None]
    complete=t['complete_vehicle']
    assert np.array_equal(complete, t['visible'].all(1) & eligible)
    coverage['current_vehicles'] += int(eligible.sum())
    coverage['visible_vehicles'] += int(visible.any(1).sum())
    coverage['complete_vehicles'] += int(complete.sum())
    coverage['visible_points'] += int(visible.sum())
    coverage['complete_points'] += int(complete.sum())*30
    cv=p[:,None,:2]+p[:,None,3:5]*(np.arange(1,31)/10)[None,:,None]
    if visible.any():
        coverage['visible_scenes'] += 1
        v=visible.any(1)
        for name,q in [('cv',cv),('skill',pred)]:
            err=np.linalg.norm(q-t['future_world'],axis=-1)
            value=float(((err*visible).sum(1)[v]/visible.sum(1)[v]).mean())
            audit['recomputed_metric_max_difference_m']=max(audit['recomputed_metric_max_difference_m'], abs(value-r[name+'_ADE']))
    if complete.any():
        coverage['complete_scenes'] += 1
        for name,q in [('cv',cv),('skill',pred)]:
            value=float(np.linalg.norm(q[complete]-t['future_world'][complete],axis=-1).mean())
            audit['recomputed_metric_max_difference_m']=max(audit['recomputed_metric_max_difference_m'], abs(value-r[name+'_complete_future_ADE']))

cv=np.array([r['cv_complete_future_ADE'] for r in complete_rows])
skill=np.array([r['skill_complete_future_ADE'] for r in complete_rows])
recon=np.array([r['VAE_reconstruction_ADE'] for r in complete_rows])
visible_rows=[r for r in new if 'cv_ADE' in r]
comparisons={
    'complete_cv_minus_reconstruction':describe(cv-recon,draws),
    'complete_skill_minus_reconstruction':describe(skill-recon,draws),
    'complete_skill_minus_cv':describe(skill-cv,draws),
    'visible_skill_minus_cv':describe([r['skill_ADE']-r['cv_ADE'] for r in visible_rows],draws)}
counts=dict(reconstruction_better_than_complete_cv=int((recon<cv).sum()),
    complete_cv_better_than_reconstruction=int((cv<recon).sum()),
    reconstruction_better_than_complete_skill=int((recon<skill).sum()),
    complete_skill_better_than_reconstruction=int((skill<recon).sum()),
    complete_skill_better_than_cv=int((skill<cv).sum()),
    complete_cv_better_than_skill=int((cv<skill).sum()),
    visible_skill_better_than_cv=sum(r['skill_ADE'] < r['cv_ADE'] for r in visible_rows),
    visible_cv_better_than_skill=sum(r['cv_ADE'] < r['skill_ADE'] for r in visible_rows))
top_losses=sorted(complete_rows,key=lambda r:r['VAE_reconstruction_ADE']-r['cv_complete_future_ADE'],reverse=True)[:5]
result=dict(scope='Numeric NPZ loaded with allow_pickle=False; attached source only read as text. No checkpoint, pickle, or PyTorch inference executed.',
    seed=SEED,bootstrap_draws=2000,bootstrap_unit='paired complete-scene rows; 99 draws per resample; all metrics scene-equal means',
    coverage=coverage,audit=audit,
    metrics=dict(complete_cv_ADE=describe(cv,draws),complete_skill_ADE=describe(skill,draws),
        complete_reconstruction_ADE=describe(recon,draws),
        visible_cv_ADE=describe([r['cv_ADE'] for r in visible_rows],draws),
        visible_skill_ADE=describe([r['skill_ADE'] for r in visible_rows],draws)),
    paired_comparisons=comparisons,scene_counts=counts,
    ratio_of_mean_complete_ADE_reduction_reconstruction_vs_cv=float((cv.mean()-recon.mean())/cv.mean()),
    ratio_of_mean_complete_ADE_reduction_reconstruction_vs_skill=float((skill.mean()-recon.mean())/skill.mean()),
    largest_reconstruction_vs_cv_losses=top_losses,
    interpretation=[
        'All original per-scene motion fields, VAE reconstruction fields, target arrays, motion inputs and held-out motion predictions are unchanged by v1.1. Ego velocity correction only affects selector future geometry.',
        'Matched complete-vehicle metrics avoid the previous unmatched visibility denominator; reconstruction remains a privileged-future offline representation diagnostic.',
        'Lower future reconstruction ADE cannot establish selector utility; the actual action-gain or selected ego-ADE experiment using reconstructed futures has not been run.',
        'GT posterior-mean reconstruction is not an ADE lower bound. Encoder output is not the minimizer of trajectory ADE over decoder latents; a causal predicted latent can occasionally yield smaller ADE.',
        'Reconstruction demonstrates available geometry under true-future access and motivates a teacher ceiling study, while online forecasting must still infer the future from history/current inputs.',
        'Intervals are descriptive on the same observed Val100 and fitted models; training uncertainty, fresh independent confirmation and multiple-comparison correction are absent.'
    ],
    valid_teacher_ceiling_test=[
        'Freeze VAE, corrected current inputs, baseline candidate action table and grouped folds. For complete current vehicles only, replace causal skill future with encode/decode of held-out GT future; explicitly label this as privileged offline access.',
        'Use the exact same completeness handling in train and evaluation. If selecting/falling back by GT completeness, label it another oracle advantage or report a matched restricted offline study; do not present this as an online policy.',
        'Retrain teacher selector using only training-log targets and action gains, evaluate held-out action gain U, resulting ego ADE, comparisons vs CV/history/causal skill and the same action oracle. A feature-only plug-in test on the existing selector answers sensitivity, while teacher retraining answers information potential.',
        'If privileged reconstruction improves selection meaningfully, distill teacher scores/rankings or gain targets to a student that takes only current/history features. Train teacher/student entirely inside each outer training fold and select with the student alone on held-out logs.',
        'Compare the deployable student directly to current history/CV/skill arms. Positive teacher ceiling does not guarantee student learnability or online improvement; no exact teacher-selected actions are available online.'
    ])
(OUT/'motion_analysis.json').write_text(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf-8')
print(json.dumps({k:result[k] for k in ('coverage','audit','metrics','paired_comparisons','scene_counts','ratio_of_mean_complete_ADE_reduction_reconstruction_vs_cv','ratio_of_mean_complete_ADE_reduction_reconstruction_vs_skill')},indent=2))
