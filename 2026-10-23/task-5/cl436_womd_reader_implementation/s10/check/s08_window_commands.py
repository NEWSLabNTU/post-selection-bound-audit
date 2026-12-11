"""CL436 supplement 10, stop record S08: the scan-window commands that precede the last delivery, in full.

S05 section A cuts each command at 170 characters, which cannot show that a script named later in a command was only
read. Read-only; adds to S04 and S05 and replaces neither.
"""
import json
import pathlib

LOG = pathlib.Path(r'C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\5fb93c94-6156-4b8b-95ec-a6e74bfd5adf.jsonl')
with open(LOG, encoding='utf-8') as f:
    for raw in f:
        r = json.loads(raw)
        c = (r.get('message') or {}).get('content')
        if not ('2026-11-22T05:00:00' <= (r.get('timestamp') or '') < '2026-11-22T05:06:00') or not isinstance(c, list):
            continue
        for x in c:
            if isinstance(x, dict) and x.get('type') == 'tool_use' and x['name'] in ('Bash', 'PowerShell'):
                print('##### (UTC)', r['timestamp'])
                print(x['input'].get('command', ''))
