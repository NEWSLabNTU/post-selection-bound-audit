"""Fills what the dispatch asked in its section 6 and the draft did not say; to be run after the review of the texts has come back."""
from pathlib import Path
R=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
p=R/'DRAFT_DELIVERY_20261224.md'; t=p.read_text('utf-8')
def put(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]); t=t.replace(a,b)
put('## 九、其余要交代的\n','''**派发第六节里还没有说到的：**

|件|结果|
|---|---|
|三个核对摘要|都取到了，填进了放行草稿。06 的 F 和 C 在 241 的验收回执里 [C42][C43]，07 的 C 在 139 的验收回执里 [C44]|
|阳性对照|不进放行件，也没有重跑，引用 Wayformer 那一次的：空白和打乱的 W4、W2 为零，植入的认得出来 [C45]。拟合和评分的 23 个程序文件与那边逐字节相同 [C46]|
|误差半径|不进放行件，没有算。三颗的 C 都在，两种分批直接比。哪一颗丢了 C，首读交付里会写明没有算和原因|
|共用访问日志|这一轮没有写，因为没有开标签。真读时由我的会话写：开始前一条，每颗结束后一条|

## 九、其余要交代的
''')
put('S5 的进程、核、目录都没有动。','S5 的进程、核、目录都没有动。{{S5}}')
put(' delete 6613d8080ec5b168cf9b85710c93891e2a66a7fc440ccb2c93cce980e2d6eb91 <只写着',' delete <上表里脚本的 SHA-256> <只写着')
p.write_text(t,'utf-8',newline='\n')
q=R/'make_delivery42.py'; m=q.read_text('utf-8')
a="        C50=('sha', C / 'delete_c_1224.py')"; assert m.count(a)==1
m=m.replace(a,"""        C42=('line', R / 'transfer/t01_241.view', 'PINS 06 F'), C43=('line', R / 'transfer/t01_241.view', 'PINS 06 C'), C44=('line', R / 'transfer/records/t01_139.out', 'PINS 07 C'),
        C45=('line', T5 / 'cl1314_keyan10/SUMMARY_CL1314.md', '空白与打乱的 W4、W2 均为零'), C46=f32('second_fit_check41', 'same 23:'),
"""+a)
q.write_text(m,'utf-8',newline='\n'); print('ok')
