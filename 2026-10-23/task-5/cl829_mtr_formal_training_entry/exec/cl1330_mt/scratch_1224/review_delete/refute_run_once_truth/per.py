import ast, json, time
from lib import H
B = 'C:\\Users\\12254\\AppData\\Local\\Temp\\claude\\s\\424216203035\\scratchpad\\'
real = {e[0][len(B):]: list(e[1:]) for e in (ast.literal_eval(x.strip().rstrip(',')) for x in (H.parent / 'real_list.txt').read_text('utf-8').splitlines() if x.strip())}
for n in ('per1.json', 'per2.json'):
    d = json.loads((H.parent / 'run_once_truth' / n).read_text('utf-8')); r = {k: v for k, v in d['per'].items() if k not in real}
    print(n, time.strftime('%H:%M:%S', time.localtime(d['now'])), 'listed as counted', sum(d['per'].get(k, [])[:4] == v for k, v in real.items()), 'beside: items', len(r), 'files', sum(v[0] for v in r.values()), 'newest', time.strftime('%m-%d %H:%M:%S', time.localtime(max(max(v[4], v[5]) for v in r.values()))))
