"""CL v0.72 deploy + launch, server side (stdin to python -B -I -S -; the runner prepends PAYLOAD_B64).  One shot.
  1. nvidia-smi first; identity; loginctl show-user.
  2. refuse (exit 3) if the code dir, the control dir or any of the 20 product dirs exists.
  3. code dir: the 9 code files and inputs/ (3 derived files), each SHA-checked before writing, written with 'xb',
     re-read and SHA-checked, mode 0444; control dir: the bound config ('xb', SHA-checked).  Any failure -> exit 4,
     nothing more is deployed, nothing is removed.
  4. start the driver detached through its own `launch` subcommand (start_new_session, stdin /dev/null, logs in the
     control dir), then confirm from /proc: PPID 1, SID == PID; record the first log lines; loginctl again."""
import base64
import hashlib
import json
import os
import subprocess
import sys
import time

PAYLOAD = json.loads(base64.b64decode(PAYLOAD_B64).decode('utf-8'))  # noqa: F821 (prepended by the runner)


def emit(kind, **kw):
    sys.stdout.write(json.dumps({'kind': kind, 't_ns': time.time_ns(), **kw}, sort_keys=True, default=str) + '\n')
    sys.stdout.flush()


def run(cmd, timeout=120):
    try:
        cp = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL)
        return {'cmd': cmd, 'returncode': cp.returncode, 'stdout': cp.stdout[-20000:], 'stderr': cp.stderr[-4000:]}
    except Exception as exc:
        return {'cmd': cmd, 'error': repr(exc)}


def loginctl(kind, user):
    show = run(['loginctl', 'show-user', user]) if user else {'error': 'no user'}
    lines = (show.get('stdout') or '').splitlines()
    emit(kind, returncode=show.get('returncode'), fields=[l for l in lines if not l.startswith('Sessions=')],
         session_count=len(next((l for l in lines if l.startswith('Sessions=')), 'Sessions=').split('=', 1)[1].split()),
         user_manager=run(['systemctl', '--user', 'is-system-running']).get('stdout', '').strip())


def stat_fields(pid):
    try:
        raw = open('/proc/%d/stat' % pid).read()
        rest = raw[raw.rfind(')') + 2:].split()
        return {'state': rest[0], 'ppid': int(rest[1]), 'pgid': int(rest[2]), 'sid': int(rest[3]), 'start_ticks': int(rest[19])}
    except (OSError, ValueError, IndexError):
        return None


def put(path, item):
    data = base64.b64decode(item['b64'])
    if hashlib.sha256(data).hexdigest() != item['sha256']:
        raise ValueError('payload SHA mismatch before write: ' + path)
    with open(path, 'xb') as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    with open(path, 'rb') as handle:
        if hashlib.sha256(handle.read()).hexdigest() != item['sha256']:
            raise ValueError('SHA mismatch after write: ' + path)
    os.chmod(path, 0o444)
    s = os.lstat(path)
    return {'path': path, 'size': s.st_size, 'allocated': getattr(s, 'st_blocks', 0) * 512, 'mode': oct(s.st_mode),
            'sha256': item['sha256']}


def main():
    emit('nvidia_smi', **run(['nvidia-smi']))
    user = (run(['id', '-un']).get('stdout') or '').strip() or None
    emit('identity', user=user, python=sys.executable, host=run(['hostname']).get('stdout', '').strip())
    loginctl('loginctl_at_launch', user)
    code, control = PAYLOAD['code_dir'], PAYLOAD['control_dir']
    existing = [p for p in [code, control] + PAYLOAD['product_dirs'] if os.path.lexists(p)]
    if existing:
        emit('refused', reason='already exists', paths=existing)
        sys.exit(3)
    written = []
    try:
        os.mkdir(code, 0o755)
        for name in sorted(PAYLOAD['code_files']):
            written.append(put(os.path.join(code, name), PAYLOAD['code_files'][name]))
        os.mkdir(os.path.join(code, 'inputs'), 0o755)
        for name in sorted(PAYLOAD['inputs']):
            written.append(put(os.path.join(code, 'inputs', name), PAYLOAD['inputs'][name]))
        emit('code_deployed', code_dir=code, files=written)
        os.mkdir(control, 0o755)
        cfg_path = os.path.join(control, PAYLOAD['config']['name'])
        emit('config_written', **put(cfg_path, PAYLOAD['config']))
    except Exception as exc:
        emit('deploy_failed', error='%s: %s' % (type(exc).__name__, exc), written=written)
        sys.exit(4)
    argv = [PAYLOAD['python'], '-B', '-I', os.path.join(code, 'serial_driver.py'), 'launch', cfg_path,
            PAYLOAD['config']['sha256'], PAYLOAD['start'], PAYLOAD['through']]
    launch = run(argv)
    emit('launch_command', **launch)
    try:
        info = json.loads([l for l in launch['stdout'].splitlines() if l.startswith('{')][-1])
        pid = int(info['pid'])
    except Exception as exc:
        emit('launch_failed', error=repr(exc))
        sys.exit(5)
    deadline = time.time() + 15
    fields = stat_fields(pid)
    while fields and fields['ppid'] != 1 and time.time() < deadline:
        time.sleep(0.5)
        fields = stat_fields(pid)
    time.sleep(5)
    fields = stat_fields(pid)
    logs = sorted(n for n in os.listdir(control) if n.startswith(info.get('logs', 'driver-')))

    def head(name):
        try:
            return open(os.path.join(control, name), 'rb').read(8192).decode('utf-8', 'replace')
        except OSError:
            return None
    try:
        cmdline = open('/proc/%d/cmdline' % pid, 'rb').read().replace(b'\0', b' ').decode()
    except OSError:
        cmdline = None
    emit('driver_started', pid=pid, launch_info=info, stat=fields, alive=fields is not None,
         ppid_is_1=bool(fields) and fields['ppid'] == 1, own_session=bool(fields) and fields['sid'] == pid,
         cmdline=cmdline, logs=logs, log_heads={n: head(n) for n in logs},
         control_listing=sorted(os.listdir(control)))
    loginctl('loginctl_after_launch', user)
    emit('done')


if __name__ == '__main__':  # `python -` runs as __main__
    main()
