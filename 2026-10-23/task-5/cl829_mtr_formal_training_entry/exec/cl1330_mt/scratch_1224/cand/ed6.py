from pathlib import Path
import re
N = Path(__file__).resolve().parent
def edit(name, pairs):
    p = N / name; t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:60])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')
edit('body_1225.md', [('动了九处', '动了八处，说明文字和检查各四处'), ('又请四个没有参与的读者对着代码重看一遍', '又派四路没有参与的子代理对着代码重看一遍')])
edit('fill_1225.py', [('缺了或坏了点名', '缺了或坏了点名。原有的检查动了两处：S_donor 从“收益与 C-eval 逐位相同却说出了手”那一条里拿出来，新的逐窗比对已经盖住它；数组不合时，拒绝的话里多写出是哪几个')])
p = N / 'parts_1225.md'
parts = dict(re.findall(r'^@@(\w+)\n(.*?)(?=^@@|\Z)', p.read_text('utf-8'), re.S | re.M))
parts['LEGEND'] = '''**“停下以后”一栏**：甲到壬见第二节第 1 条，合起来是：

|代号|停下的是什么|标签|
|---|---|---|
|甲|这一颗的主结果和交接，连同后面的颗和合并|这一颗花掉|
|乙、丙|同甲，但进程留着等人，没有回 `end` 以前还没有花掉|回 `end` 才花掉|
|丁|这一颗的交接，等负责人写两次 `accept`；合并验收也会拒|不多花|
|戊|C 这一项分析|不多花|
|己|这一颗的交接，等负责人写一次 `accept`|不多花|
|庚|主表的写出|不多花|
|辛|合并验收；主表在|不多花|
|壬|只是那几格|不多花|

**最后一栏的字**：能，指已经在真账本上查过；真，指真账本配替身真值走过，没停；造，指造数整读走过，没停；构，指读代码可知不会先在这里停。

**出处**：合同，是冻结的 WOMD 分析合同 R3，写的是 NDPNet 和 DenseTNT；附录 W，是 MTR 自己登记的分析附录；登记页、解锁文件，是 12-22 和 12-24 的两份签字件。“自设；量见……”指停是程序自己加的，那个量本身有登记。'''
parts['RAN'] = '真账本配替身真值、造数都走过，没停'
p.write_text(''.join('@@%s\n%s\n' % (k, v.strip('\n')) for k, v in parts.items()), 'utf-8', newline='\n')
print('ok')
