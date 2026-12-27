"""Local read-only wait for the launch conditions of the DenseTNT 08 ledger, r3 (CL1017-12). Supersedes wait08_r2.py.
r3: processes of this account (MTR) and of unreadable owner no longer block (SUPPLEMENT_CL1017_12 section 1); the raw
poll, which lists them, is still logged. Made by make_s08_r4.py from wait08_r2.py; nothing else changed.

Usage: <python> -B wait08_r3.py <log name in dense08_ledger/records/>
Same as wait08.py (CL1017-02 section 3) except the card condition (REPLY_CL1017_11): other accounts' processes may share
133 GPU0. Every 60 min (every 30 min once the 118 completion receipt exists) it runs scripts/poll118_08.sh on 118 and
scripts_r2/poll133_08_r2.sh on 133 (both read-only), appends their raw output and its decision to the log, and exits:
  0 CONDITIONS_MET   the 118 receipt exists with exit_code 0 and epoch 30, and on 133 FREE_MIB >= THRESHOLD_FREE_MIB
                     (r3: this account's and unreadable-owner processes on the card do not block)
  3 RECEIPT_BAD      the receipt exists but exit_code != 0 or epoch != 30
  4 TRAINING_GONE    neither training PID 704273 nor 704281 is alive and no receipt exists
  5 SSH_FAILING      three consecutive failed polls of either host
  6 CAP              2026-12-14T12:00+08:00 reached (unchanged from wait08.py)
It launches nothing and transfers nothing. THRESHOLD_FREE_MIB is read from corun/THRESHOLD_CORUN_01.txt at start.
"""
import datetime
import json
import re
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
D = HERE.parent
THRESHOLD_FREE_MIB = int(re.search(r'^THRESHOLD_FREE_MIB (\d+) = ', (D / 'corun/THRESHOLD_CORUN_01.txt').read_text(encoding='utf-8'),
                                   re.M).group(1))
CAP = datetime.datetime(2026, 12, 14, 12, 0, tzinfo=datetime.timezone(datetime.timedelta(hours=8)))


def decide(o3, threshold=THRESHOLD_FREE_MIB):
    """Card decision from the raw poll133_08_r2.sh output. Returns (ok, reasons)."""
    reasons = []
    self_uid = re.search(r'^SELF_UID (\d+)$', o3, re.M)
    free = re.search(r'^FREE_MIB (\d+)$', o3, re.M)
    if '\nAPPS_BEGIN\n' not in '\n' + o3 or '\nAPPS_END' not in o3:
        return False, ['apps block missing']
    if not self_uid:
        return False, ['SELF_UID missing']
    if not free:
        return False, ['FREE_MIB missing']
    block = o3.split('APPS_BEGIN', 1)[1].split('APPS_END', 1)[0]
    for line in block.strip().splitlines():
        m = re.match(r'^APP pid=(\d+) uid=(\S+) ', line)
        if not m:
            reasons.append('unparsed app line: ' + line[:120])
        elif m.group(2) in ('UNKNOWN', self_uid.group(1)):
            pass  # r3 (CL1017-12): this account's (MTR) and unreadable-owner processes no longer block; logged raw
    if int(free.group(1)) < threshold:
        reasons.append(f'free {free.group(1)} MiB < {threshold}')
    return not reasons, reasons


def main():
    sys.path.insert(0, str(HERE.parents[2] / 'cl820_labdrive_loader/exec'))
    from transport import ssh
    ssh133 = ['ssh', '-F', 'none', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o', 'UpdateHostKeys=no',
              '-o', 'ConnectTimeout=8', '-i', str(Path.home() / '.ssh/id_ed25519'), 'thsxw@10.4.42.133']
    log_path = D / 'records' / sys.argv[1]
    s118 = (D / 'scripts/poll118_08.sh').read_bytes().replace(b'\r\n', b'\n')
    s133 = (D / 'scripts_r2/poll133_08_r2.sh').read_bytes().replace(b'\r\n', b'\n')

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
        put(f'WAIT08_R3_START {now().isoformat()} cap {CAP.isoformat()} threshold_free_mib {THRESHOLD_FREE_MIB}')
        while True:
            t = now()
            rc1, o1, e1 = call(ssh('118', ['bash', '--noprofile', '--norc', '-s']), s118)
            rc3, o3, e3 = call(ssh133 + ['bash --noprofile --norc -s'], s133)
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
            if rc3 == 0:
                ok, reasons = decide(o3)
                put(f'CARD {"OK" if ok else "WAIT"} {reasons} receipt {"present" if receipt is not None else "absent"}')
                if receipt is not None and ok:
                    put(f'EXIT 0 CONDITIONS_MET {now().isoformat()}'); sys.exit(0)
            if max(fails.values()) >= 3:
                put(f'EXIT 5 SSH_FAILING {now().isoformat()} {fails}'); sys.exit(5)
            if now() >= CAP:
                put(f'EXIT 6 CAP {now().isoformat()}'); sys.exit(6)
            time.sleep(1800 if receipt is not None else 3600)


if __name__ == '__main__':
    main()
