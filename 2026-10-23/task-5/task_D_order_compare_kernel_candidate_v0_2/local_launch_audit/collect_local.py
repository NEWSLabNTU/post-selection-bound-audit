"""Local read-only public host-record and static launch audit. No SSH entry call."""
import ast
import base64
import hashlib
import json
import locale
from pathlib import Path
import shutil
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PREP = ROOT / 'launch_prep_02'

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def put(name, value):
    raw = value if isinstance(value, bytes) else (json.dumps(value, ensure_ascii=True, indent=2) + '\n').encode('ascii')
    with (HERE / name).open('xb') as stream:
        stream.write(raw)

def source_record(rel):
    raw = (ROOT / rel).read_bytes()
    text = raw.decode('utf-8')
    record = {'path': str(ROOT / rel), 'bytes': len(raw), 'sha256': digest(raw)}
    if rel.endswith('.py'):
        record['functions'] = [
            {'name': node.name, 'line': node.lineno, 'end_line': node.end_lineno}
            for node in ast.walk(ast.parse(text)) if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))]
    return record

def main():
    put('START.json', {'time_ns': time.time_ns(), 'scope': 'local read-only public registered host match and static source audit',
        'ssh_allowed': False, 'entry_or_case_execution_allowed': False, 'private_key_read': False})
    files = ('launch_prep_02/prepared_wrapper.py', 'launch_prep_02/PREPARED_COMMAND.json',
             'launch_prep_02/APPROVAL_ASCII.json', 'launch_prep_02/TRANSPORT_ASCII.json',
             'launch_prep_02/FILES.json', 'FILES.json', 'validation_entry.py', 'contract.py',
             'prepare_stdin.py', 'protocol.py', 'execution_01/entry.stderr', 'execution_02/entry.stderr')
    before = {name: source_record(name) for name in files}
    put('SOURCES_BEFORE.json', before)
    # Match the entry's actual default-encoding JSON read without executing the entry.
    config = json.loads((PREP / 'TRANSPORT_ASCII.json').read_text())
    approval = json.loads((PREP / 'APPROVAL_ASCII.json').read_text())
    prepared = json.loads((PREP / 'PREPARED_COMMAND.json').read_text())
    registered = 'thsxw@10.4.42.243'
    expected = 'SHA256:byleXj0cb66aHD3OHjb/lQ181pSSKDxVNyxCYEQv2gc'
    if config['host'] != registered or config['host_fingerprint'] != expected:
        raise ValueError('actual config differs from registered host binding')
    command = ['ssh-keygen', '-F', '10.4.42.243', '-f', config['known_hosts']]
    put('QUERY_COMMAND.json', {'argv': command, 'resolved_executable': shutil.which(command[0]),
        'local_python': sys.executable, 'python_version': sys.version,
        'default_encoding': locale.getpreferredencoding(False), 'stdout_decode': 'utf-8 (bytes.decode default)',
        'private_identity_path_referenced_only': config['identity_file'],
        'actual_approval_object': approval, 'prepared_command': prepared})
    started = time.time_ns()
    result = subprocess.run(command, capture_output=True, timeout=2, check=False)
    finished = time.time_ns()
    put('ssh-keygen.stdout', result.stdout)
    put('ssh-keygen.stderr', result.stderr)
    put('QUERY_EXIT.json', {'exit_code': result.returncode, 'started_ns': started, 'finished_ns': finished,
        'stdout_bytes': len(result.stdout), 'stderr_bytes': len(result.stderr),
        'stdout_sha256': digest(result.stdout), 'stderr_sha256': digest(result.stderr)})
    if result.returncode:
        raise RuntimeError('local registered-host lookup failed; no retry')
    text = result.stdout.decode()
    records = []
    notices = []
    first_rejection = None
    for line_number, line in enumerate(text.splitlines(), 1):
        if not line or line.startswith('#'):
            notices.append({'stdout_line': line_number, 'text': line, 'entry_skips': True})
            continue
        fields = line.split()
        marker = fields[0] if fields and fields[0].startswith('@') else None
        offset = 1 if marker else 0
        key_type = fields[offset + 1] if len(fields) > offset + 1 else None
        raw_key = fields[offset + 2] if len(fields) > offset + 2 else None
        trailing_count = max(0, len(fields) - (offset + 3))
        row = {'record_index': len(records) + 1, 'stdout_line': line_number,
            'field_count': len(fields), 'marker': marker,
            'key_type': key_type, 'trailing_comment_present': trailing_count > 0,
            'trailing_comment_field_count': trailing_count,
            'shape_without_key_material': ('[marker] ' if marker else '') + '[host] ' + str(key_type) + ' [public-key-base64]' + (' [comment]' if trailing_count else ''),
            'entry_field1': fields[1] if len(fields) > 1 else None,
            'entry_len_not_3': len(fields) != 3,
            'entry_field1_not_ed25519': len(fields) <= 1 or fields[1] != 'ssh-ed25519'}
        if raw_key is not None:
            try:
                blob = base64.b64decode(raw_key, validate=True)
                row['fingerprint'] = 'SHA256:' + base64.b64encode(hashlib.sha256(blob).digest()).decode('ascii').rstrip('=')
                row['fingerprint_matches_bound_ed25519'] = row['fingerprint'] == expected
            except ValueError as exc:
                row['public_key_decode_error'] = str(exc)
        row['entry_shape_assertion_rejects'] = row['entry_len_not_3'] or row['entry_field1_not_ed25519']
        if row['entry_shape_assertion_rejects'] and first_rejection is None:
            first_rejection = {'record_index': row['record_index'], 'stdout_line': line_number,
                'field_count': len(fields), 'entry_field1': row['entry_field1'],
                'len_not_3': row['entry_len_not_3'], 'field1_not_ed25519': row['entry_field1_not_ed25519']}
        records.append(row)
    report = {'query_exit_code': result.returncode, 'registered_host': registered,
        'expected_ed25519_fingerprint': expected, 'notices': notices, 'records': records,
        'first_entry_shape_rejection': first_rejection,
        'entry_source_assertion': "if len(fields)!=3 or fields[1]!='ssh-ed25519':raise ValueError('unexpected host key type')",
        'entry_called': False, 'transport_called': False, 'ssh_called': False,
        'private_key_read': False, 'unrelated_known_hosts_entries_returned': False}
    put('PUBLIC_MATCH_SHAPES.json', report)
    after = {name: source_record(name) for name in files}
    put('SOURCES_AFTER.json', after)
    if before != after:
        raise RuntimeError('bound local source changed during read-only audit')
    put('FILES.json', {p.name: {'bytes': p.stat().st_size, 'sha256': digest(p.read_bytes())}
                       for p in sorted(HERE.iterdir()) if p.is_file()})
    print(json.dumps({'source_bindings_unchanged': True, **report}, ensure_ascii=True))
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
