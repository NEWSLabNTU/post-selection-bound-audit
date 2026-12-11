import hashlib,json
from pathlib import Path
r=Path('outputs/pilot_variance_v1');remote='/root/autodl-tmp/pilot_variance_v1'
reg=json.loads((r/'REGISTRATION.json').read_text());h=hashlib.sha256((r/'run.py').read_bytes()).hexdigest()
rep={'run.py':dict(original_SHA256=reg['files_SHA256']['run.py'],current_SHA256=h,reason='Import precedence and verified staged map path; SDK nullable token NULL->None regression test; direct scene map_name uses log.map_version exactly as native SDK instead of human log.location. Previous failures before new forward/outcomes. No scientific rules, policies, weights, observations or samples changed')}
(r/'CODE_REPAIRS.json').write_text(json.dumps(rep,indent=2),encoding='utf-8')
j=[dict(action='put',local=str((r/n).resolve()),remote=remote+'/'+n) for n in ['run.py','CODE_REPAIRS.json']]
j.append(dict(action='exec',command="/root/autodl-tmp/envs/confirmation/bin/python - <<'PY'\nimport pathlib,json\nr=pathlib.Path('/root/autodl-tmp/pilot_variance_v1/results')\nfor f in r.rglob('complete.json'):\n v=json.loads(f.read_text())\n if v['status']=='technical_failure':\n  assert v.get('error')==\"KeyError: 'las_vegas'\",v.get('error')\n  f.rename(f.with_name('pre_map_field_failure.json'))\nprint('PRESERVED_PRE_MAP_FIELD_FAILURES')\nPY"))
for m in ['SF','WF']:j.append(dict(action='exec',command='/root/autodl-tmp/envs/confirmation/bin/python '+remote+'/run.py '+m+' 20 > '+remote+'/'+m+'20.log 2>&1 & echo $!'))
Path('work/pilot_repaired_launch.json').write_text(json.dumps(j),encoding='utf-8')
