"""CL471 start report: machine-check its quoted blocks and figures against the saved records."""
import hashlib
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
rep = (H / 'REPORT_CL471_START_20261122.md').read_text(encoding='utf-8').replace('\r\n', '\n')
bad = []
n = 0


def check(name, ok):
    global n
    n += 1
    print('OK  ' if ok else 'DIFF', name)
    if not ok:
        bad.append(name)


def rec(name):
    return (H / 'records' / name).read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n')


blocks = re.findall(r'```\n(.*?)```', rep, re.S)
check('three quoted blocks', len(blocks) == 3)
for body, name in zip(blocks, ('s07_step0b_verify.txt', 's07_step0b_final_state.txt', 's07_watcher_first_round.txt')):
    check('block equals ' + name, body.strip() == rec(name).strip())
e = rec('s07_step1_evidence.txt')
check('three success conditions', 'START_SUCCESS' in e and e.count(' OK ') == 3 and '0076_10.2.15.142' in e and 'STARTED pid=1176095 2026-11-22T21:01:43+08:00' in e)
for name in ('s07_step0_judge.txt', 's07_step0b_judge.txt'):
    check('PROCEED ' + name, 'PROCEED' in rec(name) and rec(name).count('OK  ') == 18)
b = rec('s07_step0b_backend.txt')
check('backend lines', '210:  "ledger_endpoint"' in b and '216:  "local_budget"' in b and '219-    "quota_bytes"' in b
      and 'BACKEND class=LocalBudgetBackend' in b and '25:"state": "LOCAL_SETTLED"' in b)
a = rec('s07_after_start_1.txt')
check('after start', 'daemon_pids [1176095 ]' in a and 'formal_daemons_any 1' in a and 'train_or_launch 0' in a and 'ok_markers 13' in a
      and 'NOW 2026-11-22T21:01:49' in a and 'loop error' not in a and 'ALERT PRECONDITION' not in a and a.count('6afccd1c') == 3)
r = rec('s07_home_rate_3.txt')
check('rates', '291.89 GB/h' in r and '70.83 GB/h' in r and '346186657792' in r and '261131755520' in r)
check('16 minutes after the alarm', int(82e9 / 291.89e9 * 60) == 16)
check('294 GB for one hour', 293 <= 291.89 + 1.219420904 <= 294)
need = (252625956864 - 82e9) / 1e9
check('about 170 GB/h to cross in one hour (%.2f)' % need, 170 <= need <= 171)
p = rec('s07_local_processes_after.txt')
check('local processes', 'recorded_pid=31016 is_bash_now=True' in p and 'age_min=2.6' in p and 'age_min=0.1' in p and 'count=24' in p)
s = rec('s07_scan_all.txt')
check('scan', 'tool calls scanned 30 hits 36' in s and 'file_tool_write unprotected 11' in s and 'redirect_truncate noclobber 25' in s
      and 'SCANNED transcripts=12 scanner_failures=0' in s)
check('delivered unchanged', rec('s07_delivered_unchanged.txt').strip() == '' and 'FAILED' not in rec('s07_scripts_unchanged.txt'))
check('ruling', hashlib.sha256((H.parent / 'cl508_cl471_s06_gate/GATE_CL471_S06_AND_RULINGS.md').read_bytes()).hexdigest().startswith('b755f6cc'))
for path in sorted(set(re.findall(r'`((?:records|checks|remote|raw)\\[A-Za-z0-9_.\\]+)`', rep))):
    check('exists ' + path, (H / path.replace('\\', '/')).exists())
print('VERIFY_REPORT checked=%d differences=%d %s' % (n, len(bad), bad))
raise SystemExit(1 if bad else 0)
