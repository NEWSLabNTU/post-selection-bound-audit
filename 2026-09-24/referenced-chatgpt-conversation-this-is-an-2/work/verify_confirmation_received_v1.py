import csv
import json
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'outputs/confirmation_experiment_v1'))
from confirmation_experiment_v1.common import read_json, sha256, verify_signature
from confirmation_experiment_v1.run import validate_confirmation_panel, verify_gate
from confirmation_experiment_v1.result_checks import load_manifest, load_result
from confirmation_experiment_v1._engine.common import load_pool
from confirmation_experiment_v1.analysis import analyze_cache

folder = ROOT/'work/confirmation_received_v1'
panel = validate_confirmation_panel(folder/'panel/panel.json',folder/'pools')
config = verify_signature(read_json(folder/'models.json'))
binding = verify_signature(read_json(folder/'results/confirmation_binding.json'))
assert binding['config_file_sha256']==sha256(folder/'models.json')
assert binding['panel_file_sha256']==sha256(folder/'panel/panel.json')
assert binding['replay_gate_sha256']==sha256(folder/'replay/replay_gate.json')
verify_gate(folder/'replay/replay_gate.json',config,'cuda:0')
plan = verify_signature(read_json(folder/'inventory/candidate_plan.json'))
assert plan['signature']==panel['candidate_plan_signature']
assert plan['excluded_recordings']==panel['excluded_recordings']
assert sha256(folder/'pools/extraction_audit.json')==panel['extraction_audit_sha256']
manifests={}
for model in config['models']:
    name=model['id']
    manifest,_=load_manifest(folder/'results',name,panel)
    expected=config['expected_models'][name]
    assert manifest['model']==model
    for key in ('checkpoint_sha256','vae_sha256','z_stats_sha256','code_sha256'):
        assert manifest.get(key)==expected.get(key),(name,key)
    manifests[name]=manifest
cache=[]
extras={name: {'baselines':[], 'headrooms':[], 'own_top5':[]} for name in manifests}
for entry in panel['entries']:
    _,meta=load_pool(folder/'pools'/(entry['scene_id']+'.npz'))
    data={name:load_result(folder/'results',name,entry,meta,panel,manifest)
          for name,manifest in manifests.items()}
    for name,(D,J,record) in data.items():
        assert record['result_source']=='fresh_exact_r1'
        extras[name]['baselines'].append(J)
        extras[name]['headrooms'].append(max(0,float(D.max())))
        q=max(1,int(np.ceil(.05*D.size)))
        extras[name]['own_top5'].append(float(np.sort(D.ravel())[-q:].mean()))
    cache.append((entry,meta,data))
rows,selected,directions,paired,groups,draws=analyze_cache(panel,cache)
summary=read_json(folder/'tables/summary.json')
assert directions==summary['directions']
assert paired==summary['paired_target_contrast']['measures']
bootstrap=read_json(folder/'tables/bootstrap_plan.json')
assert bootstrap['groups']==groups and bootstrap['draws']==draws.tolist()
with (folder/'tables/confirmation_per_scene.csv').open(encoding='utf-8-sig',newline='') as f:
    saved=list(csv.DictReader(f))
assert len(saved)==len(rows)==200
for observed,expected in zip(saved,rows):
    for key,value in expected.items():
        if isinstance(value,(float,int)) and not isinstance(value,bool):
            assert abs(float(observed[key])-value)<=1e-12,(key,observed[key],value)
        elif value is None:
            assert observed[key]==''
        else:
            assert observed[key]==str(value),(key,observed[key],value)
with (folder/'tables/selected_top5_actions.csv').open(encoding='utf-8-sig',newline='') as f:
    actions=list(csv.DictReader(f))
assert len(actions)==len(selected)
for observed,expected in zip(actions,selected):
    for key,value in expected.items():
        if isinstance(value,(float,int)) and not isinstance(value,bool):
            assert abs(float(observed[key])-value)<=1e-12
        else:
            assert observed[key]==str(value)
details={}
for name,values in extras.items():
    subset=[r for r in rows if r['target']==name]
    baselines=np.array(values['baselines'])
    details[name]={
        'mean_baseline_ADE_m':float(baselines.mean()),
        'median_baseline_ADE_m':float(np.median(baselines)),
        'minimum_baseline_ADE_m':float(baselines.min()),
        'mean_own_G1_m':float(np.mean(values['headrooms'])),
        'mean_own_top5_gain_m':float(np.mean(values['own_top5'])),
        'G1_gt_epsilon_scenes':int((np.array(values['headrooms'])>1e-5).sum())}
    if subset:
        U=np.array([r['top5_gain_m'] for r in subset])
        E=np.array([r['top5_excess_over_uniform_m'] for r in subset])
        R=np.array([r['uniform_gain_m'] for r in subset])
        details[name].update(mean_random_gain_m=float(R.mean()),
            ratio_of_mean_gain_to_mean_baseline=float(U.mean()/baselines.mean()),
            mean_top5_target_ADE_m=float(baselines.mean()-U.mean()),
            median_top5_gain_m=float(np.median(U)),
            excess_positive_scenes=int((E>1e-5).sum()))
report={'status':'passed','archive_sha256':sha256('C:/Users/12254/Downloads/confirmation_results_backup_v1.tar.gz'),
    'scenes':len(cache),'parents':len(groups),'swaps_per_model':panel['total_r1_swaps'],
    'total_swap_evaluations':panel['total_r1_swaps']*3,'summary_recomputed_exactly':True,
    'all_result_and_gain_hashes_checked':True,'all_pool_and_metadata_hashes_checked':True,
    'panel_excluded_recording_overlap':0,'bootstrap_draws_checked':2000,
    'per_scene_csv_rows_checked':len(rows),'selected_action_rows_checked':len(selected),
    'N_range':[min(e['N'] for e in panel['entries']),max(e['N'] for e in panel['entries'])],
    'model_asset_bytes_rechecked_locally':False,
    'limitation':'Asset weights, SDK and maps are not in this results-only backup; their recorded hashes and replay are checked, physical bytes were checked on server.',
    'details':details}
out=ROOT/'outputs/confirmation_analysis_v1';out.mkdir(exist_ok=True)
(out/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2))
