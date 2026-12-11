import json
from pathlib import Path
root=Path(__file__).absolute().parents[1];out=root/'outputs/wf_diagnostics/results';remote='/root/autodl-tmp/wf_selector_diagnostics_v1'
command="""/root/autodl-tmp/envs/confirmation/bin/python - <<'PY'
from pathlib import Path
import json,hashlib,zipfile
root=Path('/root/autodl-tmp/wf_selector_diagnostics_v1')
print('AGGREGATE_LOG',(root/'aggregate.log').read_text()[-1800:])
assert (root/'mode_summary.json').exists()
assert json.loads((root/'GPU_execution.json').read_text())['completed']
files=[p for p in root.rglob('*') if p.is_file() and p.suffix in ('.json','.csv','.npz') and not p.name.endswith('_pid.json')]
manifest={str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
archive=Path('/root/autodl-tmp/wf_selector_diagnostics_results_v1.zip')
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED) as z:
 for p in sorted(files):z.write(p,str(p.relative_to(root)))
 z.writestr('SHA256_MANIFEST.json',json.dumps(manifest,indent=2))
print('DIAGNOSTIC_ARCHIVE_BYTES',archive.stat().st_size)
r=json.loads((root/'mode_summary.json').read_text())
for g in r['all_swap_groups']:print('ALL',g)
for g in r['selected_groups']:print('SELECTED',g)
PY"""
jobs=[dict(action='exec',command=command)]
names=['mode_summary.json','mode_progress.json','GPU_execution.json','GPU_nvidia_smi_snapshot.json','mode_baselines.csv','mode_all_swaps.csv','mode_per_scene.csv','mode_groups.csv','mode_selected300.csv','mode_selected_groups.csv','joint_OOF_score_decile_margin.csv','joint_selected_score_decile_margin.csv','OOF_score_deciles_mode.csv','OOF_margin_bins_mode.csv']
for name in names:jobs.append(dict(action='get',remote=remote+'/'+name,local=str(out/name)))
jobs.append(dict(action='get',remote='/root/autodl-tmp/wf_selector_diagnostics_results_v1.zip',local=str(root/'outputs/wf_selector_diagnostics_results_v1.zip')))
jobs.append(dict(action='close'))
(root/'work/diagnostics_download_jobs.jsonl').write_text(''.join(json.dumps(j)+'\n' for j in jobs),encoding='utf-8')
