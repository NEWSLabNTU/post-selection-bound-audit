"""Wait for the DenseTNT 20261007 completion receipt on 118 (read-only), by running `transfer07.py check` every
600 s (plan step 2), each into its own record receipt_check_NN.txt. Exits when the receipt is listed, after three
consecutive ssh failures, or at the cap.

Cap 2026-12-07 23:30 +08:00. Basis: epoch 30 of 20261007 began at 18:31:37 (records/progress118_07_02.txt); the
slowest epoch so far took 6,603 s, so two slowest epochs end about 22:12; 23:30 leaves 78 min beyond that. Reaching
the cap means something other than slow training is happening and is reported, not waited out.
Usage: python -B watch118_receipt.py <first record number>
"""
import datetime
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REC = HERE.parent / 'records'
CAP = datetime.datetime(2026, 12, 7, 23, 30, tzinfo=datetime.timezone(datetime.timedelta(hours=8)))
n = int(sys.argv[1])
fails = 0
log = (REC / 'receipt_watch.log').open('a', encoding='utf-8', buffering=1)


def say(*p):
    line = datetime.datetime.now().astimezone().isoformat(timespec='seconds') + ' ' + ' '.join(str(x) for x in p)
    print(line, file=log)
    print(line, flush=True)


say('START cap', CAP.isoformat())
while True:
    name = f'receipt_check_{n:02d}.txt'
    r = subprocess.run([sys.executable, '-B', str(HERE / 'transfer07.py'), 'check', name], capture_output=True, text=True,
                       timeout=120)
    text = (REC / name).read_text(encoding='utf-8')
    exit_line = [x for x in text.splitlines() if x.startswith('SSH_EXIT')]
    code = exit_line[0].split()[1] if exit_line else '?'
    listed = [x for x in text.splitlines() if 'formal_20261007.complete.json' in x and 'cannot access' not in x
              and not x.startswith('COMMAND')]
    say(name, 'ssh_exit', code, 'receipt_listed', bool(listed))
    if listed:
        say('RECEIPT_PRESENT', listed[0][:300])
        raise SystemExit(0)
    fails = fails + 1 if code not in ('0', '2') else 0
    if fails >= 3:
        say('STOP three consecutive ssh failures')
        raise SystemExit(3)
    if datetime.datetime.now().astimezone() >= CAP:
        say('STOP cap reached without receipt')
        raise SystemExit(4)
    n += 1
    time.sleep(600)
