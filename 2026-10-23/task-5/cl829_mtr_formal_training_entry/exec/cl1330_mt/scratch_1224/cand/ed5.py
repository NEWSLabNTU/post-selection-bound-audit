"""The body and the filler after the readers' findings."""
from pathlib import Path
N = Path(__file__).resolve().parent
def edit(name, pairs):
    p = N / name; t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:60])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')
edit('fill_1225.py', [("(N / 'sec2.md')", "(N / 'sec2_r2.md')"), ("assert len(joint) == 2 and", "assert len(joint) == 3 and"),
    ("    assert n == 1, (k, n)", "    assert n == (2 if k == 'RAN' else 1), (k, n)")])
edit('body_1225.md', [
    ('反驳出 33 处不对，已改；漏的是一般报错那一类（分解不收敛、缺栏目），补了 8 条，附表里是 G 开头的。', '反驳出 33 处不对，已改；漏的是一般报错那一类（分解不收敛、缺栏目），补了 8 条，附表里是 G 开头的。成文以后又请四个没有参与的读者对着代码重看一遍，再改了附表 20 来处和本节几句说重了的话。'),
    ('就是登记页 C3 那条界要的', '登记页 C3 那条界要的是'),
    ('“供体场景里被选中的那个替换”', '“供体场景里被选中的那个替换”，存的就是它'),
    ('照主线总表第 5 条。', '照主线总表那份 S_donor 说明的第 5 条。'),
    ('5. 登记页其余各条照旧有效；`staged_r11.py`', '5. **草稿第三节第 11 条要改。** 那里写存下以后登记页这一句照原文有效 {{E cl_mainline_mtr_correction_20261225/CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225_DRAFT01.md | 登记页这一句照原文有效}}。照上面三条，这一句要补三处才算得出来。第一节的“三个文件各一行”也请改：`check_records42.py` 动了九处，逐处见对照记录 {{S first_read_s_donor/records/THREE_FILES_OLD_NEW_20261225.txt}}。登记页其余各条照旧有效；`staged_r11.py`'),
    ('它代替 12-24 的那一份', '更正件第一节“放行草稿”那一格填它：没有另出草稿，它就是从 12-24 的候选改来的。它代替 12-24 的那一份'),
])
print('ok')
