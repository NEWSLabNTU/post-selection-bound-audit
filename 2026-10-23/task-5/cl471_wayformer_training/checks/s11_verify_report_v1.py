"""CL528 stop report: machine-check its quoted blocks, figures, SHAs and cited paths against the saved records.
Not checked: the wording of decisions and inferences, and anything said in chat."""
import hashlib
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
rep = (H / 'REPORT_CL471_HOLD_AND_MOVE_STOP_20261122.md').read_text(encoding='utf-8').replace('\r\n', '\n')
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
check('three quoted blocks', len(blocks) == 3)
for body, name in zip(blocks, ('s11_hold_rehearsal_2.txt', 's11_hold_send.txt', 's11_world_smoke_1.txt')):
    check('block equals ' + name, body.strip() == rec(name).strip())
for i in (1, 2):
    check('hold judge %d' % i, 'HELD compared=14 differences=0' in rec('s11_hold_judge_%d.txt' % i))
k = rec('s11_hold_look_2.txt')
check('23:46 state', all(x in k for x in ('NOW 2026-11-22T23:46:50', 'ok_markers 14', 'verified_markers 14', 'daemon_pids [1176095 ]',
                                          'repack_pids [978136 ]', 'AVAIL /home 0\n', 'hold present regular'))
      and int(re.search(r'AVAIL /tmp3 (\d+)', k).group(1)) // 10**9 == 3964)
check('142 pgrep reference', 'formal_daemons_any 1' in rec('s08_look_1.txt'))
d = rec('s11_daemon_v3_1_v3_2.diff').split('\n')[2:]
check('daemon diff 5 changed, 1 added', sum(x.startswith('-') for x in d) == 5 and sum(x.startswith('+') for x in d) == 6)
d = rec('s11_make_config_v1_v2.diff')
check('make_config diff line 12', '@@ -12 +12 @@' in d and d.count('\n@@') == 1)
d = rec('s11_rehearse_v1_v2.diff')
check('rehearsal diff line 45', d.startswith('45c45') and d.count('\n< ') == 1 and d.count('\n> ') == 1)
u = rec('s11_unpack_1.txt')
check('fixtures', 'files=62 compared=46 differences=0' in u and u.count('NOPIN ') == 16
      and len(re.findall(r'^\S+ [0-9a-f]{64} /home/thsxw/wf_train/', u, re.M)) == 22
      and len(re.findall(r'^\S+ [0-9a-f]{64} /home/thsxw/cl464/', u, re.M)) == 40)
p = rec('s11_local_processes_3.txt')
check('local processes', 'recorded_pid=11576 is_bash_now=True' in p and 'recorded_pid=36276 is_python_now=True' in p and 'age_min=9.8' in p)
s = rec('s11_scan_all.txt')
check('scan', 'tool calls scanned 65 hits 63' in s and 'file_tool_write unprotected 32' in s and 'redirect_truncate noclobber 31' in s
      and 'SCANNED transcripts=18 scanner_failures=0' in s)
check('no agent calls in the window', all('[]' in x for x in s.split('\n') if x.startswith('TOOLS')))
check('delivered unchanged', rec('s11_delivered_unchanged.txt').strip() == '')
for path, sha in re.findall(r'^\| `([^`]+)` \| `([0-9a-f]{64})` \|$', rep, re.M):
    check('sha ' + path, hashlib.sha256((H / path.replace('\\', '/')).read_bytes()).hexdigest() == sha)
for rel in ('cl528_cl471_hold_and_move/RULING_CL471_HOLD_AND_MOVE.md', 'cl530_rule13_application/NOTE_RULE13_APPLICATION.md'):
    check('named ' + rel, hashlib.sha256((H.parent / rel).read_bytes()).hexdigest() in rep)
for path in sorted(set(re.findall(r'`((?:records|checks|remote)\\[A-Za-z0-9_.\\]+)`', rep))):
    if path == 'records\\s11_pgrep_diag_1':
        check('not yet run ' + path, not (H / path.replace('\\', '/')).exists())
    else:
        check('exists ' + path, (H / path.replace('\\', '/')).exists())
print('VERIFY_REPORT checked=%d differences=%d %s' % (n, len(bad), bad))
raise SystemExit(1 if bad else 0)
