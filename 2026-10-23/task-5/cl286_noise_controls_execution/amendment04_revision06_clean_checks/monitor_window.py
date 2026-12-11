"""Current-task monitoring only; no scheduler or recurring automation is installed."""
import base64,json,sys,time
from pathlib import Path
from remote import C,execute
iterations=int(sys.argv[1]) if len(sys.argv)>1 else 5
# Optional arguments: controller label, explicit run ID, phases to keep watching.
# Select one run so a completed earlier rehearsal cannot terminate a later watch.
state_path=C/'WORKING_STATE.json'
selected_run=sys.argv[3] if len(sys.argv)>3 else json.loads(state_path.read_bytes()).get('current_run_id') if state_path.exists() else None
phase_letters=sys.argv[4] if len(sys.argv)>4 else 'ac'
if not phase_letters or not set(phase_letters)<=set('abcdefghij'):
    raise ValueError('watch phases must be preflight step letters')
wait_phases={'preflight '+key for key in phase_letters}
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
    # Observation only: allow slow metadata I/O; candidate RPC deadlines stay unchanged.
    raw=execute('light_'+stamp,(C/'light_observe.py').read_text(encoding='utf-8'),timeout=180)
    observation=json.loads(raw);runs=[]
    selected=[row for row in observation['runs'] if selected_run is None or row['run_id']==selected_run]
    if selected_run is not None and not selected:
        raise ValueError('selected run is absent from the real observation: '+selected_run)
    for row in selected:
        process,launch=row['process'],row['launch']
        runs.append(dict(run_id=row['run_id'],phase=row['phase'],generation=row['generation'],
                         terminal=row['terminal'],read_GB=row['read_GB'],
                         same_process=bool(process and process['start_ticks']==launch['start_ticks'] and process['state']!='Z'),
                         process_state=process['state'] if process else None,
                         finished_steps=list(row['steps'])))
    print(json.dumps(dict(at=stamp,runs=runs,controller=controller_status())),flush=True)
    if any(r['terminal'] or r['phase'] not in wait_phases for r in runs):break
    if index+1<iterations:time.sleep(50)
