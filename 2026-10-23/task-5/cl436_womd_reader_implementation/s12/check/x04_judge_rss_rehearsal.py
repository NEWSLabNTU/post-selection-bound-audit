"""CL436, CL536 point 4: judge the probe's rehearsal from the stored remote output. Expectations written before the run.

usage: x04_judge_rss_rehearsal.py SSH_RECORD

Rehearsal: seed 20261006 of the stored 600-scene stand-in on dev33.
  - return code 0; eight check points are cl298_core.py:177, 233, 263, 269, 271, 304, 378, 441;
  - occurrences: 177, 233, 271, 304, 441 once each; 269 once per 500 replaceable windows, rounded down; 378 six arms
    by five folds = 30; 263 never, because it is in the branch for more than one worker and the reader passes workers=1;
  - every reading comes from cl298_core.py, carries the 12 GiB limit, and has VmRSS no larger than VmHWM and the limit;
  - the two arms products and S1 are byte for byte those of the run without the probe (the probe changes no value).
"""
import json
import pathlib
import re
import sys

POINTS = (177, 233, 263, 269, 271, 304, 378, 441)
LIMIT = 12 * 1048576
n = failed = 0


def ok(cond, what):
    global n, failed
    n += 1
    failed += not cond
    print(('ok   ' if cond else 'FAIL ') + what)


text = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n')
m = re.search(r'^probe rc (\d+)$', text, re.M)
ok(m is not None and m.group(1) == '0', 'probe return code 0')
rows = [json.loads(x) for x in text.split('\n') if x.startswith('{') and '"event"' in x]
checks = [r for r in rows if r['event'] == 'check']
ok([r['event'] for r in rows if r['event'] != 'check'] == ['arms_begin', 'arms_end', 'process_end'], 'stage marks')
rep = re.search(r'^replaceable (\d+)$', text, re.M)
ok(rep is not None, 'replaceable windows read')
many = int(rep.group(1)) // 500 if rep else -1
want = {177: 1, 233: 1, 263: 0, 269: many, 271: 1, 304: 1, 378: 30, 441: 1}
for p in POINTS:
    ok(sum(r['line'] == p for r in checks) == want[p], 'line %d | %d readings, expected %d' % (
        p, sum(r['line'] == p for r in checks), want[p]))
ok(many >= 1, 'this rehearsal reaches line 269 at all')
ok(all(r['line'] in POINTS and r['file'] == 'cl298_core.py' for r in checks), 'no reading from another place')
ok(all(r['limit_kb'] == LIMIT for r in checks), 'limit in every reading')
ok(bool(checks) and all(0 < r['rss_kb'] <= r['hwm_kb'] for r in checks), 'VmRSS no larger than VmHWM')
ok(bool(checks) and all(r['rss_kb'] <= LIMIT for r in checks), 'no reading above the limit')
for name in ('ARM_GAINS.csv', 'PROJECTION_SIGN.json'):
    got = re.findall(r'^([0-9a-f]{64})  \S+/%s$' % re.escape(name), text, re.M)
    ok(len(got) == 2 and got[0] == got[1], '%s byte-equal to the run without the probe' % name)
ok('arms aggregates equal' in text.split('\n'), 'arms block of SEED_AGGREGATES equal to the run without the probe')
for p in POINTS:
    r = [x for x in checks if x['line'] == p]
    if r:
        print('note line %d | readings %d | largest VmRSS %.3f GiB | VmHWM there %.3f GiB | limit 12 GiB' % (
            p, len(r), max(x['rss_kb'] for x in r) / 1048576.0, max(x['hwm_kb'] for x in r) / 1048576.0))
    else:
        print('note line %d | not reached' % p)
print('## memory probe rehearsal: compared %d, failed %d' % (n, failed))
sys.exit(1 if failed else 0)
