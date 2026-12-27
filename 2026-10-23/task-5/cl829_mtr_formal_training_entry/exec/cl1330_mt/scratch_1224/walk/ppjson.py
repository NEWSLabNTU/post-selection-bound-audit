"""Pretty print a JSON file (no truth, only named files). usage: ppjson.py file [maxstr] [maxlist] [maxkeys] [key.path]"""
import json, sys
sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace')
f = sys.argv[1]
ms = int(sys.argv[2]) if len(sys.argv) > 2 else 300
ml = int(sys.argv[3]) if len(sys.argv) > 3 else 6
mk = int(sys.argv[4]) if len(sys.argv) > 4 else 60
d = json.load(open(f, encoding='utf-8'))
if len(sys.argv) > 5:
    for k in sys.argv[5].split('/'):
        d = d[int(k)] if isinstance(d, list) else d[k]
def cut(x):
    if isinstance(x, dict):
        o = {k: cut(v) for k, v in list(x.items())[:mk]}
        if len(x) > mk: o['...'] = '%d keys in all' % len(x)
        return o
    if isinstance(x, list):
        return [cut(v) for v in x[:ml]] + (['... %d in all' % len(x)] if len(x) > ml else [])
    if isinstance(x, str) and len(x) > ms: return x[:ms] + '...(%d)' % len(x)
    return x
print(json.dumps(cut(d), ensure_ascii=False, indent=1))
