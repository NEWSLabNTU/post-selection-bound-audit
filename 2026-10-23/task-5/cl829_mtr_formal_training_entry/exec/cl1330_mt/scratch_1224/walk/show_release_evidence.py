import json, sys
d = json.load(open(sys.argv[1], encoding='utf-8'))
sys.stdout.reconfigure(encoding='utf-8')
for k, v in d.items():
    if k == 'code':
        print('code: %d files' % len(v)); continue
    s = json.dumps(v, ensure_ascii=False, indent=1)
    print(k + ': ' + s)
