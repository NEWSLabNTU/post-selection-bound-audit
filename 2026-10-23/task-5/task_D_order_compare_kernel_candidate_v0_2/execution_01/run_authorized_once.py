"""Evidence wrapper around the unchanged, approved real validation entry.

No candidate mutation, remote retry, manual remote cleanup, or scientific work.
"""
import datetime
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
EXPECTED = {
    'FILES.json': '8ec735beb2c9786cd7b3d769547b162ac5cbd41f8aa394336e3019efea1e496e',
    'REQUEST.md': '077920de1ec6077637e469c8741271b041be117043b87ccac2278e8d8ffc6356',
    'APPROVAL_PENDING.json': '0de0c42011240c8ca21d0d0f51aa0011853813edddcc269f77b7ca1001179b05',
    'validation_entry.py': 'ed9bacb8cc9133b17a51b1b55838babad2a1eabac5f6ed2ad6dc20dc4e7c6337',
}
CASES = ['V1', 'V2', 'V3', 'V4', 'V5', 'V6', 'V7_SUPERVISOR', 'V7_DISCONNECT', 'V8']

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def put(name, value):
    path = HERE / name
    raw = value if isinstance(value, bytes) else (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode()
    with path.open('xb') as target:
        target.write(raw)

def verify():
    result = {}
    for name, expected in EXPECTED.items():
        actual = sha((ROOT / name).read_bytes())
        result[name] = {'expected': expected, 'actual': actual, 'match': actual == expected}
    manifest = json.loads((ROOT / 'FILES.json').read_bytes())
    for name, expected in manifest['files'].items():
        path = Path(name)
        if path.is_absolute() or '..' in path.parts:
            raise ValueError('candidate manifest traversal')
        actual = sha((ROOT / path).read_bytes())
        result[name] = {'expected': expected, 'actual': actual, 'match': actual == expected}
    return {'files': result, 'all_match': all(r['match'] for r in result.values()), 'count': len(result)}

def main():
    put('START.json', {'local_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'time_ns': time.time_ns(), 'operation': 'one frozen validation_entry.py round',
        'no_retry': True, 'real_comparison': 'BLOCKED_NOT_RUN', 'H5_started': False,
        'training_started': False, 'production_authorized': False})
    before = verify()
    put('CANDIDATE_BEFORE.json', before)
    if not before['all_match']:
        raise RuntimeError('frozen candidate hash mismatch; no entry started')
    original = (ROOT / 'APPROVAL_PENDING.json').read_bytes()
    put('APPROVAL_PENDING_ORIGINAL.json', original)
    pending = json.loads(original)
    if pending['cases'] != CASES or pending['entry'] != 'validation_v1_v8' or pending['manifest_sha256'] != EXPECTED['FILES.json']:
        raise RuntimeError('pending contract differs; no entry started')
    approved = {
        'approved': True, 'server_execution_approved': True,
        'production_authorized': False, 'real_comparison_authorized': False,
        'entry': pending['entry'], 'manifest_sha256': pending['manifest_sha256'], 'cases': pending['cases'],
        'scope': 'ONE_FIXED_V1_V8_ROUND_NO_REAL_COMPARISON_H5_OR_TRAINING',
        'pending_source_sha256': EXPECTED['APPROVAL_PENDING.json'],
        'entry_sha256': EXPECTED['validation_entry.py'],
        'approval_basis': {
            'request_message': 'Sentinel_c25e7838afa48191835063ed1ff30629',
            'user_approval_message': 'Sentinel_03ef5023514081918b10a73d82197b95',
            'user_approval_text': '批准。是否需要打开VPN？',
            'vpn_and_review_message': 'Sentinel_347c4247c31481918e06ea73e4c8e6e0',
            'continue_message': 'Sentinel_00512674f3c48191965a24780c461662',
            'continue_text': '繼續執行吧，不要再犯低級錯誤',
            'parent_review_complete': True,
            'bounds': 'exact nine cases, fixed scopes, total600s, first failure stop; no candidate edit or retry; own controlled tasks only'
        }
    }
    put('USER_VALIDATION_APPROVAL.json', approved)
    connection = {'host': 'thsxw@10.4.42.243',
        'host_fingerprint': 'SHA256:byleXj0cb66aHD3OHjb/lQ181pSSKDxVNyxCYEQv2gc',
        'known_hosts': r'C:\Users\12254\.ssh\known_hosts',
        'identity_file': r'C:\Users\12254\.ssh\id_ed25519'}
    put('TRANSPORT.json', connection)
    argv = [sys.executable, '-B', '-S', str(ROOT / 'validation_entry.py'),
            '--approval', str(HERE / 'USER_VALIDATION_APPROVAL.json'),
            '--transport', str(HERE / 'TRANSPORT.json'), '--output', str(HERE / 'cases')]
    put('COMMAND.json', {'argv': argv, 'cwd': str(ROOT),
        'approval_sha256': sha((HERE / 'USER_VALIDATION_APPROVAL.json').read_bytes()),
        'transport_sha256': sha((HERE / 'TRANSPORT.json').read_bytes()),
        'candidate_sha256': EXPECTED['FILES.json'], 'entry_sha256': EXPECTED['validation_entry.py']})
    started = time.time_ns()
    process = subprocess.Popen(argv, cwd=str(ROOT), stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, close_fds=True,
        creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
    put('ENTRY_STARTED.json', {'local_pid': process.pid, 'started_ns': started})
    try:
        out, err = process.communicate(timeout=615)
    except subprocess.TimeoutExpired as exc:
        put('ENTRY_TIMEOUT.json', {'local_pid': process.pid, 'state': 'UNKNOWN',
            'time_ns': time.time_ns(), 'signals_sent': [], 'retry': False})
        if exc.output is not None:
            put('entry.stdout.partial', exc.output)
        if exc.stderr is not None:
            put('entry.stderr.partial', exc.stderr)
        raise
    finished = time.time_ns()
    put('entry.stdout', out)
    put('entry.stderr', err)
    put('ENTRY_EXIT.json', {'exit_code': process.returncode, 'started_ns': started,
        'finished_ns': finished, 'seconds': (finished - started) / 1e9,
        'stdout_sha256': sha(out), 'stderr_sha256': sha(err),
        'no_retry': True, 'real_comparison': 'BLOCKED_NOT_RUN'})
    after = verify()
    put('CANDIDATE_AFTER.json', after)
    put('EVIDENCE_FILES.json', {p.relative_to(HERE).as_posix():
        {'bytes': p.stat().st_size, 'sha256': sha(p.read_bytes())}
        for p in sorted(HERE.rglob('*')) if p.is_file()})
    print(json.dumps({'entry_exit': process.returncode, 'seconds': (finished - started) / 1e9,
        'candidate_hashes_match': before == after and after['all_match'],
        'case_directories': [p.name for p in sorted((HERE / 'cases').iterdir()) if p.is_dir()],
        'real_comparison': 'BLOCKED_NOT_RUN'}))
    return process.returncode

if __name__ == '__main__':
    raise SystemExit(main())
