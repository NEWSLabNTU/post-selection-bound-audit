"""Run only for the explicitly selected synthetic run 3, after desktop cut and attach.

Create a genuine interrupted state using signals to recorded, owned processes;
never fabricate terminal/receipt/step records or change continuation eligibility.
"""
from pathlib import Path
import json,os,signal,sys,time,uuid
ROOT=Path('/home/thsxw/cl131/cl286_rehearsal241_02')
sys.path.insert(0,str(ROOT/'amendment04'))
import cl286_truth as truth

def stop_h(run_id):
    if not isinstance(run_id,str) or not run_id.startswith('20') or '/' in run_id:
        raise ValueError('explicit rehearsal run ID required')
    directory=ROOT/'preflight_runs'/run_id
    launch=json.loads((directory/'launch.json').read_bytes())
    heartbeat=json.loads((directory/'heartbeat.json').read_bytes())
    if (launch['mode']!='preflight' or launch['run_id']!=run_id or
            launch['uid']!=os.getuid() or launch['session']!=launch['pid'] or
            heartbeat['phase']!='preflight h' or (directory/'h.json').exists() or
            (directory/'terminal.json').exists() or
            list((directory/'journal').glob('*.receipt.json')) or
            not list((directory/'h_attempts').glob('*/rehearsal/SYNTHETIC_NOT_RESULTS.txt'))):
        raise ValueError('not an uncompleted synthetic h with no published receipt')
    if not truth.same_process(launch) or not truth.group_present(launch):
        raise ValueError('original process/session not proven alive')
    owned=[]
    for path in truth.process_paths():
        row=truth.process_identity(int(path.name),include_command=False)
        if row is None or row.get('session')!=launch['session']:continue
        if row.get('uid')!=os.getuid() or row.get('state')=='unknown':
            raise ValueError('unowned/unreadable member of selected session')
        if row['state']=='Z':continue
        env=(path/'environ').read_bytes().split(b'\0')
        if ('CL286_RUN_OWNER='+launch['owner_token']).encode() not in env:
            raise ValueError('member lacks exact owner token')
        row=truth.process_identity(row['pid'],include_command=True)
        if 'nvidia-cuda-mps-server' in row.get('command',''):
            raise ValueError('forbidden process')
        owned.append(row)
    if not any(row['pid']==launch['pid'] for row in owned):
        raise ValueError('leader absent from ownership set')
    # Last eligibility check immediately before signalling. Leader first prevents its
    # ordinary child-failure handler from manufacturing a genuinely failed h result.
    if (directory/'h.json').exists() or (directory/'terminal.json').exists():
        raise ValueError('h finished before the controlled interruption')
    owned.sort(key=lambda row:row['pid']!=launch['pid'])
    folder=ROOT/'engineering_cuts';folder.mkdir(exist_ok=True)
    record=folder/(run_id+'-'+uuid.uuid4().hex+'.json')
    proof=dict(at=truth.now(),purpose='run3 genuine synthetic interruption before documented continue',
               launch=launch,heartbeat=heartbeat,owned_processes=owned,signals=[],other_user_signals=0)
    record.write_text(json.dumps(proof,sort_keys=True,indent=2)+'\n')
    for row in owned:
        if truth.same_process(row):
            os.kill(row['pid'],signal.SIGTERM)
            proof['signals'].append(dict(pid=row['pid'],start_ticks=row['start_ticks'],signal='SIGTERM'))
    deadline=time.monotonic()+10
    while time.monotonic()<deadline and any(truth.same_process(row) for row in owned):time.sleep(.2)
    proof['remaining']=[row for row in owned if truth.same_process(row)]
    proof['after_same_process']=truth.same_process(launch)
    proof['after_group_present']=truth.group_present(launch)
    proof['terminal_exists']=(directory/'terminal.json').exists()
    record.with_name(record.stem+'.after.json').write_text(json.dumps(proof,sort_keys=True,indent=2)+'\n')
    print(json.dumps(proof))

if 'RUN_ID' not in globals():raise ValueError('RUN_ID must be supplied explicitly; nothing stopped')
stop_h(RUN_ID)
