from pathlib import Path
R=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
def edit(n,*ps):
    p=R/n; t=p.read_text('utf-8')
    for a,b in ps:
        assert t.count(a)==1,(t.count(a),a[:70]); t=t.replace(a,b)
    p.write_text(t,'utf-8',newline='\n')
edit('WATCH_MTR_WOMD_FIRST_READ_20261224.md',
 ('全部走完，看守结束。','全部走完，看守结束 [C14]。'),('查明以后可以再给 `P joint`。','查明以后可以再给 `P joint` [C14]。'),
 ('（这一条是我加的，派发和补充一里没有）|','（这一条是我加的，派发和补充一里没有）[C07]|'),('|报负责人，附原句，不再给|','|报负责人，附原句，不再给 [C11]|'),
 ('标签没有读全就写没有）、','标签没有读全就写没有 [C05]）、'))
edit('DRAFT_DELIVERY_20261224.md',('结束这一颗的进程，还缺的就没有了。','结束这一颗的进程，还缺的就没有了 [C19]。'),
 ('只有合并的 `MTR_F_EXIT.json` 差在写进去的时间；\n','只有合并的 `MTR_F_EXIT.json` 差在写进去的时间 [C49]；\n'),('全值写在 [C08]。','全值写在 [C08]，字段的算法见 [C39]。'))
edit('make_delivery42.py',("C31=('sha', R / 'ACCEPTANCE_PLAN_r2.md')","C39=('line', T5 / 'cl1315_wf_first/adapter.py', \"validity=sha(b''.join(v.tobytes() for v in masks))\"), C49=f32('dress42_same', 'files=38'),\n        C31=('sha', R / 'ACCEPTANCE_PLAN_r2.md')"))
