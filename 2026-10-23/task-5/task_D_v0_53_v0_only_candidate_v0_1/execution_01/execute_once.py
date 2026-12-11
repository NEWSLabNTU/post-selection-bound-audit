"""Local evidence capture for the single approved, unchanged V0 stdin run."""
import datetime
import hashlib
import json
import pathlib
import subprocess
import sys
import time

OUT = pathlib.Path(__file__).resolve().parent
ROOT = OUT.parent
FILES_SHA = 'bac2514d95d251e688fc9966acddb25eabd542fb60d7ded39fa25f161f6573e4'
STDIN_SHA = '28bdccd31b60a4a31c4abe725e5f2f30e079b389838cf57ce6b82cbec8cabd6f'
COLLECTOR_SHA = '793250f6eb0e7d8648932e85a136b06c60b508d9e62c225f55ef2a19a9df56ae'
UNIT = 'cl52-v0-56d29a04f7c54c9a88e7cf611e49b603.scope'
HOST_FP = 'SHA256:byleXj0cb66aHD3OHjb/lQ181pSSKDxVNyxCYEQv2gc'
SSH = [r'C:\Windows\System32\OpenSSH\ssh.exe', '-i', r'C:\Users\12254\.ssh\id_ed25519',
       '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
       '-o', r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts',
       '-o', 'HostKeyAlgorithms=ssh-ed25519', '-o', 'ConnectTimeout=15',
       'thsxw@10.4.42.243']
REMOTE = '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def save(name, value):
    with (OUT / name).open('x', encoding='utf-8', newline='\n') as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write('\n')


def main():
    # Exclusive start marker prevents any second invocation, including after failure.
    save('START.json', {'local_utc': utc(), 'time_ns': time.time_ns(),
                        'scope_unit': UNIT, 'ssh_command': SSH + [REMOTE],
                        'stdin_file': str(ROOT / 'V0_STDIN.py'),
                        'stdin_sha256': STDIN_SHA})
    result = {'local_started_utc': utc(), 'ssh_started': False,
              'ssh_exit_code': None, 'local_capture_timeout_seconds': 60,
              'signals_sent_by_local_wrapper': [], 'retries': 0}
    begun = time.monotonic()
    try:
        if digest(ROOT / 'FILES.json') != FILES_SHA:
            raise ValueError('FILES.json hash mismatch')
        manifest = json.loads((ROOT / 'FILES.json').read_text(encoding='utf-8'))
        verified = []
        for entry in manifest['files']:
            path = ROOT / entry['path']
            sha = digest(path)
            size = path.stat().st_size
            if sha != entry['sha256'] or size != entry['bytes']:
                raise ValueError('Candidate file mismatch: ' + entry['path'])
            verified.append({'path': entry['path'], 'bytes': size, 'sha256': sha})
        if digest(ROOT / 'V0_STDIN.py') != STDIN_SHA:
            raise ValueError('Approved stdin mismatch')
        if digest(ROOT / 'v0_collect.py') != COLLECTOR_SHA:
            raise ValueError('Approved collector mismatch')
        save('CANDIDATE_VERIFICATION_BEFORE.json', {'files_sha256': FILES_SHA, 'files': verified})
        # Public known-host records only. No credential content is read.
        keygen = r'C:\Windows\System32\OpenSSH\ssh-keygen.exe'
        found = subprocess.run([keygen, '-F', '10.4.42.243', '-f',
                                r'C:\Users\12254\.ssh\known_hosts'],
                               stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                               stderr=subprocess.PIPE, timeout=5, check=True)
        fingerprints = subprocess.run([keygen, '-l', '-f', '-'], input=found.stdout,
                                      stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                      timeout=5, check=True)
        fp_text = fingerprints.stdout.decode('utf-8', errors='strict')
        matches = [line for line in fp_text.splitlines()
                   if HOST_FP in line and '(ED25519)' in line]
        if len(matches) != 1:
            raise ValueError('Registered Ed25519 host fingerprint mismatch')
        save('HOST_FINGERPRINT.json', {'expected': HOST_FP, 'matched_record': matches[0],
                                      'enforced_ssh_algorithm': 'ssh-ed25519'})
        payload = (ROOT / 'V0_STDIN.py').read_bytes()
        with (OUT / 'stdout.bin').open('xb') as stdout, (OUT / 'stderr.bin').open('xb') as stderr:
            proc = subprocess.Popen(SSH + [REMOTE], stdin=subprocess.PIPE,
                                    stdout=stdout, stderr=stderr, close_fds=True)
            result.update(ssh_started=True, local_ssh_pid=proc.pid,
                          ssh_started_utc=utc(), ssh_started_ns=time.time_ns())
            save('SSH_STARTED.json', dict(result))
            try:
                proc.communicate(input=payload, timeout=60)
                result['ssh_exit_code'] = proc.returncode
                result['outcome'] = 'SSH_RETURNED'
            except subprocess.TimeoutExpired:
                result['outcome'] = 'LOCAL_WAIT_EXPIRED_REMOTE_OUTCOME_UNKNOWN'
                result['ssh_exit_code'] = proc.poll()
                # No terminate, kill, reconnect, query or cleanup is issued.
        after = [{'path': entry['path'], 'sha256': digest(ROOT / entry['path']),
                  'unchanged': digest(ROOT / entry['path']) == entry['sha256']}
                 for entry in manifest['files']]
        save('CANDIDATE_VERIFICATION_AFTER.json', {'files': after})
        if result['outcome'] == 'SSH_RETURNED':
            raw = (OUT / 'stdout.bin').read_bytes()
            frames = [json.loads(line[len(b'CL52_V0 '):])
                      for line in raw.splitlines() if line.startswith(b'CL52_V0 ')]
            result['terminal_frame_count'] = len(frames)
            if len(frames) == 1:
                save('TERMINAL_FRAME.json', frames[0])
                result['terminal_status'] = frames[0].get('status')
            else:
                result['terminal_frame_gap'] = 'Expected exactly one terminal frame'
    except BaseException as exc:
        result['local_capture_error'] = type(exc).__name__ + ': ' + str(exc)
    finally:
        result['local_finished_utc'] = utc()
        result['local_elapsed_seconds'] = time.monotonic() - begun
        save('EXECUTION_RESULT.json', result)
        entries = [{'path': p.name, 'bytes': p.stat().st_size, 'sha256': digest(p)}
                   for p in sorted(OUT.iterdir()) if p.is_file() and p.name != 'SHA256_MANIFEST.json']
        save('SHA256_MANIFEST.json', {'files': entries,
             'scope': 'Local execution evidence; no remote files created by the wrapper'})
    print(json.dumps(result, ensure_ascii=True, indent=2))
    return result['ssh_exit_code'] if result['ssh_exit_code'] is not None else 2


if __name__ == '__main__':
    raise SystemExit(main())
