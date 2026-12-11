import sys, json
seen = set()
for l in open(sys.argv[1], encoding='utf-8', errors='replace'):
    l = l.strip()
    if not (l.startswith('{') and '"batch"' in l and '"status"' in l and '"attempt"' in l and 'receipt_sha256' in l or 'FAILED' in l and '"attempt"' in l):
        continue
    try:
        d = json.loads(l)
    except ValueError:
        continue
    k = (d['batch'], d['attempt'], d['status'])
    if k in seen:
        continue
    seen.add(k)
    print(d['batch'], d['attempt'], d['status'], d.get('t'), d.get('seconds'), d.get('h5_bytes'), d.get('failure', ''))
