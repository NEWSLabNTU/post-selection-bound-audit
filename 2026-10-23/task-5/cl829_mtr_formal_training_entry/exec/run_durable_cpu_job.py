"""Execute one task-owned CPU program with durable start/stdout/stderr/exit records."""

import base64
import contextlib
import hashlib
import importlib.util
import json
import re
import sys

from run_step1_readonly import HERE, HOSTS, T5, WRAPPERS


ROOTS = {'241': '/home/thsxw/mtr_formal_241', '243': '/mnt/disk1/thsxw/mtr_formal_243'}
PYTHONS = {host: ('/mnt/evo' if host == '241' else '/mnt/disk1') +
           '/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python' for host in ROOTS}


class DiscardConsole:
    @property
    def buffer(self):
        return self
    def write(self, value):
        return len(value)
    def flush(self):
        pass


def run(host, tag, program, timeout=21600):
    if host not in ROOTS or not re.fullmatch('[a-z0-9_]+', tag):
        raise ValueError('Invalid CPU job scope')
    compile(program, tag + '.py', 'exec')
    records = HERE / 'records' / ('cpu_job_' + host + '_' + tag)
    records.mkdir()
    if isinstance(program, str):
        program = program.encode()
    program_sha = hashlib.sha256(program).hexdigest()
    with (records / 'program.py').open('xb') as handle:
        handle.write(program)
    body = f'''import base64, contextlib, hashlib, json, os, subprocess, sys, traceback
from datetime import datetime, timezone
from pathlib import Path
task = Path({ROOTS[host]!r})
if task.resolve(strict=True) != task or os.environ.get('CUDA_VISIBLE_DEVICES') != '' or os.nice(0) != 19:
    raise ValueError('Wrong CPU task domain or priority')
if subprocess.check_output(['ionice', '-p', str(os.getpid())], text=True).strip() != 'idle':
    raise ValueError('CPU job requires idle-class I/O')
jobs = task / 'jobs'
jobs.mkdir(exist_ok=True)
control = jobs / {tag!r}
control.mkdir()
program = base64.b64decode({base64.b64encode(program).decode()!r}, validate=True)
if hashlib.sha256(program).hexdigest() != {program_sha!r}:
    raise ValueError('CPU program transfer digest differs')
record = {{'pid': os.getpid(), 'host': {host!r}, 'tag': {tag!r}, 'program_sha256': {program_sha!r},
          'started_utc': datetime.now(timezone.utc).isoformat()}}
with (control / 'start.json').open('x', encoding='utf-8') as handle:
    json.dump(record, handle, sort_keys=True)
with (control / 'stdout.txt').open('x', encoding='utf-8', buffering=1) as out, (control / 'stderr.txt').open('x', encoding='utf-8', buffering=1) as err:
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        status = 0
        try:
            exec(compile(program, {tag + '.py'!r}, 'exec'), {{'__name__': '__main__', '__file__': {tag + '.py'!r}}})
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
'''
    compile(body, tag + '_envelope.py', 'exec')
    command = (f'nvidia-smi || exit $?\ncd {ROOTS[host]} || exit $?\n'
               f'env CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=20261201 '
               f'nice -n 19 ionice -c3 {PYTHONS[host]} -I -B - ' + "<<'CL829_CPU_JOB'\n" + body + 'CL829_CPU_JOB\n')
    request = records / 'request_source.sh'
    with request.open('x', encoding='utf-8', newline='\n') as handle:
        handle.write(command)
    relative, expected = WRAPPERS[host]
    path = T5 / relative
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError('Bound CPU SSH wrapper changed')
    spec = importlib.util.spec_from_file_location('cl829_cpu_job_wrapper', path)
    wrapper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wrapper)
    wrapper.LOG = records / 'ssh_log'
    print('CPU_JOB_BINDINGS', json.dumps({'host': host, 'tag': tag, 'program_sha256': program_sha,
          'request_sha256': hashlib.sha256(request.read_bytes()).hexdigest()}, sort_keys=True), flush=True)
    sys.argv = [str(path), HOSTS[host], '--script', str(request), '--timeout', str(timeout)]
    with contextlib.redirect_stdout(DiscardConsole()), contextlib.redirect_stderr(DiscardConsole()):
        status = wrapper.main()
    metadata = json.loads((wrapper.LOG / ('0001_' + HOSTS[host]) / 'meta.json').read_bytes())
    print('CPU_JOB_WRAPPER_EXIT', json.dumps(metadata, sort_keys=True), flush=True)
    if status != 0 or metadata['rc'] != 0:
        receipt_root = wrapper.LOG / ('0001_' + HOSTS[host])
        print((receipt_root / 'stderr.txt').read_text(encoding='utf-8'))
        print((receipt_root / 'stdout.txt').read_text(encoding='utf-8')[-20000:])
        raise RuntimeError('CPU job did not exit successfully; preserve its first logs')
    return records
