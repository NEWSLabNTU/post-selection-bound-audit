"""One authorized read-only stop check per invocation; no connection retry and no request writing."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FORMAL = HERE.parents[2]
sys.path[:0] = [str(FORMAL), str(FORMAL.parent)]
import runner_common_cl98 as C

plan = json.loads((HERE / 'CHECK_PLAN.json').read_bytes())
script = (HERE / 'remote_check.py').read_bytes()
if C.sha(script) != plan['remote_script_sha256']:
    raise ValueError('record=remote_check.py field=SHA-256: mismatch')
payload = dict(plan['payload'])
baseline_path = HERE / 'BASELINE.json'
if baseline_path.exists():
    payload['baseline_epoch'] = json.loads(baseline_path.read_bytes())['latest_step']['epoch']
data = C.stdin_bytes(payload, script)
compile(data, 'readonly_stop_check', 'exec')
scan = C.local_scan()
blocks = C.block_checks(scan, shutil.which('ssh'))
if blocks['problems'] or scan.get('powershell_returncode') != 0 or not scan.get('process_total'):
    raise ValueError('record=stop_check field=local_scan: ' + repr(blocks['problems']))
used = [int(p.name[6:]) for p in HERE.glob('check_[0-9][0-9]') if p.is_dir()]
folder = HERE / ('check_%02d' % (max(used, default=0) + 1))
folder.mkdir()
C.dump(folder / 'PRE_SSH.json', {'clock': C.now_pair(), 'payload': payload, 'stdin_sha256': C.sha(data), 'scan': scan, 'block_checks': blocks})
start = C.now_pair()
try:
    cp = subprocess.run(C.SSH + [plan['interpreter'] + ' -B -I -S -'], input=data, capture_output=True, timeout=120)
    rc, out, err = cp.returncode, cp.stdout, cp.stderr
except subprocess.TimeoutExpired as exc:
    rc, out, err = None, exc.stdout or b'', exc.stderr or b''
(folder / 'stdout.jsonl').write_bytes(out)
(folder / 'stderr.txt').write_bytes(err)
rows, bad = C.jsonl_rows(out)
unknown = rc != 0 or bad != 0 or len(rows) != 1 or rows[0].get('section') != 'stop_check'
receipt = {'start': start, 'end': C.now_pair(), 'exit_code': rc, 'remote_completion_unknown': unknown, 'rows': rows, 'unparsable_lines': bad}
C.dump(folder / 'SSH_EXIT.json', receipt)
if unknown:
    print(json.dumps({'state': 'check_unknown_stop_and_report', 'receipt': str(folder / 'SSH_EXIT.json'), 'exit_code': rc, 'stderr': err.decode('utf-8', 'replace')[-2000:]}))
    raise SystemExit(1)
result = dict(rows[0], local_receipt=str(folder / 'SSH_EXIT.json'), local_end=receipt['end'])
if not baseline_path.exists():
    C.dump(baseline_path, result)
C.dump(HERE / 'LATEST_CHECK.json', result)
print(json.dumps(result, ensure_ascii=True))
