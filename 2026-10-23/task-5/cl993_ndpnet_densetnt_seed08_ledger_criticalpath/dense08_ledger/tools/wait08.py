"""Local read-only wait for the three launch conditions of the DenseTNT 08 ledger (CL1017-02 section 3).

Usage: python -B wait08.py <log name in dense08_ledger/records/>
Every 60 min (every 30 min once the 118 completion receipt exists) it runs poll118_08.sh on 118 and poll133_08.sh on 133
(both read-only) and appends their raw output to the log. It exits, which wakes the session, when:
  0 CONDITIONS_MET   the 118 receipt exists with exit_code 0 and epoch 30, and 133 lists no compute process
  3 RECEIPT_BAD      the receipt exists but exit_code != 0 or epoch != 30
  4 TRAINING_GONE    neither training PID 704273 nor 704281 is alive and no receipt exists
  5 SSH_FAILING      three consecutive failed polls of either host
  6 CAP              2026-12-14T12:00+08:00 reached (latest training-end estimate 12-13 02:04 plus 34 h for the MTR
                     certificate on 133, whose end time is not known to this session)
It launches nothing and transfers nothing; the transfer and launch are done by the session after it wakes.
"""
import datetime
import json
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
sys.path.insert(0, str(T5 / 'cl820_labdrive_loader/exec'))
from transport import ssh  # noqa: E402

SSH133 = ['ssh', '-F', 'none', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o', 'UpdateHostKeys=no',
          '-o', 'ConnectTimeout=8', '-i', str(Path.home() / '.ssh/id_ed25519'), 'thsxw@10.4.42.133']
CAP = datetime.datetime(2026, 12, 14, 12, 0, tzinfo=datetime.timezone(datetime.timedelta(hours=8)))
log_path = HERE.parent / 'records' / sys.argv[1]
s118 = (HERE.parent / 'scripts/poll118_08.sh').read_bytes().replace(b'\r\n', b'\n')
s133 = (HERE.parent / 'scripts/poll133_08.sh').read_bytes().replace(b'\r\n', b'\n')


def now():
    return datetime.datetime.now().astimezone()


def call(cmd, body):
    try:
        r = subprocess.run(cmd, input=body, capture_output=True, timeout=120)
        return r.returncode, r.stdout.decode('utf-8', 'replace'), r.stderr.decode('utf-8', 'replace')[-400:]
    except subprocess.TimeoutExpired:
        return 'timeout', '', ''


fails = {'118': 0, '133': 0}
with log_path.open('x', encoding='utf-8') as log:
    def put(text):
        log.write(text + '\n'); log.flush(); print(text, flush=True)
    put(f'WAIT08_START {now().isoformat()} cap {CAP.isoformat()}')
    while True:
        t = now()
        rc1, o1, e1 = call(ssh('118', ['bash', '--noprofile', '--norc', '-s']), s118)
        rc3, o3, e3 = call(SSH133 + ['bash --noprofile --norc -s'], s133)
        put(f'=== POLL {t.isoformat()} 118 rc {rc1} 133 rc {rc3}\n{o1.strip()}\n{e1.strip()}\n--- 133\n{o3.strip()}\n{e3.strip()}')
        fails['118'] = fails['118'] + 1 if rc1 != 0 else 0
        fails['133'] = fails['133'] + 1 if rc3 != 0 else 0
        receipt = None
        if rc1 == 0:
            line = next((x for x in o1.splitlines() if x.startswith('COMPLETE_JSON ')), 'COMPLETE_JSON absent')
            if line != 'COMPLETE_JSON absent':
                receipt = json.loads(line[len('COMPLETE_JSON '):])
                if receipt.get('exit_code') != 0 or receipt.get('epoch') != 30:
                    put(f'EXIT 3 RECEIPT_BAD {now().isoformat()}'); sys.exit(3)
            else:
                pids = next((x for x in o1.splitlines() if x.startswith('PIDS')), 'PIDS').split()[1:]
                if not pids:
                    put(f'EXIT 4 TRAINING_GONE {now().isoformat()}'); sys.exit(4)
        if receipt is not None and rc3 == 0:
            apps = o3.split('APPS_BEGIN', 1)[1].split('APPS_END', 1)[0].strip()
            if apps == '':
                put(f'EXIT 0 CONDITIONS_MET {now().isoformat()}'); sys.exit(0)
        if max(fails.values()) >= 3:
            put(f'EXIT 5 SSH_FAILING {now().isoformat()} {fails}'); sys.exit(5)
        if now() >= CAP:
            put(f'EXIT 6 CAP {now().isoformat()}'); sys.exit(6)
        time.sleep(1800 if receipt is not None else 3600)
