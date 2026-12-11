"""Check discipline v2 rule 12: scan of this session's tool calls since a given delivery.

usage: python -I -B scan_commands.py SESSION_JSONL AFTER_WRITE_OF_BASENAME TASK_DIR
Read-only; prints to stdout.  The window opens after the Write call that created AFTER_WRITE_OF_BASENAME and closes at the last
record present when the scan runs.  Every matching line is printed; nothing is filtered by judgement.
"""
import collections, datetime, hashlib, json, os, re, sys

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

delivered = set()
for man in ('SHA256SUMS_CL417_STAGE_A.txt', 'SHA256SUMS_CL417_LAUNCH.txt'):
    delivered.add(man.lower())
    for line in open(os.path.join(task, man), encoding='utf-8'):
        delivered.add(line.rstrip('\r\n').split(' ', 1)[1].lstrip(' *').replace('./', '', 1).lower())
for name in os.listdir(task):
    if os.path.isfile(os.path.join(task, name)):
        delivered.add(name.lower())
task_norm = os.path.abspath(task).replace('\\', '/').lower() + '/'

raw = open(jsonl, 'rb').read()
raw = raw[:raw.rfind(b'\n') + 1]  # the record is live: drop a half-written last line
calls, results, first_line, start_ts, bad = [], {}, None, None, 0
seen = set()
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
            inp = c.get('input') or {}
            if first_line is None:
                if c['name'] == 'Write' and os.path.basename(str(inp.get('file_path', '')).replace('\\', '/')) == after:
                    first_line, start_ts = no, rec.get('timestamp')
                continue
            calls.append((no, rec.get('timestamp'), c['name'], c['id'], inp))
        elif c.get('type') == 'tool_result':
            body = c.get('content')
            results[c.get('tool_use_id')] = body if isinstance(body, str) else json.dumps(body, ensure_ascii=False)
if first_line is None:
    sys.exit('STOP: the delivery that opens the window was not found')


def local(ts):
    if not ts:
        return '?'
    t = datetime.datetime.strptime(ts[:19], '%Y-%m-%dT%H:%M:%S') + datetime.timedelta(hours=8)
    return t.strftime('%m-%d %H:%M:%S')


print('CL417 rule-12 scan')
print('script_sha256', hashlib.sha256(open(__file__, 'rb').read()).hexdigest())
print('session_record', os.path.basename(jsonl), 'bytes_read', len(raw), 'sha256_of_bytes_read', hashlib.sha256(raw).hexdigest(), 'unparsed_lines', bad)
print('window: after line', first_line, local(start_ts), '(Write of %s)' % after)
if calls:
    print('window: last call line', calls[-1][0], local(calls[-1][1]))
print('tool_calls_scanned', len(calls), dict(sorted(collections.Counter(c[2] for c in calls).items())))
print('fields scanned: Bash/PowerShell command; Write content; Edit new_string; TaskStop and every file-writing tool listed by path')

hits = collections.defaultdict(list)
writes = []
stops = []
for no, ts, name, cid, inp in calls:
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
        elif rel.startswith('checks/'):
            kind = 'check-dir'
        elif rel in delivered:
            kind = 'DELIVERED-NAME'
        else:
            kind = 'task-other'
        writes.append('  L%d %s %s %s %s %s' % (no, local(ts), name, how, kind, path))
    if name == 'TaskStop':
        stops.append('  L%d %s TaskStop %s' % (no, local(ts), json.dumps(inp)))
    for k, rx in PATTERNS.items():
        for i, ln in enumerate(text.split('\n'), 1):
            if rx.search(ln):
                hits[k].append('  L%d %s %s %s:%d | %s' % (no, local(ts), name, where, i, ln.strip()[:190]))

print('== file-writing tool calls: %d' % len(writes))
for w in writes:
    print(w)
print('== TaskStop calls: %d' % len(stops))
for s in stops:
    print(s)
for k in PATTERNS:
    print('== %s: %d matching lines' % (k, len(hits[k])))
    for h in hits[k]:
        print(h)
print('not covered: processes or other sessions not started by a tool call of this session; files a called program writes without naming them in the call')
print('scan_end')
