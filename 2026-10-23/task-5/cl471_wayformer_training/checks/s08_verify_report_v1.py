"""CL471 alarm report: machine-check its quoted block, figures and cited paths against the saved records.
Not checked: the wording of inferences, the cited code line numbers, and what was said in chat."""
import math
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
rep = (H / 'REPORT_CL471_HOME_ALARM_20261122.md').read_text(encoding='utf-8').replace('\r\n', '\n')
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
check('quoted table equals the record', len(blocks) == 1 and blocks[0].strip() == rec('s08_alarm_table.txt').strip())
a = rec('s08_acceptance_compare.txt')
check('compare', 'NOT_FROZEN_YET' in a and 'rc=2' in a and a.count('6afccd1c') == 2)
k = rec('s08_look_5.txt')
check('look 5 state', 'NOW 2026-11-22T22:38:05' in k and 'daemon_pids [1176095 ]' in k and 'train_or_launch 0' in k and 'compute processes: []' in k
      and k.count('6afccd1c') >= 2 and 'loop error' not in k and 'ok_markers 14' in k)
check('look 5 space', round(int(re.search(r'AVAIL /home (\d+)', k).group(1)) / 1e9, 1) == 33.3 and int(re.search(r'AVAIL /tmp3 (\d+)', k).group(1)) // 10**9 == 3964)
for sha in ('6582177450b32e594d5060389fce508f3c8d8f7f110e8e184cbc1d28eae7305f', 'bc5105365f8ade8e05abdd55576a9b4d905faf7dea6f4d1eb502789193e0d901',
            '4e2cc2363f3483132830b1ac4e94c13fe574d757d9beec197b04af2106160a3f'):
    check('placed ' + sha[:8], sha in k)
e = rec('s08_home_evidence_1.txt')
check('evidence', 'SAMPLE 1 2026-11-22T22:34:40' in e and 'SAMPLE 12 2026-11-22T22:35:36' in e and 'xfer_markers 14' in e and 'options -i and --output' in e
      and '22:33 /home/aeon' in e and '21:59 /home/shiritai' in e and '21:57 /home/allen0814' in e)
check('20.7 GB under the line', round((82e9 - 61270278144) / 1e9, 1) == 20.7)
check('at least 8 times 80.7', math.floor(717 / 80.7) == 8)
check('50 minutes', (22 * 60 + 32) - (21 * 60 + 42) == 50)
p = rec('s08_local_processes_2.txt')
check('local processes', 'recorded_pid=11576 is_bash_now=True' in p and 'age_min=3.5' in p and 'PIPELINE alive' in p)
check('watcher restart', 'STARTED 2026-11-22T22:36:08' in rec('s08_watcher_winpid.txt') and 'ARGS launch home' in rec('s08_watcher_winpid.txt'))
s = rec('s08_scan_all.txt')
check('scan', 'tool calls scanned 30 hits 26' in s and 'file_tool_write unprotected 6' in s and 'redirect_truncate noclobber 20' in s and 'SCANNED transcripts=12 scanner_failures=0' in s)
check('edit timing', rec('s08_edit_timing.txt').count('True') == 3)
check('delivered unchanged', rec('s08_delivered_unchanged.txt').strip() == '')
for path in sorted(set(re.findall(r'`((?:records|checks|remote|raw)\\[A-Za-z0-9_.\\]+)`', rep))):
    check('exists ' + path, (H / path.replace('\\', '/')).exists())
print('VERIFY_REPORT checked=%d differences=%d %s' % (n, len(bad), bad))
raise SystemExit(1 if bad else 0)
