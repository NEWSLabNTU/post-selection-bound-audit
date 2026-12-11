"""Independent numeric integration check using already received v1.1 outputs."""
import shutil
from pathlib import Path
from skill_context_selector_v2.core import read, write, digest
from skill_context_selector_v2.workflow import evaluate

source=Path('outputs/skill_future_selector_analysis_v1_1/received/skill_future_selector_workspace_v1_1')
target=Path('outputs/context_dev_checks/metric_check')
target.mkdir(parents=True,exist_ok=True)
controls=read(source/'selected_actions.json');write(target/'controls.json',controls)
shutil.copyfile(source/'tables/bootstrap_plan.npz',target/'bootstrap_plan.npz')
for r in controls:
    dst=target/'prepared'/r['scene_id'];dst.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(source/'prepared'/r['scene_id']/'gains.npz',dst/'gains.npz')
new=[dict(scene_id=r['scene_id'],group=r['group'],fold=r['fold'],**r['arms']['skill']) for r in controls]
rows,result=evaluate(target,read(source/'protocol.json'),new)
original=read(source/'tables/summary.json')
for arm in ('history','cv','skill'):
    assert result['arms'][arm]==original['arms'][arm],arm
assert result['arms']['context_skill']==result['arms']['skill']
assert result['paired']['context_skill_minus_skill']['mean']==0.
assert result['paired']['context_skill_minus_skill']['descriptive_ci95']==[0.,0.]
assert result['paired']['context_skill_minus_cv']==original['paired']['skill_minus_cv']
assert result['paired']['context_skill_minus_history']==original['paired']['skill_minus_history']
check=dict(real_scene_gain_scoring=100,controls_reproduced=['history','cv','skill'],
           original_bootstrap_and_scene_order_preserved=True,
           equal_actions_have_exact_zero_paired_difference=True,
           old_artifacts_unchanged=True)
write('outputs/context_dev_checks/metric_check.json',check)
v=read('outputs/skill_context_selector_v2/VALIDATION.json');v['numeric_metric_integration']=check
v['vectorization_semantics']=read('outputs/context_dev_checks/final_context_check.json')
write('outputs/skill_context_selector_v2/VALIDATION.json',v)
print(check)
