"""CL1001 owner FDE ruling: result tables from the three per-seed FDE SUMMARY.json files (06, 07, 08).
EXPLORATORY, UNREGISTERED (探索性、未登记). Writes one markdown file: per seed and as the three-seed mean, for S0, the
deletion actions, the replacement actions and the registered choice (best replacement or abstain), Top-1 FDE and
minFDE6 at frame 30 (3.0 s), with Top-1 ADE beside them, each as the simple window mean and the registered day-equal
mean, and the difference from S0 on the same windows. Plus the ADE consistency record per seed.
usage: python -B fde_tables.py OUT.md S06_SUMMARY SHA S07_SUMMARY SHA S08_SUMMARY SHA"""
import hashlib
import json
import math
import sys
from pathlib import Path

out = Path(sys.argv[1])
args = sys.argv[2:]
assert len(args) == 6 and not out.exists()
S = []
for path, sha in zip(args[0::2], args[1::2]):
    raw = Path(path).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == sha, 'summary digest differs: ' + path
    S.append(json.loads(raw))
assert [s['seed'] for s in S] == [20261006, 20261007, 20261008], 'seed set must be exactly 06, 07, 08 in order'
GROUPS = [('S0', 'S0（原生）'), ('D_all', '删除动作（窗口内平均）'), ('R_all', '替换动作（窗口内平均）'),
          ('registered_choice_best_R_or_abstain', '登记选择（最佳替换或弃权）')]
METRICS = [('top1_fde_mm', 'Top-1 FDE@3.0s'), ('minfde6_mm', 'minFDE6@3.0s'), ('top1_ade_mm', 'Top-1 ADE')]


def m(v):
    return math.fsum(v) / len(v)


def f(x):
    return f'{x:.3f}'


L = ['# Wayformer nuPlan 开发集 FDE（探索性、未登记）', '',
     'EXPLORATORY, UNREGISTERED. 第 30 帧（3.0 s），与正式打分同一窗口集合、同一计分掩码、同一 Top-1 规则（np.argmax）。单位 mm。', '',
     '输入：' + '；'.join(f'{s["seed"]} {Path(p).name} {h[:8]}…' for s, p, h in zip(S, args[0::2], args[1::2])), '']
for agg, title in (('day_equal', '登记的日等权均值'), ('simple', '简单窗口均值')):
    L += [f'## {title}', '', '| 动作组 | 指标 | 窗口数 (06/07/08) | 06 | 07 | 08 | 三颗均值 | 相对 S0 差值 06 | 07 | 08 | 三颗均值 |',
          '|---|---|---|---|---|---|---|---|---|---|---|']
    for g, gname in GROUPS:
        for k, mname in METRICS:
            a = [s[g][f'a_{k}_{agg}'] for s in S]
            d = [s[g][f'd_{k}_{agg}'] for s in S]
            n = '/'.join(str(s[g]['windows']) for s in S)
            L.append(f'| {gname} | {mname} | {n} | ' + ' | '.join(f(x) for x in a) + f' | {f(m(a))} | '
                     + ' | '.join(f(x) for x in d) + f' | {f(m(d))} |')
    L.append('')
L += ['## ADE 复算一致性', '', '| 种子 | 比较的动作行 | 窗口 | 全部逐位相等 | 最大绝对差 (mm) | NA 窗口 | 存储 Top-1 与 argmax 不同 |',
      '|---|---|---|---|---|---|---|']
for s in S:
    c = s['ade_consistency']
    L.append(f'| {s["seed"]} | {c["action_rows_compared"]} | {c["windows_compared"]} | {c["all_bit_equal"]} | '
             f'{c["max_abs_difference_mm"]} | {c["windows_na"]} | {c["stored_top1_differs_from_argmax"]} |')
L += ['', '登记选择的次数：' + '；'.join(f'{s["seed"]} replace {s["choice_counts"]["replace"]} / abstain {s["choice_counts"]["abstain"]}' for s in S), '']
with out.open('x', encoding='utf-8', newline='\n') as fh:
    fh.write('\n'.join(L))
print('TABLES', out.name, hashlib.sha256(out.read_bytes()).hexdigest())
