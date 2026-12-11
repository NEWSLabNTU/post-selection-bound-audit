"""One bounded SSH read; evidence is written locally only."""
import base64
import datetime
import hashlib
import json
from pathlib import Path
import subprocess
import time

HERE = Path(__file__).resolve().parent
SSH = [r'C:\Windows\System32\OpenSSH\ssh.exe', '-i', r'C:\Users\12254\.ssh\id_ed25519',
       '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
       '-o', r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts',
       '-o', 'HostKeyAlgorithms=ssh-ed25519', '-o', 'ConnectTimeout=15',
       '-o', 'ConnectionAttempts=1', 'thsxw@10.4.42.243']
REMOTE = '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -'
FP = 'SHA256:byleXj0cb66aHD3OHjb/lQ181pSSKDxVNyxCYEQv2gc'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def put(relative, value):
    path = HERE / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = value if isinstance(value, bytes) else (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
    with path.open('xb') as stream:
        stream.write(raw)


def main():
    started = time.time_ns()
    put('START.json', {
        'local_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'started_ns': started,
        'authorization': 'Sentinel_22ab0c67efcc8191b42940a91592ab7b',
        'scope': 'one bounded read-only selected UniTraj model import source retrieval',
        'ssh_attempt_limit': 1,
        'server_execution_or_sdk_import': False,
    })
    keygen = r'C:\Windows\System32\OpenSSH\ssh-keygen.exe'
    found = subprocess.run([keygen, '-F', '10.4.42.243', '-f', r'C:\Users\12254\.ssh\known_hosts'],
                           capture_output=True, timeout=5, check=False)
    fingerprints = subprocess.run([keygen, '-l', '-f', '-'], input=found.stdout,
                                  capture_output=True, timeout=5, check=False)
    fp_text = fingerprints.stdout.decode('utf-8', 'replace')
    put('HOST_FINGERPRINT.json', {
        'lookup_exit': found.returncode, 'fingerprint_exit': fingerprints.returncode,
        'fingerprints': fp_text, 'stderr': fingerprints.stderr.decode('utf-8', 'replace'),
        'expected_ed25519': FP,
    })
    if found.returncode or fingerprints.returncode or FP not in fp_text:
        raise RuntimeError('registered ed25519 host fingerprint mismatch')
    source = (HERE / 'collect_remote.py').read_bytes()
    compile(source, '<readonly-selected-model-imports>', 'exec')
    put('INPUT.json', {
        'collector_sha256': sha(source), 'stdin_sha256': sha(source),
        'ssh_argv_without_identity_contents': SSH + [REMOTE],
        'source_root': '/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch',
        'wire_timeout_seconds': 60,
    })
    child = subprocess.Popen(SSH + [REMOTE], stdin=subprocess.PIPE,
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    put('SSH_STARTED.json', {'pid': child.pid, 'started_ns': time.time_ns()})
    try:
        out, err = child.communicate(source, timeout=60)
    except subprocess.TimeoutExpired:
        put('TIMEOUT.json', {'pid': child.pid, 'time_ns': time.time_ns(),
                            'state': 'UNKNOWN', 'signals_sent': []})
        raise
    put('stdout.raw', out)
    put('stderr.raw', err)
    put('SSH_EXIT.json', {
        'exit_code': child.returncode, 'started_ns': started, 'finished_ns': time.time_ns(),
        'stdout_bytes': len(out), 'stderr_bytes': len(err),
        'stdout_sha256': sha(out), 'stderr_sha256': sha(err),
    })
    if child.returncode != 0:
        raise RuntimeError('single SSH read failed')
    if len(out) > 3 * 1024 * 1024:
        raise RuntimeError('wire output exceeded 3 MiB')
    receipt = json.loads(out.decode('utf-8'))
    for row in receipt.get('files', []):
        raw = base64.b64decode(row.pop('data_b64'), validate=True)
        if len(raw) != row['bytes'] or sha(raw) != row['sha256']:
            raise RuntimeError('returned source hash mismatch: ' + row['relative'])
        rel = Path(row['relative'])
        if rel.is_absolute() or '..' in rel.parts:
            raise RuntimeError('invalid returned relative path')
        put('originals/' + rel.as_posix(), raw)
    put('READBACK.json', receipt)
    manifest = {}
    for path in sorted(HERE.rglob('*')):
        if path.is_file() and path.name != 'FILES.json':
            manifest[path.relative_to(HERE).as_posix()] = {'bytes': path.stat().st_size,
                                                           'sha256': sha(path.read_bytes())}
    put('FILES.json', {'schema': 'local-readback-files-v1', 'files': manifest})
    print(json.dumps({'status': receipt.get('status'), 'ssh_exit': child.returncode,
                      'files': receipt.get('returned_file_count'),
                      'bytes': receipt.get('returned_total_bytes'),
                      'missing': receipt.get('missing'), 'error': receipt.get('error')},
                     ensure_ascii=True))
    return 0 if receipt.get('status') == 'READ_ONLY_COMPLETE' else 1


if __name__ == '__main__':
    raise SystemExit(main())
