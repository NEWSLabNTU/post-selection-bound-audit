#!/usr/bin/env python3
"""CL447 watch v8, ruling CL545 section 1 item 1: the five clauses of AMENDMENT_PROPOSAL_v4.md on one diagnostic output.

Use: "EXPECT has started" is replaced only by write_accept itself, read from 243's own driver log.
L  the output is bound to its own ssh_log entry: host 243, rc 0, the request is diagnostic v2, stdout as logged
1  the whole line "unparsed_lines 0"
2  exactly one 0019 "shell_start WRITE" and one "shell_end WRITE"; the end has rc=1 and the time of line (a)
3  the first 0019 ROW after that end is "step write_accept rc=None ok=True attempt=1"
4  no 0019 "shell_start WRITE" after that end
5  the driver's pid in the output is the one in the exit poll's process list
Every item prints what was observed and what is expected.  Not checked: the bytes on 243.

argv: <saved wrapper stdout> <phase_b dir> <exit poll text> <line (a)>
exit 0 all hold, 1 not
"""
import hashlib
import json
import locale
import os
import re
import sys

sys.dont_write_bytecode = True
H243 = '10.4.42.243'
REQUEST = 'e724c43f46ca92ba4466f32b3b1fef6b9b3f5b19e57a236aaf53d8a20a1b4ffe'
ACCEPT = 'step write_accept rc=None ok=True attempt=1'
ROW = re.compile(r'^ROW (\S+) (\d+) 0019 (.+)$')
LINE_A = re.compile(r'^(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\+0800) 0019 shell_end WRITE   1 $')
STATE_DRIVER = re.compile(r'^\s*(\d+)\s+[0-9:-]+\s+python .*wf_driver_v3g\.py run wf_config_v5g\.json ff5603c240803457')
DIAG_DRIVER = re.compile(r'^\s*(\d+)\s+\w{3} .*/wf_driver_v3g\.py run \S*/wf_config_v5g\.json ff5603c240803457')
bad = []


def read(p):
    with open(p, 'rb') as f:
        return f.read()


def lf(text):
    return text.replace('\r', '')


def item(name, ok, observed, expected):
    if not ok:
        bad.append(name)
    print('%-34s %s observed=%r expected=%r' % (name, 'OK' if ok else 'STOP', observed, expected), flush=True)
    return ok


def main(argv):
    saved, phb, exit_text, line = argv[1:5]
    enc = os.environ.get('PYTHONIOENCODING', '').split(':')[0] or locale.getpreferredencoding(False)
    got = lf(read(saved).decode(enc, 'replace'))
    marks = [x for x in got.split('\n') if x.startswith('[ssh_log]')]
    m = re.match(r'^\[ssh_log\] #([1-9]\d*) host=%s rc=0$' % re.escape(H243), marks[0]) if len(marks) == 1 else None
    out = ''
    if item('L one wrapper line, 243, rc 0', bool(m), marks, 'one, rc=0'):
        d = os.path.join(phb, 'ssh_log', '%04d_%s' % (int(m.group(1)), H243))
        meta = json.loads(read(os.path.join(d, 'meta.json')).decode('utf-8'))
        so, se = read(os.path.join(d, 'stdout.txt')), read(os.path.join(d, 'stderr.txt'))
        seen = (meta.get('n'), meta.get('host'), meta.get('rc'))
        item('L entry n, host, rc', seen == (int(m.group(1)), H243, 0), seen, (int(m.group(1)), H243, 0))
        item('L request is diagnostic v2', meta.get('request_sha256') == REQUEST, meta.get('request_sha256'), REQUEST)
        seen = (hashlib.sha256(so).hexdigest(), hashlib.sha256(se).hexdigest())
        want = (meta.get('stdout_sha256'), meta.get('stderr_sha256'))
        item('L entry stdout, stderr SHA', seen == want, seen, want)
        out = lf(so.decode('utf-8', 'replace'))
        same = got == lf(out.encode(enc, 'backslashreplace').decode(enc, 'replace')) + '\n' + marks[0] + '\n'
        item('L saved output = that entry', same, same, True)

    lines = out.split('\n')
    counts = [x for x in lines if x.startswith('unparsed_lines')]
    item('1 unparsed_lines 0', counts == ['unparsed_lines 0'], counts, ['unparsed_lines 0'])

    rows = [m.groups() for m in (ROW.match(x) for x in lines) if m]
    starts = [i for i, r in enumerate(rows) if r[2].startswith('shell_start WRITE ')]
    ends = [i for i, r in enumerate(rows) if r[2].startswith('shell_end WRITE ')]
    a = LINE_A.match(line)
    seen = (len(starts), len(ends), [(rows[i][0], rows[i][2]) for i in ends])
    ok = bool(a) and len(starts) == 1 and len(ends) == 1 and ' rc=1 ' in rows[ends[0]][2] and rows[ends[0]][0] == a.group(1)
    item('2 one start, one end rc=1 at (a)', ok, seen, (1, 1, 'rc=1 at %s' % (a.group(1) if a else 'no valid line (a)')))

    later = [r[2] for r in rows[ends[-1] + 1:]] if ends else None
    item('3 then write_accept ok', bool(later) and later[0] == ACCEPT, later[:1] if later else later, ACCEPT)
    again = [x for x in later if x.startswith('shell_start WRITE ')] if later is not None else None
    item('4 no WRITE start after that end', again == [], again, [])

    state = lf(read(exit_text).decode('utf-8', 'replace')).split('\n')
    procs = state[state.index('=== processes') + 1:state.index('=== control')]
    poll_pid = [m.group(1) for m in (STATE_DRIVER.match(x) for x in procs) if m]
    diag_pid = [m.group(1) for m in (DIAG_DRIVER.match(x) for x in lines if not x.startswith('ROW ')) if m]
    item('5 driver pid = exit poll', len(poll_pid) == 1 and diag_pid == poll_pid, diag_pid, poll_pid)
    return 1 if bad else 0


if __name__ == '__main__':
    try:
        code = main(sys.argv)
    except Exception as exc:
        print('not readable: %s: %s' % (type(exc).__name__, exc))
        code = 1
    print('FIVE CHECKS_PASS' if code == 0 else 'FIVE STOP %s' % bad)
    sys.exit(code)
