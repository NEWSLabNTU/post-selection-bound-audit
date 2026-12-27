"""Every 'evidence'/'reproduction'/'checked' sentence of the review results (session/workflows/*.json on D:) that names a file of kind json, jsonl, out, err, npz or an unsealed record: the name, and whether files of that name in the review folder it speaks of are on D:."""
import json, os, re
from collections import defaultdict
from pathlib import Path
import common_lost as K
F = Path(K.R) / 'from_c_1224/session/workflows'
pat = re.compile(r'[\w./{}$~-]*[\w}]+\.(?:jsonl?|out|err|npz|npy|pkl|unsealed)\b')
for p in sorted(F.glob('*.json')):
    d = json.loads(p.read_text('utf-8'))
    t = json.dumps(d.get('result', d), ensure_ascii=False)
    m = re.search(r'scratchpad[/\\]+w[/\\]+(\w+)', t)
    names = sorted(set(pat.findall(t.replace('\\\\', '/'))))
    print('##', p.name, (d.get('workflowName') or d.get('name') or '')[:50], 'result', len(t), 'first folder', m and m.group(1), 'names', len(names)); print('    ', names[:60])
