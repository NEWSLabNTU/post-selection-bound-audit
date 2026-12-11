"""Discipline v2 rule 12 for CL436 supplement 10 (modelled on cl308 wave2/supp03/scan_commands.py).
Read-only; prints raw matching lines and judges nothing.

Window: 2026-11-22 13:00:00 +08:00 (before the supplement 09 delivery) to the moment of this run.
  0 receipt of the supplement 10 brief; 1 shell commands; 2 bodies of the scripts those commands name, and of the saved
  supplement 10 scripts; 3 file-writing tools; 4 tools that can stop work or start agents; 5 remote calls and commands
  that name dev30. Matches in comments, quoted text and patterns are printed too.
"""
import collections
import datetime
import hashlib
import json
import pathlib
import re

LOG = pathlib.Path(r'C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\5fb93c94-6156-4b8b-95ec-a6e74bfd5adf.jsonl')
SCRATCH = pathlib.Path(r'C:\Users\12254\AppData\Local\Temp\claude\137d7563a809368e\5fb93c94-6156-4b8b-95ec-a6e74bfd5adf\scratchpad')
SINCE = '2026-11-22T05:00:00'
S = pathlib.Path(__file__).resolve().parent.parent
R = S.parent
T5 = R.parent
PAT = [('DELETE', r'(?<![\w-])(rm|rmdir|del|Remove-Item)\s|rmtree\(|os\.(remove|unlink|rmdir)\(|\.unlink\('),
       ('MOVE', r'(?<![\w-])(mv|Move-Item)\s|os\.(replace|rename)\('),
       ('OVERWRITE', r'\bsed\s+-i|(?<![\w-])(cp|tee|truncate|Copy-Item|Set-Content|Out-File)\s'
                     r'|\.write_(bytes|text)\(|open\([^)\n]*,\s*["\'][wa]'),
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
            yield '+'.join(kinds), line.strip()[:240]


calls, results, received, unreadable = [], {}, [], 0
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
        if isinstance(c, str):
            if c.startswith('Task:') and 'SUPPLEMENT_10' in c:
                received.append(ts)
            continue
        for x in c or []:
            if not isinstance(x, dict):
                continue
            if x.get('type') == 'tool_use':
                calls.append((ts, x['name'], x.get('input', {}), x['id']))
            elif x.get('type') == 'tool_result':
                results[x.get('tool_use_id')] = str(x.get('content'))
            elif x.get('type') == 'text' and r.get('type') == 'user':
                if x['text'].startswith('Task:') and 'SUPPLEMENT_10' in x['text']:
                    received.append(ts)
print('window', local(calls[0][0]), 'to', local(calls[-1][0]), '+0800 | tool calls', len(calls), '| unreadable lines', unreadable)
print('tools', dict(collections.Counter(c[1] for c in calls)))
print('## 0 supplement 10 received', [local(t) for t in received])

count, named = collections.Counter(), set()
shell = [c for c in calls if c[1] in ('Bash', 'PowerShell')]
print('## 1 shell commands scanned', len(shell))
for ts, name, i, _ in shell:
    cmd = i.get('command', '')
    named |= {re.split(r'[/\\]', m)[-1] for m in re.findall(r'[\w./:\\-]+\.(?:py|sh)\b', cmd)}
    for k, line in hits(cmd, True):
        count.update('1:' + x for x in k.split('+'))
        print(local(ts), k, '|', line)

own = [p for d in ('build', 'check') for p in (S / d).glob('*') if p.suffix in ('.py', '.sh')]
pool = [p for base in (R / 'exec', SCRATCH) if base.is_dir() for p in base.rglob('*')
        if p.name in named and p.suffix in ('.py', '.sh') and p.is_file()]
bodies = {}
for p in own + pool + [T5 / 'cl131_post_seed2_tools' / 'phase_b' / 'ssh_log.py']:
    bodies.setdefault(hashlib.sha256(p.read_bytes()).hexdigest(), p)
found = {p.name for p in bodies.values()}
print('## 2 distinct script bodies scanned', len(bodies))
for h, p in bodies.items():
    print('#', p.as_posix(), h)
    if p.name == pathlib.Path(__file__).name:
        print('  (this scanner: its own patterns are not printed again)')
        continue
    for k, line in hits(p.read_text(encoding='utf-8', errors='replace'), p.suffix == '.sh'):
        count.update('2:' + x for x in k.split('+'))
        print('  ', k, '|', line)
print('named in a command, body not scanned:', sorted(named - found))

writes = [c for c in calls if c[1] in ('Write', 'Edit', 'NotebookEdit')]
print('## 3 file-writing tool calls', len(writes))
for ts, name, i, uid in writes:
    how = 'created' if 'created successfully' in results.get(uid, '') else 'changed_or_failed_or_pending'
    count.update(['3:' + how])
    print(local(ts), name, how, i.get('file_path'))

other = [c for c in calls if c[1] in ('TaskStop', 'KillShell', 'Agent', 'Workflow')]
print('## 4 stop or agent tools', len(other))
for ts, name, i, _ in other:
    print(local(ts), name, json.dumps(i)[:160])

print('## 5 remote calls and commands naming dev30, after the brief')
start = min(received) if received else SINCE
for ts, name, i, _ in shell:
    cmd = i.get('command', '')
    if ts < start:
        continue
    for tag in ('ssh_log', 'dev30'):
        if tag in cmd:
            count.update(['5:' + tag])
            print(local(ts), tag, '|', ' '.join(cmd.split())[:240])
print('## counts', json.dumps(dict(sorted(count.items()))))
