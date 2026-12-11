"""Judge of a saved output of checks/s19_preswitch_look_142_v1.sh.  Expectations fixed before any run.
usage: python -B checks/s19_preswitch_judge_v1.py RECORD
Passes when the look ran to its end, the four paths are ABSENT, exactly one v3.1 daemon matches and no v3.2 daemon does."""
import pathlib
import re
import sys

t = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8', errors='replace').replace('\r', '')
T = '/tmp3/thsxw_wf'
WANT = [T + '/formal_tmp', T + '/formal_v3_2', T + '/formal_logs/formal_daemon_v3_2.log', T + '/formal_v3_2/daemon_state.json.part']
bad, n = [], [0]


def check(name, ok, seen=''):
    n[0] += 1
    print('%s %s | observed %s' % ('OK  ' if ok else 'DIFF', name, seen))
    if not ok:
        bad.append(name)


check('look ran to its end', 'END_PRESWITCH' in t)
for p in WANT:
    check('absent: ' + p, ('ABSENT %s' % p) in t.splitlines(), [x for x in t.splitlines() if x.endswith(' ' + p)])
check('one v3.1 daemon', bool(re.search(r'^V31_DAEMONS 1$', t, re.M)), re.findall(r'^V31_DAEMONS .*$', t, re.M))
check('no v3.2 daemon', bool(re.search(r'^V32_DAEMONS 0$', t, re.M)), re.findall(r'^V32_DAEMONS .*$', t, re.M))
print('PRESWITCH items=%d differences=%d %s' % (n[0], len(bad), bad))
raise SystemExit(1 if bad else 0)
