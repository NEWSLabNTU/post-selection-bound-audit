"""Discipline v2 rule 12 for the stop report of CL436 supplement 12 (s10/check/s27_scan_commands.py, extended).
Read-only; prints raw matching lines and judges nothing.

Why a new file: the window now covers supplements 11 and 12, whose script directories s27 does not scan. The patterns
are s27's. Window: from 2026-11-22 21:15:00 +08:00 (before supplement 10 was delivered) to the moment of this run.
  0 briefs received and deliveries; 1 shell commands; 2 script bodies; 3 file-writing tools; 4 tools that can stop work,
  start agents or start background work; 5 remote calls; 6 code of the executed packages; 7 tool calls refused, denied or
  failed; 8 inline Python in shell commands.
Matches in comments, quoted text and patterns are printed too. A payload of hex data is scanned through section 6.
"""
import collections
import datetime
import hashlib
import json
import pathlib
import re
import tarfile

LOG = pathlib.Path(r'C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\5fb93c94-6156-4b8b-95ec-a6e74bfd5adf.jsonl')
SCRATCH = pathlib.Path(r'C:\Users\12254\AppData\Local\Temp\claude\137d7563a809368e\5fb93c94-6156-4b8b-95ec-a6e74bfd5adf\scratchpad')
SINCE = '2026-11-22T13:15:00'
S = pathlib.Path(__file__).resolve().parent.parent
R = S.parent
T5 = R.parent
PAT = [('DELETE', r'(?<![\w-])(rm|rmdir|del|Remove-Item)\s|rmtree\(|os\.(remove|unlink|rmdir)\(|\.unlink\('),
       ('MOVE', r'(?<![\w-])(mv|Move-Item)\s|os\.(replace|rename)\('),
       ('OVERWRITE', r'\bsed\s+-i|(?<![\w-])(cp|tee|truncate|Copy-Item|Set-Content|Out-File)\s'
                     r'|\.write_(bytes|text)\(|open\([^\n]*,\s*["\'][wa]b?["\']|copytree\(|copyfile\('),
       ('KILL', r'(?<![\w-])(kill|pkill|killall|taskkill|Stop-Process)\s|os\.kill\(|\.terminate\(\)')]
REDIR = re.compile(r'(?<![-=<>&\d])>>?\s*(?!/dev/null|&)(["$/.][^\s;|)]*|[A-Za-z_][\w./-]*)')


def local(ts):
    t = datetime.datetime.strptime(ts[:19], '%Y-%m-%dT%H:%M:%S') + datetime.timedelta(hours=8)
    return t.strftime('%m-%d %H:%M:%S')


def hits(text, shell):
    for line in text.split('\n'):
        kinds = [k for k, rx in PAT if re.search(rx, line)]
        if shell and REDIR.search(line):
            kinds.append('REDIRECT')
        if kinds:
            yield '+'.join(kinds), line.strip()[:200]


calls, results, errors, briefs, unreadable = [], {}, [], [], 0
with open(LOG, encoding='utf-8') as f:
    for raw in f:
        try:
            r = json.loads(raw)
        except ValueError:
            unreadable += 1
            continue
        ts = r.get('timestamp') or ''
        c = (r.get('message') or {}).get('content')
        if ts < SINCE:
            continue
        texts = [c] if isinstance(c, str) else [x.get('text', '') for x in c or []
                                                 if isinstance(x, dict) and x.get('type') == 'text']
        if r.get('type') == 'user':
            for t in texts:
                for m in re.findall(r'PROMPT_CL436_SUPPLEMENT_\w+\.md', t[:400]):
                    briefs.append((ts, m))
        if isinstance(c, list):
            for x in c:
                if not isinstance(x, dict):
                    continue
                if x.get('type') == 'tool_use':
                    calls.append((ts, x['name'], x.get('input', {}), x['id']))
                elif x.get('type') == 'tool_result':
                    results[x.get('tool_use_id')] = str(x.get('content'))
                    if x.get('is_error'):
                        errors.append((ts, x.get('tool_use_id'), str(x.get('content'))))
print('window', local(calls[0][0]), 'to', local(calls[-1][0]), '+0800 | tool calls', len(calls), '| unreadable lines', unreadable)
print('tools', dict(collections.Counter(c[1] for c in calls)))
print('## 0 briefs received and deliveries')
for ts, m in briefs:
    print(local(ts), 'brief', m)
for ts, name, i, _ in calls:
    if name == 'SendUserFile':
        print(local(ts), 'delivered', [re.split(r'[/\\]', x)[-1] for x in i.get('files', [])])

count, named = collections.Counter(), set()
shell = [c for c in calls if c[1] in ('Bash', 'PowerShell')]
print('## 1 shell commands scanned', len(shell))
for ts, name, i, _ in shell:
    cmd = i.get('command', '')
    named |= {re.split(r'[/\\]', m)[-1] for m in re.findall(r'[\w./:\\-]+\.(?:py|sh)\b', cmd)}
    for k, line in hits(cmd, True):
        count.update('1:' + x for x in k.split('+'))
        print(local(ts), k, '|', line)

own = [p for base in (R / 's11', S) for d in ('build', 'check', 'remote', 'tests', 'preaccess')
       for p in sorted((base / d).glob('*')) if p.suffix in ('.py', '.sh')]
pool = [p for base in (R / 'exec', R / 's10', SCRATCH) if base.is_dir() for p in base.rglob('*')
        if p.name in named and p.suffix in ('.py', '.sh') and p.is_file() and 'stage' not in p.parts]
bodies = {}
for p in own + pool + [T5 / 'cl131_post_seed2_tools' / 'phase_b' / 'ssh_log.py']:
    bodies.setdefault(hashlib.sha256(p.read_bytes()).hexdigest(), p)
print('## 2 distinct script bodies scanned', len(bodies))
for h, p in bodies.items():
    print('#', p.relative_to(T5).as_posix() if T5 in p.parents else p.as_posix(), h)
    if re.search(r'scan_commands|^s04_scan', p.name):
        print('  (a scanner: its own patterns are not printed again)')
        continue
    for k, line in hits(p.read_text(encoding='utf-8', errors='replace'), p.suffix == '.sh'):
        count.update('2:' + x for x in k.split('+'))
        print('  ', k, '|', line)
print('named in a command, body not scanned:', sorted(named - {p.name for p in bodies.values()}))

writes = [c for c in calls if c[1] in ('Write', 'Edit', 'NotebookEdit')]
print('## 3 file-writing tool calls', len(writes))
for ts, name, i, uid in writes:
    how = 'created' if 'created successfully' in results.get(uid, '') else 'changed_or_failed_or_pending'
    count.update(['3:' + how])
    print(local(ts), name, how, i.get('file_path'))

other = [c for c in calls if c[1] in ('TaskStop', 'KillShell', 'Agent', 'Workflow', 'Skill')]
print('## 4 stop, agent, workflow or skill tools', len(other))
for ts, name, i, _ in other:
    print(local(ts), name, json.dumps(i)[:160])
for ts, name, i, _ in shell:
    if i.get('run_in_background'):
        count.update(['4:background'])
        print(local(ts), 'background', i.get('description'))

print('## 5 remote calls')
for ts, name, i, _ in shell:
    cmd = i.get('command', '')
    for m in re.finditer(r'python \S*ssh_log\.py (\S+) --(script|cmd) (\S+)', cmd):
        count.update(['5:remote'])
        print(local(ts), m.group(1), m.group(2), m.group(3))
    if re.search(r'(?<![\w.-])(ssh|scp|sftp|rsync)\s+(-|\w+@|\d)', cmd):
        count.update(['5:outside_wrapper'])
        print(local(ts), 'outside the wrapper |', ' '.join(cmd.split())[:200])

print('## 6 code of the packages executed on 241')
seen = set()
for name, path in (('dev29', R / 'exec/stage/dev29.tar'), ('dev32', R / 's10/stage/dev32.tar'),
                   ('dev33', S / 'stage/dev33.tar')):
    with tarfile.open(str(path)) as t:
        for m in t.getmembers():
            if not m.isfile() or not m.name.endswith(('.py', '.sh')):
                continue
            data = t.extractfile(m).read()
            h = hashlib.sha256(data).hexdigest()
            if h in seen:
                continue
            seen.add(h)
            for k, line in hits(data.decode('utf-8', 'replace'), m.name.endswith('.sh')):
                count.update('6:' + x for x in k.split('+'))
                print('  ', name, m.name, k, '|', line)
print('package members scanned, distinct', len(seen))

print('## 7 tool calls refused, denied or failed', len(errors))
by_id = {c[3]: c for c in calls}
for ts, uid, body in errors:
    c = by_id.get(uid)
    count.update(['7:error'])
    print(local(ts), c[1] if c else '?', '|', (c[2].get('description') if c else ''), '|', ' '.join(body.split())[:200])
print('wrapper refusals in results:', sum('REFUSED:' in v and '[ssh_log]' not in v and 'print(' not in v for v in results.values()))

print('## 8 inline Python in shell commands')
for ts, name, i, _ in shell:
    if re.search(r'python[^\n|;]*( -c | - <<)', i.get('command', '')):
        count.update(['8:inline_python'])
        print(local(ts), i.get('description'))
print('## counts', json.dumps(dict(sorted(count.items()))))
