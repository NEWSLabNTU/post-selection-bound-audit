"""Scan manually transcribed command heads in this executor's visible Codex calls.
Also tabulate the units underlying the v3 costs. Not an automatic session export."""
from pathlib import Path
import re
rows=Path(__file__).with_name('tool_scope.tsv').read_text(encoding='utf8').splitlines()
print(rows[0])
for r in rows[1:]:
    num,heads,purpose,target=r.split('\t')
    hits=[h for h in heads.split() if re.fullmatch('rm|rmdir|del|remove-item|mv|move-item|ssh|scp|rsync|kill|stop-process|git|sudo|sh|bash',h,re.I)]
    print(r,'head_hits',hits)
print('W=cl1332_mtr_nuplan_118/exec, J=W/heldout_chain/join_r2/code')
print('Post-cut tooling only: scan.py, records/scope.txt, final report, v6 gate and digest, no station.')
print('Planning counts, not actual or approved retention. FP64 = 8 bytes, integer references here int64.')
a=4975485*6
w=4817*6
for name,n in [('six columns',a*6),('up to four radii',a*4),('N6 dense column',a),('N6 summary pair',w*2),
               ('one per window',w),('one per action',a),('two menus of twenty index references',w*40),
               ('four metrics per arm per packing',w*4),('offsets',w+6)]:
    print(name,n,'x 8 bytes =',n*8)
