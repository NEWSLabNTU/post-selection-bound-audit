from pathlib import Path
R=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
def edit(n,*ps):
    p=R/n; t=p.read_text('utf-8')
    for a,b in ps:
        assert t.count(a)==1,(n,t.count(a),a[:70]); t=t.replace(a,b)
    p.write_text(t,'utf-8',newline='\n'); print('ok',n)
edit('DRAFT_DELIVERY_20261224.md',('盘上没有别人时每秒约 94 MB，见第三节；','读盘按每秒 94 MB 算，这是 S5 也在读时量到的，见第三节；'))
edit('make_delivery42.py',("C80=('sha', R / 'records/watch42/walk_pc_run1.txt')","C80=('line', R / 'records/watch42/walk_pc_run1.txt', 'failed=0')"))
