"""Render the submit-and-readback script of one seed-07/08 recovery attempt after its stage call (r1, 2026-12-07 21:0x).

usage: python -B make_s0708_launch.py FACTS_JSON STAGE_CALL_N
Reads <here>/<tag>/ (the rendered driver) and the stage call's saved stdout (ssh_log/<N>_10.4.42.241/stdout.txt):
the CL829_S0708_FILES line gives the receipt, whose digest and jobs are bound into the script. Writes
<here>/<tag>/launch_verify_<tag>.sh (exclusive create) and prints its SHA-256. Sends nothing.

The script, on 241: checks the receipt and driver digests, that the failed attempt exited non-zero, that the new work
root and submission record do not exist and that no process of this task runs; submits the driver detached (as
recovery16/launch_resume16.sh); then waits up to 1200 s for at least 8 batches of the new attempt and reads back the
first and last step rows, the run record's bindings, the resume events and the GPU/CPU/I-O state. It sends no signal.
"""
import base64
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = next(p for p in HERE.parents if (p / 'cl131_post_seed2_tools').is_dir())


def main():
    facts = json.loads(Path(sys.argv[1]).read_bytes())
    n = sys.argv[2]
    tag, seed = facts['tag'], facts['seed']
    folder = HERE / tag if len(sys.argv) < 4 else Path(sys.argv[3])   # third argument: self-test folder only
    driver_name = 'run_seeds_%s.py' % tag
    driver_sha = hashlib.sha256((folder / driver_name).read_bytes()).hexdigest()
    stdout = T5 / ('cl131_post_seed2_tools/phase_b/ssh_log/%04d_10.4.42.241/stdout.txt' % int(n)) if n.isdecimal() else Path(n)
    text = stdout.read_text(encoding='utf-8')
    line, = [l for l in text.splitlines() if l.startswith('CL829_S0708_FILES ')]
    returned = {f['name']: f for f in json.loads(line.split(' ', 1)[1])}
    receipt_raw = base64.b64decode(returned['TARGET_NAS_PARSE_RECEIPT.json']['base64'])
    receipt_sha = hashlib.sha256(receipt_raw).hexdigest()
    assert receipt_sha == returned['TARGET_NAS_PARSE_RECEIPT.json']['sha256']
    jobs = json.loads(receipt_raw)
    assert [j['seed'] for j in jobs] == [seed] + facts['later_seeds']
    job = jobs[0]
    identity = 'cl829-mtr-womd-s%d-a%04d' % (seed, facts['new_attempt'])
    if job['mode'] == 'resume':
        first_epoch, first_step, rng_epoch = job['resume']['epoch'] + 1, job['resume']['global_step'], job['resume']['epoch']
    else:
        first_epoch, first_step, rng_epoch = 1, 0, None
    watched = ['%s/entry_evo/train_entry.py' % facts['old_package'], '%s/entry_evo/train_entry.py' % facts['package'],
               '%s/%s' % (facts['old_control'], facts['old_driver']), '%s/%s' % (facts['control'], driver_name)]
    values = {'root': '/home/thsxw/mtr_formal_241', 'package': facts['package'], 'control': facts['control'],
              'work': facts['work'], 'old_work': facts['old_work'], 'seeddir': 's%d' % seed, 'receipt_sha': receipt_sha,
              'driver': driver_name, 'driver_sha': driver_sha, 'watched': watched, 'identity': identity,
              'config_sha': job['config']['sha256'], 'binding_sha': job['binding_config_sha256'],
              'first_epoch': first_epoch, 'first_step': first_step, 'rng_epoch': rng_epoch, 'tag': tag,
              'later': facts['later_seeds']}
    script = '''set -euo pipefail
umask 077
/usr/bin/python3 -I -S -B - <<'CL829_S0708_SUBMIT'
import hashlib,json,os,subprocess
from datetime import datetime,timezone
from pathlib import Path
root=Path(%(root)r);package=root/%(package)r;control=root/%(control)r
receipt=package/'TARGET_NAS_PARSE_RECEIPT.json';receipt_sha=%(receipt_sha)r
assert hashlib.sha256(receipt.read_bytes()).hexdigest()==receipt_sha
assert json.loads((root/%(old_work)r/%(seeddir)r/'exit.json').read_bytes())['exit_code']!=0
assert not (root/%(work)r).exists()
script=control/%(driver)r
assert hashlib.sha256(script.read_bytes()).hexdigest()==%(driver_sha)r
assert not (control/'serial_submission.json').exists()
watched=[str(root/n) for n in %(watched)r]
found=[]
for p in Path('/proc').iterdir():
    if not p.name.isdecimal():continue
    try:
        if p.stat().st_uid!=os.getuid():continue
        args=[a.decode('utf8','replace') for a in (p/'cmdline').read_bytes().split(b'\\0') if a]
        if any(a in watched for a in args):found.append(int(p.name))
    except (FileNotFoundError,ProcessLookupError):continue
assert not found,found
with (control/'serial_stdout.txt').open('xb') as out,(control/'serial_stderr.txt').open('xb') as err:
    process=subprocess.Popen(['/usr/bin/python3','-I','-S','-B',str(script),receipt_sha],cwd='/home/thsxw',stdin=subprocess.DEVNULL,stdout=out,stderr=err,start_new_session=True)
record={'observed_utc':datetime.now(timezone.utc).isoformat(),'pid':process.pid,'script':str(script),'script_sha256':%(driver_sha)r,'parse_receipt_sha256':receipt_sha,'scope':'seed-07/08 recovery %(tag)s under the user standing rule of 2026-12-07 19:4x'}
with (control/'serial_submission.json').open('x') as f:json.dump(record,f,indent=2,sort_keys=True)
print('CL829_S0708_SUBMITTED',json.dumps(record,sort_keys=True))
CL829_S0708_SUBMIT
echo CL829_S0708_SUBMIT_DONE
/usr/bin/python3 -I -S -B - <<'CL829_S0708_VERIFY'
import json,time
from datetime import datetime,timezone
from pathlib import Path
root=Path(%(root)r);work=root/%(work)r;seeddir=%(seeddir)r
out=root/'runs'/%(identity)r;deadline=time.monotonic()+1200
def read(p):return json.loads(p.read_bytes()) if p.is_file() else None
def lastrow(p):
    with p.open('rb') as f:f.seek(max(0,p.stat().st_size-8192));return json.loads(f.read().splitlines()[-1])
while True:
    failure=read(work/seeddir/'exit.json')
    if failure:raise RuntimeError('Recovery child exited; preserve and inspect: '+json.dumps(failure))
    if read(work/'serial_exit.json'):raise RuntimeError('Driver ended: '+json.dumps(read(work/'serial_exit.json')))
    paths=list((out/'runs').glob('*/step_log_rank0.jsonl')) if (out/'runs').is_dir() else []
    if len(paths)==1 and paths[0].stat().st_size:
        step=lastrow(paths[0])
        if step['batch_idx']>=7:
            assert step['epoch']==%(first_epoch)d and step['global_step']>=%(first_step)d,step
            break
    if time.monotonic()>deadline:raise TimeoutError('No qualified progress yet (the driver may still wait for GPU memory); retain and inspect')
    time.sleep(20)
run=paths[0].parent;record=read(run/'run_record.json');launch=read(work/seeddir/'launch.json')
events=[json.loads(l) for l in (run/'run_events.jsonl').read_bytes().splitlines()]
assert record['binding_config_sha256']==%(binding_sha)r
assert record['config_file_sha256']==launch['config_sha256']==%(config_sha)r
rng=%(rng_epoch)r
assert rng is None or any(e.get('kind')=='rng_restored' and e['at_completed_epoch']==rng for e in events)
with paths[0].open('rb') as f:first=json.loads(f.readline())
assert first['epoch']==%(first_epoch)d and first['global_step']==%(first_step)d,first
proc=Path('/proc')/str(launch['pid']);fields=(proc/'stat').read_text().rsplit(')',1)[1].split()
assert fields[19]==str(launch['start_ticks'])
result={'observed_utc':datetime.now(timezone.utc).isoformat(),'launch':launch,'first_step':first,'last_step':step,
    'step_age_seconds':time.time()-paths[0].stat().st_mtime,'serial_launch':read(work/'serial_launch.json'),
    'admission':read(work/seeddir/'admission.json'),'serial_exit':read(work/'serial_exit.json'),'native_end':read(run/'run_end_record.json'),
    'binding_config_sha256_equal':True,'config_sha256_equal':True,'native_process_state':fields[0],
    'process_io':(proc/'io').read_text(),'replica':record['values']['mtr']['replica'],
    'recovery_events':[e for e in events if e.get('kind') in ('parent_chain_verified','rng_restored') or e.get('kind','').startswith('nas_')],
    'later_seeds_launched':{str(s):(work/('s'+str(s))/'launch.json').is_file() for s in %(later)r}}
print('CL829_CUDA_READBACK',json.dumps(result,sort_keys=True))
CL829_S0708_VERIFY
date -Iseconds
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
vmstat 1 2
echo CL829_S0708_VERIFY_END
''' % values
    target = folder / ('launch_verify_%s.sh' % tag)
    with target.open('xb') as handle:
        handle.write(script.encode('utf-8'))
    print(hashlib.sha256(script.encode('utf-8')).hexdigest(), target.name)


if __name__ == '__main__':
    main()
