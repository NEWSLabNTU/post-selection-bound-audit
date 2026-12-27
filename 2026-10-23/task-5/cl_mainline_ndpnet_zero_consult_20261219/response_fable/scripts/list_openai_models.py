"""GET https://api.openai.com/v1/models and print the ids containing 'astra' or '6.3' (no generation, nothing sent).
The key comes from the environment variable OPENAI_API_KEY and is never printed."""
import json, os, re, sys, urllib.error, urllib.request

key = os.environ.get('OPENAI_API_KEY')
if not key:
    sys.exit('STOP: OPENAI_API_KEY not in environment')
req = urllib.request.Request('https://api.openai.com/v1/models', headers={'Authorization': 'Bearer ' + key})
try:
    with urllib.request.urlopen(req, timeout=60) as r:
        ids = sorted(m['id'] for m in json.loads(r.read())['data'])
except urllib.error.HTTPError as e:
    sys.exit('HTTP %s %s' % (e.code, re.sub(r'sk-[A-Za-z0-9_*.\-]+', 'sk-REDACTED', e.read().decode('utf-8', 'replace'))))
print('models listed:', len(ids))
for i in ids:
    if 'astra' in i or '6.3' in i:
        print(i)
