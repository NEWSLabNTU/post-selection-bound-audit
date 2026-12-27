from pathlib import Path
R=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
def edit(n,*ps):
    p=R/n; t=p.read_text('utf-8')
    for a,b in ps:
        assert t.count(a)==1,(n,t.count(a),a[:70]); t=t.replace(a,b)
    p.write_text(t,'utf-8',newline='\n'); print('ok',n)
edit('DRAFT_DELIVERY_20261224.md',('正式的放行检查在本机能走通；','正式的放行检查在本机能走通 [C91]；'),('还有一万三千多倍 [C88]','还有一万三千多倍 [C88]') if False else ('离它还有一万三千多倍 [C88]','离它还有一万三千多倍 [C88]'))
edit('make_delivery42.py',("C90=('line',","C91=('line', R / 'records/final_numbers/draft_check42.txt', 'filled with dummies -> ACCEPTED'), C90=('line',"))
