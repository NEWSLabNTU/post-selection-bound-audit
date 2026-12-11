nvidia-smi || exit $?
cd /mnt/disk1/thsxw/mtr_formal_243 || exit $?
env CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=20261201 nice -n 19 ionice -c3 /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'CL829_CPU_JOB'
import base64, contextlib, hashlib, json, os, subprocess, sys, traceback
from datetime import datetime, timezone
from pathlib import Path
task = Path('/mnt/disk1/thsxw/mtr_formal_243')
if task.resolve(strict=True) != task or os.environ.get('CUDA_VISIBLE_DEVICES') != '' or os.nice(0) != 19:
    raise ValueError('Wrong CPU task domain or priority')
if subprocess.check_output(['ionice', '-p', str(os.getpid())], text=True).strip() != 'idle':
    raise ValueError('CPU job requires idle-class I/O')
jobs = task / 'jobs'
jobs.mkdir(exist_ok=True)
control = jobs / 'cluster_compare_v1'
control.mkdir()
program = base64.b64decode('aW1wb3J0IGhhc2hsaWIsIGpzb24sIHN5cwpmcm9tIHBhdGhsaWIgaW1wb3J0IFBhdGgKc3RhZ2UgPSBQYXRoKCcvbW50L2Rpc2sxL3Roc3h3L210cl9mb3JtYWxfMjQzL2NsdXN0ZXJfdjEnKQpleHBlY3RlZCA9IHsncmVmZXJlbmNlX29yZGVyLnB5JzogJzZmOWFmMTk4ZDQ3ZTc3OWM4MzVlNWM5ZDI0YzA0MjNlZTQ2ODU4MzZhOTE2OGQwNDllOWQ2OGM2YzUxZjhlZWUnLCAnYnVpbGRfbWVtYmVyc2hpcC5weSc6ICcwNWQ3ZTc5NTNmNjdlNjhkMjhlOTkzZjk1MGZlZTI3MmY1YmZlMWRkZjJhODM5YzY5ZTgyN2E0NWVmM2NhNjY1JywgJ2NsdXN0ZXJfaW50ZW50aW9uX3BvaW50cy5weSc6ICc2NDNjOTNmNWY5ZGQ2YjJlODhlYTMxOGZhY2U0N2I5YTAxYjVjOTkyZWNkOWY0MWU2ZWQyZTUyNmE1ZjdjYjcyJywgJ2V4dHJhY3RfY2x1c3Rlcl9lbmRwb2ludHMucHknOiAnN2E1MWIxOWFiODIyNWVjMDUxZTk0YWViYWY3ZDQ0ZTk2NTNlYmQyYTM2ZTU0NGY5MDY3NWMyNDc2NGVmZjg2MScsICdmaXRfY2x1c3Rlcl9mcm9tX2VuZHBvaW50cy5weSc6ICc4ZjU4NWE1YWViZmY3YTNlNDQzOTc0NTk2ZmFmNWY1MTcwZTQ4NmU3NGE5ZDhkYTk5NjAxOGY0Yzc1NzEzZGVmJywgJ2NvbXBhcmVfY2x1c3Rlcl9vdXRwdXRzLnB5JzogJ2IyNWI5ODBlOWMwMThjY2MwMGNlMThlOWQxNGVkYTg1NjM1Nzg0MzE2MWEyNjg3YzBiYjVlODZkZmY4OWY3YTMnfQpmb3IgbmFtZSwgZGlnZXN0IGluIGV4cGVjdGVkLml0ZW1zKCk6CiAgICBpZiBoYXNobGliLnNoYTI1Nigoc3RhZ2UgLyBuYW1lKS5yZWFkX2J5dGVzKCkpLmhleGRpZ2VzdCgpICE9IGRpZ2VzdDoKICAgICAgICByYWlzZSBWYWx1ZUVycm9yKCdBIHN0YWdlZCBjbHVzdGVyaW5nIG1vZHVsZSBjaGFuZ2VkJykKc3BlYyA9IHN0YWdlIC8gJ2NsdXN0ZXJfaW5wdXRfc3BlYy5qc29uJwppZiBoYXNobGliLnNoYTI1NihzcGVjLnJlYWRfYnl0ZXMoKSkuaGV4ZGlnZXN0KCkgIT0gJzIxMDY5NzM2MGYwYWNhYTE3NzY5Mjk2NTA4NTc4NGJmZGJmYzQ4MzUzOTk4OGI3MTg3MGRjYzcwMDc5NGEwZDgnOgogICAgcmFpc2UgVmFsdWVFcnJvcignQ2x1c3RlciBpbnB1dCBzcGVjIGNoYW5nZWQnKQpzeXMucGF0aC5pbnNlcnQoMCwgc3RyKHN0YWdlKSkKZnJvbSBjb21wYXJlX2NsdXN0ZXJfb3V0cHV0cyBpbXBvcnQgbWFpbgpmaXJzdCwgc2Vjb25kID0gc3RhZ2UgLyAnaW50ZW50aW9uX0EucGtsJywgc3RhZ2UgLyAnaW50ZW50aW9uX0IucGtsJwpzeXMuYXJndiA9IFsnY29tcGFyZV9jbHVzdGVyX291dHB1dHMucHknLCBzdHIoZmlyc3QpLCBzdHIoc2Vjb25kKV0Kc3RhdHVzID0gbWFpbigpCnJlY2VpcHQgPSB7J2JpdHdpc2VfZXF1YWwnOiBzdGF0dXMgPT0gMCwgJ2NvbXBhcmF0b3JfcmV0dXJuX2NvZGUnOiBzdGF0dXMsCiAgICAgICAgICAgJ2V4cGxpY2l0X3JhbmRvbV9zdGF0ZV9wYWlyJzogRmFsc2UsCiAgICAgICAgICAgJ2ZpcnN0X3NoYTI1Nic6IGhhc2hsaWIuc2hhMjU2KGZpcnN0LnJlYWRfYnl0ZXMoKSkuaGV4ZGlnZXN0KCksCiAgICAgICAgICAgJ3NlY29uZF9zaGEyNTYnOiBoYXNobGliLnNoYTI1NihzZWNvbmQucmVhZF9ieXRlcygpKS5oZXhkaWdlc3QoKX0Kd2l0aCAoc3RhZ2UgLyAnY29tcGFyZV9yZWNlaXB0Lmpzb24nKS5vcGVuKCd4JywgZW5jb2Rpbmc9J3V0Zi04JykgYXMgaGFuZGxlOgogICAganNvbi5kdW1wKHJlY2VpcHQsIGhhbmRsZSwgc29ydF9rZXlzPVRydWUsIGluZGVudD0yKQogICAgaGFuZGxlLndyaXRlKGNocigxMCkpCnByaW50KCdDTFVTVEVSX1BBSVJfQ09NUEFSSVNPTicsIGpzb24uZHVtcHMocmVjZWlwdCwgc29ydF9rZXlzPVRydWUpLCBmbHVzaD1UcnVlKQo=', validate=True)
if hashlib.sha256(program).hexdigest() != '0934d7e8819ebc78120f48be60e75700fab62f9ca7f7ab45b96916146365e755':
    raise ValueError('CPU program transfer digest differs')
record = {'pid': os.getpid(), 'host': '243', 'tag': 'cluster_compare_v1', 'program_sha256': '0934d7e8819ebc78120f48be60e75700fab62f9ca7f7ab45b96916146365e755',
          'started_utc': datetime.now(timezone.utc).isoformat()}
with (control / 'start.json').open('x', encoding='utf-8') as handle:
    json.dump(record, handle, sort_keys=True)
with (control / 'stdout.txt').open('x', encoding='utf-8', buffering=1) as out, (control / 'stderr.txt').open('x', encoding='utf-8', buffering=1) as err:
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        status = 0
        try:
            exec(compile(program, 'cluster_compare_v1.py', 'exec'), {'__name__': '__main__', '__file__': 'cluster_compare_v1.py'})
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
