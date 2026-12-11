#!/usr/bin/env bash
set -eu
nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv,noheader
exec /usr/bin/python3 -I -S -B - <<'PY'
import ast,json,math,os,statistics,time
from datetime import datetime
from hashlib import sha256
from pathlib import Path

output=Path('/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002')
config=Path('/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006/MTR_NUPLAN_S20261006_NAS_A0002.json')
entry=Path('/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/entry/train_entry.py')
pid=632320
cmd=(Path('/proc')/str(pid)/'cmdline').read_bytes().split(b'\0')[:-1]
argv=[r.decode() for r in cmd]
if str(entry) not in argv or str(config) not in argv:raise ValueError('MTR process identity differs')
config_sha=sha256(config.read_bytes()).hexdigest()
if config_sha!='844b1be6f1bf9fd5e67e4789a68037d113769179f955fbcc90f5c8fa5b112b24':raise ValueError('MTR config SHA differs')
lineage=output/'RUN_LINEAGE.jsonl'
rows=[json.loads(line) for line in lineage.read_bytes().splitlines()]
starts=[r for r in rows if r.get('kind')=='run_start']
if not starts:raise ValueError('MTR run_start absent')
run=starts[-1]
path=output/'runs'/run['run_id']/'timing_rank0.jsonl'
if path.resolve()!=path:raise ValueError('MTR timing path resolves differently')
st=path.stat()
source=Path('/tmp3/thsxw_wf/cl807/r4_scopefix_a03/bundle/cl788_wayformer_ledger_stage_b/code/gpu_rehearsal_r4.py')
raw=source.read_bytes()
if sha256(raw).hexdigest()!='dcb15f83fa1cf35bbef9a5e664104765625b990e588fde975dbfe38d62b42f9a':raise ValueError('registered timing comparison source differs')
definitions=[n for n in ast.parse(raw).body if isinstance(n,ast.FunctionDef) and n.name in ('timing_window','guard_decision')]
env=dict(Path=Path,os=os,json=json,math=math,statistics=statistics,WINDOW_ROWS=60,EXCESS_RATIO=1.10)
exec(compile(ast.Module(body=definitions,type_ignores=[]),str(source),'exec'),env)
baseline=env['timing_window'](path,(st.st_dev,st.st_ino))
if baseline['rows']!=60 or time.time()-baseline['source_mtime']>60:raise ValueError('MTR baseline lacks fresh 60 steps')
start_ticks=(Path('/proc')/str(pid)/'stat').read_text().split(') ',1)[1].split()[19]
result=dict(at=datetime.now().astimezone().isoformat(timespec='seconds'),pid=pid,pid_start_ticks=start_ticks,
    command=argv,config_path=str(config),config_sha256=config_sha,producer=str(entry),producer_sha256=sha256(entry.read_bytes()).hexdigest(),
    output=str(output),lineage_path=str(lineage),run_id=run['run_id'],run_start_identity=run,
    timing_path=str(path),timing_device=st.st_dev,timing_inode=st.st_ino,
    baseline=baseline,baseline_age_s=time.time()-baseline['source_mtime'],registered_comparison_sha256=sha256(raw).hexdigest())
print('CL807_MTR_BASELINE_PROBE',json.dumps(result,sort_keys=True),flush=True)
PY
