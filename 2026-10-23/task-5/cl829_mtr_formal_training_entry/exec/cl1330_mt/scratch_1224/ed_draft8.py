from pathlib import Path
R=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
p=R/'DRAFT_DELIVERY_20261224.md'; t=p.read_text('utf-8')
a='还有今早查看脚本测试里的一处 [N01]；'; assert t.count(a)==1
t=t.replace(a,'还有今早查看脚本测试里的一处 [C30]；'); p.write_text(t,'utf-8',newline='\n')
q=R/'make_delivery42.py'; m=q.read_text('utf-8')
a="C29=('sha', R / 'records/edits/e20_tests.py'),"; assert m.count(a)==1
m=m.replace(a,a+" C30=('sha', R / 'records/edits/e40_test_watch.py'),"); q.write_text(m,'utf-8',newline='\n')
