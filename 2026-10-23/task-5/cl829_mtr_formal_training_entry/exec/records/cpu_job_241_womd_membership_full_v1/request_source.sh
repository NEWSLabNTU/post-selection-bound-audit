nvidia-smi || exit $?
cd /home/thsxw/mtr_formal_241 || exit $?
env CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=20261201 nice -n 19 ionice -c3 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'CL829_CPU_JOB'
import base64, contextlib, hashlib, json, os, subprocess, sys, traceback
from datetime import datetime, timezone
from pathlib import Path
task = Path('/home/thsxw/mtr_formal_241')
if task.resolve(strict=True) != task or os.environ.get('CUDA_VISIBLE_DEVICES') != '' or os.nice(0) != 19:
    raise ValueError('Wrong CPU task domain or priority')
if subprocess.check_output(['ionice', '-p', str(os.getpid())], text=True).strip() != 'idle':
    raise ValueError('CPU job requires idle-class I/O')
jobs = task / 'jobs'
jobs.mkdir(exist_ok=True)
control = jobs / 'womd_membership_full_v1'
control.mkdir()
program = base64.b64decode('aW1wb3J0IGhhc2hsaWIsIGpzb24sIHN5cwpmcm9tIHBhdGhsaWIgaW1wb3J0IFBhdGgKc3RhZ2UgPSBQYXRoKCcvaG9tZS90aHN4dy9tdHJfZm9ybWFsXzI0MS9tZW1iZXJzaGlwX2J1aWxkX3YxJykKZXhwZWN0ZWQgPSB7J3JlZmVyZW5jZV9vcmRlci5weSc6ICc2ZjlhZjE5OGQ0N2U3NzljODM1ZTVjOWQyNGMwNDIzZWU0Njg1ODM2YTkxNjhkMDQ5ZTlkNjhjNmM1MWY4ZWVlJywKICAgICAgICAgICAgJ2J1aWxkX21lbWJlcnNoaXAucHknOiAnMDVkN2U3OTUzZjY3ZTY4ZDI4ZTk5M2Y5NTBmZWUyNzJmNWJmZTFkZGYyYTgzOWM2OWU4MjdhNDVlZjNjYTY2NSd9CmZvciBuYW1lLCBkaWdlc3QgaW4gZXhwZWN0ZWQuaXRlbXMoKToKICAgIGlmIGhhc2hsaWIuc2hhMjU2KChzdGFnZSAvIG5hbWUpLnJlYWRfYnl0ZXMoKSkuaGV4ZGlnZXN0KCkgIT0gZGlnZXN0OgogICAgICAgIHJhaXNlIFZhbHVlRXJyb3IoJ01hcHBpbmcgc291cmNlIGNoYW5nZWQgYWZ0ZXIgcHJlcGFyYXRpb24nKQpzcGVjID0gc3RhZ2UgLyAnd29tZF9tZW1iZXJzaGlwX3NwZWMuanNvbicKaWYgaGFzaGxpYi5zaGEyNTYoc3BlYy5yZWFkX2J5dGVzKCkpLmhleGRpZ2VzdCgpICE9ICdlOWE4M2MyMGIxMjg5MGM0MWU5NzVjMGRhOTc4ZmYzMjhhNWU3MjVjNDBmYTY0N2ZiMWU3ODI0OGE4ZGFhMTYzJzoKICAgIHJhaXNlIFZhbHVlRXJyb3IoJ1RoZSBwcmVwYXJlZCBmdWxsIG1hcHBpbmcgaW5wdXQgc3BlYyBjaGFuZ2VkJykKcHJpbnQoJ01FTUJFUlNISVBfU1BFQ19TSEEyNTYnLCAnZTlhODNjMjBiMTI4OTBjNDFlOTc1YzBkYTk3OGZmMzI4YTVlNzI1YzQwZmE2NDdmYjFlNzgyNDhhOGRhYTE2MycsIGZsdXNoPVRydWUpCnN5cy5wYXRoLmluc2VydCgwLCBzdHIoc3RhZ2UpKQpmcm9tIGJ1aWxkX21lbWJlcnNoaXAgaW1wb3J0IGFzc2VydF9jcHVfcHJpb3JpdHksIGZyZWV6ZQphc3NlcnRfY3B1X3ByaW9yaXR5KCkKb3V0cHV0ID0gUGF0aCgnL2hvbWUvdGhzeHcvbXRyX2Zvcm1hbF8yNDEvbWVtYmVyc2hpcF92MScpCmZyZWV6ZShqc29uLmxvYWRzKHNwZWMucmVhZF9ieXRlcygpKSwgb3V0cHV0KQpwcmludCgnTUVNQkVSU0hJUF9DT01QTEVURV9GSUxFX1NIQTI1NicsIGhhc2hsaWIuc2hhMjU2KChvdXRwdXQgLyAnY29tcGxldGUuanNvbicpLnJlYWRfYnl0ZXMoKSkuaGV4ZGlnZXN0KCksIGZsdXNoPVRydWUpCg==', validate=True)
if hashlib.sha256(program).hexdigest() != '030f7997890327547d311ed58db75f14edeb44489b2532d1aef11a182fd54a62':
    raise ValueError('CPU program transfer digest differs')
record = {'pid': os.getpid(), 'host': '241', 'tag': 'womd_membership_full_v1', 'program_sha256': '030f7997890327547d311ed58db75f14edeb44489b2532d1aef11a182fd54a62',
          'started_utc': datetime.now(timezone.utc).isoformat()}
with (control / 'start.json').open('x', encoding='utf-8') as handle:
    json.dump(record, handle, sort_keys=True)
with (control / 'stdout.txt').open('x', encoding='utf-8', buffering=1) as out, (control / 'stderr.txt').open('x', encoding='utf-8', buffering=1) as err:
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        status = 0
        try:
            exec(compile(program, 'womd_membership_full_v1.py', 'exec'), {'__name__': '__main__', '__file__': 'womd_membership_full_v1.py'})
        except SystemExit as error:
            status = 0 if error.code in (None, 0) else (error.code if isinstance(error.code, int) else 1)
            if status:
                traceback.print_exc()
        except BaseException:
            status = 1
            traceback.print_exc()
record.update(exit_code=status, finished_utc=datetime.now(timezone.utc).isoformat())
for name in ('stdout.txt', 'stderr.txt'):
    record[name] = hashlib.sha256((control / name).read_bytes()).hexdigest()
with (control / 'exit.json').open('x', encoding='utf-8') as handle:
    json.dump(record, handle, sort_keys=True, indent=2)
    handle.write(chr(10))
print((control / 'stdout.txt').read_text(encoding='utf-8'), end='')
print((control / 'stderr.txt').read_text(encoding='utf-8'), end='', file=sys.stderr)
print('DURABLE_CPU_JOB_EXIT', json.dumps(record, sort_keys=True), flush=True)
raise SystemExit(status)
CL829_CPU_JOB
