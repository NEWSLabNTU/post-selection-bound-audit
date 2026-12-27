# -*- coding: utf-8 -*-
"""PC, research 11. From the stored output of the one opening (ssh record 10072): writes the access ledger line and the table of bounds.
usage: python -I -B record_access_01.py <T5>"""
import hashlib, json, re, sys
from fractions import Fraction
from pathlib import Path

T = Path(sys.argv[1]); H = T / 'cl1329_keyan11/hp07/a05'
rec = T / 'cl131_post_seed2_tools/phase_b/ssh_log/10072_10.4.42.241/stdout.txt'
raw = rec.read_bytes(); text = raw.decode('utf-8')
acc = re.search(r'^ACCESS (\S+) file closed\.json bytes (\d+) sha256 ([0-9a-f]{64}) openings 1$', text, re.M)
assert acc and 'SUMMARY_OPENED_OK' in text and '\nUNCHANGED True\n' in text and '\nRC 0\n' in text
rows = [x.split() for x in text.splitlines() if x.startswith('BOUND ')]
assert len(rows) == 144 and len({tuple(r[1:5]) for r in rows}) == 144
val = {(r[1], r[2], r[3], int(r[4])): Fraction(int(r[6]), int(r[7])) for r in rows}
PAIRS = ['H-U', 'H-O', 'O-U', 'H-Fo', 'Fo-Fu', 'Fu-U']; SEEDS = ['20261006', '20261007', '20261008']
for p in PAIRS:
    for b in ('N6', 'S'):
        for k in (2, 3, 5):
            assert val[p, 'mean', b, k] == sum(val[p, s, b, k] for s in SEEDS) / 3
            if p in ('H-U', 'O-U', 'Fo-Fu', 'Fu-U'): assert all(val[p, s, b, k] > 0 for s in SEEDS)


def up(v):  # rounded upwards to 1e-5 mm: these are upper bounds
    x = v * 10**5
    n = -(-x.numerator // x.denominator)
    assert Fraction(n, 10**5) >= v > Fraction(n - 1, 10**5)
    return '0' if v == 0 else '%d.%05d' % (n // 10**5, n % 10**5)


out = ['# HP07-a05 无标签的同真值点值上界（毫米，向上取到小数第五位）', '', '| 比较 | 基准 | k | 06 | 07 | 08 | 三颗平均 |', '|---|---|---:|---:|---:|---:|---:|']
for p in PAIRS:
    for b in ('N6', 'S'):
        for k in (2, 3, 5):
            out.append('| %s | %s | %d | %s |' % (p.replace('-', ' 到 '), b, k, ' | '.join(up(val[p, s, b, k]) for s in (*SEEDS, 'mean'))))
tab = H / 'BOUNDS_HP07_A05_20261220.md'
tab.open('x', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
zero = {p: all(val[p, s, b, k] == 0 for s in SEEDS for b in ('N6', 'S') for k in (2, 3, 5)) for p in PAIRS}
top = {p: max((v, k) for k, v in val.items() if k[0] == p) for p in PAIRS}
led = H / 'ACCESS_LEDGER_HP07_A05_JOINT_SUMMARY.txt'
led.open('x', encoding='utf-8', newline='\n').write('\n'.join([
    'HP07-a05 联合汇总访问账（科研（11），Claude Code）',
    '第 1 次，也是获准的一次。时间 %s（241 时钟）' % acc[1],
    '文件 241:/home/thsxw/cl131/cl1005_multiobj/heldout/pair1303_a05/HP07-a05/closed.json，%s 字节，sha256 %s' % (acc[2], acc[3]),
    '方式 只读，打开一次；原件未移动、未改动（前后大小、修改时间、inode 相同）；没有复制整份文件',
    '取了 bounds_mm 六组 H-U H-O H-Fo Fo-Fu Fu-U O-U，各 24 个值，共 144 个',
    '只比对、没有取出 各层字段名、号名是否为 HP07-a05',
    '没有取 run grant utc children',
    '没有打开 逐颗私有汇总、索引、事件内容；没有评分，没有 Q6',
    '依据 OWNER_RULING_HP07_A05_SUMMARY_20261220.txt b02a88d6d89a4aa6a62357766d2e3be41b47e526823c48c499dac4ec066d4f72',
    '     OWNER_RULING_HP07_A05_SUMMARY_20261220_02.txt 9e5f07b72523b1e9b7078db0187de7563f5dd077ec3eb1b7437250c38166833d',
    '脚本 hp07\\a05\\open_summary_241.sh %s' % hashlib.sha256((H / 'open_summary_241.sh').read_bytes()).hexdigest(),
    '记录 ssh_log #10072，stdout %s' % hashlib.sha256(raw).hexdigest(),
    '241 上的一次性记号 /home/thsxw/KEYAN11_HP07_A05_SUMMARY/OPENED.txt', '']))
print('\n'.join(out[2:]))
print('all zero', zero)
for p, (v, k) in top.items(): print('largest', p, k, float(v), up(v))
print('H-U equals O-U', all(val['H-U', s, b, k] == val['O-U', s, b, k] for s in (*SEEDS, 'mean') for b in ('N6', 'S') for k in (2, 3, 5)))
for f in (tab, led, rec): print(hashlib.sha256(f.read_bytes()).hexdigest(), f.name)
