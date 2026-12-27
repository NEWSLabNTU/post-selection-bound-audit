# -*- coding: utf-8 -*-
"""PC, research 11. Section text of the ten-window strict check from the fetched files; recounts the classes itself.
usage: python -I -B make_ten_section_01.py <folder result_ten> <tables.json of the four-window check> <out .md, new>"""
import json, re, sys
from pathlib import Path

R, tables, out = Path(sys.argv[1]), json.loads(Path(sys.argv[2]).read_text('utf-8')), Path(sys.argv[3])
c = json.loads((R / 's3/compare.json').read_text('utf-8')); log = (R / 's3.log').read_text('utf-8')
assert 'JOB_END rc=0 ALL_END passes 4' in log and log.count('PASS_START') == 4 and log.count(' OK [] rows') == 4 and 'CHANGED 0 []' in log
sec = {m[0]: float(m[1]) for m in re.findall(r'PASS_RC (\w\d) rc=0 seconds ([\d.]+)', log)}; assert list(sec) == ['F1', 'F2', 'Z1', 'Z2']
assert log.count('"writes_outside": []') == 4 and log.count('"reads_outside": []') == 4
for p in ('F1', 'F2', 'Z1', 'Z2'):
    s = json.loads((R / f's3/checks/{p}.strict.json').read_text('utf-8')); assert s['exit'] == 0 if 'exit' in s else True
U = 2.0 ** -24; W = c['windows']; assert len(W) == 10 and len({w['window'] for w in W}) == 10
order = re.search(r'stored field ((?:[0-9a-f]{16} ?)+)', log)[1].split(); W = sorted(W, key=lambda w: order.index(w['window']))
rows, fz, n = [], [0, 0], {'same': 0, 'cross': 0}
for w in W:
    same = all(v['rows'] == v['same_bytes'] > 0 for v in w['same_path'].values()) and set(w['same_path']) == {'F1|F2', 'Z1|Z2'}
    cross = all(v['rows'] == v['same_bytes'] > 0 for v in w['between_paths'].values()) and len(w['between_paths']) == 4
    assert same and cross
    f, b = w['against_formal_ledger'], w['against_original_batch']
    assert len({(v['max_coordinate_m'], v['max_score'], v['other_first_choice'], v['same_bytes']) for v in b.values()}) == 1 and len(b) == 4 and len(f) == 4
    F, Z, B = f['F1|formal'], f['Z1|formal'], b['Z1|batch']
    assert F == f['F2|formal'] and Z == f['Z2|formal'] and F['same_bytes'] == Z['same_bytes'] == B['same_bytes'] == 0
    nf, nz = w['same_path']['F1|F2']['rows'], w['same_path']['Z1|Z2']['rows']; fz[0] += nf; fz[1] += nz
    rows.append('| %s | %s | %d / %d | %d / %d | %d / %d | 甲 | %.4f、%.1f、%d | %.4f、%.1f、%d |' % (w['window'], w['shard'][1:], nf, nf, nz, nz, nz, nz,
                F['max_coordinate_m'] * 1000, F['max_score'] / U, F['other_first_choice'], B['max_coordinate_m'] * 1000, B['max_score'] / U, B['other_first_choice']))
ff = sum(w['against_formal_ledger']['F1|formal']['other_first_choice'] for w in W); bb = sum(w['against_original_batch']['Z1|batch']['other_first_choice'] for w in W)
mx = lambda k, a, q: max(w[k][a][q] for w in W)
text = f'''**10 个窗都是甲：两条路径各自可重复，彼此逐字节相同。** 这 10 个窗是 N2 06 里其余出过首选变化或超线的窗。结果只对这 10 个窗、在严格设置下成立，不等于全账本等价，也不放行闸 R 或闸 V。

四遍，每遍一个新进程、含全部 10 个窗，一次只跑一个进程。用时依次是 {sec['F1'] / 60:.1f}、{sec['F2'] / 60:.1f}、{sec['Z1'] / 60:.1f}、{sec['Z2'] / 60:.1f} 分钟，全部退出 0，没有重起，没有加遍数，没有换窗。四项严格设置每遍运行前后各读回一次，都生效。新目录以外写入 0 次，原目录 45,590 个文件前后一致，权重起跑前核过。每一遍都有别人的进程同卡。

表里前三组比较是逐字节相同的行数 / 总行数；后两列只作描述，依次是最大坐标差（mm）、最大分数差（单位 2^-24）、首选不同的行数。

| 窗 | 片 | 正式程序两遍之间 | 零幅路径两遍之间 | 两条路径之间 | 分类 | 对原正式账本 | 对原批 |
|---|---:|---:|---:|---:|---|---:|---:|
''' + '\n'.join(rows) + f'''

- 合计正式程序每遍 {fz[0]:,} 行，零幅路径每遍 {fz[1]:,} 行。两条路径之间比四组，读数相同。
- 与原来存下的结果没有一行逐字节相同，和前面四窗一样。坐标最大差 {1000 * mx('against_formal_ledger', 'F1|formal', 'max_coordinate_m'):.4f} mm（对原正式账本）、{1000 * mx('against_original_batch', 'Z1|batch', 'max_coordinate_m'):.4f} mm（对原批）。
- 首选不同的行：对原正式账本 {ff} 行，对原批 {bb} 行。原批对原正式账本在这些窗上是 10 行。严格结果有时跟账本一致，有时跟原批一致，所以首选翻动不能归到某一边算错，它来自几乎并列的分数。
'''
out.open('x', encoding='utf-8', newline='\n').write(text)
print(text)
