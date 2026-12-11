from pathlib import Path
from datetime import datetime,timezone
import json,subprocess,sys,time
C=Path(__file__).resolve().parent
run_id='20261120T173533-1795167333736308800'
previous=None
last_notice=0
while True:
    result=subprocess.run([sys.executable,'-B',str(C/'collect_remote.py')],capture_output=True)
    if result.returncode:
        (C/'watch_error.txt').write_bytes(result.stderr)
        print(json.dumps(dict(observation_failed=True,returncode=result.returncode)),flush=True)
        raise SystemExit(result.returncode)
    summary=json.loads(result.stdout)
    item=summary['runs'].get(run_id,{})
    current=dict(run_id=run_id,at=datetime.now(timezone.utc).isoformat(),
                 phase=item.get('heartbeat',{}).get('phase'),steps=item.get('steps'),terminal=item.get('terminal'),
                 pid=item.get('ownership',{}).get('actual_identity'),nice=item.get('ownership',{}).get('nice'),
                 io_priority=item.get('ownership',{}).get('io_priority'),io_counters=item.get('io'),
                 unreadable=summary['unreadable'],observation=summary['file'])
    (C/'WATCH_STATUS.json').write_text(json.dumps(current,indent=2)+'\n',encoding='utf-8')
    state=(current['phase'],json.dumps(current['steps']),json.dumps(current['terminal']),json.dumps(current['unreadable']))
    if state!=previous or time.monotonic()-last_notice>300:
        print(json.dumps(current),flush=True)
        last_notice=time.monotonic()
    previous=state
    if current['terminal'] is not None:
        break
    time.sleep(45)
