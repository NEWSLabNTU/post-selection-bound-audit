import hashlib
import json
import re
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
SEEDS = ('20261006', '20261007', '20261008')
POLICIES = ('S-PI-med', 'S-PI-mean')
CELLS = ('11', '10', '01', '00')
RATIOS = ('A', 'B', 'intersection_over_union', 'B_given_A', 'A_given_B')
PREFIX = r'T5\cl887_flip_definition_overlap_count\exec' + '\\'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def number(value, digits):
    return 'NA' if value is None else f'{value:.{digits}f}'


def percent(value):
    return 'NA' if value is None else f'{100 * value:.4f}%'


def table_row(*values):
    return '| ' + ' | '.join(map(str, values)) + ' |'


def overlap_row(labels, d):
    b = d['cells']['01'] + d['cells']['11']
    return table_row(*labels, d['n'], *(d['cells'][c] for c in CELLS),
                     *(percent(d[k]) for k in RATIOS),
                     f"{d['m_eq_kB_in_B_count']}/{b}", percent(d['m_eq_kB_given_B']))


def capture(raw, pattern):
    return re.search(pattern, raw, re.M).group(1)


def main(output, receipt, entry, prior):
    result_path = HERE / 'RESULTS_CL887.json'
    result = json.loads(result_path.read_text(encoding='utf-8'))
    raw = receipt.read_text(encoding='utf-8')
    n = receipt.parent.name.split('_', 1)[0]
    started = capture(raw, r'^started=(\S+)$')
    done = capture(raw, r'^done=(\S+)$')
    rss = capture(raw, r'Maximum resident set size \(kbytes\): (\d+)')
    elapsed = capture(raw, r'^\s*Elapsed \(wall clock\) time \(h:mm:ss or m:ss\): (\S+)$')
    ix = result['replacement_index']
    cols = ('n', 'A1 B1', 'A1 B0', 'A0 B1', 'A0 B0', 'A', 'B', '交集/并集', 'B∣A', 'A∣B', 'B 中 m=kB 数/分母', 'B 中 m=kB 比例')
    lines = [
        '# CL887 开发集翻模态定义重合计数', '',
        '级别 1 - 开发集无标签计数，可按绑定输入重算。',
        'Action: none', '',
        '## 定义', '',
        'S0 的六条原生轨迹记为 M，S0 概率最高的编号为 k0。替换动作的最高概率编号为 kB，其 Top-1 轨迹为 Ya。m 是 Ya 到六条 S0 原生轨迹的 30 帧 x、y ADE 最小者。概率或 ADE 并列时取最小编号。A 为 m≠k0，B 为 kB≠k0。d_m、d_0、d_B 分别是 Ya 到 M[m]、M[k0]、M[kB] 的 ADE，单位 mm。[C01]', '',
        '## 策略实际执行的动作', '',
        '每个出手窗口计一次。合计行按策略跨三系统加总计数后计算比率。NA 表示分母为零。[C01][C03]', '',
        table_row('系统', '策略', *cols), table_row(*(['---'] * (2 + len(cols)))),
    ]
    for seed in SEEDS:
        for policy in POLICIES:
            lines.append(overlap_row((seed, policy), result['systems'][seed]['selected'][policy]))
    for policy in POLICIES:
        lines.append(overlap_row(('合计', policy), result['pooled'][policy]))
    lines += ['', '### 四格 ADE 分布', '',
              '各距离按最小值、Q1、中位数、Q3、最大值排列。分位数按 NumPy 线性规则。空格的距离写为 NA。[C01][C03]', '',
              table_row('系统', '策略', '格 A B', 'n', 'd_m（mm）', 'd_0（mm）', 'd_B（mm）'),
              table_row(*(['---'] * 7))]
    for seed in SEEDS:
        for policy in POLICIES:
            distances = result['systems'][seed]['selected'][policy]['distance_mm']
            for cell in CELLS:
                d = distances[cell]
                lines.append(table_row(seed, policy, cell, d['n'],
                                       *(' / '.join(number(v, 6) for v in d[k]) for k in ('d_m', 'd_0', 'd_B'))))
    lines += ['', '## 全部合法替换动作', '', table_row('系统', *cols), table_row(*(['---'] * (1 + len(cols))))]
    for seed in SEEDS:
        lines.append(overlap_row((seed,), result['systems'][seed]['all_replacements']))
    lines += ['', table_row('系统', '可替换窗口', '至少一条 A', '至少一条 B', '逐窗 A 比例 Q1 / Q2 / Q3', '逐窗 B 比例 Q1 / Q2 / Q3'),
              table_row(*(['---'] * 6))]
    for seed in SEEDS:
        s = result['systems'][seed]['all_replacements']
        lines.append(table_row(seed, s['replaceable_windows'], s['windows_any_A'], s['windows_any_B'],
                               *(' / '.join(percent(v) for v in s[k]) for k in ('window_A_quartiles', 'window_B_quartiles'))))
    lines += ['', '## 验收核对', '',
              '- P1。源码检查禁项的观察值和期望均为空。替身插入一次真值对象调用时返回该禁项。审读了配置、特征索引、逐窗 CSV、账本及分片的读取调用。未构造真值对象、调用拆分检查、打开开发集 H5、解锁文件或标签表。[C04][C05][N01]',
              f"- CL889。索引观察形状为 `{tuple(ix['observed_shape'])}`。窗口表行数之和为 {ix['expected_rows']}，列数下限为 {ix['minimum_columns']}，第 0 列比较 {ix['window_column_rows_compared']} 行、差异 {ix['window_column_mismatches']}，期望差异为 0。槽位与候选序号逐行对账。第 3 列未用于计算。[C02][C03][C04]", '',
              table_row('系统', 'P3 窗口 观测/期望', 'P3 CSV 与 S0 差异', 'P4 替换行 观测/期望', 'P4 差异', 'P5 全替换 观测/账本/索引', 'P5 可替换窗口 观测/期望'),
              table_row(*(['---'] * 7))]
    for seed in SEEDS:
        c = result['systems'][seed]['checks']
        p3, p4, p5 = c['P3'], c['P4'], c['P5']['all_replacements']
        lines.append(table_row(seed, f"{p3['observed']}/{p3['expected']}", f"{p3['mismatches']}/0（期望 0/0）",
                               f"{p4['observed']}/{p4['expected']}", f"{p4['mismatches']}（期望 0）",
                               f"{p5['n']}/{p5['expected_ledger_n']}/{p5['expected_index_n']}",
                               f"{p5['windows']}/{p5['expected_windows']}"))
    lines += ['', table_row('系统', '策略', 'P2 对位动作 观测/期望', 'P2 m 差异 观测/期望', 'P2 ADE 最大误差/上限（mm）',
                            'P5 四格和/CSV 出手数', 'P5 A 数/CSV A 数'), table_row(*(['---'] * 7))]
    for seed in SEEDS:
        c = result['systems'][seed]['checks']
        for policy in POLICIES:
            p2, p5 = c['P2'][policy], c['P5'][policy]
            lines.append(table_row(seed, policy, f"{p2['observed']}/{p2['expected']}", f"{p2['m_mismatches']}/0",
                                   f"{p2['max_error_mm']:.10g}/{p2['tolerance_mm']:.1g}",
                                   f"{p5['n']}/{p5['expected_n']}", f"{p5['A_count']}/{p5['expected_A_count']}"))
    a4 = result['systems'][SEEDS[0]]['checks']['A4']
    lines += ['', f"20261006 S-PI-med 的 CSV A 数为 {a4['csv_A_count']}/{a4['csv_act_count']}，比例 {a4['csv_A']:.10f}，四舍五入至四位小数为 {a4['rounded']}，CL247 表 A4 参照为 {a4['expected']}。[C03][C06]", '',
              '## 执行与访问记录', '',
              '- 本机 CL887 与 CL889 派发、相邻 CLAIMS、绑定摘要均已核对。首轮 SSH #5563 超时，VPN 重连后 #5564 至 #5566 完成资源、帐本模块与窗口布局查询。#5567 首次实跑将四列索引误设为三列，详见 #5569 原始终态。#5568 状态工具读错自身 PID 回执文件名，之后经单项修复取回同一实跑终态。CL889 修正前置检查，脚本与计划另存，首轮输出留存。[C01][C02][C07][N01]',
              '- 续跑前 #5570 观测时刻为 2026-12-04 17:52:59（台北）。125 GiB 总内存、91 GiB 可用、无交换空间。GPU 0 为 12942/32607 MiB、利用率 100%，GPU 1 为 20551/32607 MiB、利用率 25%。三个头部、三个逐窗文件和五个冻结代码摘要相符。账本读取模块在 `/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code/inputs/cl131/ledger.py`，完整摘要见 #5570。计算走独立逐窗读取器；特征使用 `eval_windows.csv`、`windows_index.csv`、`index_oi.npy`，缓存目录确认存在。[C08][C04][N01]',
              f'- #5571 在 241 的 `/home/thsxw/cl131/cl887_flip_overlap/r2` 部署和启动。只用 CPU，`nice -n 19`，数值线程设为 1。#5572 和后续只读查询记录于下。#{n} 留有开始 {started}、结束 {done}、退出码 0、墙钟 {elapsed}、峰值 RSS {rss} kB。[C09][C10][N01]',
              f'- 逐窗 CSV 来自已有 CL247 开发集分析。按原派发要求，在开发集访问日志追加第 {entry} 条，记录未读真值的一次查看。[C01][C10][N01]', '',
              '### 文件摘要', '',
              '- 旧计算脚本 `count_overlap.py`，SHA-256 `2f5ef5b52423504d4f64135cbeb299ac0beeffe3a8c6fd5b85e4571bfb28ef31`。[C11]',
              '- 新计算脚本 `count_overlap_r2.py`，SHA-256 `4174ed2ef40abea80bb04ebd6af9ec14a08c0e52aadf38ee1b5fc9b1b46588c7`。[C04]',
              '- 旧计划 `ACCEPTANCE_PLAN.md`，SHA-256 `3706059f5c851da145c42dbb90cdf2a1e90b82dc98ee9f6fd223a235d9c13d6d`。[C12]',
              '- 新计划 `ACCEPTANCE_PLAN_R2.md`，SHA-256 `406a4143efd8ab1931a54458c9beed01b2ed808017c63e078eec140dc9e29781`。[C13]', '',
              '## 前提清单', '',
              '| 角色 | 文件或读取范围 | 支撑项 |', '|---|---|---|',
              '| 前提 | CL887 r2 派发及回执、CL889 裁定及回执、ENVIRONMENT、核对纪律 v4 | 定义、授权、停止及恢复条件 |',
              '| 前提 | CL247 规格、报告表 A4、运行源码、CL240 与 CL247 核心、配置、远端逐窗摘要、阶段二登记 | A/B 定义、行号与 A4 参照。本机逐窗副本只核摘要 |',
              '| 前提 | 241 三个账本的 `HEADER.json`、`LEDGER.jsonl`、`w/*.npz` 与三个 CL247 逐窗 CSV | 策略动作与全替换计数。NPZ 的路径及逐窗 SHA 由各自清单指认 |',
              '| 前提 | 241 三个特征索引文件、冻结 Dev 源码片段、账本读取模块源码片段和摘要 | 窗次、偏移与动作身份 |',
              f'| 前提 | SSH #5563–#5572{prior} 的 `request.txt`、`stdout.txt`、`stderr.txt` 与 `meta.json` | 命令原文、读数时间、进度及首次与续跑终态 |',
              '| 前提 | `count_overlap.py`、`count_overlap_r2.py`、`input_hashes.json`、两个验收计划、`records/synthetic*.txt`、`RESULTS_CL887.json` | 计算执行、验证与数字 |',
              '| 背景 | 前两份 CL887 停止记录、CL248 补充 02 报告、开发集访问日志及本次追加条目 | 停止原因和访问记录 |',
              '| 工具 | research-core、SSH 包装器、提交检查 v5、部署/读取/替身/配置/报告生成脚本、`records/` | 操作与留档 |',
              '| 未打开 | 开发集 H5、标签表、解锁文件、账本模块的缓存依赖 | 不用于本次计数 |', '',
              f'Codex 手工扫描本会话可见的工具调用、补丁、SSH #5563–#5572{prior} 的请求脚本。运行前后未对既有远端文件执行删除、覆盖或进程信号。远端写入限 CL887 新目录及其 r2 子目录。本机写入在 exec、包装器自身日志目录和派发要求追加的开发集访问日志。无子代理。[C07][C09][N01]', '',
              '```claims',
              r'C01 | sha | T5\cl887_flip_definition_overlap_count\DISPATCH_CL887_FLIP_DEFINITION_OVERLAP_r2.md | bc8b1022c7b0d60fdf4d789d05e3919c3d780d104fcdd1f0dbcf574e96bf1c09',
              r'C02 | sha | T5\cl889_cl887_ruling_index_columns\RULING_CL889_CL887_INDEX_COLUMNS.md | 6b407684fac9d652a19f464085daf5b4b463226035e7a4863a2165c5bad98ee3',
              f'C03 | sha | {PREFIX}RESULTS_CL887.json | {digest(result_path)}',
              f'C04 | sha | {PREFIX}count_overlap_r2.py | 4174ed2ef40abea80bb04ebd6af9ec14a08c0e52aadf38ee1b5fc9b1b46588c7',
              f'C05 | sha | {PREFIX}records\\synthetic_r2.txt | 6a779c5c8c1f1560fbd11c673ca7649e7fefe27e22a09d735f939bce7baed520',
              r'C06 | sha | T5\cl247_bias_audit_native_rerank\REPORT_CL247.md | feed2fe898243aed02b3c451ed1ba806debdae454c333e0a35fa9b4fc3acbce4',
              f'C07 | sha | {PREFIX}STOP_CL887_INDEX_SHAPE.md | 9df08ce8e54f77c87344aad875f116a4c320030019c2923ca9f72b8c3894c74a',
              r'C08 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5570_10.4.42.241\stdout.txt | regex ^2026-12-04T17:52:59\+08:00$ | exactly 1',
              r'C09 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5571_10.4.42.241\stdout.txt | regex ^started supervisor pid 1314608$ | exactly 1',
              f'C10 | output | T5\\cl131_post_seed2_tools\\phase_b\\ssh_log\\{n}_10.4.42.241\\stdout.txt | regex ^rc=0$ | exactly 1',
              f'C11 | sha | {PREFIX}count_overlap.py | 2f5ef5b52423504d4f64135cbeb299ac0beeffe3a8c6fd5b85e4571bfb28ef31',
              f'C12 | sha | {PREFIX}ACCEPTANCE_PLAN.md | 3706059f5c851da145c42dbb90cdf2a1e90b82dc98ee9f6fd223a235d9c13d6d',
              f'C13 | sha | {PREFIX}ACCEPTANCE_PLAN_R2.md | 406a4143efd8ab1931a54458c9beed01b2ed808017c63e078eec140dc9e29781',
              'N01 | nocode | 操作范围、访问登记与执行记录', '```']
    with output.open('x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')


if __name__ == '__main__':
    main(Path(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
