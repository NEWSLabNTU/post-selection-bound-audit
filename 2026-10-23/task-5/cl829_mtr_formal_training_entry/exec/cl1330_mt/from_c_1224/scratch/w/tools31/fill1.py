"""Fills sections of the draft of the delivery that are settled. Usage: fill1.py"""
from pathlib import Path
p = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/deliver/body.md')
t = p.read_text('utf-8')
new = {
 '{{RULINGS}}': """放行件里有三个科学取值，程序不替您选，只给建议。前两项依据在收过的文件里，第三项没有登记过。

|要定的|建议|依据|
|---|---|---|
|可用性检查里的匀速预测用哪条规则|`latest_consecutive_pair`，最近一对相邻的有效帧|登记的读取程序就是这条 [C51]，已收的 `profile39.py` 也写明检查用的是这条 [C52]。两条规则在第 19 帧缺失时才不同；有几个窗不同，免标签那一遍会数出来。第 12b 项另用自己登记的规则，不受影响|
|没有标注的窗怎么算|`no_label_rows`，不出标签行|登记的读取程序对这种窗给的是“没有”，不是空集合 [C53]。给空集合会多写出 12 个有数的格子，例如“选中率 0” [C54]。选这一项要改已收文件 `fit29/main.py` 的一行，自造数据里两种写法结果都跑通|
|两套独立拟合最多允许差多少毫米|{{TOL}}|没有登记过数值。{{TOL_WHY}}|

第一项请转告 Wayformer 那条线：它的读取程序给检查传的是另一条规则，对它的数有没有影响我没有核。

还要您点头的三件：

1. **`accept` 这个出口留不留。** 某一项分析怎么也算不出来时，由人回话放行这一颗的其余记录，缺的写明。不留的话，那一颗只能停在那里，后两颗也不起。我建议留。
2. **没有放行期限管住 07、08。** 期限只管到 06 第一次开标签之前。不这样做，06 停着等人时过了期，07、08 就读不成了。
3. **07、08 的账本从 139 搬到 241。** 见第八节。要不要现在就派，请您定。""",
 '{{READ_GB}}': '{{READ}}',
}
for a, b in new.items():
    assert t.count(a) == 1, a
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
print('ok')
