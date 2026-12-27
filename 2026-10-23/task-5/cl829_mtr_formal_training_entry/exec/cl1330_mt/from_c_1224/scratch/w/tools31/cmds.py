"""Commands of this session's own record that name dev35. Usage: cmds.py <transcript> <word>"""
import json, sys
n = 0
for line in open(sys.argv[1], encoding='utf-8'):
    if sys.argv[2] not in line:
        continue
    try:
        x = json.loads(line)
    except ValueError:
        continue
    c = (x.get('message') or {}).get('content')
    for b in c if isinstance(c, list) else ():
        if b.get('type') == 'tool_use':
            s = json.dumps(b['input'], ensure_ascii=False)
            i = s.find(sys.argv[2])
            if i >= 0:
                n += 1
                print('...', s[max(0, i - 200):i + 200].replace('\\n', '\n    '))
                if n > 5:
                    sys.exit()
