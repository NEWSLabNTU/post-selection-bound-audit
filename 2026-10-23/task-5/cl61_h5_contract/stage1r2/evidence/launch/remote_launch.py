"""CL65 r2 launcher (stdin to python -B -I -S -; PAYLOAD prepended). One shot, no retry.
Writes: the code dir (8 files, read-only mode) and the control dir (config + driver logs). Then starts the
driver detached (double fork, new session, stdin /dev/null, logs in the control dir) and confirms PPID and SID."""
import base64
import hashlib
import json
import os
import subprocess
import sys
import time

P = '/mnt/disk1/thsxw/unitraj_av2_v1'


def emit(kind, **kw):
    sys.stdout.write(json.dumps({'kind': kind, 't_ns': time.time_ns(), **kw}, default=str) + '\n')
    sys.stdout.flush()


def stat_fields(pid):
    raw = open('/proc/%d/stat' % pid).read()
    rest = raw[raw.rfind(')') + 2:].split()
    return {'state': rest[0], 'ppid': int(rest[1]), 'pgid': int(rest[2]), 'sid': int(rest[3]), 'start_ticks': int(rest[19])}


gpu = subprocess.run(['nvidia-smi'], capture_output=True, text=True, stdin=subprocess.DEVNULL)
emit('nvidia_smi', returncode=gpu.returncode, stdout=gpu.stdout, stderr=gpu.stderr)
user = subprocess.run(['id', '-un'], capture_output=True, text=True).stdout.strip()
show = subprocess.run(['loginctl', 'show-user', user], capture_output=True, text=True)
emit('loginctl_at_launch', returncode=show.returncode,
     fields=[l for l in show.stdout.splitlines() if not l.startswith('Sessions=')],
     session_count=len(next((l for l in show.stdout.splitlines() if l.startswith('Sessions=')), 'Sessions=').split('=', 1)[1].split()),
     user_manager=subprocess.run(['systemctl', '--user', 'is-system-running'], capture_output=True, text=True).stdout.strip())
code_dir, control, product = PAYLOAD['code_dir'], PAYLOAD['control_dir'], PAYLOAD['output_root']
for path in (code_dir, control, product):
    if os.path.lexists(path):
        emit('refused', reason='already exists: ' + path)
        raise SystemExit(3)
os.mkdir(code_dir, 0o755)
for name, item in PAYLOAD['code_files'].items():
    data = base64.b64decode(item['b64'])
    assert hashlib.sha256(data).hexdigest() == item['sha256'], name
    with open(os.path.join(code_dir, name), 'xb') as handle:
        handle.write(data)
    os.chmod(os.path.join(code_dir, name), 0o444)
sizes = {n: os.lstat(os.path.join(code_dir, n)) for n in sorted(os.listdir(code_dir))}
emit('code_deployed', code_dir=code_dir, files={n: i['sha256'] for n, i in PAYLOAD['code_files'].items()},
     logical_bytes=sum(s.st_size for s in sizes.values()),
     allocated_bytes=sum(s.st_blocks * 512 for s in sizes.values()) + os.lstat(code_dir).st_blocks * 512,
     modes={n: oct(s.st_mode) for n, s in sizes.items()})
os.mkdir(control, 0o755)
config = base64.b64decode(PAYLOAD['config']['b64'])
assert hashlib.sha256(config).hexdigest() == PAYLOAD['config']['sha256']
config_path = os.path.join(control, 'stage1r2_config.json')
with open(config_path, 'xb') as handle:
    handle.write(config)
argv = [PAYLOAD['python'], '-B', '-I', os.path.join(code_dir, 'stage1_driver.py'), config_path, PAYLOAD['config']['sha256']]
r, w = os.pipe()
pid = os.fork()
if pid == 0:  # intermediate: start the driver in its own session, report its pid, exit
    os.close(r)
    out = open(os.path.join(control, 'driver.stdout.log'), 'xb')
    err = open(os.path.join(control, 'driver.stderr.log'), 'xb')
    child = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out, stderr=err, cwd=control,
                             start_new_session=True, close_fds=True)
    os.write(w, str(child.pid).encode())
    os._exit(0)
os.close(w)
os.waitpid(pid, 0)
driver = int(os.read(r, 64).decode())
deadline = time.time() + 15
fields = stat_fields(driver)
while fields['ppid'] != 1 and time.time() < deadline:
    time.sleep(0.5)
    fields = stat_fields(driver)
time.sleep(5)
fields = stat_fields(driver)
first = open(os.path.join(control, 'driver.stdout.log'), 'rb').read(8192).decode('utf-8', 'replace')
errs = open(os.path.join(control, 'driver.stderr.log'), 'rb').read(8192).decode('utf-8', 'replace')
emit('driver_started', pid=driver, argv=argv, stat=fields, ppid_is_1=fields['ppid'] == 1, own_sid=fields['sid'] == driver,
     cmdline=open('/proc/%d/cmdline' % driver, 'rb').read().replace(b'\0', b' ').decode(), stdout_head=first, stderr_head=errs)
emit('done')
