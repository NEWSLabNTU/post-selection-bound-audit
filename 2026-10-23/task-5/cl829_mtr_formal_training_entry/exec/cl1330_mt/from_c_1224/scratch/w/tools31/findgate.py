import json
J = "C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/5d4331dc-768d-4222-841f-574e09df04b1.jsonl"
for n, l in enumerate(open(J, encoding='utf-8')):
    if 'gate_all.py' in l or 'commit_gate.py' in l:
        x = json.loads(l)
        c = (x.get('message') or {}).get('content')
        if isinstance(c, list):
            for b in c:
                if b.get('type') == 'tool_use' and 'gate' in json.dumps(b['input']):
                    s = b['input'].get('command') or ''
                    if 'gate_all' in s or 'commit_gate' in s:
                        print(n, x.get('timestamp'), s[:900]); print()
