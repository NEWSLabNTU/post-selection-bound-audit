"""Judge v2 of a saved output of checks/s19_preswitch_look_142_v1.sh (CL580 section 3; supersedes checks/s19_preswitch_judge_v1.py, whose
items are all kept).  Expectations fixed before any run.
usage: python -B checks/s20_preswitch_judge_v2.py RECORD
Passes when: the look ran to its end; its NOW line occurs once and is at most 15 minutes before (and not after) the judge's own clock;
each of the four paths has exactly one line, and it is ABSENT (any PRESENT line is a difference); exactly one v3.1 daemon and no v3.2 daemon,
each count printed once."""
import datetime
import pathlib
import re
import sys

t = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8', errors='replace').replace('\r', '')
T = '/tmp3/thsxw_wf'
WANT = [T + '/formal_tmp', T + '/formal_v3_2', T + '/formal_logs/formal_daemon_v3_2.log', T + '/formal_v3_2/daemon_state.json.part']
lines = t.splitlines()
bad, n = [], [0]


def check(name, ok, seen=''):
    n[0] += 1
    print('%s %s | observed %s' % ('OK  ' if ok else 'DIFF', name, seen))
    if not ok:
        bad.append(name)


check('look ran to its end', 'END_PRESWITCH' in t)
nows = re.findall(r'^NOW (\S+)$', t, re.M)
age = None
if len(nows) == 1:
    try:
        age = (datetime.datetime.now().astimezone() - datetime.datetime.fromisoformat(nows[0])).total_seconds()
    except ValueError:
        age = None
check('one NOW line, at most 15 minutes old and not in the future', age is not None and 0 <= age <= 900, (nows, age))
for p in WANT:
    mine = [x for x in lines if x == 'ABSENT ' + p or (x.startswith('PRESENT ') and x.endswith(' ' + p))]
    check('absent, exactly one line: ' + p, mine == ['ABSENT ' + p], mine)
check('no PRESENT line at all', not [x for x in lines if x.startswith('PRESENT ')], [x for x in lines if x.startswith('PRESENT ')])
check('one v3.1 daemon, printed once', re.findall(r'^V31_DAEMONS .*$', t, re.M) == ['V31_DAEMONS 1'], re.findall(r'^V31_DAEMONS .*$', t, re.M))
check('no v3.2 daemon, printed once', re.findall(r'^V32_DAEMONS .*$', t, re.M) == ['V32_DAEMONS 0'], re.findall(r'^V32_DAEMONS .*$', t, re.M))
print('PRESWITCH_V2 items=%d differences=%d %s' % (n[0], len(bad), bad))
raise SystemExit(1 if bad else 0)
