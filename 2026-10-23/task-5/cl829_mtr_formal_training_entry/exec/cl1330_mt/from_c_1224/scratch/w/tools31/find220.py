import json, re
J = "C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/5d4331dc-768d-4222-841f-574e09df04b1.jsonl"
for n, l in enumerate(open(J, encoding='utf-8')):
    if '220 MB' in l or '220MB' in l:
        for m in re.finditer(r'.{160}220 ?MB.{120}', l):
            print(n, json.loads(l).get('timestamp'), m[0].replace('\\n', ' ')[:300]); print()
            break
