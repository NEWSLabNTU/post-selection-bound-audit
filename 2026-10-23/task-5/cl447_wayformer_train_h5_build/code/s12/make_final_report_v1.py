#!/usr/bin/env python3
"""Build REPORT_CL447_SUPPLEMENT_12.md from the pre-deletion version (left unchanged), by exact, counted replacements.
Totals quoted from the map follow-up are read from its raw output and checked.  argv: <report dir>"""
import hashlib
import json
import os
import sys

D = sys.argv[1]
SRC_SHA = '930a3ae4fa8cf6548d74c26cbf6b3dfc1de79287bf2305a25269d49512dd2788'
path = lambda *p: os.path.join(D, *p)
sha = lambda *p: hashlib.sha256(open(path(*p), 'rb').read()).hexdigest()
if sha('REPORT_CL447_SUPPLEMENT_12_PREDELETE.md') != SRC_SHA:
    sys.exit('source report sha differs')
t = open(path('REPORT_CL447_SUPPLEMENT_12_PREDELETE.md'), encoding='utf-8').read()

out = open(path('raw', 's12', 'map_tie_points_stdout.txt'), encoding='utf-8').read().splitlines()
S = json.loads([l for l in out if l.startswith('SUMMARY ')][0][8:])
rows = [json.loads(l[4:]) for l in out if l.startswith('ROW ')]
C = S['columns_by_kind']
single = sum(r['valid_points'] == 1 for r in rows)
multi = sum(r['valid_points'] > 1 and r['distinct_xy'] > 1 for r in rows)
assert S['status'] == 'CHECKS_PASS' and (single, multi, len(rows)) == (406, 456, 862)
assert S['records_all_single_point'] == 187 and S['valid_points']['30'] == 198
assert C['3,4|single_point'] == 392 and C['3,4,16,27|single_point'] == 12 and C['15,16|single_point'] == 2
assert C['15,16|multi_point'] == 316 and C['3,4|multi_point'] + C['3|multi_point'] + C['4|multi_point'] == 140
kept = sha('raw', 's12', 'listing_kept.tsv')
assert kept == sha('raw', 's12', 'listing_before.tsv')


def replace(old, new):
    global t
    if t.count(old) != 1:
        sys.exit('not exactly once: ' + old[:60])
    t = t.replace(old, new)


def between(start, end, new):
    """Replace from `start` up to, not including, `end`."""
    global t
    if t.count(start) != 1 or t.count(end) != 1:
        sys.exit('section not unique: ' + start[:60])
    a, b = t.index(start), t.index(end)
    t = t[:a] + new + t[b:]


between('# CL447 补充 12：选择差异的只读刻画（删除前版）', '- 范围：只有批次 0001 的两份产物', '''# CL447 补充 12：选择差异的只读刻画

- 派发：`cl487_cl447_build_on_142/PROMPT_CL447_SUPPLEMENT_12.md`，SHA-256 `0c56fd439b983241d1ed872f43a512b1c601e93d9cf7aa986cf9ebd5e2465c9b`。
- 本文件取代 `REPORT_CL447_SUPPLEMENT_12_PREDELETE.md`（`%s`，原文件不改）。改动有三处：记录用户的保留决定；更正第 3 节一处说得过头的描述（见 5.2）；更新状态。
- **状态：第 1–4 项完成。v3g 已启动。第 5 项没有执行：用户在对话里答复“Keep it for now”，所以 `/tmp3/thsxw_wf/cl447_b142/` 原样保留，什么都没有删。** 以后若删除，需要用户另行确认，并另出一份记录。
''' % SRC_SHA)

replace('862 个换序位置上，两边的距离、x、y 和掩码逐字节相同，不同的是方向列或类型列。',
        '862 个换序位置上，两边的距离相同，x、y 和掩码逐字节相同，不同的是方向列或类型列。其中 406 个是只有 1 个有效点的短段，456 个是多点折线段。')

between('即：并列的是几何完全重合、但方向或类型不同的折线段。', '全批背景：', '''按有效点数再分（`code/s12/map_tie_points_v1.py`，只读）：

| 折线段 | 位置数 | 只有方向不同 | 只有类型不同 | 方向与类型都不同 |
|---|--:|--:|--:|--:|
| 1 个有效点 | 406 | 392 | 2 | 12 |
| 多个有效点（至少两个不同的 x、y） | 456 | 140 | 316 | 0 |

- 456 个多点段里，198 个是满 30 点的段。这些是 x、y 序列完全相同、方向或类型不同的折线段。
- 406 个单点段只说明两段各有一个点落在同一处，不能说明两条折线重合。
- 414 条样本里有 187 条的换序位置全部是单点段。
- 这些段的来源（切段、共用端点或地图里的重复要素）没有查。产物中的 z 在排序后被置零，所以“相同”只对 x、y 而言。

''')

replace('地图的 414 条全部是有限距离并列（重合折线段），与 1e10 无关。',
        '地图的 414 条全部是有限距离并列（x、y 相同的单点段或多点段），与 1e10 无关。')
replace('两台机器排序实现不同（AVX-512 与 NEON）仍是推断，本次没有检验。', '''两台机器排序实现不同（AVX-512 与 NEON）仍是推断，本次没有检验。

### 5.2 对删除前版的更正

| 删除前版的说法 | 更正 |
|---|---|
| 862 个并列位置都是“几何完全重合的折线段” | 说得过头。写那句话时没有看有效点数。实际 406 个是单点段，只是一个点重合；456 个才是 x、y 序列相同的多点段。计数与距离值不变，附表不受影响。 |''')

replace('| 附表 | 6 个总数与 `summary.json` | 相等 |', '''| 附表 | 6 个总数与 `summary.json` | 相等 |
| 地图补查 | 862 个位置：x、y 与掩码两边相同，不同的列与已列出的相同；另核对列表文件 SHA | 相等，不一致 0 |

地图补查的脚本 SHA-256 为 `%s`，运行前冻结（`FROZEN_SHA256SUMS_S12_MAP_POINTS.txt`）。它只读地图的两个数据集，不在 142 上写任何文件，也没有重算两份 H5 的 SHA。原始输出 `raw/s12/map_tie_points_stdout.txt`，SHA-256 `%s`。''' % (
    sha('code', 's12', 'map_tie_points_v1.py'), sha('raw', 's12', 'map_tie_points_stdout.txt')))

replace('243 时钟 15:36:42 查进程：', '243 时钟 15:53:52 复查：驱动与两路 WRITE 仍在跑，15:33 之后没有失败事件（`raw/s12/s243_state_kept.txt`）。当时 1 分钟负载 59，15:49 曾到 82，swap 基本用尽（剩 244 kB），仍有被外部终止的风险。\n\n243 时钟 15:36:42 查进程：')

replace('## 8. 删除前的目录与 du', '## 8. 目录与 du（保留，未删除）')
replace('删除后会失去什么：', '''用户决定保留之后，15:56:47（142 时钟）又列了一次：

- inode 仍是 147849236，`du -sB1` 仍是 28,717,740,032；
- 完整目录 `raw/s12/listing_kept.tsv` 与删除前那次逐字节相同，SHA-256 `%s`；
- 原始输出 `raw/s12/kept_listing.txt`。

没有“删除后”的列表，因为没有删除。目录里的 `NOT_FOR_TRAINING.txt` 仍在：**这份候选产物不得用于训练。** 以下供以后决定是否删除时参考。

若删除会失去什么：''' % kept)

replace('142 上只在本任务目录内新增了 `tools/s12/` 与 `runs/s12/`。',
        '没有删除任何东西。142 上只在本任务目录内新增了 `tools/s12/` 与 `runs/s12/`。')
t = t.rstrip('\n') + '''

顺带看到、未作处理：142 的 `nvidia-smi` 报 `WARNING: infoROM is corrupted at gpu 0000:01:00.0`（例如 `raw/s12/d1_tests.txt`）。本任务不用显卡，是否影响在该机上的训练请相关会话判断。
'''
open(path('REPORT_CL447_SUPPLEMENT_12.md'), 'x', encoding='utf-8', newline='\n').write(t)
print(sha('REPORT_CL447_SUPPLEMENT_12.md'))
