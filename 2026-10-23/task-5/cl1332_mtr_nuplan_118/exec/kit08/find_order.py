"""Print the user's own messages that speak of seed 08 (from this session's transcript), in full."""
import json, sys
seen = set()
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
        if '08 优先' in t and len(t) < 6000 and t not in seen and 'This session is being continued' not in t:
            seen.add(t)
            print('=====', d.get('timestamp'), '\n', t[:3500])
