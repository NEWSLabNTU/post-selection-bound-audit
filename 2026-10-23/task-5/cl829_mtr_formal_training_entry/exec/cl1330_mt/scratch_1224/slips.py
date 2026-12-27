import json,re
n=0
for l in open('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/5d4331dc-768d-4222-841f-574e09df04b1.jsonl',encoding='utf-8'):
    try: d=json.loads(l)
    except Exception: continue
    if d.get('timestamp','')<'2026-12-23T12:00' or d.get('type')!='assistant': continue
    for c in d['message'].get('content',[]):
        if isinstance(c,dict) and c.get('type')=='tool_use' and c['name'] in('Bash','PowerShell'):
            s=c['input'].get('command','')
            for m in re.finditer(r'(python(3|\.exe)?|\$P|\$P39|\$PY)"?\s+(-[A-Za-z]+(\s+utf8)?\s+)*(-c\b|-m json|- |-$|-\s*<<)',s):
                print(d['timestamp'][:19], 'ssh' if 'ssh' in s else '   ', repr(s[max(0,m.start()-30):m.end()+70]))
