from pathlib import Path
import base64,json,shlex,subprocess,zlib
C=Path(__file__).resolve().parent;T=C.parent
cfg=json.loads((T/'amendment04/config.json').read_bytes())
script=r'''
from pathlib import Path
import json,os,signal,sys,time
root=Path('/home/thsxw/cl131/cl286_rehearsal241_01')
run_id='20261120T173533-1795167333736308800'
directory=root/'preflight_runs'/run_id
sys.path.insert(0,str(root/'amendment04'))
import cl286_truth as truth
record=json.loads((directory/'launch.json').read_bytes())
assert record['pid']==1452416 and record['start_ticks']=='553184838'
assert record['owner_token']=='bef56ebcbc05f498262496119d1b6d962c0f7a513534b6fb62f6d67dd997db6a'
actual=truth.process_identity(record['pid'])
assert actual and actual['uid']==os.getuid() and truth.same_process(record)
assert actual['session']==record['session']==record['pid']
assert str(root/'amendment04/cl286_truth.py') in actual['command'] and run_id in actual['command']
assert record['freeze_sha256'] in actual['command'] and record['bindings_sha256'] in actual['command']
environment=truth.process_metadata(actual,'environ').split(b'\0')
assert ('CL286_RUN_OWNER='+record['owner_token']).encode() in environment
heartbeat=json.loads((directory/'heartbeat.json').read_bytes())
assert heartbeat['phase']=='preflight a', 'Do not stop an unreviewed phase/process tree'
members=[]
for entry in truth.process_paths():
    row=truth.process_identity(int(entry.name),include_command=False)
    if row is not None and row.get('session')==record['session'] and row['state']!='Z':members.append(row)
assert [r['pid'] for r in members]==[record['pid']], 'unexpected child: record/review before signalling'
note=dict(reason='Production persist_role_result would write synthetic h continuation payload into bound production DATA; stop before h',
          signal='SIGTERM',pid=record['pid'],verified_identity=actual,owner_token=record['owner_token'],
          phase=heartbeat['phase'],other_processes_signalled=[],at=time.time())
(root/'STOP_BEFORE_UNISOLATED_H.json').write_text(json.dumps(note,indent=2)+'\n')
os.kill(record['pid'],signal.SIGTERM)
for attempt in range(100):
    if not truth.same_process(record):break
    time.sleep(.1)
note['process_alive_after_wait']=truth.same_process(record)
note['group_present_after_wait']=truth.group_present(record)
(root/'STOP_BEFORE_UNISOLATED_H_RESULT.json').write_text(json.dumps(note,indent=2)+'\n')
print(json.dumps(note))
'''
payload=base64.b64encode(zlib.compress(script.encode())).decode()
command=shlex.join(['ionice','-c','3','nice','-n','19',cfg['launch']['python'],'-B','-c',"import base64,zlib;exec(compile(zlib.decompress(base64.b64decode("+repr(payload)+")),'<stop-owned-affected-run>','exec'))"])
argv=[cfg['desktop']['ssh'],'-n','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=20',cfg['desktop']['target'],command]
(C/'STOP_OWN_RUN_COMMAND.json').write_text(json.dumps(dict(argv=argv),indent=2)+'\n',encoding='utf-8')
r=subprocess.run(argv,capture_output=True,timeout=40)
(C/'STOP_OWN_RUN_RESULT.json').write_bytes(r.stdout)
(C/'STOP_OWN_RUN.stderr.txt').write_bytes(r.stderr)
assert r.returncode==0,r.stderr.decode(errors='replace')
print(r.stdout.decode())
