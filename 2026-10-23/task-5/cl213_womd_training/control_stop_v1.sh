nvidia-smi
set -eu
python3 - <<'PY'
import pathlib,os,json,datetime
B=pathlib.Path('/home/thsxw/womd_training/cl213');expected={180899:'formal_scheduler.py',182535:'womd-s20261006-v1/job_formal_local.py',182999:'womd-s20261006-v1/train_entry.py',357859:'womd-s20261007-v1/job_formal_local.py',357949:'womd-s20261007-v1/train_entry.py'};rows=[]
for pid,needle in expected.items():
 p=pathlib.Path('/proc')/str(pid);cmd=(p/'cmdline').read_bytes().replace(b'\0',b' ').decode();cwd=os.readlink(p/'cwd');assert p.stat().st_uid==os.getuid() and str(B)+'/'+needle in cmd,(pid,cmd,cwd);rows.append(dict(pid=pid,cmd=cmd,cwd=cwd))
(B/'restart_stop_precheck.json').write_text(json.dumps(dict(at=datetime.datetime.now().astimezone().isoformat(),processes=rows),indent=2));print(json.dumps(rows))
PY
p=180899
kill -TERM "$p"
python3 - <<'PY'
import pathlib,json,datetime,time
B=pathlib.Path('/home/thsxw/womd_training/cl213');time.sleep(1);p=pathlib.Path('/proc/180899/stat');assert not p.exists() or p.read_text().split(') ')[1].startswith('Z')
rows=[dict(pid=180899,method='SIGTERM',exit_observed_at=datetime.datetime.now().astimezone().isoformat())]
for seed in (20261006,20261007):
 name='womd-s%d-v1'%seed;d=B/name;root=d/'runtime'/name
 lineage=[json.loads(x) for x in (root/'RUN_LINEAGE.jsonl').read_text().splitlines()];first=lineage[0]
 print('LINEAGE_IDENTITY',json.dumps(first))
 request=dict(schema='cl99-stop-request-v1',run_identity=name,run_id=first['run_id'],branch_id=first['branch_id'],request_id='CL213-supp01-20261115-1826')
 with (d/'control/stop_request.json').open('x') as f:json.dump(request,f)
 rows.append(dict(seed=seed,method='native_control_stop',requested_at=datetime.datetime.now().astimezone().isoformat(),request=request))
(B/'restart_stop_requested.json').write_text(json.dumps(rows,indent=2));print('STOP_REQUESTED',json.dumps(rows))
PY
