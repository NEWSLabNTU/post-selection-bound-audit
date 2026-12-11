"""CL436, discipline v3 rule 13: forms that s09's patterns do not see, from the one named transcript only.

  E multi-file reads and searches without recursion (wildcards, glob) outside this task's own directory
  F the ssh wrapper: distinct calls, each of which lists the wrapper's own log directory to number itself
  G calls of this session after the ruling was read, by tool
A088 and A034 of s09 are printed in full, because their matched line alone does not show what followed.
"""
import collections
import json
import pathlib
import re

LOG = pathlib.Path(r'C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\5fb93c94-6156-4b8b-95ec-a6e74bfd5adf.jsonl')
RULING_READ = '2026-11-22T15:20:28'
READER = re.compile(r'(?<![\w-])([ef]?grep|cat|sed|head|tail|wc|sha256sum|awk|diff)\s|glob\.glob\(|\.glob\(')
WILD = re.compile(r'(?<![\w-])((?:\.\./|/|\./)?[\w./$-]*\*[\w./*-]*)')

calls, seen = [], set()
shell_all = []
with open(str(LOG), encoding='utf-8') as f:
    for raw in f:
        try:
            r = json.loads(raw)
        except ValueError:
            continue
        c = (r.get('message') or {}).get('content')
        for x in c if isinstance(c, list) else ():
            if not isinstance(x, dict) or x.get('type') != 'tool_use':
                continue
            rec = (r.get('timestamp') or '', x['name'], x.get('input', {}), x['id'])
            if x['name'] in ('Bash', 'PowerShell'):
                shell_all.append(rec)
            if x['id'] not in seen:
                seen.add(x['id'])
                calls.append(rec)
print('distinct tool calls', len(calls))

print('## full text')
for n, label in ((251, 'A034'), (1154, 'A088')):
    print('#', label, shell_all[n][2].get('command'))

print('## E')
count = 0
for ts, name, i, _ in calls:
    if name not in ('Bash', 'PowerShell'):
        continue
    here = ''
    for line in i.get('command', '').split('\n'):
        for seg in re.split(r';|&&|\|\|', line):
            m = re.search(r'\bcd\s+("[^"]+"|\S+)', seg)
            if m:
                here = m.group(1)
            if not READER.search(seg):
                continue
            outside = []
            for t in WILD.findall(re.sub(r'--include=\S+', '', seg)):
                if 'cl436_womd' in t or t.startswith('$') or t in ('*', '/*', '*/'):
                    continue
                if re.match(r'(cl\d|\.\./\.\./|/d/Codex|/home/thsxw/|/mnt/)', t) and not t.startswith('/home/thsxw/cl436'):
                    outside.append(t)
                elif '/' not in t and re.search(r'task-5/cl(?!436)\d', here) and re.search(r'\.\w+$', t):
                    outside.append(t)
            if outside:
                count += 1
                print('E%03d %s cd=%s %s | %s' % (count, ts[:19] + 'Z', here[-70:], sorted(set(outside))[:4], seg.strip()[:230]))
print('E entries', count)

wrap = [c for c in calls if c[1] in ('Bash', 'PowerShell') and re.search(r'ssh_log\.py"?\s+\d', c[2].get('command', ''))]
print('## F distinct wrapper calls', len(wrap))

print('## G after the ruling was read')
after = [c for c in calls if c[0] >= RULING_READ]
print(dict(collections.Counter(c[1] for c in after)))
for ts, name, i, _ in after:
    if name in ('Bash', 'PowerShell', 'Grep', 'Glob', 'Agent', 'Workflow'):
        print(ts[:19] + 'Z', name, i.get('description') or i.get('path'))
