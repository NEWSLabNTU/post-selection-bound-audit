"""Current-task monitoring only; no scheduler or recurring automation is installed."""
import base64,json,sys,time
from pathlib import Path
from remote import C,execute
iterations=int(sys.argv[1]) if len(sys.argv)>1 else 5
def controller_status():
    state=C/'WORKING_STATE.json'
    label=sys.argv[2] if len(sys.argv)>2 else json.loads(state.read_bytes()).get('controller_label') if state.exists() else None
    if label is None:return None
    folder=C/'controller_jobs'/label
    result=folder/'exit.json'
    return dict(label=label,exit=json.loads(result.read_bytes()) if result.exists() else None)
for index in range(iterations):
    stamp=time.strftime('%Y%m%dT%H%M%S')
    controller=controller_status()
    if controller and controller['exit'] is not None:
        print(json.dumps(dict(at=stamp,controller=controller,monitor_stopped='controller exited')),flush=True)
        break
    raw=execute('light_'+stamp,(C/'light_observe.py').read_text(encoding='utf-8'))
    observation=json.loads(raw);runs=[]
    for row in observation['runs']:
        process,launch=row['process'],row['launch']
        runs.append(dict(run_id=row['run_id'],phase=row['phase'],generation=row['generation'],
                         terminal=row['terminal'],read_GB=row['read_GB'],
                         same_process=bool(process and process['start_ticks']==launch['start_ticks'] and process['state']!='Z'),
                         process_state=process['state'] if process else None,
                         finished_steps=list(row['steps'])))
    print(json.dumps(dict(at=stamp,runs=runs,controller=controller_status())),flush=True)
    if any(r['terminal'] or r['phase'] not in ('preflight a','preflight c') for r in runs):break
    if index+1<iterations:time.sleep(50)
