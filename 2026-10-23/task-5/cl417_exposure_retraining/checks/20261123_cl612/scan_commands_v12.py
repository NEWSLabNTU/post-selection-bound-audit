"""Check discipline v2 rule 12: scan of this session's tool calls since a given delivery.

Version 2, a new file; the delivered checks/20261122_supp09_s1/scan_commands.py (57fd5047...) stays as it is.
Why changed, before running:
  (a) the section 1 delivery made files under checks/ delivered files, so its manifest is loaded and a write to one is DELIVERED-NAME;
  (b) sub-agent tool calls (agent-*.jsonl of this session) are scanned too;
  (c) every Agent call is listed.
Patterns and fields are the same as version 1.

usage: python -I -B scan_commands_v2.py SESSION_JSONL AFTER_WRITE_OF_BASENAME TASK_DIR
Read-only; prints to stdout.  The window opens after the Write call that created AFTER_WRITE_OF_BASENAME and closes at the last
record present when the scan runs.  Every matching line is printed; nothing is filtered by judgement.
"""
import collections, datetime, glob, hashlib, json, os, re, sys

jsonl, after, task = sys.argv[1:]
sys.stdout.reconfigure(encoding='utf-8', newline='\n')

PATTERNS = collections.OrderedDict([
    ('delete', re.compile(r'\brm\b|\brmdir\b|rmtree|os\.remove|\bunlink\b|Remove-Item|\s-delete\b')),
    ('move', re.compile(r'\bmv\b|os\.rename|os\.replace|Move-Item|\bgit mv\b')),
    ('in_place_or_append', re.compile(r'\bsed\s+-i|>>|\btee\b|Add-Content|Set-Content|Out-File')),
    ('redirect_write', re.compile(r'(?:^|[\s;)}])(?:[12&])?>(?![>&=])\s*(?!/dev/null)["\'$/\w.]')),
    ('copy_or_open_for_write', re.compile(r'\bcp\s|Copy-Item|shutil\.copy|open\([^)]*,\s*[\'"][wa]')),
    ('signal', re.compile(r'\bkill\b|\bpkill\b|\bkillall\b|SIGTERM|SIGKILL|-TERM\b|Stop-Process')),
    ('retired_runner', re.compile(r'run_start_241')),
])
MANIFESTS = ('SHA256SUMS_CL417_STAGE_A.txt', 'SHA256SUMS_CL417_LAUNCH.txt', 'SHA256SUMS_CL417_SUPP09_S1.txt', 'SHA256SUMS_CL417_SUPP09_S3_1_STOP.txt', 'SHA256SUMS_CL417_CL514_31B.txt', 'SHA256SUMS_CL417_CL521.txt', 'SHA256SUMS_CL417_CORRECTION_NOTE.txt', 'SHA256SUMS_CL417_STEP4_REHEARSAL_STOP.txt', 'SHA256SUMS_CL417_STEP4_REHEARSAL_STOP_ADDENDUM_1.txt', 'SHA256SUMS_CL417_STEP4.txt', 'SHA256SUMS_CL417_CL574.txt', 'SHA256SUMS_CL417_CL587_Q.txt', 'SHA256SUMS_CL417_CL587.txt')

delivered = set()
for man in MANIFESTS:
    delivered.add(man.lower())
    for line in open(os.path.join(task, man), encoding='utf-8'):
        delivered.add(line.rstrip('\r\n').split(' ', 1)[1].lstrip(' *').replace('./', '', 1).lower())
for name in os.listdir(task):
    if os.path.isfile(os.path.join(task, name)):
        delivered.add(name.lower())
task_norm = os.path.abspath(task).replace('\\', '/').lower() + '/'


def load(path):
    raw = open(path, 'rb').read()
    raw = raw[:raw.rfind(b'\n') + 1]  # the record is live: drop a half-written last line
    out, results, bad, seen = [], {}, 0, set()
    for no, line in enumerate(raw.decode('utf-8', 'replace').split('\n'), 1):
        if not line.strip():
            continue
        try:
            rec = json.loads(line)
        except ValueError:
            bad += 1
            continue
        content = (rec.get('message') or {}).get('content') if isinstance(rec, dict) else None
        if not isinstance(content, list):
            continue
        for c in content:
            if not isinstance(c, dict):
                continue
            if c.get('type') == 'tool_use' and c['id'] not in seen:
                seen.add(c['id'])
                out.append((no, rec.get('timestamp'), c['name'], c['id'], c.get('input') or {}))
            elif c.get('type') == 'tool_result':
                body = c.get('content')
                results[c.get('tool_use_id')] = body if isinstance(body, str) else json.dumps(body, ensure_ascii=False)
    return raw, out, results, bad


def local(ts):
    if not ts:
        return '?'
    t = datetime.datetime.strptime(ts[:19], '%Y-%m-%dT%H:%M:%S') + datetime.timedelta(hours=8)
    return t.strftime('%m-%d %H:%M:%S')


raw, main, results, bad = load(jsonl)
start = next((i for i, (no, ts, name, cid, inp) in enumerate(main)
              if name == 'Write' and os.path.basename(str(inp.get('file_path', '')).replace('\\', '/')) == after), None)
if start is None:
    sys.exit('STOP: the delivery that opens the window was not found')
start_no, start_ts = main[start][:2]
calls = [('', ) + c for c in main[start + 1:]]
agents = sorted(glob.glob(os.path.join(glob.escape(os.path.splitext(jsonl)[0]), '**', 'agent-*.jsonl'), recursive=True))

print('CL417 rule-12 scan, version 2')
print('script_sha256', hashlib.sha256(open(__file__, 'rb').read()).hexdigest())
print('session_record', os.path.basename(jsonl), 'bytes_read', len(raw), 'sha256_of_bytes_read', hashlib.sha256(raw).hexdigest(), 'unparsed_lines', bad)
for k, path in enumerate(agents, 1):
    araw, acalls, ares, abad = load(path)
    results.update(ares)
    use = [c for c in acalls if (c[1] or '9') >= (start_ts or '')]
    calls += [('A%d ' % k, ) + c for c in use]
    print('agent_record A%d' % k, os.path.basename(path), 'bytes_read', len(araw), 'sha256_of_bytes_read', hashlib.sha256(araw).hexdigest(), 'calls_in_window', len(use), 'unparsed_lines', abad)
print('agent_records_found', len(agents))
print('delivered_manifests', ', '.join(MANIFESTS))
print('window: after line', start_no, local(start_ts), '(Write of %s)' % after)
if len(main) > start + 1:
    print('window: last main-session call line', main[-1][0], local(main[-1][1]))
print('tool_calls_scanned', len(calls), dict(sorted(collections.Counter(c[3] for c in calls).items())))
print('fields scanned: Bash/PowerShell command; Write content; Edit new_string; TaskStop, Agent and every file-writing tool listed')

hits = collections.defaultdict(list)
writes, stops, spawned = [], [], []
for who, no, ts, name, cid, inp in calls:
    at = '  %sL%d %s' % (who, no, local(ts))
    if name in ('Bash', 'PowerShell'):
        where, text = 'command', inp.get('command', '')
    elif name == 'Write':
        where, text = 'content of ' + os.path.basename(inp.get('file_path', '')), inp.get('content', '')
    elif name == 'Edit':
        where, text = 'new text of ' + os.path.basename(inp.get('file_path', '')), inp.get('new_string', '')
    else:
        where, text = None, ''
    if name in ('Write', 'Edit', 'NotebookEdit'):
        path = str(inp.get('file_path') or inp.get('notebook_path'))
        norm = path.replace('\\', '/').lower()
        rel = norm[len(task_norm):] if norm.startswith(task_norm) else None
        res = results.get(cid, '')
        how = 'created' if 'created successfully' in res else 'updated-existing' if 'updated' in res or 'overwritten' in res else 'failed-or-unknown'
        if rel is None:
            kind = 'outside-task'
        elif rel in delivered:
            kind = 'DELIVERED-NAME'
        elif rel.startswith('checks/'):
            kind = 'check-dir'
        else:
            kind = 'task-other'
        writes.append('%s %s %s %s %s' % (at, name, how, kind, path))
    if name == 'TaskStop':
        stops.append('%s TaskStop %s' % (at, json.dumps(inp)))
    if name in ('Agent', 'Task', 'Workflow'):
        spawned.append('%s %s type=%s description=%s' % (at, name, inp.get('subagent_type'), inp.get('description')))
    for k, rx in PATTERNS.items():
        for i, ln in enumerate(text.split('\n'), 1):
            if rx.search(ln):
                hits[k].append('%s %s %s:%d | %s' % (at, name, where, i, ln.strip()[:190]))

print('== file-writing tool calls: %d' % len(writes))
for w in writes:
    print(w)
print('== TaskStop calls: %d' % len(stops))
for s in stops:
    print(s)
print('== agent calls: %d' % len(spawned))
for s in spawned:
    print(s)
for k in PATTERNS:
    print('== %s: %d matching lines' % (k, len(hits[k])))
    for h in hits[k]:
        print(h)
print('not covered: processes or other sessions not started by a tool call of this session; files a called program writes without naming them in the call')
print('scan_end')
