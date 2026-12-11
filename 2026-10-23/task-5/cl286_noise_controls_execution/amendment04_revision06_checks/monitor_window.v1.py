"""Current-task monitoring only; no scheduler or recurring automation is installed."""
import base64,json,sys,time
from pathlib import Path
from remote import C,execute
iterations=int(sys.argv[1]) if len(sys.argv)>1 else 5
for index in range(iterations):
    stamp=time.strftime('%Y%m%dT%H%M%S')
    raw=execute('light_'+stamp,(C/'light_observe.py').read_text(encoding='utf-8'))
    observation=json.loads(raw);runs=[]
    for row in observation['runs']:
        process,launch=row['process'],row['launch']
        runs.append(dict(run_id=row['run_id'],phase=row['phase'],generation=row['generation'],
                         terminal=row['terminal'],read_GB=row['read_GB'],
                         same_process=bool(process and process['start_ticks']==launch['start_ticks'] and process['state']!='Z'),
                         process_state=process['state'] if process else None,
                         finished_steps=list(row['steps'])))
    print(json.dumps(dict(at=stamp,runs=runs)),flush=True)
    if any(r['terminal'] or r['phase'] not in ('preflight a','preflight c') for r in runs):break
    if index+1<iterations:time.sleep(50)
