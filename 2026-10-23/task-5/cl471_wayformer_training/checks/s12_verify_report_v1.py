"""CL534 stop report: machine-check its blocks, figures, SHAs and cited paths against the saved records.
This judges the report's quotations only.  It does not judge the pgrep reading (that is what waits for a ruling)."""
import hashlib
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
rep = (H / 'REPORT_CL471_PGREP_JUDGE_STOP_20261123.md').read_text(encoding='utf-8').replace('\r\n', '\n')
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


blocks = re.findall(r'^```\n(.*?)^```', rep, re.S | re.M)
check('two quoted blocks', len(blocks) == 2)
check('diff block', blocks[0].strip() == rec('s12_judge_v1_v2b.diff').strip())
check('raw output block', blocks[1].strip() in rec('s12_pgrep_query_142.txt') and blocks[1].startswith('### 2 version') and blocks[1].strip().endswith('END_QUERY'))
check('judge v1 output', 'STOP_AND_REPORT compared=3 differences=2' in rec('s12_pgrep_judge_1.txt'))
check('send', '[ssh_log] #102 host=10.2.15.142 rc=0' in rec('s12_pgrep_query_142.txt'))
k = rec('s12_hold_look.txt')
check('state', all(x in k for x in ('NOW 2026-11-23T00:19:34', 'verified_markers 15', 'ok_markers 14', 'train-s02-batch-0016-wayformer-full.running',
                                    'repack_pids [978136 1888609 ]', 'daemon_pids [1176095 ]', 'AVAIL /home 0\n', 'hold sha 048142d9',
                                    'state d1e5a613', 'acceptance_0001 6afccd1c'))
      and int(re.search(r'AVAIL /tmp3 (\d+)', k).group(1)) // 10**9 == 3909 and k.count('absent ') == 7)
i = rec('s12_inforom_history.txt')
check('infoROM', 'scanned=102 full_tables=7 hits=7' in i and i.count('warning=True') == 7 and 'TABLE 0001_10.2.15.142 2026-11-21T20:32:13' in i)
p = rec('s12_local_processes_1.txt')
check('local processes', 'recorded_pid=11576 is_bash_now=True' in p and 'recorded_pid=36276 is_python_now=True' in p and 'age_min=6.5' in p)
s = rec('s12_scan_all.txt')
check('scan', 'tool calls scanned 20 hits 25' in s and 'file_tool_write unprotected 9' in s and 'redirect_truncate noclobber 16' in s
      and 'SCANNED transcripts=18 scanner_failures=0' in s and all('[]' in x for x in s.split('\n') if x.startswith('TOOLS')))
check('delivered unchanged', rec('s12_delivered_unchanged.txt').strip() == '')
check('empty v2 diff', rec('s12_judge_v1_v2.diff') == ''
      and (H / 'checks/s12_pgrep_judge_v2.py').read_bytes() == (H / 'checks/s12_pgrep_judge_v1.py').read_bytes())
check('repack job line', 'job $p &' in (H / 'remote/repack_daemon.sh').read_text(encoding='utf-8').split('\n')[23])
check('v2b sha', hashlib.sha256((H / 'checks/s12_pgrep_judge_v2b.py').read_bytes()).hexdigest() in rep)
check('ruling sha', hashlib.sha256((H.parent / 'cl534_server_first_and_three_rulings/RULING_CL471_SERVER_FIRST.md').read_bytes()).hexdigest() in rep)
for path in sorted(set(re.findall(r'`((?:records|checks|remote)\\[A-Za-z0-9_.\\]+)`', rep))):
    check('exists ' + path, (H / path.replace('\\', '/')).exists())
print('VERIFY_REPORT checked=%d differences=%d %s' % (n, len(bad), bad))
raise SystemExit(1 if bad else 0)
