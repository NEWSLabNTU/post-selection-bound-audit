"""r2 of s59: the selftest case "RUN.json rc 1" now alters the RUN.json block (s59 altered the first "rc": 0 of the record, which is in formal_run.txt). CL436 supplement 12, CL604 section 2.3: judge the record of remote/r19_fetch_dev32_formal.sh, taken once after dev32
wrote t11/DONE. Read-only; reads only the record it is given. A failed item means: keep the raw output, stop, report.

  python -B s59_dev32_formal_check.py RECORD              judge a record
  python -B s59_dev32_formal_check.py --selftest RECORD   the record must pass; altered copies must each fail

Items (each printed with ok/FAIL):
  the wrapper ended with rc 0 and the record reaches '== end'
  t11/DONE present, t11/STOP absent
  t11.log: every started step ended, every end line has rc 0, no 'STOP' line, and formal_run, formal_check, budget and
           packages_after each ended rc 0
  formal_check, budget, packages_after: each output has its '## ...: compared N, failed M' total; every such total in
           the step outputs has failed 0
  RUN.json: steps 20261006, 20261007, 20261008, joint, each rc 0
  marks: each of the four marks files has a process begin and a process end
  no master11.sh process left; tests_s11 digests unchanged
Printed only, not judged: stdout of each step, BUDGET.json, run-level state files, tree counts, non-empty error streams.
"""
import json
import pathlib
import re
import sys

STEPS = ('20261006', '20261007', '20261008', 'joint')
NAMED = ('formal_run', 'formal_check', 'budget', 'packages_after')


def section(t, head):
    if '== ' + head not in t:
        return []
    a = t.index('== ' + head)
    b = t.find('\n== ', a + 1)
    return t[a:b if b > 0 else len(t)].split('\n')[1:]


def files(lines):
    """'-- name ...' blocks up to '<<' -> {name: [lines]}."""
    out, cur = {}, None
    for x in lines:
        if x.startswith('-- '):
            cur = x[3:].split()[0]
            out[cur] = []
        elif x == '<<':
            cur = None
        elif cur is not None:
            out[cur].append(x)
    return out


def judge(t):
    items = []

    def item(name, ok, detail=''):
        items.append((name, bool(ok), detail))

    t = t.replace('\r', '')
    item('wrapper rc 0 and the record is complete', '\n== end' in t and re.search(r'\[ssh_log\] #\d+ host=\S+ rc=0\b', t))
    mk = section(t, 'markers')
    item('t11/DONE present', any(x.startswith('present t11/DONE') for x in mk))
    item('t11/STOP absent', 'absent t11/STOP' in mk)
    log = t[t.index('== dev32 master log t11.log'):t.index('<< end of t11.log')].split('\n')[1:] \
        if '<< end of t11.log' in t else []
    starts = [x.split()[2] for x in log if re.match(r'^\S+ start \S+$', x)]
    ends = {m.group(1): m.group(2) for m in (re.match(r'^\S+ end (\S+) rc (-?\d+)$', x) for x in log) if m}
    item('t11.log: every started step ended', starts and sorted(starts) == sorted(ends), '%d started' % len(starts))
    item('t11.log: every end line has rc 0', ends and all(v == '0' for v in ends.values()),
         str({k: v for k, v in ends.items() if v != '0'}))
    item('t11.log: no STOP line', not [x for x in log if x.startswith('STOP')])
    for n in NAMED:
        item('t11.log: %s ended rc 0' % n, ends.get(n) == '0')
    outs = files(section(t, 'step outputs'))
    totals = [(k, x) for k, v in outs.items() for x in v if re.match(r'^## .*: compared \d+, failed \d+$', x)]
    for n in NAMED[1:]:
        item('t11/out/%s.txt has its total' % n, any(k == 't11/out/%s.txt' % n for k, _ in totals))
    item('every total in the step outputs has failed 0', totals and all(x.endswith('failed 0') for _, x in totals),
         str([x for _, x in totals if not x.endswith('failed 0')]))
    rr = files(section(t, 'run record'))
    try:
        steps = json.loads('\n'.join(rr.get('t11/runs/formal/RUN.json', [])))['steps']
    except (ValueError, KeyError, TypeError):
        steps = None
    item('RUN.json parses and has the four steps', steps is not None and sorted(steps) == sorted(STEPS),
         sorted(steps) if steps else '')
    for s in STEPS:
        item('RUN.json %s rc 0' % s, steps is not None and s in steps and steps[s].get('rc') == 0,
             steps[s].get('rc') if steps and s in steps else '')
        lines = rr.get('t11/runs/formal/marks_%s.jsonl' % s, [])
        ev = []
        for x in lines:
            try:
                ev.append(json.loads(x))
            except ValueError:
                pass
        item('marks %s: process begin and end' % s,
             any(e.get('event') == 'begin' and e.get('name') == 'process' for e in ev)
             and any(e.get('event') == 'end' and e.get('name') == 'process' for e in ev))
    item('no master11.sh process', not [x for x in section(t, 'processes of this task') if 'tests_s11/master11.sh' in x])
    item('tests_s11 digests unchanged', 'unchanged tests_s11' in section(t, 'script digests now'))
    return items, rr, outs


def show(t):
    items, rr, outs = judge(t)
    for name, ok, detail in items:
        print('%s %s%s' % ('ok  ' if ok else 'FAIL', name, (' | %s' % detail) if detail not in ('', None) else ''))
    print('-- printed only')
    for k, v in rr.items():
        if 'stdout_' in k or k.endswith('BUDGET.json'):
            print('  %s | %s' % (k, ' '.join(v)[:600]))
    for x in section(t.replace('\r', ''), 'run tree: counts and top levels')[:1]:
        print('  tree', x)
    for x in section(t.replace('\r', ''), 'run-level state files'):
        if x.startswith('-- '):
            print('  state file', x[3:])
    failed = sum(1 for _, ok, _ in items if not ok)
    print('## dev32 formal outputs: compared %d, failed %d' % (len(items), failed))
    return failed


def selftest(path):
    t = pathlib.Path(path).read_text(encoding='utf-8', errors='replace').replace('\r', '')
    cases = [('stored record', t, 0),
             ('DONE absent', t.replace('present t11/DONE', 'absent t11/DONE'), 1),
             ('STOP present', t.replace('absent t11/STOP', 'present t11/STOP size 1'), 1),
             ('formal_check rc 1', re.sub(r'end formal_check rc 0', 'end formal_check rc 1', t), 1),
             ('a total failed 1', t.replace('failed 0', 'failed 1', 1), 1),
             ('RUN.json rc 1', t[:t.index('-- t11/runs/formal/RUN.json')] + t[t.index('-- t11/runs/formal/RUN.json'):].replace('"rc": 0', '"rc": 1', 1), 1),
             ('digests line lost', t.replace('unchanged tests_s11', ''), 1),
             ('master11 left', t.replace('== script digests now', '1 1 1 0 1 bash /x/tests_s11/master11.sh\n== script digests now'),
              1),
             ('cut record', t.split('== run record')[0], 1)]
    wrong = 0
    for name, body, want_fail in cases:
        got = sum(1 for _, ok, _ in judge(body)[0] if not ok)
        good = (got == 0) if want_fail == 0 else (got > 0)
        wrong += not good
        print('%s %s | failed items %d' % ('ok  ' if good else 'FAIL', name, got))
    print('## s59 selftest: compared %d, failed %d' % (len(cases), wrong))
    return 1 if wrong else 0


if __name__ == '__main__':
    if sys.argv[1] == '--selftest':
        sys.exit(selftest(sys.argv[2]))
    sys.exit(1 if show(pathlib.Path(sys.argv[1]).read_text(encoding='utf-8', errors='replace')) else 0)
