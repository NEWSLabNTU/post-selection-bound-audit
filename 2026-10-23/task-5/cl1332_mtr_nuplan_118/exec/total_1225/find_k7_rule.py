import json, sys
for line in open(sys.argv[1], encoding='utf-8'):
    try:
        d = json.loads(line)
    except ValueError:
        continue
    if d.get('type') != 'user':
        continue
    c = d.get('message', {}).get('content')
    texts = [c] if isinstance(c, str) else [x.get('text', '') for x in c or [] if isinstance(x, dict) and x.get('type') == 'text']
    for t in texts:
        if 'draft4' in t and 'K7' in t and '手上的诊断和生产照常进行' in t and len(t) < 6000:
            print(d.get('timestamp'), t[:3000]); print('-----')
