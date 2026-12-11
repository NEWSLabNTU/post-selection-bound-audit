"""CL436 supplement 12: facts for the stop report on the dev33 STOP at step dev32_done (2026-11-23 18:42:50 +08:00).
Read-only. Reads only the named files below; prints what it finds; every number in the report comes from this output.

Named files (all inside this task's directory):
  s12/remote/master33.sh, s12/remote/r06_launch.sh, s12/tests/TESTS.sha256, s12/tests/t33_check11.py,
  s12/tests/m_config33.py, s12/tests/m_sizes.py, s11/tests/{m_run.py,m_timed.py,lib11.py,expect11.py,TESTS.sha256},
  s11/remote/master11.sh, s12/records/{SSH_r18_state_at_t33s_stop.txt,POLL_20261123_184029.txt,
  POLL_20261123_185531.txt,POLL_20261123_162429.txt,A01_audit_kept_found.txt,T13_r18_before_send.txt}
"""
import datetime
import hashlib
import json
import pathlib
import re
import sys

S = pathlib.Path(__file__).resolve().parent.parent
R = S.parent
REC = S / 'records'
TZ = datetime.timezone(datetime.timedelta(hours=8))
items = []


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def text(p):
    return p.read_text(encoding='utf-8', errors='replace').replace('\r', '')


def item(name, ok, detail=''):
    items.append(ok)
    print('%s %s | %s' % ('ok  ' if ok else 'FAIL', name, detail))


def local(t):
    return datetime.datetime.fromtimestamp(t, TZ).strftime('%Y-%m-%d %H:%M:%S')


def stamp(s):
    """'2026-11-23T03:38:46,219821929+08:00' -> epoch seconds (microsecond precision)."""
    m = re.match(r'(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d),(\d{6})\d*\+08:00', s)
    return datetime.datetime.strptime(m.group(1) + '.' + m.group(2), '%Y-%m-%dT%H:%M:%S.%f').replace(
        tzinfo=TZ).timestamp()


def section(t, head):
    a = t.index('== ' + head)
    b = t.index('\n== ', a + 1)
    return t[a:b].split('\n')[1:]


print('## A master33.sh and what it was told to do')
m33 = S / 'remote/master33.sh'
ml = text(m33).split('\n')
item('master33.sh digest is the deployed one', sha(m33) == '76486414889187834bb67e58e3567022ff57c38661f118626f6d9c1e19e640a4',
     sha(m33))
for n in (9, 20, 26, 32, 36, 47, 49, 50, 51, 52, 55, 57, 59, 99, 105, 112):
    print('  master33.sh:%d | %s' % (n, ml[n - 1]))
loop = re.search(r'seq 1 (\d+)', ml[48])
nap = re.search(r'sleep (\d+)', ml[56])
item('wait loop: iterations x seconds of sleep', bool(loop and nap),
     '%s x %s s = %d s = %.2f h of sleep alone, plus a ps|grep per iteration' % (
         loop.group(1), nap.group(1), int(loop.group(1)) * int(nap.group(1)), int(loop.group(1)) * int(nap.group(1)) / 3600))
part3 = [re.match(r'step "\$O" (\S+)', x).group(1) for x in ml[98:110] if x.startswith('step ')]
print('  part 3 steps (master33.sh:99-110):', ' '.join(part3))
item('part 3 has 11 steps, dev32_done first', len(part3) == 11 and part3[0] == 'dev32_done', str(len(part3)))
r06 = text(S / 'remote/r06_launch.sh').split('\n')
print('  r06_launch.sh:%d | %s' % (9, r06[8]))
tl = text(S / 'tests/TESTS.sha256')
item('TESTS.sha256 (s12) lists master33.sh with that digest', '76486414889187834bb67e58e3567022ff57c38661f118626f6d9c1e19e640a4  master33.sh' in tl)
print('  s12/tests/TESTS.sha256', sha(S / 'tests/TESTS.sha256'))

print('## B the stop as read on 241 (r18, one read-only call)')
pin = text(REC / 'T13_r18_before_send.txt')
item('r18 sent as pinned', sha(S / 'remote/r18_state_at_t33s_stop.sh') in pin, sha(S / 'remote/r18_state_at_t33s_stop.sh'))
r18p = REC / 'SSH_r18_state_at_t33s_stop.txt'
r18 = text(r18p)
print('  record', r18p.name, sha(r18p))
item('r18 ended with rc 0', bool(re.search(r'\[ssh_log\] #\d+ host=10\.4\.42\.241 rc=0', r18)),
     re.search(r'\[ssh_log\] #\d+[^\n]*', r18).group(0))
print('  read at', r18.split('\n')[2])
mk = section(r18, 'markers, full contents')
for x in mk:
    if x.startswith(('present', 'absent')):
        print('  ', x)
item('t11/DONE and t11/STOP absent', 'absent t11/DONE' in mk and 'absent t11/STOP' in mk)
k = mk.index([x for x in mk if x.startswith('present t33s/STOP')][0])
item('t33s/STOP says "dev32_done: rc 1"', mk[k + 1] == 'dev32_done: rc 1', mk[k + 1])
item('server master33.sh and TESTS.sha256 digests equal the local ones',
     '76486414889187834bb67e58e3567022ff57c38661f118626f6d9c1e19e640a4  /home/thsxw/cl436_womd_reader/tests_s12/master33.sh' in r18
     and sha(S / 'tests/TESTS.sha256') + '  /home/thsxw/cl436_womd_reader/tests_s12/TESTS.sha256' in r18)
log = r18[r18.index('== dev33 master log t33.log, full'):r18.index('<< end of t33.log')].split('\n')[1:]
st = [x for x in log if x.endswith('start dev32_done')]
en = [x for x in log if x.endswith('end dev32_done rc 1')]
item('t33.log: one start and one end of dev32_done', len(st) == 1 and len(en) == 1)
t0, t1 = stamp(st[0].split()[0]), stamp(en[0].split()[0])
print('  dev32_done from %s to %s: %.0f s = %.2f h' % (local(t0), local(t1), t1 - t0, (t1 - t0) / 3600))
item('t33.log ends with "STOP dev32_done: rc 1"', [x for x in log if x][-1] == 'STOP dev32_done: rc 1')
rc0 = [x for x in log if re.search(r' end \S+ rc 0$', x)]
print('  steps ended rc 0 before it:', len(rc0), '| other end lines:', [x for x in log if ' end ' in x and not x.endswith('rc 0')])
raw = section(r18, 'raw outputs of step dev32_done, full')
print('  ' + '\n  '.join(raw))
item('dev32_done.txt is exactly "waited 15 hours"', raw[1] == 'waited 15 hours' and 'size 16 ' in raw[0])
item('dev32_done.err is empty', 'size 0 ' in raw[3] and raw[4] == '<<')
absent = section(r18, 'part 3 outputs that must not exist')
item('every part 3 output checked is absent', all(x.startswith('absent ') for x in absent if x) and len([x for x in absent if x]) == 8,
     '%d lines' % len([x for x in absent if x]))
tree = section(r18, 't33s tree, top two levels')
newer = [x for x in tree if x and x.split()[2] > '2026-11-23_03:38:46.3']
print('  t33s entries changed after 03:38:46.3 (the end of packages_middle):')
for x in newer:
    print('    ', x)
item('only the t33s directory itself, out/dev32_done.txt and STOP changed after part 2',
     sorted(x.split()[3] if len(x.split()) > 3 else '.' for x in newer) == ['.', 'STOP', 'out/dev32_done.txt'])
procs = section(r18, 'processes of this task')
for x in procs:
    print('   ', x[:160])
item('no master33.sh process; master11.sh, m_run.py formal, m_timed.py running',
     not any('master33.sh' in x for x in procs) and any('tests_s11/master11.sh' in x for x in procs)
     and any('m_run.py formal' in x for x in procs) and any('m_timed.py' in x for x in procs))
dig = section(r18, 'script digests now')
item('script digests unchanged on 241 (tests_s11, tests_s12)', dig[:2] == ['unchanged tests_s11', 'unchanged tests_s12'], str(dig[:2]))

print('## C when the poll saw it')
for n in ('POLL_20261123_184029.txt', 'POLL_20261123_185531.txt'):
    p = text(REC / n)
    print('  %s %s | %s | %s' % (n, sha(REC / n), p.split('\n')[2],
                                 [x for x in p.split('\n') if x.startswith(('absent t33s/STOP', 'present t33s/STOP'))]))
item('18:40:29 poll: t33s/STOP absent; 18:55:31 poll: present',
     'absent t33s/STOP' in text(REC / 'POLL_20261123_184029.txt')
     and 'present t33s/STOP dev32_done: rc 1' in text(REC / 'POLL_20261123_185531.txt'))

print('## D dev32: where it is and how long a seed takes (marks of the formal run, read through r18)')
marks = {}
cur = None
for x in section(r18, 'formal-scale marks of dev32'):
    if x.startswith('-- '):
        cur = re.search(r'marks_(\d+)\.jsonl', x).group(1)
        marks[cur] = []
    elif x.startswith('{'):
        marks[cur].append(json.loads(x))
for seed, ev in marks.items():
    for e in ev:
        print('  %s %-5s %-20s %s hwm %d' % (seed, e['event'], e['name'], local(e['t']), e['hwm']))
s1 = marks['20261006']
d1 = s1[-1]['t'] - s1[0]['t']
item('seed 20261006 has process begin and end', s1[0]['name'] == 'process' and s1[-1]['name'] == 'process' and s1[-1]['event'] == 'end')
print('  seed 20261006: %.0f s = %.2f h; after arms.run end: %.0f s = %.2f h' % (
    d1, d1 / 3600, s1[-1]['t'] - s1[4]['t'], (s1[-1]['t'] - s1[4]['t']) / 3600))
s2 = marks['20261007']
item('seed 20261007 began and has no process end', s2[0]['name'] == 'process' and not any(
    e['name'] == 'process' and e['event'] == 'end' for e in s2))
el = [x for x in procs if 'm_timed.py' in x][0].split()
read_at = stamp(r18.split('\n')[2])
print('  m_timed.py elapsed at the r18 read: %s s; seed 20261007 began %s, %.0f s before the read' % (
    el[2], local(s2[0]['t']), read_at - s2[0]['t']))
item('m_timed elapsed agrees with the seed 2 begin mark within 5 s', abs(int(el[2]) - (read_at - s2[0]['t'])) < 5)
print('  [estimate, assumes later seeds take as long as seed 20261006] seed 20261007 ends about %s; seed 20261008 about %s;'
      ' then the joint, formal_check, budget, packages_after (no formal-scale timing for these here)' % (
          local(s2[0]['t'] + d1), local(s2[0]['t'] + 2 * d1)))
fr = [x for x in section(r18, 'dev32 master log t11.log, last lines') if 'start formal_run' in x]
item('dev32 formal_run started (t11.log)', len(fr) == 1, fr[0] if fr else '')
print('  formal_run start %s; seed 20261006 process begin %s' % (local(stamp(fr[0].split()[0])), local(s1[0]['t'])))
print('  dev32 would have had to finish formal_run, formal_check, budget and packages_after by %s, %.2f h after formal_run'
      ' started' % (local(t1), (t1 - stamp(fr[0].split()[0])) / 3600))
m11 = text(R / 's11/remote/master11.sh').split('\n')
after = [x for x in m11 if re.match(r'step (formal_check|budget|packages_after) ', x)]
print('  master11.sh after formal_run:', ' / '.join(after), '/', [x for x in m11 if 'DONE' in x and ':' in x][:1])
item('dev32 has three steps after formal_run, then DONE', len(after) == 3)
t11sums = text(R / 's11/tests/TESTS.sha256')
item('s11 TESTS.sha256 lists the local master11.sh digest', sha(R / 's11/remote/master11.sh') in t11sums,
     sha(R / 's11/remote/master11.sh'))

print('## E the risk was in my own audit record before the wait began')
a01 = REC / 'A01_audit_kept_found.txt'
al = text(a01).split('\n')
print('  A01_audit_kept_found.txt', sha(a01), 'modified', datetime.datetime.fromtimestamp(a01.stat().st_mtime, TZ).strftime(
    '%Y-%m-%d %H:%M:%S'))
print('  A01:107 |', al[106])
item('A01 line 107 names the 15-hour wait', '15 hours' in al[106])
item('A01 written before the wait began', a01.stat().st_mtime < t0, '%s < %s' % (
    datetime.datetime.fromtimestamp(a01.stat().st_mtime, TZ).strftime('%H:%M:%S'), local(t0)))
p16 = text(REC / 'POLL_20261123_162429.txt')
item('16:24 poll (my last status before the stop): master33.sh running, t33s/STOP absent',
     'tests_s12/master33.sh' in p16 and 'absent t33s/STOP' in p16)

print('## F what part 3 needs if it is run later (tools unchanged)')
src = {n: text(p).split('\n') for n, p in (
    ('t33_check11.py', S / 'tests/t33_check11.py'), ('m_config33.py', S / 'tests/m_config33.py'),
    ('m_sizes.py', S / 'tests/m_sizes.py'), ('m_run.py', R / 's11/tests/m_run.py'), ('m_timed.py', R / 's11/tests/m_timed.py'),
    ('lib11.py', R / 's11/tests/lib11.py'), ('expect11.py', R / 's11/tests/expect11.py'))}
for n in ('m_run.py', 'm_timed.py', 'lib11.py', 'expect11.py', 'm_sizes.py', 'm_config33.py', 't33_check11.py'):
    p = (R / 's11/tests' / n) if n in ('m_run.py', 'm_timed.py', 'lib11.py', 'expect11.py') else (S / 'tests' / n)
    item('%s digest listed in s12 TESTS.sha256' % n, ('%s  %s' % (sha(p), n)) in tl, sha(p)[:16])
for n, lines in src.items():
    for i, x in enumerate(lines, 1):
        if re.search(r"S11_T'|'S11_T|os\.makedirs|, 'x'|'xb'|'BUDGET|'RUN\.json'|release_overhead\.txt|layout\.json'\)", x):
            print('  %s:%d | %s' % (n, i, x.strip()[:150]))
stopref = [(n, i, x.strip()) for n, lines in src.items() for i, x in enumerate(lines, 1)
           if re.search(r"""['"/]STOP['"]|['"]DONE['"]|PART2_DONE""", x)]
print('  lines naming a STOP, DONE or PART2_DONE file:', stopref)
item('no part 3 tool reads a STOP, DONE or PART2_DONE marker file', not stopref)
item('master33.sh cannot be launched again as it is: mkdir of t33 and t33s exits 3', '|| exit 3' in ml[19] and 'mkdir' in ml[19])
item('a step named dev32_done cannot write again into t33s/out (set -C, file exists)',
     'set -u -C' in ml[8] and '"$@" > "$out/$name.txt"' in ml[31])

print('## facts for the stop report: compared %d, failed %d' % (len(items), items.count(False)))
sys.exit(1 if False in items else 0)
