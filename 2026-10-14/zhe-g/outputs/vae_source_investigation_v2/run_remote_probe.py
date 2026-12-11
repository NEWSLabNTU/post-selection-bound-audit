"""Run one fixed read-only SSH stdin probe; retain local PID, output and identity."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess

parser = argparse.ArgumentParser()
parser.add_argument('--port', choices=('52950', '48329'), required=True)
parser.add_argument('--python', choices=('python3', '/root/miniconda3/bin/python'), default='python3')
parser.add_argument('--attempt', choices=('1', '2'), default='1')
parser.add_argument('--probe', choices=('records', 'archives', 'integrity'), default='records')
args = parser.parse_args()
host = {'52950': 'connect.bjb2.seetacloud.com', '48329': 'connect.bjb1.seetacloud.com'}[args.port]
root = Path(__file__).resolve().parent
script = root / {'records': 'probe_server_records.py', 'archives': 'probe_server_archives.py', 'integrity': 'probe_archive_integrity.py'}[args.probe]
output = root / ('server_' + args.port + ('' if args.probe == 'records' else '_' + args.probe) + ('' if args.attempt == '1' else '_attempt' + args.attempt))
output.mkdir(exist_ok=True)
payload = script.read_bytes()
command = ['ssh.exe', '-T', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=10',
           '-o', 'StrictHostKeyChecking=yes', '-p', args.port, 'root@' + host,
           args.python + ' -I -S -']
record = {'utc_start': datetime.now(timezone.utc).isoformat(), 'port': int(args.port),
          'attempt': int(args.attempt),
          'probe': args.probe,
          'host': host, 'argv': command, 'script_sha256': hashlib.sha256(payload).hexdigest(),
          'remote_files_write_requested': False, 'training': False, 'model_forward': False}
with (output / 'STDOUT.txt').open('wb') as stdout, (output / 'STDERR.txt').open('wb') as stderr:
    process = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=stdout, stderr=stderr)
    record['local_ssh_pid'] = process.pid
    (output / 'RUN.json').write_text(json.dumps(record, indent=2) + '\n', encoding='utf-8')
    try:
        process.communicate(payload, timeout=240 if args.probe == 'archives' else 180)
        record['exit_code'] = process.returncode
    except subprocess.TimeoutExpired:
        process.terminate()
        process.communicate(timeout=15)
        record['timeout'] = True
        record['exit_code'] = process.returncode
    record['utc_end'] = datetime.now(timezone.utc).isoformat()
    (output / 'RUN.json').write_text(json.dumps(record, indent=2) + '\n', encoding='utf-8')
if record['exit_code'] != 0:
    print(json.dumps(record))
    raise SystemExit(1)
text = (output / 'STDOUT.txt').read_text(encoding='utf-8')
result = json.loads(text)
(output / 'PROBE.json').write_text(text, encoding='utf-8')
if args.probe == 'records':
    print(json.dumps({'port': args.port, 'host': result['host'],
                      'source_files_considered': result['source_files_considered'],
                      'source_matches': len(result['source_matches']),
                      'artifact_identity': len(result['artifact_identity']),
                      'training_logs': len(result['training_logs']),
                      'history_records': len(result['history_matches']), 'errors': result['errors']}))
elif args.probe == 'archives':
    print(json.dumps({'port': args.port, 'archives': [
        {k:a.get(k) for k in ('path','exists','members_seen','source_files_read','complete_header_traversal','stopped_at_time_limit','archive_stat_unchanged','error')}
        for a in result['archives']]}))
else:
    print(json.dumps(result))
