# -*- coding: utf-8 -*-
"""template_06.md and make_report.py after the result came: a paragraph on the rows over the limit and on what they can move H by, and its claims."""
from pathlib import Path
H = Path(__file__).resolve().parents[1]


def change(name, pairs):
    p = H / name; a = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
    for x, y in pairs: assert a.count(x) == 1, (name, a.count(x), x[:80]); a = a.replace(x, y)
    p.write_bytes(a.encode('utf-8')); print('done', name)


change('template_06.md', (('@@TABLE_QUANTILES@@\n', '''@@TABLE_QUANTILES@@

**超过 1e-3 m 的 5,071 行是什么样** [C45]：

- 2,894 行里，首选轨迹的平均位移差不到 1e-3 m，动的是别的模态 [C46]。
- 2,177 行里，首选轨迹也动了，落在 519 个窗 [C47]。
- 不是集中在几个窗：行数最多的 10 个窗一共占 772 行 [C49]。

118 上同一份输入重算是逐位相同的 [C30]，所以这些差来自两台机器的计算不同，不是 118 自己不稳 [N02]。为什么会一下跳几米，我没有单独查；我的推断是 DenseTNT 从密集的候选终点里挑点，两处分数很接近时，一点点差就会挑到另一处 [N02]。

**附加读数，你没有要：H̄ 最多会差多少，不看标签的上界** [N01]。收益按首选轨迹的 ADE 算 [C37]，换一台机器，一个窗的 H 最多变“原生的平均位移差 + 各替换里最大的平均位移差” [N02]。

- 列出的 5,071 行，平均到 5,858 个窗是 0.0085 m；467 个窗的上界超过 1 cm，120 个窗超过 10 cm [C50]。
- 没有列出的行，每窗最多再加 0.0029 m；合起来 **H̄ 最多差 0.0113 m** [C48]。
- 这是最坏情形，实际多半小得多；假定 30 帧都有标签，有缺帧的窗这个界不严格 [N02]。
'''), ('| 结果；超限和首选不同的逐行清单 | [C16][C17] |', '| 结果；超限和首选不同的逐行清单；读清单的程序 | [C16][C17][C51] |')))
change('make_report.py', (("'N01 | nocode | 本会话的设计、动作和没有做的事；如实列出'", "line('C37', V1, '（ego Top-1 ADE，mm；评分帧不变）'), *(out(t, F + r'outputs\\OVER_06.txt', rx) for t, rx in (('C45', r'^ROWS 5071 windows 1147 first_choice_different 0$'), ('C46', r'^SPLIT first_choice_moved_under_1e-3_m rows 2894 windows 783 '), ('C47', r'^SPLIT first_choice_moved_over_1e-3_m rows 2177 windows 519 '), ('C48', r'^BOUND rows not listed add at most 0\\.002828 m a window, .* by at most 0\\.011258 m; share of rows listed 0\\.1537 %$'), ('C49', r'^WINDOWS_OF_THE_ROWS top_10 772 '), ('C50', r'^WINDOW_GAIN listed rows only: windows over 1e-2 m 467 over 1e-1 m 120 largest 0\\.9529 m, mean over all 5858 windows 0\\.008430 m$'))), sha('C51', F + r'tools\\read_over.py'), 'N01 | nocode | 本会话的设计、动作和没有做的事；如实列出'"),))
