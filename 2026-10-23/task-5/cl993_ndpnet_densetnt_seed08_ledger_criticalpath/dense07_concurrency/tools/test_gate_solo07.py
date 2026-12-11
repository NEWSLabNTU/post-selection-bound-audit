"""Must-pass and must-fail cases of gate_solo07.py, from REAL 133 records with only the 07 weight fields supplied
(they cannot exist before the 07 training ends).

Pass: real preflight (07 fields set to a synthetic transfer record) + real solo reading taken after 06 ended + real
reference reading taken while 06 ran; --now = solo start + 60 s.
Fail A (one field): available_bytes one byte below the requirement -> only the disk check fails.
Fail B (one field): 06 exit_code.txt "1" -> only the exit check fails.
Usage: python -B test_gate_solo07.py <preflight> <solo after 06 ended> <reference solo while 06 ran> <scratch folder (new)>
"""
import datetime
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
pre_p, solo_p, ref_p, work = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
work.mkdir(exist_ok=False)


def last_json(p):
    lines = p.read_text(encoding='utf-8').splitlines()
    return json.loads([x for x in lines if x.startswith('{')][-1])


def write(p, obj):
    p.write_text(f'PC_START synthetic copy\n--- remote output ---\n{json.dumps(obj)}\n--- end ---\n', encoding='utf-8')


pre = last_json(pre_p)
w = dict(bytes=5907239, sha256='a' * 64)
rc = dict(bytes=403, sha256='b' * 64)
pre['checkpoint_07'] = w
pre['receipt_07'] = rc
pre['receipt_07_json'] = dict(checkpoint_sha256=w['sha256'])
pre['checkpoint_07_dir_exists'] = True
write(work / 'preflight_with_07.txt', pre)
(work / 'transfer.json').write_text(json.dumps([dict(name='last.pt', **w), dict(name='formal_20261007.complete.json', **rc)]))
solo = last_json(solo_p)
now = (datetime.datetime.fromisoformat(solo['start']) + datetime.timedelta(seconds=60)).isoformat()


def gate(solo_path, tag):
    r = subprocess.run([sys.executable, '-B', str(HERE / 'gate_solo07.py'), '--preflight', str(work / 'preflight_with_07.txt'),
                        '--solo', str(solo_path), '--transfer', str(work / 'transfer.json'), '--ref-solo', str(ref_p),
                        '--now', now], capture_output=True, text=True)
    (work / f'{tag}_output.txt').write_text(r.stdout + r.stderr, encoding='utf-8')
    return r, [x.split(':')[0] for x in r.stdout.splitlines() if x.startswith('FAIL')]


r1, f1 = gate(solo_p, 'pass_case')
need = int(float(re.search(r"available bytes >= full 07 ledger \+ M: observed \d+ expected '>= ([\d,]+)'",
                           r1.stdout).group(1).replace(',', '')))
sa = dict(solo, available_bytes=need - 1)
write(work / 'solo_disk_short.txt', sa)
r2, f2 = gate(work / 'solo_disk_short.txt', 'fail_disk')
sb = json.loads(json.dumps(solo))
sb['ledgers']['20261006']['exit_code.txt'] = '1'
write(work / 'solo_06_exit1.txt', sb)
r3, f3 = gate(work / 'solo_06_exit1.txt', 'fail_exit')
ok1 = r1.returncode == 0 and f1 == []
ok2 = r2.returncode == 1 and f2 == ['FAIL available bytes >= full 07 ledger + M']
ok3 = r3.returncode == 1 and f3 == ['FAIL 06 ended with exit 0']
print(f'{"AS EXPECTED" if ok1 else "UNEXPECTED"}: real records + 07 fields: exit {r1.returncode} (expected 0), failed {f1}')
print(f'{"AS EXPECTED" if ok2 else "UNEXPECTED"}: available one byte short: exit {r2.returncode} (expected 1), failed {f2}')
print(f'{"AS EXPECTED" if ok3 else "UNEXPECTED"}: 06 exit code 1: exit {r3.returncode} (expected 1), failed {f3}')
print('RESULT', 'PASS' if ok1 and ok2 and ok3 else 'FAIL')
raise SystemExit(0 if ok1 and ok2 and ok3 else 1)
