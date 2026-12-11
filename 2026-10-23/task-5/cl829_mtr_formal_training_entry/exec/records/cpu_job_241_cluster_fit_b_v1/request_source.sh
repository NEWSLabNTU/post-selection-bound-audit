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
control = jobs / 'cluster_fit_b_v1'
control.mkdir()
program = base64.b64decode('aW1wb3J0IGhhc2hsaWIsIGpzb24sIHN5cwpmcm9tIHBhdGhsaWIgaW1wb3J0IFBhdGgKc3RhZ2UgPSBQYXRoKCcvaG9tZS90aHN4dy9tdHJfZm9ybWFsXzI0MS9jbHVzdGVyX3YxJykKZXhwZWN0ZWQgPSB7J3JlZmVyZW5jZV9vcmRlci5weSc6ICc2ZjlhZjE5OGQ0N2U3NzljODM1ZTVjOWQyNGMwNDIzZWU0Njg1ODM2YTkxNjhkMDQ5ZTlkNjhjNmM1MWY4ZWVlJywgJ2J1aWxkX21lbWJlcnNoaXAucHknOiAnMDVkN2U3OTUzZjY3ZTY4ZDI4ZTk5M2Y5NTBmZWUyNzJmNWJmZTFkZGYyYTgzOWM2OWU4MjdhNDVlZjNjYTY2NScsICdjbHVzdGVyX2ludGVudGlvbl9wb2ludHMucHknOiAnNjQzYzkzZjVmOWRkNmIyZTg4ZWEzMThmYWNlNDdiOWEwMWI1Yzk5MmVjZDlmNDFlNmVkMmU1MjZhNWY3Y2I3MicsICdleHRyYWN0X2NsdXN0ZXJfZW5kcG9pbnRzLnB5JzogJzdhNTFiMTlhYjgyMjVlYzA1MWU5NGFlYmFmN2Q0NGU5NjUzZWJkMmEzNmU1NDRmOTA2NzVjMjQ3NjRlZmY4NjEnLCAnZml0X2NsdXN0ZXJfZnJvbV9lbmRwb2ludHMucHknOiAnOGY1ODVhNWFlYmZmN2EzZTQ0Mzk3NDU5NmZhZjVmNTE3MGU0ODZlNzRhOWQ4ZGE5OTYwMThmNGM3NTcxM2RlZicsICdjb21wYXJlX2NsdXN0ZXJfb3V0cHV0cy5weSc6ICdiMjViOTgwZTljMDE4Y2NjMDBjZTE4ZTlkMTRlZGE4NTYzNTc4NDMxNjFhMjY4N2MwYmI1ZTg2ZGZmODlmN2EzJ30KZm9yIG5hbWUsIGRpZ2VzdCBpbiBleHBlY3RlZC5pdGVtcygpOgogICAgaWYgaGFzaGxpYi5zaGEyNTYoKHN0YWdlIC8gbmFtZSkucmVhZF9ieXRlcygpKS5oZXhkaWdlc3QoKSAhPSBkaWdlc3Q6CiAgICAgICAgcmFpc2UgVmFsdWVFcnJvcignQSBzdGFnZWQgY2x1c3RlcmluZyBtb2R1bGUgY2hhbmdlZCcpCnNwZWMgPSBzdGFnZSAvICdjbHVzdGVyX2lucHV0X3NwZWMuanNvbicKaWYgaGFzaGxpYi5zaGEyNTYoc3BlYy5yZWFkX2J5dGVzKCkpLmhleGRpZ2VzdCgpICE9ICdhMTdhNTE4NjcxMmFiMTRkY2ZhMTA2MTYxOTNjOWVkNzU1MWMxZWZhOGFmYTlhMGQyZmI3MTgzMjU1Zjg1MDlmJzoKICAgIHJhaXNlIFZhbHVlRXJyb3IoJ0NsdXN0ZXIgaW5wdXQgc3BlYyBjaGFuZ2VkJykKc3lzLnBhdGguaW5zZXJ0KDAsIHN0cihzdGFnZSkpCmZyb20gZml0X2NsdXN0ZXJfZnJvbV9lbmRwb2ludHMgaW1wb3J0IG1haW4Kc3lzLmFyZ3YgPSBbJ2ZpdF9jbHVzdGVyX2Zyb21fZW5kcG9pbnRzLnB5Jywgc3RyKHNwZWMpLCAnYTE3YTUxODY3MTJhYjE0ZGNmYTEwNjE2MTkzYzllZDc1NTFjMWVmYThhZmE5YTBkMmZiNzE4MzI1NWY4NTA5ZicsIHN0cihzdGFnZSAvICdlbmRwb2ludHNfdjEvY29tcGxldGUuanNvbicpLCAnYzgyZmViNDAxYTkzMGRlZDIyYTlhZmY1NGNmNTJkYjgzN2RmMzg4OGZiYTcwNmRmMWJjMDg3ZTNiOTk2ZDI2OCcsIHN0cihzdGFnZSAvICdpbnRlbnRpb25fQi5wa2wnKV0KbWFpbigpCg==', validate=True)
if hashlib.sha256(program).hexdigest() != 'eadc798e3069b0ee40a33d670eec870546a4a4eb0b1d330382216851fe903b17':
    raise ValueError('CPU program transfer digest differs')
record = {'pid': os.getpid(), 'host': '241', 'tag': 'cluster_fit_b_v1', 'program_sha256': 'eadc798e3069b0ee40a33d670eec870546a4a4eb0b1d330382216851fe903b17',
          'started_utc': datetime.now(timezone.utc).isoformat()}
with (control / 'start.json').open('x', encoding='utf-8') as handle:
    json.dump(record, handle, sort_keys=True)
with (control / 'stdout.txt').open('x', encoding='utf-8', buffering=1) as out, (control / 'stderr.txt').open('x', encoding='utf-8', buffering=1) as err:
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        status = 0
        try:
            exec(compile(program, 'cluster_fit_b_v1.py', 'exec'), {'__name__': '__main__', '__file__': 'cluster_fit_b_v1.py'})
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
