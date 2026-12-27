import json, sys
x = json.load(open(sys.argv[1], encoding='utf-8'))
print({k: (type(v).__name__, len(v) if hasattr(v, '__len__') else v) for k, v in x.items()})
