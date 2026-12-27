from pathlib import Path
S=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/scratch_1224/size3')
def ch(n,*pairs):
    p=S/n; t=p.read_text('utf-8')
    for a,b in pairs:
        assert t.count(a)==1,(n,t.count(a),a[:80]); t=t.replace(a,b)
    p.write_text(t,'utf-8',newline='\n')
ch('run.py',("SCRIPT = HERE.parent / 'delete_copy.py'","SCRIPT = HERE / 'delete_copy.py'"),
 ("m.BASE, m.KEPT, m.KEPT_SHA, m.RECEIPT = str(W / 'scratch'), str(W / 'kept'), led['kept_sha'], str(W / 'RECEIPT.jsonl')","m.BASE, m.KEPT, m.RECEIPT = str(W / 'scratch'), [(str(W / 'kept'), led['kept_sha'])], str(W / 'RECEIPT.jsonl')"))
ch('build.py',("(HERE.parent / 'real_list.txt')","(HERE / 'real_list.txt')"))
