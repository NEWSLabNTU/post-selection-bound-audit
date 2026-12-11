from pathlib import Path
import zipfile,json,csv
root=Path('outputs/coverage_analysis').resolve()
with zipfile.ZipFile('outputs/coverage_recovery_results.zip') as z:
    assert z.testzip() is None
    for member in z.infolist():
        target=(root/member.filename).resolve()
        assert target.is_relative_to(root),member.filename
    z.extractall(root)
folder=root/'full_report_v1'
summary=json.loads((folder/'summary.json').read_text(encoding='utf-8'))
print('SUMMARY',json.dumps({k:summary[k] for k in ['bootstrap','robust_per_seed','archived_summary_gate','missing']},ensure_ascii=False))
def read(name):
    return list(csv.DictReader((folder/name).open(encoding='utf-8-sig',newline='')))
print('TOP_K_ALL',json.dumps([r for r in read('top_k_sensitivity.csv') if r['population']=='all'],ensure_ascii=False))
print('POLICY',json.dumps([r for r in read('policy_rates.csv') if r['seed']=='all_fixed_seeds'],ensure_ascii=False))
print('PRIMARY_SCENE',json.dumps([r for r in read('scene_seed_pairs.csv') if r['scene']=='0473517ac5465df7__0'],ensure_ascii=False))
print('GROUPS',json.dumps([r for r in read('group_analysis.csv') if r['field'] in ('location','scenario_type')],ensure_ascii=False))
print('TRANSITIONS',json.dumps([r for r in read('decision_transitions.csv') if r['population'] in ('all','fold_2')],ensure_ascii=False))
print('HEADROOM',json.dumps(read('headroom_quartiles.csv'),ensure_ascii=False))
