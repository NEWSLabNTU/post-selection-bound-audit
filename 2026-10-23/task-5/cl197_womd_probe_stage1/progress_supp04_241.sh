nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
nice -n 19 python3 -B - <<'PY'
import pathlib,json,hashlib,datetime
p=pathlib.Path('/mnt/evo/thsxw/womd_probe/stage1')
print('TIME',datetime.datetime.now().astimezone().isoformat())
print('MARKERS',sorted(q.name for pattern in ['DONE_*','STOP_*'] for q in p.glob(pattern)))
for q in sorted(p.glob('STOP_*')):
    print('STOP_RECORD',q.name,q.read_text())
names=['INPUT_SUMMARY.json','RUN_STATE.md','INPUT_PROCESS_ACCESS.jsonl','controller.log','controller_supp04.log','inputs.log','inputs_supp03.log']
names+=sorted(q.name for q in p.glob('seed_*.log'))
for name in names:
    q=p/name
    if not q.exists():continue
    if name=='INPUT_SUMMARY.json':print(name,q.read_text())
    elif name in ['RUN_STATE.md','INPUT_PROCESS_ACCESS.jsonl']:print(name,q.read_text())
    else:
        # Only operational counters; do not export data IDs, object details, or coordinates.
        lines=q.read_text(errors='replace').splitlines()[-20:]
        lines=[s for s in lines if s.startswith(('INPUTS ','EXCLUDED ','GATE ','LEDGER ','SCORE ','ANALYSIS ','Traceback','AssertionError','RuntimeError','KeyError','FileNotFoundError','ImportError','ModuleNotFoundError'))]
        print('LOG_TAIL',name,json.dumps(lines))
PY
