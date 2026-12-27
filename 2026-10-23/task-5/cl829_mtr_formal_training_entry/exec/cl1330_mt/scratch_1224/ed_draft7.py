from pathlib import Path
R=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
p=R/'DRAFT_DELIVERY_20261224.md'; t=p.read_text('utf-8')
def put(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]); t=t.replace(a,b)
put('回执里两种门槛的差分开报。','回执里两种门槛的差分开报 [C17]。')
put('程序自己也会逐窗核，不对就拒。','程序自己也会逐窗核，不对就拒 [C18]。')
put('因为它们里面就有标签。','因为它们里面就有标签 [C19]。')
put('**够。** 窗次序','**够** [C23]。窗次序')
put('S5 几乎没有拿到盘；它在 01:04 就掉到 5%，','S5 几乎没有拿到盘 [C24]；它在 01:04 就掉到 5%，')
put('那时别的用户在往 `/home` 打包、编译。','01:19 看到别的用户在往 `/home` 打包、编译 [C25]。')
put('它是解码标注用的消息定义，不含标签。','它是解码标注用的消息定义，不含标签 [C26]。')
put('- 旧测试的预期跟着程序改过的有这些：','- 旧测试的预期跟着程序改过的有这些 [C27][C28][C29]：')
put('还有今早查看脚本测试里的一处；','还有今早查看脚本测试里的一处 [N01]；')
put('- 我自己的失误：','- 我自己的失误 [N01]：')
p.write_text(t,'utf-8',newline='\n')
q=R/'make_delivery42.py'; m=q.read_text('utf-8')
def putm(a,b):
    global m
    assert m.count(a)==1,(m.count(a),a[:60]); m=m.replace(a,b)
putm("        C31=('sha', R / 'ACCEPTANCE_PLAN_r2.md')","""        C17=('line', R / 'code/measure41.py', "self.mm['threshold_' + arm]"), C18=('line', T5 / 'cl1316_wf_main/operator_main.py', "record(self.root,'qualification.json',p)"),
        C19=('line', R / 'code/seed41.py', "('stage', 'end') if self.truth.scanned is not None else ('end',)"), C23=('line', R / 'code/store41.py', "ARMS = ('F', 'C', 'F_product'"),
        C24=('line', SITE / 's5_0120.txt', 'S5 since the last line: ran or ready 5, ran 1'), C25=('line', SITE / 'disk_0121.txt', 'evan gzip x1; root jbd2/sdb1-8 x1; evan cc1plus x12'), C26=('line', R / 'code/labels41.py', "name, p = 'causal_labels_pb2'"),
        C27=('sha', R / 'records/edits/e15_tests.py'), C28=('sha', R / 'records/edits/e16_state25.py'), C29=('sha', R / 'records/edits/e20_tests.py'),
        C31=('sha', R / 'ACCEPTANCE_PLAN_r2.md')""")
putm("r[1].read_text('utf-8', 'replace').splitlines()","r[1].read_bytes().decode('utf-8', 'replace').split('\\n')")
q.write_text(m,'utf-8',newline='\n'); print('ok')
