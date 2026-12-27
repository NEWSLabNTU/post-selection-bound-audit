import os, sys
from collections import Counter, defaultdict
from pathlib import Path
L=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/scratch_1224/review_delete/lost_for_good')
n,b=Counter(),Counter(); e=Counter(); eb=Counter()
rows=[x.split('\t') for x in (L/'only.tsv').read_text('utf-8').splitlines()]
for h,s,k,p in rows:
    q=p.split('\\'); t='/'.join(q[:2]) if q[0]=='w' else q[0]
    n[t]+=1; b[t]+=int(s); x=os.path.splitext(p)[1].lower() or '(none)'; e[x]+=1; eb[x]+=int(s)
print(len(rows), sum(b.values())/1e6,'MB')
print([(x,e[x],round(eb[x]/1e6,1)) for x,_ in eb.most_common(25)])
print([(x,n[x],round(b[x]/1e6,1)) for x,_ in b.most_common(60)])
C=Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/5d4331dc-768d-4222-841f-574e09df04b1/subagents')
f=[p for p in C.rglob('agent-*.jsonl')]; print('transcripts',len(f),sum(p.stat().st_size for p in f)/1e6,'MB')
print((L/'only.py').read_text('utf-8')[:1500])
