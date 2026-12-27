"""Draft text fixes before the first build: section 5 said the opposite of list_ten.py; start-check line exact."""
from pathlib import Path
p = Path(__file__).with_name('template.md'); t = p.read_text(encoding='utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, a; t = t.replace(a, b)
sub('''## 5. 两份输入不一致的 10 条

有 10 条记录，DenseTNT 的训练包里某个邻车在个别历史帧标为有效，原始场景里那一帧的无效标记不同。我照原始场景做，自车自己的历史没有不同 [N01]。逐条如下，每条一个邻车 [C70]：
''', '''## 5. 那 10 条只有训练包能看出无效的记录

这 10 条里，邻车在下面这些历史帧带着尺寸，只有 DenseTNT 的训练包看得出这一帧无效，没有第二个来源可对。CL1175 已接受，要求验收时列出 [C71]。每条一个邻车 [C70]：
''')
sub('DenseTNT 三颗过，66 条首选都相同 [C45]', 'DenseTNT 三颗过，66 条首选都相同，1 厘米内 66、65、66 条 [C45]')
sub('用时、10 条清单 | [C80] |', '用时、10 条清单 | [C80] |') if t.count('用时、10 条清单 | [C80] |') == 1 else None
sub('做的 NDPNet 小样表作废，不引用 [N01]。', '做的 NDPNet 小样表作废，不引用 [N01]。')
p.write_bytes(t.encode()); print('ok')
