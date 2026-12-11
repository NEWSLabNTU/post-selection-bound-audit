"""CL522 report: machine-check its quoted blocks, table, figures, SHAs and cited paths against the saved records.
Not checked: the wording of inferences and decisions, code line numbers outside the generated table (those were read by hand), chat."""
import hashlib
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
rep = (H / 'REPORT_CL471_HOME_RULING_20261122.md').read_text(encoding='utf-8').replace('\r\n', '\n')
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
check('four quoted blocks', len(blocks) == 4)
check('C drill block', blocks[0].strip() == rec('s09_alarm_drill_1.txt').strip())
variants = [l for l in rec('s09_path_trace_1.txt').split('\n') if l.startswith('VARIANT ')]
check('variant block', blocks[1].strip().split('\n') == variants and len(variants) == 11)
check('hold drill block', blocks[2].strip() == rec('s09_hold_drill_1.txt').strip())
check('failed rehearsal block', blocks[3].strip() == rec('s09_hold_rehearsal_1.txt').strip())
table = rec('s09_home_sites_1.txt').split('\nCHECKED')[0].strip()
check('/home table and legend', table in rep)
check('table record', 'citations=54 write_sites=11 traced_write_sites=11 differences=0' in rec('s09_home_sites_1.txt'))
check('row 9 verbatim', rec('s09_timing_1.txt').split('ROW9 ', 1)[1].strip() in rep)
k = rec('s09_look_4.txt')
check('23:18 state', 'NOW 2026-11-22T23:18:38' in k and 'AVAIL /home 0\n' in k and 'daemon_pids [1176095 ]' in k and 'train_or_launch 0' in k
      and 'compute processes: []' in k and 'ok_markers 14' in k and k.count('6afccd1c') >= 3)
f = rec('s09_figures_1.txt')
check('figures', '23:06:18' in f and '23:09:20' in f and '01:10' in f and 'rates 20 to 56' in f and ': 1 to 41 min' in f)
t = rec('s09_timing_1.txt')
check('timing', 'min 14 max 28' in t and 'min 30 max 44' in t and '146 MB' in t)
d = rec('s09_full_disk_3.txt')
check('state intact on the full disk', 'd1e5a613afe3a6af65b2753d17dfeffebb80b300762db8600cdae3af87ee4e8a' in d and "23:11:39+0800 loop error OSError(28" in d
      and re.search(r' 0 \S+ 23:15:39\S+ \S+ daemon_state.json.part', d) is not None)
g = rec('s09_full_disk_1.txt')
ign = int(re.search(r'SigIgn:\s+([0-9a-f]+)', g).group(1), 16)
cgt = int(re.search(r'SigCgt:\s+([0-9a-f]+)', g).group(1), 16)
check('TERM neither ignored nor caught; MAXJ unset; inodes', not (ign | cgt) >> 14 & 1 and 'MAXJ []' in g and 'IAVAIL /home 2215' in g)
log = (H / 'raw/log_alarm_v1.log').read_text(encoding='utf-8')
check('alarm times', '22:47:59+08:00 ARMED pid=3268' in log and '23:16:26+08:00 EVENT loop_error,home_zero' in log and '23:16:40+08:00 ARMED pid=36276' in log)
p = rec('s09_local_processes_5.txt')
check('local processes', 'recorded_pid=11576 is_bash_now=True' in p and 'recorded_pid=36276 is_python_now=True' in p and 'age_min=2.3' in p)
s = rec('s09_scan2_all.txt')
check('scan', 'tool calls scanned 82 hits 72' in s and 'file_tool_write unprotected 21' in s and 'redirect_truncate noclobber 51' in s
      and 'SCANNED transcripts=18 scanner_failures=0' in s)
agents = [l for l in s.split('\n') if l.startswith('TOOLS') and '[]' not in l]
names = set(re.findall(r"\('([A-Za-z_]+)', \d+\)", '\n'.join(agents)))
calls = sum(int(x) for x in re.findall(r"', (\d+)\)", '\n'.join(agents)))
check('agents read-only', len(agents) == 6 and calls == 453 and names <= {'Read', 'Grep', 'Glob', 'StructuredOutput'}
      and all('remote_command_starts=0' in l for l in agents))
check('static inventory', 'SHA_COMPARED 17 differences 0' in rec('s09_static_inventory_1.txt'))
check('leftover', '2562641' in rec('s09_leftover_142_1.txt') and '2562650' in rec('s09_leftover_142_1.txt'))
check('delivered unchanged', rec('s09_delivered_unchanged.txt').strip() == '' and rec('s09_delivered_unchanged_start.txt').strip() == '')
for path, sha in re.findall(r'^\| `([^`]+)`[^|]*\| `([0-9a-f]{64})` \|$', rep, re.M):
    check('sha ' + path, hashlib.sha256((H / path.replace('\\', '/')).read_bytes()).hexdigest() == sha)
check('ruling sha', hashlib.sha256((H.parent / 'cl522_cl471_home_alarm/RULING_CL471_HOME_ALARM.md').read_bytes()).hexdigest() in rep)
for path in sorted(set(re.findall(r'`((?:records|checks|remote|raw|entry)\\[A-Za-z0-9_.\\]+)`', rep))):
    check('exists ' + path, (H / path.replace('\\', '/')).exists())
print('VERIFY_REPORT checked=%d differences=%d %s' % (n, len(bad), bad))
raise SystemExit(1 if bad else 0)
