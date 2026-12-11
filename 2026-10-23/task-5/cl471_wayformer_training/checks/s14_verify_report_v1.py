"""CL536 stop report: machine-check its figures, SHAs and cited paths against the saved records.
Judges the report's quotations only, not the package and not the wording of inferences."""
import hashlib
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
rep = (H / 'REPORT_CL471_REHEARSAL_STOP_20261123.md').read_text(encoding='utf-8').replace('\r\n', '\n')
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


check('judge v2b', 'HOLDS_ON_142 compared=9 differences=0' in rec('s13_pgrep_judge_v2b.txt'))
for g, c, d in (('switch', 76, 50), ('release', 34, 33), ('other', 21, 13)):
    check('rehearsal ' + g, 'PACKAGE_REHEARSAL group=%s cases=%d differences=%d' % (g, c, d) in rec('s13_rehearsal_%s_1.txt' % g))
m = rec('s14_make_harness_v3.txt')
check('classification', "'cases': 131, 'differences': 96, 'indirect': 2, 'refused: SIGTERM ignored': 83, 'stand-in remount failed': 9" in m and 96 - 83 - 9 - 2 == 2)
check('expectations identical', 'case_calls=124 identical=True' in m)
u = rec('s13_unshare_diag_1.txt')
check('unshare masks', u.count('SigIgn:\t0000000000004002') == 2 and u.count('SigIgn:\t0000000000000000') == 2 and '2.37.2' in u)
d = rec('s13_harness_diag_1.txt')
check('harness diagnostic', 'A TERM gone=False after 4.0' in d and 'B TERM gone=True after 0.05' in d and 'B daemon SigIgn=0000000001001007' in d
      and "C1 target only" in d and d.count('rc=32') == 1)
f = rec('s13_command_facts_142_1.txt')
check('142 mask and fstab', 'sig_masks [0000000001001007 ' in f and 'tmp3_fstab [/tmp3 UUID=' in f)
check('smoke v2', 'items=9 differences=0' in rec('s13_world_smoke_2.txt'))
check('builder', 'KeyError' in rec('s13_make_package_r2.txt') and 'PINS code=21 new_root=7' in rec('s13_make_package_r2b.txt'))
check('guard', 'GUARD_CHECK files=7 differences=0' in rec('s13_package_guard.txt'))
p = rec('s13_prefreeze_142_1.txt')
check('prefreeze', 'products=15 records=513106 of 705832 differences=0' in p and 'PREFREEZE_EXIT rc=0' in p
      and round(float(re.search(r'manifest bytes per record \| observed ([\d.]+)', p).group(1)) * 705832 / 1e6) == 144)
i = rec('s13_import_writes_142_1.txt')
check('import probe', 'filelock' in i and 'wandb-media' in i and 'STAGE failed' in i)
k = rec('s14_hold_look.txt')
check('state', all(x in k for x in ('NOW 2026-11-23T00:48:42', 'ok_markers 15', 'verified_markers 15', 'daemon_pids [1176095 ]', 'repack_pids [978136 ]',
                                    'hold sha 048142d9', 'state d1e5a613', 'acceptance_0001 6afccd1c', 'AVAIL /home 43782144',
                                    '00:39:46+0800 conditions A(lzf sums)=False'))
      and k.count('absent ') == 7 and 'loop error' not in k.split('00:39:46+0800', 1)[1])
lp = rec('s14_local_processes.txt')
check('local processes', 'recorded_pid=11576 is_bash_now=True' in lp and 'recorded_pid=36276 is_python_now=True' in lp and 'age_min=1.2' in lp)
s = rec('s14_scan_all.txt')
check('scan', 'tool calls scanned 53 hits 68' in s and 'file_tool_write unprotected 27' in s and 'redirect_truncate noclobber 41' in s
      and s.split('##### agent-')[0].count('| Edit ') == 7 and 'SCANNED transcripts=18 scanner_failures=0' in s
      and all('[]' in x for x in s.split('\n') if x.startswith('TOOLS')))
check('delivered unchanged', rec('s14_delivered_unchanged.txt').strip() == '' and rec('s14_delivered_unchanged_2.txt').strip() == '')
before = dict((b, a) for a, b in re.findall(r'^([0-9a-f]{64}) \*(\S+)$', rec('s13_rehearsal_before_run.sha256'), re.M))
check('package bytes as rehearsed', all(hashlib.sha256((H / x).read_bytes()).hexdigest() == y for x, y in before.items()) and len(before) == 13)
for path, sha in re.findall(r'^\| `([^`]+)` \| `([0-9a-f]{64})` \|$', rep, re.M):
    check('sha ' + path, hashlib.sha256((H / path.replace('\\', '/')).read_bytes()).hexdigest() == sha)
check('ruling sha', hashlib.sha256((H.parent / 'cl536_rulings_0025/RULING_CL471_JUDGE_RERUN.md').read_bytes()).hexdigest() in rep)
for path in sorted(set(re.findall(r'`((?:records|checks|remote)\\[A-Za-z0-9_.\\]+)`', rep))):
    check('exists ' + path, (H / path.replace('\\', '/')).exists())
print('VERIFY_REPORT checked=%d differences=%d %s' % (n, len(bad), bad))
raise SystemExit(1 if bad else 0)
