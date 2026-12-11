"""Discipline v3 rule 12 for the rule 13 stop report of CL436 supplement 12. Read-only; prints raw matches.

Why a new file: s05 walks the scratch directory and earlier script trees, which rule 13 no longer allows. This one opens
named files only: this session's transcript, the scripts of this window (named in its tool calls, resolved against
s12/check and s12/remote without listing), and the files delivered or superseded at the last delivery.
Window: from 2026-11-22 23:00:30 +08:00 (before the last delivery) to this run. Patterns: those of s05.
"""
import collections
import hashlib
import json
import pathlib
import re

LOG = pathlib.Path(r'C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\5fb93c94-6156-4b8b-95ec-a6e74bfd5adf.jsonl')
SINCE = '2026-11-22T15:00:30'
S = pathlib.Path(__file__).resolve().parent.parent
R = S.parent
PAT = [('DELETE', r'(?<![\w-])(rm|rmdir|del|Remove-Item)\s|rmtree\(|os\.(remove|unlink|rmdir)\(|\.unlink\('),
       ('MOVE', r'(?<![\w-])(mv|Move-Item)\s|os\.(replace|rename)\('),
       ('OVERWRITE', r'\bsed\s+-i|(?<![\w-])(cp|tee|truncate|Copy-Item|Set-Content|Out-File)\s'
                     r'|\.write_(bytes|text)\(|open\([^\n]*,\s*["\'][wa]b?["\']|copytree\(|copyfile\('),
       ('KILL', r'(?<![\w-])(kill|pkill|killall|taskkill|Stop-Process)\s|os\.kill\(|\.terminate\(\)')]
REDIR = re.compile(r'(?<![-=<>&\d])>>?\s*(?!/dev/null|&)(["$/.][^\s;|)]*|[A-Za-z_][\w./-]*)')
FIXED = {'STOP_REPORT_CL436_SUPPLEMENT_12_ITEM_J.md': 'be48f03454c332b844aec56b7cc513af62034a4d84514e1ce9b1ae2e3a8a57c5',
         'STOP_REPORT_CL436_SUPPLEMENT_12_ITEM_J_r2.md': '25080095c106c9e16384a96c920f7bad75901e9613c82a00545566fe015935e6',
         's12/stage/dev33.tar': '07f382a5455e6d9dfb0d0a4fa60fc4378c7d222369ccb7917a6163ecd0e78d7e',
         's12/stage/dev33_vs_dev32.diff': 'ecdb9d73c35e434b5ebfaa9bb09a952ec114ac8978a78166b8091d485a8e5411',
         's12/check/s01_item_J.py': '4ca67de9e3561b4c96653dd2e8051f9c2698f48b3437139c2cbc6a5becd798f1'}


def hits(text, shell):
    for line in text.split('\n'):
        kinds = [k for k, rx in PAT if re.search(rx, line)]
        if shell and REDIR.search(line):
            kinds.append('REDIRECT')
        if kinds:
            yield '+'.join(kinds), line.strip()[:220]


calls, results, seen = [], {}, set()
with open(str(LOG), encoding='utf-8') as f:
    for raw in f:
        try:
            r = json.loads(raw)
        except ValueError:
            continue
        if (r.get('timestamp') or '') < SINCE:
            continue
        c = (r.get('message') or {}).get('content')
        for x in c if isinstance(c, list) else ():
            if not isinstance(x, dict):
                continue
            if x.get('type') == 'tool_use' and x['id'] not in seen:
                seen.add(x['id'])
                calls.append((r['timestamp'], x['name'], x.get('input', {}), x['id']))
            elif x.get('type') == 'tool_result':
                results[x.get('tool_use_id')] = (str(x.get('content')), bool(x.get('is_error')))
print('window (UTC)', calls[0][0], 'to', calls[-1][0], '| distinct tool calls', len(calls))
print('tools', dict(collections.Counter(c[1] for c in calls)))
count, named = collections.Counter(), set()
shell = [c for c in calls if c[1] in ('Bash', 'PowerShell')]
print('## 1 shell commands', len(shell))
for ts, name, i, uid in shell:
    cmd = i.get('command', '')
    named |= {re.split(r'[/\\]', m)[-1] for m in re.findall(r'[\w./:\\-]+\.(?:py|sh)\b', cmd)}
    for k, line in hits(cmd, True):
        count.update('1:' + x for x in k.split('+'))
        print(ts[11:19], k, '|', line)
print('## 2 script bodies')
missing = []
for base in sorted(named):
    found = [p for p in (S / 'check' / base, S / 'remote' / base) if p.is_file()]
    if not found:
        missing.append(base)
    for p in found:
        print('#', p.relative_to(R).as_posix(), hashlib.sha256(p.read_bytes()).hexdigest())
        if 'scan_commands' in base:
            print('  (a scanner: its own patterns are not printed again)')
            continue
        for k, line in hits(p.read_text(encoding='utf-8', errors='replace'), p.suffix == '.sh'):
            count.update('2:' + x for x in k.split('+'))
            print('  ', k, '|', line)
print('named in a command, not a script of this window:', missing)
print('## 3 file-writing tools')
for ts, name, i, uid in calls:
    if name in ('Write', 'Edit', 'NotebookEdit'):
        how = 'created' if 'created successfully' in results.get(uid, ('',))[0] else 'changed_or_failed_or_pending'
        count['3:' + how] += 1
        print(ts[11:19], name, how, i.get('file_path'))
other = [c for c in calls if c[1] in ('TaskStop', 'KillShell', 'Agent', 'Workflow', 'Skill')]
print('## 4 stop, agent, workflow, skill tools', len(other))
print('## 5 remote calls')
for ts, name, i, uid in shell:
    for m in re.finditer(r'ssh_log\.py (\S+) --(script|cmd) (\S+)', i.get('command', '')):
        count['5:remote'] += 1
        print(ts[11:19], m.group(1), m.group(3))
errors = [c for c in calls if results.get(c[3], ('', False))[1]]
print('## 6 tool calls refused, denied or failed', len(errors))
for c in errors:
    print(c[0][11:19], c[1], c[2].get('description'))
print('## 7 files delivered or fixed, recomputed')
for rel, want in FIXED.items():
    print('same' if hashlib.sha256((R / rel).read_bytes()).hexdigest() == want else 'DIFF', want, rel)
print('## counts', json.dumps(dict(sorted(count.items()))))
