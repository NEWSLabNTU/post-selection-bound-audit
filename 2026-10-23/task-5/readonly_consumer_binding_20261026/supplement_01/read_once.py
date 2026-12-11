"""Single approved SSH source read. No retries; new local evidence only."""
import base64
import datetime
import hashlib
import json
from pathlib import Path
import subprocess
import time

HERE = Path(__file__).resolve().parent
KEYGEN = r'C:\Windows\System32\OpenSSH\ssh-keygen.exe'
KNOWN_HOSTS = r'C:\Users\12254\.ssh\known_hosts'
FINGERPRINT = 'SHA256:byleXj0cb66aHD3OHjb/lQ181pSSKDxVNyxCYEQv2gc'
SSH = [r'C:\Windows\System32\OpenSSH\ssh.exe', '-T', '-i', r'C:\Users\12254\.ssh\id_ed25519',
       '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
       '-o', 'UserKnownHostsFile=' + KNOWN_HOSTS, '-o', 'HostKeyAlgorithms=ssh-ed25519',
       '-o', 'ConnectTimeout=5', 'thsxw@10.4.42.243',
       '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -']

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def put(name, value):
    path = HERE / name
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = value if isinstance(value, bytes) else (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode()
    with path.open('xb') as target:
        target.write(raw)

def main():
    put('START.json', {'local_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'approval_message': 'Sentinel_03ef5023514081918b10a73d82197b95',
        'vpn_and_review_message': 'Sentinel_347c4247c31481918e06ea73e4c8e6e0',
        'continue_message': 'Sentinel_00512674f3c48191965a24780c461662',
        'scope': 'exact ten previously identified installed source files; read-only',
        'production_authorized': False, 'real_comparison_authorized': False})
    found = subprocess.run([KEYGEN, '-F', '10.4.42.243', '-f', KNOWN_HOSTS], capture_output=True, timeout=5)
    fp = subprocess.run([KEYGEN, '-l', '-f', '-'], input=found.stdout, capture_output=True, timeout=5)
    put('HOST_FINGERPRINT.json', {'lookup_exit': found.returncode, 'fingerprint_exit': fp.returncode,
        'stdout': fp.stdout.decode(), 'stderr': fp.stderr.decode(), 'expected': FINGERPRINT})
    if found.returncode or fp.returncode or FINGERPRINT not in fp.stdout.decode():
        raise RuntimeError('host fingerprint mismatch')
    payload = (HERE / 'collect_remote.py').read_bytes()
    compile(payload, '<exact-source-supplement-stdin>', 'exec')
    put('INPUT.json', {'ssh_argv': SSH, 'stdin_sha256': sha(payload), 'stdin_bytes': len(payload)})
    started = time.time_ns()
    child = subprocess.Popen(SSH, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    put('SSH_STARTED.json', {'pid': child.pid, 'started_ns': started})
    try:
        out, err = child.communicate(payload, timeout=65)
    except subprocess.TimeoutExpired as exc:
        put('TIMEOUT.json', {'pid': child.pid, 'time_ns': time.time_ns(), 'state': 'UNKNOWN', 'signals_sent': []})
        if exc.output is not None:
            put('stdout.partial', exc.output)
        if exc.stderr is not None:
            put('stderr.partial', exc.stderr)
        raise
    put('stdout.raw', out)
    put('stderr.raw', err)
    put('SSH_EXIT.json', {'exit_code': child.returncode, 'started_ns': started, 'finished_ns': time.time_ns(),
        'stdout_bytes': len(out), 'stderr_bytes': len(err), 'stdout_sha256': sha(out), 'stderr_sha256': sha(err)})
    if len(out) > 4 * 1024**2:
        raise RuntimeError('source wire bound')
    data = json.loads(out)
    for row in data['files']:
        rel = Path(row['relative_path'])
        if rel.is_absolute() or '..' in rel.parts:
            raise RuntimeError('invalid source receipt path')
        raw = base64.b64decode(row.pop('data_b64'), validate=True)
        if len(raw) != row['bytes'] or sha(raw) != row['sha256']:
            raise RuntimeError('source wire hash mismatch')
        put('originals/' + rel.as_posix(), raw)
    put('READBACK.json', data)
    put('FILES.json', {p.relative_to(HERE).as_posix(): sha(p.read_bytes())
                       for p in sorted(HERE.rglob('*')) if p.is_file()})
    print(json.dumps({'status': data['status'], 'ssh_exit': child.returncode,
        'files': len(data['files']), 'bytes': data['total_source_bytes'],
        'missing': data['missing'], 'error': data.get('error')}))
    return child.returncode

if __name__ == '__main__':
    raise SystemExit(main())
