"""Supplement 09 sections 3.4 and 3.5: numbers from the saved raw records, with the arithmetic printed.

Inputs by name only: ssh_log 1140, 1144, 1147, 1148, 1161 (this session's own sends), three of the runner's stdout files, the H5 size
table, the 22:16 status, and this session's record.  Reads nothing else.

usage: python -I -B speed_and_polls.py"""
import datetime, hashlib, json, re, sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
T5 = 'D:/Codex/2026-10-23/task-5/'
C = T5 + 'cl417_exposure_retraining/'
LOG = T5 + 'cl131_post_seed2_tools/phase_b/ssh_log/'
J = 'C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/8b03a9f6-435a-4847-995f-d13142dfcada.jsonl'
TZ = datetime.timezone(datetime.timedelta(hours=8))


def rd(path):
    with open(path, 'rb') as f:
        data = f.read()
    print('input %s %s' % (path.replace(T5, '').split('/projects/')[-1], hashlib.sha256(data).hexdigest()))
    return data.decode('utf-8', 'replace')


def log(n):
    meta = json.loads(rd(LOG + '%04d_10.4.42.241/meta.json' % n))
    out = rd(LOG + '%04d_10.4.42.241/stdout.txt' % n)
    if hashlib.sha256(out.encode('utf-8')).hexdigest() != meta['stdout_sha256']:
        sys.exit('STOP: ssh_log %d stdout differs from meta' % n)
    return out


def t(s):
    return datetime.datetime.fromisoformat(re.sub(r'\+0800$', '+08:00', s)).timestamp()


def hms(x):
    return datetime.datetime.fromtimestamp(x, TZ).strftime('%m-%d %H:%M:%S')


def rate(label, b, s):
    print('RATE %-72s %d B / %d s = %.2f MB/s' % (label, b, s, b / s / 1e6))


o1140, o1144, o1147, o1148, o1161 = (log(n) for n in (1140, 1144, 1147, 1148, 1161))
r3, r4 = rd(C + 'evidence/start_restart-copy3/stdout.txt'), rd(C + 'evidence/start_restart-copy4/stdout.txt')
start = t(re.search(r'phase_b_rerun_start", "pid": 513236, "t": "([^"]+)"', o1140).group(1))
stamps = re.findall(r'^(2026-11-21T\d\d:\d\d:\d\d\+08:00)', o1144, re.M)
term_lo, term_hi = t(stamps[0]) + 3, t(stamps[-1]) - 75 + 1
sizes = [int(x) for x in re.findall(r' (\d{9,}) Nov 21 17:58 \.0\.h5', o1147)]
t1 = t(o1147.split('\n')[0].strip())
print('TIME copy start %s' % hms(start))
print('TIME first TERM to old M_X: between %s (first stamp + sleep 3) and %s (last stamp - sleeps 60 + 15, +1 s rounding)' % (hms(term_lo), hms(term_hi)))
print('TIME old M_X processes 0 by %s' % hms(t(stamps[-1])))
print('TIME first byte reading ever taken of this copy %s, %d s after the latest possible TERM' % (hms(t1), t1 - term_hi))
print('BEFORE_STOP measured=none')
rate('bound on the mean before the stop (all bytes by 17:58:11 / shortest possible time)', sizes[0], term_lo - start)
rate('17:49:14-17:58:11, straddles the stop', sizes[0], t1 - start)
rate('after: 10 s from 17:58:11', sizes[1] - sizes[0], 10)
s3 = int(re.search(r' (\d{9,}) Nov 21 17:59 \.0\.h5', r3).group(1))
t3 = t(r3.split('\n')[0].strip())
rate('after: to the rsync TERM at 17:59:05', s3 - sizes[1], t3 - (t1 + 10))
s4 = int(re.search(r' (\d{8,}) Nov 21 18:00 \.0\.h5', r4).group(1))
t4 = t(re.search(r'phase_b_rerun_start", "pid": 749889, "t": "([^"]+)"', r4).group(1))
rate('after: first 30 s of attempt 4', s4, 30)
print('RATE after: one minute from 18:00:42, printed as an integer by the script: %s MB/s' % re.search(r'60 s: (\d+)', o1148).group(1))
s6 = int(re.search(r' (\d{9,}) Nov 21 18:15 \.0\.h5', o1161).group(1))
rate('after: 18:00:01-18:15:43', s6, t(o1161.split('\n')[0].strip()) - t4)

size = {}
for ln in rd(C + 'launch/h5_stat_243.txt').splitlines():
    s, m, name = ln.split()
    size[re.search(r'batch-(\d{4})', name).group(1)] = int(s)
status = rd(C + 'STATUS_CL417_2026-11-21_2216_restart_on_evo.md').split('\n')
rates = []
total = 0
for i, ln in enumerate(status, 1):
    m = re.match(r'\| (00\d\d) \| ([\d,]+) s \|', ln)
    if m:
        secs = int(m.group(2).replace(',', ''))
        rate('after: whole root %s, SHA re-read included (status line %d)' % (m.group(1), i), size[m.group(1)], secs)
        rates.append(size[m.group(1)] / secs / 1e6)
        total += size[m.group(1)]
print('RANGE whole roots, all after the stop: %.2f to %.2f MB/s; %d bytes in all' % (min(rates), max(rates), total))
for i, ln in enumerate(status, 1):
    if i in (27, 43, 68, 78):
        print('STATUS line %d | %s' % (i, ln.strip()))

print('== background watches started, start of session to 11-22 20:57')
lines = rd(J).split('\n')
cut = t('2026-11-22T20:57:00+08:00')
bg, ends, res = [], {}, {}
for no, raw in enumerate(lines, 1):
    try:
        rec = json.loads(raw)
    except ValueError:
        continue
    if not isinstance(rec, dict) or not rec.get('timestamp'):
        continue
    when = t(rec['timestamp'].replace('Z', '+00:00'))
    content = (rec.get('message') or {}).get('content')
    for c in content if isinstance(content, list) else ():
        if not isinstance(c, dict):
            continue
        if c.get('type') == 'tool_use' and c.get('name') == 'Bash' and (c.get('input') or {}).get('run_in_background') and when < cut:
            bg.append((no, when, c['id'], c['input']['command']))
        elif c.get('type') == 'tool_use' and c.get('name') == 'TaskStop':
            ends.setdefault((c.get('input') or {}).get('task_id'), (no, when, 'stopped by this session'))
        elif c.get('type') == 'tool_result':
            body = c.get('content')
            res[c.get('tool_use_id')] = body if isinstance(body, str) else json.dumps(body, ensure_ascii=False)
    m = re.search(r'<task-id>([a-z0-9]+)</task-id>.{0,700}?<status>([a-z_]+)</status>.{0,400}?(?:exit code (\d+))?', raw, re.S)
    if m and rec.get('type') in ('user', 'queue-operation', 'attachment'):
        ends.setdefault(m.group(1), (no, when, m.group(2)))
for no, when, cid, cmd in bg:
    m = re.search(r'with ID: ([a-z0-9]+)', res.get(cid, ''))
    tid = m.group(1) if m else None
    end = ends.get(tid)
    loop = re.search(r'seq 1 (\d+)', cmd)
    nap = re.search(r'sleep (\d+)', cmd)
    print('WATCH L%d start=%s task=%s rounds=%s sleep=%s breaks_at_500_steps=%s end=%s | %s'
          % (no, hms(when), tid, loop.group(1) if loop else '-', nap.group(1) if nap else '-', bool(re.search(r'-ge 500\b', cmd)),
             'L%d %s %s' % (end[0], hms(end[1]), end[2]) if end else 'not found', ' '.join(cmd.split())[:120]))
print('listing_end')
