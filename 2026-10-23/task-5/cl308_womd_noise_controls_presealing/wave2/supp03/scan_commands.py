"""Discipline v2 rule 12: scan of this session's tool calls.  Read-only; prints raw matching lines, judges nothing.

Window: from 2026-11-22 15:56:00 +08:00 (inside the previous scan's coverage, before the Supplement 01 delivery) to
the moment of this run.
  1 shell commands; 2 the bodies of scripts those commands name plus the wrappers they call; 3 Write / Edit targets;
  4 other tools that can stop work; 5 appends to the sealed wave-1 call log; 6 delivered digests recomputed.
Matches inside comments, quoted text and regular expressions are printed too.
"""
import collections
import hashlib
import json
import pathlib
import re

P = pathlib.Path(r'C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\b7db7e46-e205-48cc-800c-56f818617dcc.jsonl')
SINCE = '2026-11-22T07:56:00'
W = pathlib.Path(__file__).resolve().parent.parent
T5 = W.parent.parent
PAT = [('DELETE', r'(?<![\w-])(rm|rmdir|del|Remove-Item)\s|rmtree\(|os\.(remove|unlink|rmdir)\(|\.unlink\('),
       ('MOVE', r'(?<![\w-])(mv|Move-Item)\s|os\.(replace|rename)\('),
       ('OVERWRITE', r'\bsed\s+-i|(?<![\w-])(cp|tee|truncate|Copy-Item|Set-Content|Out-File)\s'
                     r'|\.write_(bytes|text)\(|open\([^)\n]*,\s*["\'][wa]'),
       ('KILL', r'(?<![\w-])(kill|pkill|killall|taskkill|Stop-Process)\s|os\.kill\(|\.terminate\(\)')]
REDIR = re.compile(r'(?<![-=<>&\d])>>?\s*(?!/dev/null|&)(["$/.][^\s;|)]*|[A-Za-z_][\w./-]*)')


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def hits(text, shell):
    for line in text.split('\n'):
        kinds = [k for k, rx in PAT if re.search(rx, line)]
        if shell and REDIR.search(line):
            kinds.append('REDIRECT')
        if kinds:
            yield '+'.join(kinds), line.strip()[:200]


calls, results = [], {}
for raw in open(P, encoding='utf-8'):
    try:
        r = json.loads(raw)
    except ValueError:
        continue
    ts = r.get('timestamp') or ''
    c = (r.get('message') or {}).get('content')
    if ts < SINCE or not isinstance(c, list):
        continue
    for x in c:
        if not isinstance(x, dict):
            continue
        if x.get('type') == 'tool_use':
            calls.append((ts, x['name'], x.get('input', {}), x['id']))
        elif x.get('type') == 'tool_result':
            results[x.get('tool_use_id')] = str(x.get('content'))
print('window', calls[0][0], 'to', calls[-1][0], 'tool calls', len(calls), dict(collections.Counter(c[1] for c in calls)))

count = collections.Counter()
named = set()
shell_calls = [c for c in calls if c[1] in ('Bash', 'PowerShell')]
print('## 1 shell commands scanned', len(shell_calls))
for ts, name, i, _ in shell_calls:
    cmd = i.get('command', '')
    named |= {pathlib.PurePosixPath(m).name for m in re.findall(r'[\w./:-]+\.(?:py|sh)\b', cmd)}
    for k, line in hits(cmd, True):
        count.update('1:' + x for x in k.split('+'))
        print(ts, k, '|', line)

pool = [p for d in ('ssh', 'launcher', 'supp03') for p in (W / d).rglob('*') if p.is_file() and p.suffix in ('.py', '.sh')]
extra = ('run_ssh.py', 's78_w2_watch.template.sh', 's79_member_stat.remote.sh')
files = sorted(set(p for p in pool if p.name in named or p.name in extra))
files.append(T5 / 'cl131_post_seed2_tools' / 'phase_b' / 'ssh_log.py')
print('## 2 script files scanned', len(files))
for p in files:
    print('#', p.relative_to(T5).as_posix(), sha(p))
    if p.name == pathlib.Path(__file__).name:
        print('  (this scanner: its own patterns are not printed again)')
        continue
    for k, line in hits(p.read_text(encoding='utf-8', errors='replace'), p.suffix == '.sh'):
        count.update('2:' + x for x in k.split('+'))
        print('  ', k, '|', line)

writes = [c for c in calls if c[1] in ('Write', 'Edit', 'NotebookEdit')]
print('## 3 Write / Edit calls', len(writes))
for ts, name, i, uid in writes:
    res = results.get(uid, '')
    how = 'created' if 'created successfully' in res else 'changed_or_failed_or_pending'
    count.update(['3:' + how])
    print(ts, name, how, i.get('file_path'))

print('## 4 tools that can stop work', sum(1 for c in calls if c[1] in ('TaskStop', 'KillShell')))

print('## 5 sealed wave-1 call log, lines ending inside the window')
for line in (W.parent / 'wave1' / 'records' / 'ssh_calls.jsonl').read_text(encoding='utf-8').splitlines():
    if json.loads(line)['local_utc_after'] >= SINCE:
        count.update(['5:append'])
        print('  ', line)

print('## 6 digests recorded at delivery or before a run, recomputed')
lists = [(W / 'records' / 'SHA256SUMS_CL308_W2_SUPPLEMENT_01.txt', W)]
lists += [(p, W) for p in sorted((W / 'records').glob('*PRE_RUN.sha256'))]
for sums, base in lists:
    n, bad = 0, []
    for line in sums.read_text(encoding='utf-8').splitlines():
        m = re.fullmatch(r'([0-9a-f]{64}) [ *](.+)', line)
        if m:
            n += 1
            f = base / m.group(2)
            if not f.is_file() or sha(f) != m.group(1):
                bad.append(m.group(2))
    count['6:compared'] += n
    count['6:different'] += len(bad)
    print('  ', sums.name, 'compared', n, 'different', bad)
print('## counts', json.dumps(dict(sorted(count.items()))))
