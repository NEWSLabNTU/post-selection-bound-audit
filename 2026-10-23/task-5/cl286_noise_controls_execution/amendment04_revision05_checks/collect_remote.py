from pathlib import Path
from datetime import datetime,timezone
import base64,json,shlex,subprocess,zlib
C=Path(__file__).resolve().parent;T=C.parent
cfg=json.loads((T/'amendment04/config.json').read_bytes())
payload=base64.b64encode(zlib.compress((C/'observe_remote.py').read_bytes())).decode()
script="import base64,zlib;exec(compile(zlib.decompress(base64.b64decode("+repr(payload)+")),'<real-proc-observation>','exec'))"
argv=[cfg['desktop']['ssh'],'-n','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=20',cfg['desktop']['target'],shlex.join(['ionice','-c','3','nice','-n','19',cfg['launch']['python'],'-B','-c',script])]
stamp=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S_%fZ')
folder=C/'remote_observations';folder.mkdir(exist_ok=True)
r=subprocess.run(argv,capture_output=True,timeout=60)
(folder/(stamp+'.stderr.txt')).write_bytes(r.stderr)
assert r.returncode==0,r.stderr.decode(errors='replace')
(folder/(stamp+'.json')).write_bytes(r.stdout)
data=json.loads(r.stdout)
summary=dict(file=str(folder/(stamp+'.json')),process_count=data['process_count'],unreadable=data['unreadable_basic_metadata'],runs={})
for run_id,run in data['runs'].items():
    destination=C/'remote_evidence'/run_id;destination.mkdir(parents=True,exist_ok=True)
    decoded={}
    for name,record in run['files'].items():
        raw=base64.b64decode(record['body_base64']);p=destination/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(raw)
        if name.endswith('.json'):decoded[name]=json.loads(raw)
    (destination/'run.log.tail.txt').write_text(run.get('run_log_tail',''),encoding='utf-8')
    summary['runs'][run_id]=dict(heartbeat=decoded.get('heartbeat.json'),terminal=decoded.get('terminal.json'),
        steps={k:decoded[k+'.json'].get('status') for k in 'abcdefghij' if k+'.json' in decoded},
        ownership={k:run['ownership'].get(k) for k in ('actual_identity','same_process','group_present','starter_present','nice','io_priority')},
        launch_generation=run['ownership'].get('launch_identity',{}).get('generation'),
        io=run['ownership'].get('io_counters'))
print(json.dumps(summary))
