"""CL471 supplement 06: machine-check the figures, SHA prefixes and paths the report quotes against the files they come from."""
import hashlib
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
R = H / 'raw/rehearsal_s06_20261122T193953'
C = H / 'raw/rehearsal_s06_candidates_20261122T201611'
rep = (H / 'REPORT_CL471_SUPPLEMENT_06.md').read_text(encoding='utf-8')
bad = []
n = 0


def check(name, ok):
    global n
    n += 1
    print('OK  ' if ok else 'DIFF', name)
    if not ok:
        bad.append(name)


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def rec(p):
    return (H / 'records' / p).read_text(encoding='utf-8', errors='replace')


for path, full in re.findall(r'^\| `((?:remote|checks)\\[^`]+)` \| `([0-9a-f]{64})`', rep, re.M):
    check('sha ' + path, sha(H / path.replace('\\', '/')) == full)
quoted = {'a74ce367': 'checks/s06_derive_v1.py', '05630f5a': 'checks/s06_harness_v1.py', '8cb115f0': 'checks/s06_rehearse_v1.py',
          '325a8ba5': 'checks/s06_added_case_v1.py', '65c071d9': 'checks/s06_unpack_and_compare_v1.py', 'de09e9f1': 'checks/s06_rehearse_start_v2.py',
          '77d56e50': 'checks/s06_fault_harness_v2.py', 'e246463a': 'checks/s06_extra_cases_v2.py', 'ad222c5d': 'checks/s06_test_watcher_v1.sh',
          '3afed70f': R / 'raw_outputs.tgz', 'f517dc3e': R / 'files/driver.log', '2b9ecd44': R / 'files/added_case.log',
          'bac51ab9': C / 'raw_outputs.tgz', 'e11b6525': C / 'files/start.log', '725d6e7e': C / 'files/extra.log',
          '714292b1': 'remote/formal_daemon_v3.py', '651040d5': 'remote/watch_launch_v4.sh'}
for prefix, path in quoted.items():
    check('prefix ' + prefix, prefix in rep and sha(H / path).startswith(prefix))
prompt = H.parent / 'cl503_cl471_s05_gate/PROMPT_CL471_SUPPLEMENT_06_v3_1_logs_on_tmp3.md'
check('prompt', sha(prompt).startswith('3cd47c99'))
d = (R / 'files/driver.log').read_text(encoding='utf-8')
cases = [l for l in d.splitlines() if l.startswith('CASE ')]
check('49 all OK', len(cases) == 49 and 'REHEARSAL_RESULT PASS cases=49 failed=0' in d and not [l for l in cases if ' FAIL ' in l])
check('groups', [sum(1 for l in cases if l.split()[1] == g) for g in ('A', 'M', 'N', 'X', 'B', 'B0', 'C')] == [1, 21, 5, 18, 1, 1, 2])
check('18 negatives', sum(1 for l in cases if l.startswith('CASE M ') and 'spawned=0' in l) == 18)
a = (R / 'files/added_case.log').read_text(encoding='utf-8')
check('31 / 4 finished', 'ADDED_CASE PASS checks=31 failed=0' in a and a.count('file says finished') == 4)
check('68', 'START_REHEARSAL PASS cases=68 failed=0' in (C / 'files/start.log').read_text(encoding='utf-8'))
check('10', 'EXTRA_RESULT PASS cases=10 failed=0' in (C / 'files/extra.log').read_text(encoding='utf-8'))
check('watcher 16', 'WATCHER_TEST pass=16 fail=0' in rec('s06_test_watcher_v1.txt'))
u = rec('s06_unpack_and_compare_v1.txt')
check('60 lines / 205 / 307', '60 lines vs 60; case lines 49; differing after normalizing path and SHA: 0' in u
      and '205 lines before, 205 after, 0 only before, 0 only after' in u and 'unpacked 307 files' in u)
u = rec('s06_unpack_candidates_v2.txt')
check('144 / 141', '144 lines before, 144 after, 0 only before, 0 only after' in u and 'unpacked 141 files' in u)
t = rec('s06_home_trend_v1.txt')
check('trend', 'ADJACENT_RANGE -260.4 32.2' in t and 'below 82 GB at 11-23 04:49, empty at 11-23 07:22' in t)
f = rec('s06_final_state_142_v1.txt')
check('final state', 'formal_daemons 0' in f and 'train_or_launch 0' in f and 'absent /tmp3/thsxw_wf/formal_logs' in f
      and 'absent /tmp3/thsxw_wf/train' in f and 'acceptance_sha 6afccd1c' in f and 'state_sha d1e5a613' in f
      and 'AVAIL /home 346186657792' in f and 'OUR_HOME_ALL 9077313536' in f)
check('20:21 home', 'AVAIL /home 279011590144' in rec('s06_collect_candidates_v2.txt'))
s = rec('s06_scan_all_v1.txt')
check('scan', 'tool calls scanned 80 hits 92' in s and 'SCANNED transcripts=11 scanner_failures=0' in s
      and 'file_tool_write unprotected 40' in s and 'redirect_truncate noclobber 47' in s and 'redirect_truncate unprotected 5' in s)
r = rec('s06_review_findings.txt')
check('review tally', "findings 53 verdicts 53 [('confirmed', 50), ('refuted', 2), ('uncertain', 1)] missed 19" in r)
check('scripts unchanged', rec('s06_scripts_unchanged.txt').strip() == '')
for path in sorted(set(re.findall(r'`((?:records|checks|remote)\\[A-Za-z0-9_.]+)`', rep))):
    check('exists ' + path, (H / path.replace('\\', '/')).exists())
print('VERIFY_REPORT checked=%d differences=%d %s' % (n, len(bad), bad))
raise SystemExit(1 if bad else 0)
