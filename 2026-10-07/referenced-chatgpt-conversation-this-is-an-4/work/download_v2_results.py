import json
from pathlib import Path

r=Path.cwd();out=r/'outputs/cross_backbone_validation/results';out.mkdir(exist_ok=True)
remote='/root/autodl-tmp/cross_backbone_selector_workspace_v2'
files=['tables/summary.json','tables/main.csv','tables/per_seed.csv','tables/per_fold.csv','tables/per_scene.csv',
       'tables/pool_strata.csv','tables/relevance.json','tables/relevance_per_scene.csv','tables/relevance_primary94.csv',
       'audit/alignment.json','audit/feature_provenance.json','audit/native_feature_inputs.json',
       'audit/SF_native_sanity.json','audit/WF_native_sanity.json','audit/SF_baseline_reproduction.json',
       'stage_progress.json','panel.json']
jobs=[]
for path in files:
    target=out/path;target.parent.mkdir(parents=True,exist_ok=True)
    jobs.append(dict(action='get',remote=remote+'/'+path,local=str(target)))
jobs.append(dict(action='exec',command="/root/autodl-tmp/envs/confirmation/bin/python -u - <<'PY'\nfrom pathlib import Path\nimport json,numpy as np\nr=Path('/root/autodl-tmp/cross_backbone_selector_workspace_v2')\ns=json.loads((r/'tables/summary.json').read_text())\nprint('SF_REPRODUCED',s['SF_historical_baseline_reproduced'])\nfor k,v in s['models'].items():\n print('MODEL',k,{x:v[x] for x in ['baseline_ADE','selected_ADE','mean_U','mean_E','relative_improvement_pct','mean_G1','capture_pct','multi_seed_U_std','conditional_scene_bootstrap_CI95_m','seed_mean_U','stable_improvement']})\nrho=json.loads((r/'tables/relevance.json').read_text());print('RELEVANCE',rho['primary_defined_spearman_mean'])\nfor model in ['SF','WF']:\n metas=[json.loads(p.read_text()) for p in (r/'gains'/model).glob('*.json') if '.checkpoint.' not in p.name]\n print('GAINS',model,len(metas),'SWAPS',sum(np.load(r/'gains'/model/(m['scene_id']+'.npz'))['D'].size for m in metas),'MAX_BATCH_ERROR',max(m.get('batch_singleton_max_error',0.) for m in metas),'SINGLETON_SCENES',sum(m.get('actual_batch_size')==1 for m in metas))\nPY"))
jobs.append(dict(action='close'))
(r/'work/download_v2_jobs.jsonl').write_text(''.join(json.dumps(j)+'\n' for j in jobs),encoding='utf-8')
