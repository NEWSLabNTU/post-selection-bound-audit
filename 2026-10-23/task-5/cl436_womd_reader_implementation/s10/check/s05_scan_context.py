"""CL436 supplement 10, stop record S05: context for the hits of scan S04. Read-only; adds to S04 and does not replace it.

A every shell command of the scan window: time and first 170 characters (what was run versus only read).
B the overwrite hits in full.
C commands containing an ssh, scp, sftp or rsync word.
D the delivery events of the window.
"""
import datetime
import json
import pathlib
import re

LOG = pathlib.Path(r'C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\5fb93c94-6156-4b8b-95ec-a6e74bfd5adf.jsonl')
SINCE = '2026-11-22T05:00:00'


def local(ts):
    t = datetime.datetime.strptime(ts[:19], '%Y-%m-%dT%H:%M:%S') + datetime.timedelta(hours=8)
    return t.strftime('%m-%d %H:%M:%S')


calls = []
with open(LOG, encoding='utf-8') as f:
    for raw in f:
        r = json.loads(raw)
        c = (r.get('message') or {}).get('content')
        if (r.get('timestamp') or '') >= SINCE and isinstance(c, list):
            calls += [(r['timestamp'], x['name'], x.get('input', {})) for x in c
                      if isinstance(x, dict) and x.get('type') == 'tool_use']
shell = [(ts, i.get('command', '')) for ts, name, i in calls if name in ('Bash', 'PowerShell')]
print('## A shell commands', len(shell))
for ts, cmd in shell:
    print(local(ts), '|', ' '.join(cmd.split())[:170])
print('## B overwrite hits in full')
for ts, cmd in shell:
    if re.search(r"\bsed\s+-i|open\([^)\n]*,\s*[\"'][wa]", cmd) and ts < '2026-11-22T05:30:00':
        print('#####', local(ts))
        print(cmd)
print('## C remote-tool words')
for ts, cmd in shell:
    for m in re.finditer(r'(?<![\w.-])(ssh|scp|sftp|rsync|ssh_log\.py)(?![\w-])', cmd):
        print(local(ts), m.group(0), '|', ' '.join(cmd[max(0, m.start() - 70):m.end() + 70].split()))
print('## D delivery events')
for ts, name, i in calls:
    if name == 'SendUserFile' or name.endswith('wrap_up'):
        print(local(ts), name, json.dumps(i, ensure_ascii=False)[:300])
