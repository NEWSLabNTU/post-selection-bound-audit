"""Must-pass and must-fail cases of gate_pre.py, built from REAL 133 records (preflight + solo reading) with only the
07 weight fields supplied (they cannot exist before the 07 training ends).

Pass: the real records, with checkpoint_07 / receipt_07 in a copy of the preflight set to a synthetic transfer record.
Fail (one field): the same, with available_bytes in a copy of the solo reading set to one byte below the requirement
(gate_pre prints the requirement; this script reads it from a first pass).
Usage: python -B test_gate_pre.py <real preflight record> <real solo record> <scratch folder (created, must not exist)>
"""
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
pre_p, solo_p, work = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
work.mkdir(exist_ok=False)


def last_json(p):
    lines = p.read_text(encoding='utf-8').splitlines()
    return json.loads([x for x in lines if x.startswith('{')][-1])


def write(p, obj):
    p.write_text(f'PC_START synthetic copy\n--- remote output ---\n{json.dumps(obj)}\n--- end ---\n', encoding='utf-8')


pre = last_json(pre_p)
w = dict(bytes=5907303, sha256='a' * 64)
rc = dict(bytes=403, sha256='b' * 64)
pre['checkpoint_07'] = w
pre['receipt_07'] = rc
pre['receipt_07_json'] = dict(checkpoint_sha256=w['sha256'])
pre['checkpoint_07_dir_exists'] = True
write(work / 'preflight_with_07.txt', pre)
(work / 'transfer.json').write_text(json.dumps([dict(name='last.pt', **w), dict(name='formal_20261007.complete.json', **rc)]))


def gate(solo):
    r = subprocess.run([sys.executable, '-B', str(HERE / 'gate_pre.py'), '--preflight', str(work / 'preflight_with_07.txt'),
                        '--solo', str(solo), '--transfer', str(work / 'transfer.json')], capture_output=True, text=True)
    return r


r1 = gate(solo_p)
(work / 'pass_case_output.txt').write_text(r1.stdout + r1.stderr, encoding='utf-8')
need = int(float(re.search(r"available bytes >= remaining growth of both \+ M: observed \d+ expected '>= ([\d,]+)'",
                           r1.stdout).group(1).replace(',', '')))
solo = last_json(solo_p)
solo['available_bytes'] = need - 1
write(work / 'solo_disk_short.txt', solo)
r2 = gate(work / 'solo_disk_short.txt')
(work / 'fail_case_output.txt').write_text(r2.stdout + r2.stderr, encoding='utf-8')
fails2 = [x.split(':')[0] for x in r2.stdout.splitlines() if x.startswith('FAIL')]
ok1 = r1.returncode == 0
ok2 = r2.returncode == 1 and fails2 == ['FAIL available bytes >= remaining growth of both + M']
print(f'{"AS EXPECTED" if ok1 else "UNEXPECTED"}: real records + 07 fields: exit {r1.returncode} (expected 0)')
print(f'{"AS EXPECTED" if ok2 else "UNEXPECTED"}: available one byte short: exit {r2.returncode} (expected 1), failed {fails2}')
print('RESULT', 'PASS' if ok1 and ok2 else 'FAIL')
raise SystemExit(0 if ok1 and ok2 else 1)
