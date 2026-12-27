import json
s = json.load(open('fetched/SELECTED.json', encoding='utf-8'))
print({k: (v if not isinstance(v, list) else len(v)) for k, v in s.items()})
print([k for k in s if '904' in json.dumps(s[k])])
