"""Corrections of the text after the reader of the last changes."""
from pathlib import Path
p = Path(__file__).with_name('body40.py')
t = p.read_text('utf-8')
mark = "assert '39' not in"
assert t.count(mark) == 1 and '收益侧的个数' not in t
new = r'''
sub("{{L:endpoint40.py|category='seed_record_absent'}}|相符。程序给原因", "{{L:endpoint40.py|'no pooled value: '}}|相符。程序给原因")
a, b = t.index('- 每颗的验收里，有几样只靠文件头认种子'), t.index('- 只在本机 Windows 上')
t = t[:a] + """- 每颗的验收里，有一部分只靠文件头认种子，没有用数值核对。
  - 统计表：由 F 日志重算的那 7 行只核窗数和均值，区间、中位数、分位数不核（模型减匀速的区间经可用性门核对）；其余各行、其余描述臂、折内选择都不核。
  - `F_product`：W3、eps、原生 S 的 FDE、第 12a 项、执行份额。
  - 投影：供体、邻车、原始编号几张表，B、D 和零的个数，命中个数，“换了”和“没换”怎么分，收益侧的个数，有贡献的窗数，最大越界量，两列 TV 及其区间。
  - 第 12b 项的 F、C 两侧；五个终点误差里除 E 以外的四个，和 E 的标准误；1,000 次和 2,000 次均值的行次序。
- 出手标志里，S 和 C(F0) 逐窗对得上，N6 与 M1 互相对得上。其余各臂只能查出一种错：说没出手，收益却不为零。
  - 把弃权记成出手，单看记录分不开，因为真的出手也可能收益恰好为零。这时验收照收，并写明这一臂有几个这样的窗。普通的自造种子里都是 0；专门造了零收益出手的地方写出 1。读后不是 0 就要看一眼。
  - 收益恰好为零的出手若被记成弃权，除 S、N6、M1 以外看不出来。
  - 文件头的窗数是从同一列标志数出来的，查不出标志本身的错。标志对不对，靠的是程序直接照抄拟合的决策，这一点已在三颗自造种子上逐臂逐窗核过 [C85][C86][C87]。
""" + t[b:]
'''
t = t.replace(mark, new.lstrip('\n') + mark)
p.write_text(t, 'utf-8', newline='\n')
