"""Copies the journals of the review workflows of this session that D: does not have yet, reads both sides again, writes a manifest and a readable form."""
import json, shutil, time
from hashlib import sha256
from pathlib import Path
W=Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/5d4331dc-768d-4222-841f-574e09df04b1/subagents/workflows')
M=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt'); O=M/'first_read_final/records/reviews_1224'
H=lambda p: sha256(p.read_bytes()).hexdigest()
have=set()
for f in ('from_c_1224','from_c_1224_b'):
    have|={x.split('\t')[0] for x in (M/f/'MANIFEST.tsv').read_text('utf-8').splitlines()[1:]}
rows=[]
for j in sorted(W.glob('*/journal.jsonl'), key=lambda p: p.stat().st_mtime):
    h=H(j); new=h not in have
    print(j.parent.name, time.strftime('%m-%d %H:%M', time.localtime(j.stat().st_mtime)), j.stat().st_size, 'already on D:' if not new else 'copied')
    if new:
        O.mkdir(exist_ok=True); q=O/(j.parent.name+'.jsonl'); shutil.copyfile(j,q); assert H(q)==h
        rows.append('%s\t%d\t%s\t%s\tyes'%(h,j.stat().st_size,q.name,j))
if rows:
    (O/'MANIFEST.tsv').write_text('sha256\tbytes\tpath\tfrom\tequal\n'+'\n'.join(rows)+'\n','utf-8',newline='\n'); print(len(rows),'manifest',H(O/'MANIFEST.tsv'))
