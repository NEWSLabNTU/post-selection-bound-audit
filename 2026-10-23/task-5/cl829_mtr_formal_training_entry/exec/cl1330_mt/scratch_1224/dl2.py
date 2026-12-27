from pathlib import Path
R=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
p=R/'DRAFT_DELIVERY_20261224.md'; t=p.read_text('utf-8')
def ch(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]); t=t.replace(a,b)
ch('{{KNOWN}}','5,858 窗的绑定和模型吃进去的历史全部通过 [C37]。没有打开场景文件，也没有打开标注。')
ch('{{LAST_STEP}}','匀速规则只用最后一步；能替换的 3,247 窗里，这一步偏离超过 10 毫秒的是 0 窗 [C38]，所以不影响匀速终点。')
ch('{{B02}}','''**定稿走完一遍，31 项全部通过** [C40]。12-24 00:30:59 到 00:46:17，241，只用 CPU，全是自造数据。走过的有：

- 正式标签源的整条入口：60 个自造场景文件，从放行检查到合并；
- 标签源和旧的表格来源，两种走法的 38 份记录逐字节相同；
- C 停下后重算、放行，F 重算出不同，缺项放行，等人时进程死掉再补交接，备用目录；
- 免标签放行件：通过一次，来要标签时停住一次。

这是第四次在 241 上走。前三次的程序后来都改过，不算数，输出留着。''')
p.write_text(t,'utf-8',newline='\n')
