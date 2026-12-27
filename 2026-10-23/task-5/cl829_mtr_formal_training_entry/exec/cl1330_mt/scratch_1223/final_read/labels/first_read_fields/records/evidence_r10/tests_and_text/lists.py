import json, sys
def walk(x, p=''):
    if isinstance(x, dict):
        for k, v in x.items(): walk(v, p + '/' + k)
    elif isinstance(x, list):
        if len(x) > 5: print(p, len(x), x[:4])
        for v in x: walk(v, p + '[]')
for f in sys.argv[1:]:
    print(f[-60:]); walk(json.load(open(f, encoding='utf8')))
