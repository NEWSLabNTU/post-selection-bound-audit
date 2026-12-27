# -*- coding: utf-8 -*-
"""PC, research 11. Writes fill4_r2.py from fill4.py: no action keys (they hold object numbers), the six scores, narrower sentences, gate V bound to its frozen line. usage: python -I -B patch_fill4.py <fourwin folder>"""
import sys
from pathlib import Path
F = Path(sys.argv[1]); s = (F / 'fill4.py').read_text('utf-8'); out = F / 'fill4_r2.py'; assert not out.exists()
E = [
 ("| {r['window']} | {r['key']} | {r['rank_in_formal']", "| {i} | {r['window']} | {six(r['formal_scores'])} | {r['rank_in_formal']"),
 ("for r in n2)\nq = lambda", "for i, r in enumerate(n2, 1))\nq = lambda"),
 ("rows = '\\n'.join(f\"| {i}", "six = lambda v: '、'.join(f'{x:.4f}' for x in v); ds = max(abs(a - b) for r in n1 + n2 for a, b in zip(r['formal_scores'], r['zero_scores'])) * 2 ** 24\nrows = '\\n'.join(f\"| {i}"),
 ("| 窗 | 动作 | 正式账本里原首选、新首选的名次 | 零幅结果里的名次 | 两者分数差（正式、零幅） | 两条首选轨迹平均距离（mm） |\n|---|---|---:|---:|---:|---:|", "| 行 | 窗 | 正式账本的六个分数（按模态次序） | 正式账本里原首选、新首选的名次 | 零幅结果里的名次 | 两者分数差（正式、零幅） | 两条首选轨迹平均距离（mm） |\n|---:|---|---|---:|---:|---:|---:|"),
 ("同一模态在两边最多差 {same * 1e6:.1f} 微米，所以差别来自并列分数的取舍，不来自轨迹变动。六个分数的原值在 `tables.json`。[C39]", "同一模态在两边平均最多差 {same * 1e6:.1f} 微米，所以首选的不同来自几乎并列的分数换了先后，不来自轨迹变动。N1 08 那 12 行的正式账本分数都是 {six(n1[0]['formal_scores'])}；这 22 行里，零幅结果的六个分数与正式账本最多差 {ds:.1f} 个单位，所以不重列，原值在 `tables.json`。[C39]"),
 ("- 严格设置换了一部分算子的实现，所以和原来存下的结果没有一行逐字节相同。第 17 片异常窗相差最大，第 18 片异常窗对原批有 12 行首选不同，与原来对参照的情形一样。[C37][C38]", "- 和原来存下的结果没有一行逐字节相同。原来的结果是在非严格设置下算的，那种设置下同一程序连跑两遍也对不上（见读表第 5 项），所以这一组不能用来判断谁对谁错。四窗里第 17 片异常窗相差最大；第 18 片异常窗对原批有 12 行首选不同，行数与原批对正式账本时一样。[C37][C38][C41]"),
 ("所以上限解释不了那一窗。", "所以上限解释不了那一窗。模型里其余四处查找，CL1179 记下的是从未超过 32 个。"),
 ("或超过 1e-3 米的窗", "或全程 60 帧超过 1e-3 米的窗"),
 ("这在非严格设置下是常态：同一个程序在 243 上连跑两遍，三颗种子各 5,858 窗也没有一窗逐字节相同。所以这个 0 不能读成两条路径不同，闸 V 原文“逐位一致”在非严格设置下达不到。[C39][C41]", "已有记录里，同一个程序在 243 上按非严格设置连跑两遍，三颗种子各 5,858 窗也没有一窗逐字节相同。所以这个 0 不能读成两条路径不同。闸 V 冻结原文要的是每个动作与正式账本同键的动作逐位一致，照这个读数没有达到；怎么处置由主线定，我不改判据。[C39][C41][C48]"),
 ("('C47', T /", "('C48', T / 'cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md'), ('C47', T /"),
]
for a, b in E:
    assert s.count(a) == 1, (s.count(a), a[:60]); s = s.replace(a, b)
with out.open('w', encoding='utf-8', newline='\n') as f: f.write(s)
print('WROTE', out)
