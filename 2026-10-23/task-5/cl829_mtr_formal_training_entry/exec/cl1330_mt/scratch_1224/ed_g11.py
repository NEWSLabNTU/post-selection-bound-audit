from pathlib import Path
from hashlib import sha256
R=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
def edit(n,*ps):
    p=R/n; t=p.read_text('utf-8')
    for a,b in ps:
        assert t.count(a)==1,(n,t.count(a),a[:70]); t=t.replace(a,b)
    p.write_text(t,'utf-8',newline='\n'); print('ok',n)
edit('DRAFT_DELIVERY_20261224.md',('**中午用定稿的说明又走了一趟**','**中午用说明的第一版又走了一趟**'),('出了第二版；命令块逐字没有变 [C96]。','出了第二版：命令块逐字没有变 [C96]，在本机用第二版再走一遍，25 项都对 [C97]；241 上没有用第二版再走。'))
edit('make_delivery42.py',("C98=('line',","C97=('line', R / 'records/watch42/walk_pc_r2.txt', 'checks=25 failed=0'), C98=('line',"))
V=R/'records/reviews_1224'
rows=['%s\t%d\t%s'%(p.relative_to(V).as_posix(),p.stat().st_size,sha256(p.read_bytes()).hexdigest()) for k in ('final_check','recheck') for p in sorted((V/k).rglob('*')) if p.is_file()]
with open(V/'MANIFEST_3.tsv','x',encoding='utf-8',newline='\n') as f: f.write('\n'.join(rows)+'\n')
print(len(rows),'files in MANIFEST_3.tsv')
