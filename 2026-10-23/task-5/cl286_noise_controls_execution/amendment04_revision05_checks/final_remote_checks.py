from pathlib import Path
import base64,hashlib,json,shlex,subprocess,zlib
C=Path(__file__).resolve().parent;T=C.parent
cfg=json.loads((T/'amendment04/config.json').read_bytes())
script=r'''
from pathlib import Path
import hashlib,json,os,subprocess,sys,time
root=Path('/home/thsxw/cl131/cl286_rehearsal241_01')
sys.path.insert(0,str(root/'amendment04'))
import cl286_truth as truth
records=[]
for path in sorted((root/'preflight_runs').glob('*/launch.json')):
    launch=json.loads(path.read_bytes())
    directory=path.parent
    report_path=directory/'PREFLIGHT.json'
    report=json.loads(report_path.read_bytes()) if report_path.exists() else None
    records.append(dict(run_id=launch['run_id'],pid=launch['pid'],same_process=truth.same_process(launch),
        group_present=truth.group_present(launch),starter_present=truth.starter_present(directory,launch),
        h_attempts_exist=(directory/'h_attempts').exists(),
        role_actual_markers=[str(p.relative_to(root)) for p in directory.rglob('*.actual.json')],
        sentinel_calls=None if report is None else report.get('truth_sentinel_calls'),
        report_exists=report is not None,
        receipt_files=[str(p.relative_to(root)) for p in (directory/'journal').glob('*.receipt.json')],
        ack_files=[str(p.relative_to(root)) for p in (directory/'journal').glob('*.ack.json')]))
files=[dict(path=p.relative_to(root).as_posix(),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(root.rglob('*')) if p.is_file()]
gpu=subprocess.run(['nvidia-smi'],capture_output=True,text=True)
print(json.dumps(dict(at=time.time(),root=str(root),runs=records,inventory=files,
    source_sha256={name:hashlib.sha256((root/'amendment04'/name).read_bytes()).hexdigest() for name in ('cl286_controller.py','cl286_truth.py','cl286_preflight.py','cl286_runtime.py','config.json')},
    gpu_final=dict(rc=gpu.returncode,stdout=gpu.stdout,stderr=gpu.stderr),remote_files_deleted_by_operator=0)))
'''
payload=base64.b64encode(zlib.compress(script.encode())).decode()
command=shlex.join(['ionice','-c','3','nice','-n','19',cfg['launch']['python'],'-B','-c',"import base64,zlib;exec(compile(zlib.decompress(base64.b64decode("+repr(payload)+")),'<final-rehearsal-metadata>','exec'))"])
argv=[cfg['desktop']['ssh'],'-n','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=20',cfg['desktop']['target'],command]
r=subprocess.run(argv,capture_output=True,timeout=60)
(C/'FINAL_REMOTE_CHECKS.json').write_bytes(r.stdout)
(C/'FINAL_REMOTE_CHECKS.stderr.txt').write_bytes(r.stderr)
assert r.returncode==0,r.stderr
v=json.loads(r.stdout)
assert all(not row['same_process'] and not row['group_present'] and not row['starter_present'] for row in v['runs'])
assert all(not row['h_attempts_exist'] and not row['role_actual_markers'] for row in v['runs'])
for name in ('cl286_controller.py','cl286_truth.py','cl286_preflight.py','cl286_runtime.py'):
    assert v['source_sha256'][name]==hashlib.sha256((T/'amendment04'/name).read_bytes()).hexdigest()
print(json.dumps(dict(runs=v['runs'],inventory_files=len(v['inventory']),remote_retained=True,all_rehearsal_processes_stopped=True)))
