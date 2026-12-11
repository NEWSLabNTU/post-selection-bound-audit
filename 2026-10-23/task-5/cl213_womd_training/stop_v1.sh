nvidia-smi
set -eu
python3 - <<'PY'
import pathlib,os,json,datetime
B=pathlib.Path('/home/thsxw/womd_training/cl213')
expected={180899:'formal_scheduler.py',182535:'womd-s20261006-v1/job_formal_local.py',182999:'womd-s20261006-v1/train_entry.py',357859:'womd-s20261007-v1/job_formal_local.py',357949:'womd-s20261007-v1/train_entry.py'}
rows=[]
for pid,needle in expected.items():
 p=pathlib.Path('/proc')/str(pid);cmd=(p/'cmdline').read_bytes().replace(b'\0',b' ').decode();cwd=os.readlink(p/'cwd')
 assert p.stat().st_uid==os.getuid() and str(B)+'/'+needle in cmd,(pid,cmd,cwd)
 rows.append(dict(pid=pid,cmd=cmd,cwd=cwd))
for seed in (20261006,20261007):
 root=B/('womd-s%d-v1'%seed)/'runtime'/('womd-s%d-v1'%seed)
 assert not list(root.glob('checkpoints/*.ckpt')),'EPOCH_ALREADY_ENDED_USE_CONTROL_STOP'
(B/'restart_stop_precheck.json').write_text(json.dumps(dict(at=datetime.datetime.now().astimezone().isoformat(),processes=rows),indent=2));print(json.dumps(rows))
PY
p=180899
kill -TERM "$p"
for p in 182535 357859 182999 357949; do
 kill -TERM "$p"
done
python3 - <<'PY'
import pathlib,time,json,datetime
B=pathlib.Path('/home/thsxw/womd_training/cl213');pending=[180899,182535,357859,182999,357949];rows=[]
for i in range(45):
 for pid in pending[:]:
  p=pathlib.Path('/proc')/str(pid)/'stat'
  if not p.exists() or p.read_text().split(') ')[1].startswith('Z'):
   rows.append(dict(pid=pid,method='SIGTERM',exit_observed_at=datetime.datetime.now().astimezone().isoformat()));pending.remove(pid)
 if not pending:break
 time.sleep(1)
(B/'restart_stop_result.json').write_text(json.dumps(dict(exited=rows,pending=pending),indent=2));print(json.dumps(dict(exited=rows,pending=pending)));assert not pending
for seed in (20261006,20261007):
 p=B/('womd-s%d-v1'%seed);dest=B/(p.name+'_VOID_data_order_seed');assert not dest.exists();p.rename(dest)
print('VOID_DIRECTORIES_PRESERVED')
PY
nvidia-smi
