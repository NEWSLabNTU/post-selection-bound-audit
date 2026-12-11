"""CL539 stop report: machine-check its figures, SHAs and cited paths against the saved records.
Judges the report's quotations only, not the package and not the wording of decisions or inferences."""
import hashlib
import math
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
rep = (H / 'REPORT_CL471_COUNTS_STOP_20261123.md').read_text(encoding='utf-8').replace('\r\n', '\n')
bad = []
n = 0


def check(name, ok):
    global n
    n += 1
    print('OK  ' if ok else 'DIFF', name)
    if not ok:
        bad.append(name)


def rec(name):
    return (H / 'records' / name).read_bytes().decode('utf-8', 'replace').replace('\r', '')


def shas(name):
    return {b: a for a, b in re.findall(r'^([0-9a-f]{64}) \*(\S+)$', rec(name), re.M)}


for g, c in (('switch', 76), ('release', 34), ('other', 21)):
    check('rerun ' + g, 'PACKAGE_REHEARSAL group=%s cases=%d differences=0' % (g, c) in rec('s15_rehearsal_%s_2.txt' % g))
check('after checks empty', all(rec(x).strip() == '' for x in ('s15_rehearsal_after_check.txt', 's15_chain_after_check_1.txt', 's15_chain_after_check_2.txt')))
first, second = shas('s13_rehearsal_before_run.sha256'), shas('s15_rehearsal_before.sha256')
table = re.findall(r'^\| `([^`]+)` \| `([0-9a-f]{64})` \|$', rep, re.M)
check('nine package files', len(table) == 9)
for path, sha in table:
    p = path.replace('\\', '/')
    check('package sha ' + path, first.get(p) == second.get(p) == sha == hashlib.sha256((H / p).read_bytes()).hexdigest())
a, b = rec('s13_command_facts_142_1.txt'), rec('s15_world_readings_1.txt')
for x in ('FACT sig_masks [0000000001001007 0000000000000000]', 'FACT term_default [0]', 'FACT parent [1]'):
    check('side by side ' + x, x in a and x in b)
for mode, k in (('launch', 46), ('checker_refuses', 29), ('freeze_fails', 25)):
    check('chain ' + mode, 'CHAIN_REHEARSAL mode=%s items=%d differences=0' % (mode, k) in rec('s15_chain_%s_1.txt' % mode))
check('chain facts', '(705832, ' in rec('s15_chain_launch_1.txt') and rec('s15_chain_launch_1.txt').count("No module named 'torch'") >= 4)
c = rec('s15_counts_1.txt')
check('counts', 'items=32 differences=5' in c and len(re.findall(r'^DIFF .*probe', c, re.M)) == 5 and len(re.findall(r'^OK ', c, re.M)) == 27)
d = rec('s15_counts_diag_1.txt')
check('counts diagnostic', '"daemon": []' in d and re.search(r'"other_daemons": \[\d+\]', d) is not None)
check('counts candidate', 'item_calls=7 identical=True' in rec('s15_make_counts_v2.txt'))
t = rec('s15_timeout_diag_1.txt')
check('timeout diagnostic', 'bytes=5365 input=bytes timeout=1 child=6 -> TimeoutExpired after 6.16 s' in t
      and 'bytes=5365 stdin=file timeout=1 child=6 -> TimeoutExpired after 1.09 s' in t)
w = rec('s15_watch_drill_1.txt')
check('watch drill', 'WATCH_DRILL items=70 differences=0' in w and 'rc 0, 0 probe lines' in w)
check('transport', 'TRANSPORT items=9 differences=0' in rec('s15_transport_1.txt'))
check('prerequisite 1', 'read=750 ' in rec('s15_prereq1.txt') and 'items=3 differences=0' in rec('s15_prereq1.txt'))
i = rec('s15_import_writes_142_2.txt')
check('import probe', i.count('STAGE ') == 3 and 'STAGE failed' not in i and 'ATTEMPT open ' not in i and i.count('ATTEMPT os.mkdir /home/') == 2)
r = rec('s15_root_space_142_1.txt')
check('first recovered reading', 'NOW 2026-11-23T01:05:33' in r and round(int(re.search(r'SPACE /home /home \d+ (\d+)', r).group(1)) / 1e9, 1) == 105.0)
al = (H / 'raw/log_alarm_v1.log').read_text(encoding='utf-8')
check('recovered event', '01:06:53+08:00 EVENT recovered' in al and 'home_avail=114254405632' in al and 'ARMED pid=33932' in al)
k = rec('s15_hold_look.txt')
check('state', all(x in k for x in ('NOW 2026-11-23T01:17:31', 'verified_markers 16', 'ok_markers 15', 'batch-0015-wayformer-full.running', 'hold sha 048142d9',
                                    'daemon_pids [1176095 ]', 'state d1e5a613', 'acceptance_0001 6afccd1c', 'AVAIL /home 236242669568'))
      and k.count('absent ') == 7 and int(re.search(r'AVAIL /tmp3 (\d+)', k).group(1)) // 10**9 == 3835)
check('19 minutes at 718 GB/h', math.floor(236.242669568 / 718 * 60) == 19 and '718 GB/h' in rec('s08_alarm_table.txt'))
check('old watcher', 'recorded_pid=11576 is_bash_now=True' in rec('s15_local_processes_old_watcher.txt')
      and re.search(r'01:16:57\S+ .*acked=,home,', rec('s15_watcher_log_tail.txt')) is not None)
p = rec('s15_local_processes_final.txt')
check('new watcher and alarm', 'recorded_pid=37236 is_bash_now=True' in p and 'recorded_pid=33932 is_python_now=True' in p
      and '01:07:44' in rec('s15_watcher_winpid.txt'))
check('compare', 'NOT_FROZEN_YET' in rec('s15_acceptance_compare.txt'))
s = rec('s15_scan_all.txt')
check('scan', 'tool calls scanned 54 hits 63' in s and 'file_tool_write unprotected 19' in s and 'process_stop unprotected 1' in s
      and 'redirect_truncate noclobber 43' in s and 'SCANNED transcripts=18 scanner_failures=0' in s
      and all('[]' in x for x in s.split('\n') if x.startswith('TOOLS')))
check('delivered unchanged', rec('s15_delivered_unchanged.txt').strip() == '')
for rel in ('checks/s15_rehearse_counts_v2.py', 'remote/watch_v5_2.py', 'checks/s15_drill_watch_v2.py'):
    check('candidate sha ' + rel, hashlib.sha256((H / rel).read_bytes()).hexdigest() in rep)
check('ruling sha', hashlib.sha256((H.parent / 'cl539_rulings_0054/RULING_CL471_REHEARSAL_RERUN.md').read_bytes()).hexdigest() in rep)
for path in sorted(set(re.findall(r'`((?:records|checks|remote)\\[A-Za-z0-9_.\\]+)`', rep))):
    check('exists ' + path, (H / path.replace('\\', '/')).exists())
print('VERIFY_REPORT checked=%d differences=%d %s' % (n, len(bad), bad))
raise SystemExit(1 if bad else 0)
