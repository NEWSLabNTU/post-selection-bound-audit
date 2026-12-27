"""Second set of edits of template.md before the first gate run (own draft). Each old text must occur once."""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'template.md'; s = p.read_bytes().decode()
for a, b in (
    ('它回答一个还没有答案的问题：NDPNet 在显卡上能不能逐位重现自己。', '它要量清一件事：NDPNet 在同一张卡上重复前向，差多大。'),
    ('如果 NDPNet 真的做不到，', '如果全部窗口上也是这样，'),
    ('   - 同一颗两遍全部逐位相同：闸 V 对 NDPNet 可行，按原计划。\n', '   - 同一颗两遍全部逐位相同：闸 V 对 NDPNet 可行，按原计划。12-11 的 2 个窗已经不是这样，所以这个结果不太可能出现。\n'),
    ('4. 中间若有别的线的主线任务要上 118，照旧让卡 [N01]。', '4. **要自动接上，得在 04:20 前定** [C86]。A、B、D 的作业脚本、比对脚本和等待程序都还没写；你选定后我写好、只读试过，再交你按摘要批准。今晚来不及的话，两张卡会从零幅作业结束时空着 [N02]。\n5. 中间若有别的线的主线任务要上 118，照旧让卡 [N01]。'),
):
    assert s.count(a) == 1, a; s = s.replace(a, b)
p.write_bytes(s.encode()); print('ok')
