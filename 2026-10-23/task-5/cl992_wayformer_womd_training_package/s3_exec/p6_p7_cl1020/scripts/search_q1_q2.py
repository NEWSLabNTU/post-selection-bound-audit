"""Questions 1 and 2 of dispatch CL1038: which programs mention what they ask for.  Reads only .py and .sh under the folders named here; folders and
files with a protected name are neither listed nor opened."""
import os
import re
from pathlib import Path
T5 = Path(__file__).resolve().parents[4]
FOLDERS = ['cl992_wayformer_womd_training_package', 'cl807_wayformer_noise_production', 'cl436_womd_reader_implementation/k31_cl1027/wf']
KEEP_OUT = re.compile(r'truth|真值|seal|封存|confirmation|judgement|_s$|\d+s(_|$)', re.I)
Q1 = re.compile(r'native.?error|ego.?error|per.?record|v0.?dist|C-train|12b|minADE|\bade\b|center_gt|displacement', re.I)
Q2 = re.compile(r'order_traj|order_probs|order_top1|order.?control|shuffled?_order|permut', re.I)
files, out, hits = 0, 0, {'Q1': {}, 'Q2': {}}
for folder in FOLDERS:
    for base, dirs, names in os.walk(str(T5 / folder)):
        n = len(dirs)
        dirs[:] = sorted(d for d in dirs if not KEEP_OUT.search(d))
        out += n - len(dirs)
        for name in sorted(names):
            if not name.endswith(('.py', '.sh')):
                continue
            if KEEP_OUT.search(name.rsplit('.', 1)[0]):
                out += 1
                continue
            files += 1
            p = Path(base) / name
            text = p.read_text(encoding='utf-8', errors='replace')
            for q, rx in (('Q1', Q1), ('Q2', Q2)):
                found = sorted({m.group(0).lower() for m in rx.finditer(text) if len(text) < 400000})
                if found:
                    hits[q][p.relative_to(T5).as_posix()] = found
print('FOLDERS', FOLDERS)
print('FILES READ %d, names kept out %d' % (files, out))
for q, rows in hits.items():
    print(q, len(rows), 'files')
    for k, v in rows.items():
        print('  ', k, v)
