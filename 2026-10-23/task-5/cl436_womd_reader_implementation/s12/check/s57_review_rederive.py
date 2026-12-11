"""CL436 supplement 12: re-derive, from the files, every review finding (workflow wf_c7fecdc5-f54, records A05_review_*)
that the stop report on the dev33 STOP at dev32_done adopts. Read-only, except section K, which asks this machine's process
table (PowerShell, Win32_Process) whether a w01 poll is still running. Prints what it finds; judges each item.

Named inputs (this task's directories only): s12/remote/{master33.sh,r06_launch.sh}, s12/check/{w01_poll_241.py,
s51_t33s_stop_facts.py}, s12/tests/{t33_check.py,t33_check11.py,m_config33.py,m_sizes.py,TESTS.sha256}, s10/tests/tlib.py,
s11/tests/{m_run.py,m_timed.py,lib11.py,expect11.py}, s11/remote/master11.sh, s12/stage/dev33/standin/dev_spine.py,
s12/stage/dev33/womdr/hooks.py, s12/records/{SSH_r18_state_at_t33s_stop.txt,S51_t33s_stop_facts.txt,
POLL_20261123_162429.txt,POLL_20261123_184029.txt,POLL_20261123_185531.txt,PREVIEW_STOP_T33S_r1.md,
S54_review_evidence.txt}, s12/check/f01_unpack.py, and this session's own transcript (section J: my own searches).
"""
import datetime
import hashlib
import importlib.util
import json
import pathlib
import re
import subprocess
import sys

S = pathlib.Path(__file__).resolve().parent.parent
R = S.parent
REC = S / 'records'
TZ = datetime.timezone(datetime.timedelta(hours=8))
SESSION = pathlib.Path(r'C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\5fb93c94-6156-4b8b-95ec-a6e74bfd5adf.jsonl')
items = []


def item(name, ok, detail=''):
    items.append(bool(ok))
    print('%s %s | %s' % ('ok  ' if ok else 'FAIL', name, detail))


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def lines(p):
    return p.read_bytes().decode('utf-8', 'replace').replace('\r', '').split('\n')


def section(t, head):
    a = t.index('== ' + head)
    return t[a:t.index('\n== ', a + 1)].split('\n')[1:]


def stamp(s):
    m = re.match(r'(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d),(\d{6})\d*\+08:00', s)
    return datetime.datetime.strptime(m.group(1) + '.' + m.group(2), '%Y-%m-%dT%H:%M:%S.%f').replace(tzinfo=TZ).timestamp()


def local(t):
    return datetime.datetime.fromtimestamp(t, TZ).strftime('%Y-%m-%d %H:%M:%S')


tests = (S / 'tests/TESTS.sha256').read_text(encoding='utf-8')
TOOLS = [('t33_check.py', S / 'tests/t33_check.py'), ('t33_check11.py', S / 'tests/t33_check11.py'),
         ('m_config33.py', S / 'tests/m_config33.py'), ('m_sizes.py', S / 'tests/m_sizes.py'),
         ('tlib.py', R / 's10/tests/tlib.py'), ('m_run.py', R / 's11/tests/m_run.py'), ('m_timed.py', R / 's11/tests/m_timed.py'),
         ('lib11.py', R / 's11/tests/lib11.py'), ('expect11.py', R / 's11/tests/expect11.py')]
print('## A part-3 tools: the nine files 241 runs or imports from tests_s12, and two package modules they import')
for n, p in TOOLS:
    item('%s equals the deployed digest' % n, '%s  %s' % (sha(p), n) in tests, sha(p)[:16])
PKG = [('standin/dev_spine.py', S / 'stage/dev33/standin/dev_spine.py'), ('womdr/hooks.py', S / 'stage/dev33/womdr/hooks.py')]
word = re.compile(r'\b(STOP|DONE|PART2_DONE)\b')
marker = re.compile(r"""['"/](STOP|DONE|PART2_DONE)['"/]|['"](STOP|DONE|PART2_DONE)$""")
hits = []
for n, p in TOOLS + PKG:
    for i, x in enumerate(lines(p), 1):
        if word.search(x):
            hits.append((n, i, x.strip()[:140]))
            print('  word %s:%d | %s' % (n, i, x.strip()[:140]))
print('  files searched: %d (%s); not searched: other modules those import' % (len(TOOLS + PKG), ', '.join(n for n, _ in TOOLS + PKG)))
item('no line names a STOP, DONE or PART2_DONE file in these 11 files', not [h for h in hits if marker.search(h[2])],
     '%d lines with the word' % len(hits))
print('  where part 3 reads and writes (lines naming T, SRC, S12_T11, /proc, statvfs, makedirs or an exclusive open):')
pat = re.compile(r"join\(T,|join\(SRC,|S12_T11|/proc/|statvfs|makedirs|, 'x'|'xb'|time_file\(\)")
for n, p in TOOLS[1:4] + [TOOLS[5]]:
    for i, x in enumerate(lines(p), 1):
        if pat.search(x):
            print('    %s:%d | %s' % (n, i, x.strip()[:150]))
c11 = lines(S / 'tests/t33_check11.py')
item('budget reads t33s/t1/rehearsal.time (t33_check11.py:84, called at 272)',
     "os.path.join(T, 't1', 'rehearsal.time')" in c11[83] and 'time_file()' in c11[271])
tc = lines(S / 'tests/t33_check.py')
a = [i for i, x in enumerate(tc) if x.startswith('def c_packages')][0]
b = [i for i, x in enumerate(tc) if i > a and x.startswith('def ')][0]
print('  t33_check.py c_packages, lines %d-%d:' % (a + 1, b))
for i in range(a, b):
    print('    %d | %s' % (i + 1, tc[i]))
body = '\n'.join(tc[a:b])
item('t33_check.py c_packages opens files for reading only, creates nothing',
     not re.search(r"makedirs|mkdir|'w'|'x'|'a'|\"w\"|write\(", body))
m33 = lines(S / 'remote/master33.sh')
print('  master33.sh:%d | %s' % (109, m33[108]))
print('  master33.sh:%d | %s' % (13, m33[12]))

print('## B what changed in t33s (top two levels) after part 2 ended')
r18 = (REC / 'SSH_r18_state_at_t33s_stop.txt').read_text(encoding='utf-8').replace('\r', '')
log = r18[r18.index('== dev33 master log t33.log, full'):r18.index('<< end of t33.log')].split('\n')
end2 = [x for x in log if x.endswith(' end packages_middle rc 0')][0].split()[0]
cut = datetime.datetime.fromtimestamp(stamp(end2), TZ).strftime('%Y-%m-%d_%H:%M:%S.%f')
start3 = [x for x in log if x.endswith(' start dev32_done')][0].split()[0]
print('  part 2 ended (end packages_middle) %s; dev32_done started %s; cut-off used here %s' % (end2, start3, cut))
print('  S51 used the cut-off 2026-11-23_03:38:46.3:', '2026-11-23_03:38:46.3' in (S / 'check/s51_t33s_stop_facts.py').read_text(
    encoding='utf-8'))
tree = [x for x in section(r18, 't33s tree, top two levels') if x]
newer = [x for x in tree if x.split()[2] > cut]
for x in newer:
    print('    ', x)
names = sorted(x.split()[3] if len(x.split()) > 3 else '.' for x in newer)
item('after part 2 ended: t33s and out (directories), out/dev32_done.txt, out/dev32_done.err, STOP, PART2_DONE',
     names == ['.', 'PART2_DONE', 'STOP', 'out', 'out/dev32_done.err', 'out/dev32_done.txt'], str(names))
item('PART2_DONE is master33.sh:96, out is created at master33.sh:21',
     'PART2_DONE' in m33[95] and '"$S11_T/out"' in m33[20])
absent = [x.split()[1] for x in section(r18, 'part 3 outputs that must not exist') if x.startswith('absent ')]
print('  named absent by r18:', absent)
for p in ('cohorts/formal', 'runs/formal', 'BUDGET.json', 'SIZES_dev32_formal.json', 'SIZES_dev33_formal.json', 'out/formal_check.txt',
          'out/budget.txt', 'out/packages_final.txt', 'out/packages_after.txt', 'out/formal_sizes.txt'):
    item('not in the depth-2 listing: t33s/%s' % p, not any(len(x.split()) > 3 and x.split()[3] == p for x in tree))

print('## C the w01 poll: what it would do if restarted unchanged')
spec = importlib.util.spec_from_file_location('w01', str(S / 'check/w01_poll_241.py'))
w01 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(w01)
p185 = (REC / 'POLL_20261123_185531.txt').read_text(encoding='utf-8', errors='replace')
j0, j1 = w01.judge(p185), w01.judge(p185, ('t33s/STOP',))
print('  judge(POLL_185531) =', j0, '| with --seen t33s/STOP =', j1)
item('unchanged: the marker t33s/STOP is the event (w01_poll_241.py:37-38)', j0 == ('event', 'marker present: t33s/STOP'))
item('with --seen t33s/STOP: master33.sh gone without its DONE (lines 39-41)',
     j1 == ('event', 'master gone without its DONE: tests_s12/master33.sh'))
wl = lines(S / 'check/w01_poll_241.py')
print('  w01_poll_241.py:69 |', wl[68].strip(), '| :76 |', wl[75].strip())
item('w01 sleeps --every (default 900 s) before each read', 'default=900' in wl[68] and 'time.sleep(a.every)' in wl[75])

print('## D timing (marks read through r18)')
marks, cur = {}, None
for x in section(r18, 'formal-scale marks of dev32'):
    if x.startswith('-- '):
        cur = re.search(r'marks_(\d+)', x).group(1)
        marks[cur] = []
    elif x.startswith('{'):
        marks[cur].append(json.loads(x))
s1, s2 = marks['20261006'], marks['20261007']
ev = lambda s, e, n: [m['t'] for m in s if m['event'] == e and m['name'] == n][0]
for lab, s in (('20261006', s1), ('20261007', s2)):
    b0 = ev(s, 'begin', 'process')
    print('  %s: begin to projection_sign.run %.0f s; arms.run %.0f s' % (
        lab, ev(s, 'begin', 'projection_sign.run') - b0, ev(s, 'end', 'arms.run') - ev(s, 'begin', 'arms.run')))
d1 = ev(s1, 'end', 'process') - ev(s1, 'begin', 'process')
tail = ev(s1, 'end', 'process') - ev(s1, 'end', 'arms.run')
whole, after = ev(s2, 'begin', 'process') + d1, ev(s2, 'end', 'arms.run') + tail
print('  [estimate] seed 20261007 ends about %s (whole-seed basis, +%.0f s) or about %s (after-arms basis, +%.0f s)' % (
    local(whole), d1, local(after), tail))
print('  [estimate] seed 20261008 ends about %s or %s (one more whole seed each)' % (local(whole + d1), local(after + d1)))
p16 = (REC / 'POLL_20261123_162429.txt').read_text(encoding='utf-8', errors='replace')
t16 = stamp(re.search(r'^(2026-11-23T16:24:\S+)', p16, re.M).group(1))
print('  at the 16:24 poll: %.2f h left on the whole-seed basis, %.2f h on the after-arms basis' % (
    (whole - t16) / 3600, (after - t16) / 3600))
item('both bases computed from the marks', whole > after > ev(s2, 'end', 'arms.run'))

print('## E nice level of the masters (process tables in the polls)')
p184 = (REC / 'POLL_20261123_184029.txt').read_text(encoding='utf-8', errors='replace').replace('\r', '')
for x in p184.split('\n'):
    if re.search(r'tests_s1[12]/(master\d\d\.sh|m_run\.py|m_timed\.py)', x):
        print('   ', x[:150])
ni = {re.search(r'(master\d\d\.sh)', x).group(1): x.split()[3] for x in p184.split('\n') if re.search(r'bash \S+/master\d\d\.sh', x)}
item('master33.sh and master11.sh ran at NI 0', ni == {'master33.sh': '0', 'master11.sh': '0'}, str(ni))
r06 = lines(S / 'remote/r06_launch.sh')
print('  r06_launch.sh:9 |', r06[8])
item('r06 starts master33.sh without nice or ionice', 'nohup setsid bash' in r06[8] and 'nice' not in r06[8])
print('  master33.sh:38 |', m33[37].strip())

print('## F what the review evidence check could not match (print only)')
raw = (REC / 'POLL_20261123_185531.txt').read_bytes()
byl = raw.split(b'\n')
print('  POLL_20261123_185531.txt: %d CR CR LF endings; line 10 by bytes: %r; line 10 after text-mode reading: %r' % (
    raw.count(b'\r\r\n'), byl[9].decode('utf-8', 'replace').strip(),
    (REC / 'POLL_20261123_185531.txt').read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n').split('\n')[9]))
pv = lines(REC / 'PREVIEW_STOP_T33S_r1.md')
print('  PREVIEW_STOP_T33S_r1.md:73 starts %r' % pv[72][:40])
for x in lines(REC / 'S54_review_evidence.txt'):
    if 'NO_MATCH |' in x:
        print('  ', x.strip()[:170])

print('## G provenance of s12\\records\\dev32_s1')
f01 = lines(S / 'check/f01_unpack.py')
print('  f01_unpack.py:1 |', f01[0])
print('  f01_unpack.py:3 |', f01[2])
item('f01_unpack writes s12/records/NAME from an ssh log; usage names dev32_s1', 'dev32_s1' in f01[2])

print('## J my own searches after the stop (this session, from 2026-11-23T10:55:00Z)')
calls, res = [], {}
with open(str(SESSION), encoding='utf-8') as f:
    for raw_line in f:
        try:
            r = json.loads(raw_line)
        except ValueError:
            continue
        c = (r.get('message') or {}).get('content')
        for x in c if isinstance(c, list) else ():
            if not isinstance(x, dict):
                continue
            if x.get('type') == 'tool_use' and (r.get('timestamp') or '') >= '2026-11-23T10:55:00':
                calls.append((r['timestamp'], x['name'], x.get('input') or {}, x['id']))
            elif x.get('type') == 'tool_result':
                cc = x.get('content')
                res[x.get('tool_use_id')] = cc if isinstance(cc, str) else ''.join(
                    y.get('text', '') for y in (cc or []) if isinstance(y, dict))
seen = set()
for ts, name, i, uid in calls:
    if uid in seen:
        continue
    seen.add(uid)
    if name == 'Grep':
        out = res.get(uid, '')
        files = {}
        for x in out.split('\n'):
            m = re.match(r'^([A-Za-z]:\\[^:]+|/[^:]+):\d+:', x)
            if m:
                files[m.group(1)] = files.get(m.group(1), 0) + 1
        print('  %s Grep pattern=%r path=%r glob=%r mode=%r | hit lines %d in %d files' % (
            ts[11:19], i.get('pattern'), i.get('path'), i.get('glob'), i.get('output_mode'), sum(files.values()), len(files)))
        for k in sorted(files):
            print('      %4d  %s' % (files[k], k))
    elif name == 'Bash' and re.search(r'\bgrep\b', i.get('command', '')):
        print('  %s Bash grep | %s' % (ts[11:19], re.sub(r'\s+', ' ', i['command'])[:300]))
        print('      result lines %d' % len([x for x in res.get(uid, '').split('\n') if x.strip()]))

print('## K is a w01 poll still running on this machine')
ps = subprocess.run(['powershell', '-NoProfile', '-Command',
                     "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*w01_poll_241*' -and $_.ProcessId -ne $PID }"
                     " | ForEach-Object { 'pid ' + $_.ProcessId + ' | ' + $_.CommandLine }"],
                    stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=120)
txt = ps.stdout.decode('utf-8', 'replace').strip()
print('  rc %d | %s' % (ps.returncode, txt or '(no such process)'))
item('no w01 poll process', ps.returncode == 0 and not txt)

print('## review re-derivation: compared %d, failed %d' % (len(items), items.count(False)))
sys.exit(1 if False in items else 0)
