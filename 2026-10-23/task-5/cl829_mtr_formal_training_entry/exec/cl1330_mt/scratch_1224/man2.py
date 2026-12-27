import hashlib
from pathlib import Path
E=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/records/reviews_1224')
o=[]
for d in ('texts_first','texts_second','repeat_with_the_final_label_source'):
    for p in sorted((E/d).rglob('*')):
        if p.is_file(): o.append('%s\t%d\t%s'%(p.relative_to(E).as_posix(),p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest()))
(E/'MANIFEST_2.tsv').write_text('\n'.join(o)+'\n','utf-8',newline='\n'); print(len(o))
