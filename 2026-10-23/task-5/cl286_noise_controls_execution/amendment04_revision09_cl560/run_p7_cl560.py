"""One approved P7 run only, with pre-run inventory and retained stdout/stderr."""
from pathlib import Path
import datetime,hashlib,json,subprocess,traceback
C=Path(__file__).resolve().parent;B=C.parent;R=C/'records';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):
    with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
scripts={str(p):sha(p) for p in C.glob('*.py')};save('p7.before.json',dict(at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),scripts=scripts));rc=1
ssh=[r'C:\Windows\System32\OpenSSH\ssh.exe','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=30','thsxw@10.4.42.241']
py='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
def call(label,cmd,data=None):
    save(label+'.argv.json',dict(argv=ssh+[cmd],input_sha256=None if data is None else hashlib.sha256(data).hexdigest()))
    with (R/(label+'.stdout.txt')).open('xb') as out,(R/(label+'.stderr.txt')).open('xb') as err:
        done=subprocess.run(ssh+[cmd],input=data,stdout=out,stderr=err)
    save(label+'.exit.json',dict(rc=done.returncode));assert done.returncode==0,(label,done.returncode)
try:
    call('p7_nvidia','nvidia-smi')
    cmd='nice -n 19 ionice -c2 -n7 env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 '+py+' -B -'
    call('p7_inventory',cmd,(C/'p7_before_query.py').read_bytes())
    inventory=json.loads((R/'p7_inventory.stdout.txt').read_bytes());expected=json.loads((B/'amendment04_revision09_cl558_retry/records/p2_r1_build_metadata.json').read_bytes())
    save('P7_BEFORE_INVENTORY.json',inventory)
    assert inventory['new_root_exists'] is False
    assert inventory['binding_sha256']==expected['bindings_sha256']
    call('p7_run',cmd,(C/'p7_upload_cl560.py').read_bytes())
    call('p7_collection',cmd,(C/'p7_collect_query.py').read_bytes())
    record=json.loads((R/'p7_collection.stdout.txt').read_bytes())
    result=record['P7_RESULT.json']['value'];timing=record['P7_TIMING.json']['value']
    assert result['passed'] is True and timing['completed'] and timing['identity_completed']
    for remote,local in [('p7_remote_case.py','p7_remote_case_cl560.py'),('p7_guard_overlay.py','p7_guard_overlay.py'),('p7_production_tail.py','p7_production_tail.py')]:assert record[remote]['sha256']==sha(C/local)
    save('P7_RESULT.json',result);save('P7_TIMING.json',timing);save('P7_ALLOWED_READS.json',record['P7_ALLOWED_READS.jsonl']['value']);save('P7_EFFECTIVE_BINDING_INVENTORY.json',record['P7_BINDING_INVENTORY.json']['value']);rc=0
except BaseException:
    with (R/'p7_first_error.txt').open('x',encoding='utf-8') as f:f.write(traceback.format_exc())
    raise
finally:
    after={p:sha(Path(p)) for p in scripts};save('p7.after.json',dict(at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),rc=rc,scripts=after,unchanged=scripts==after));assert scripts==after
print(json.dumps(dict(rc=rc,checks=len(result['checks']),identity_seconds=timing['identity_seconds'],summary_seconds=timing['summary_tail_seconds'],peak_rss_bytes=result['peak_rss_bytes'])))
