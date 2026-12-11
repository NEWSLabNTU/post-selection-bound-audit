import hashlib
import json
import re
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
PREFIX = r'T5\cl900_excess_over_displacement_bands\exec' + '\\'
SSH = r'T5\cl131_post_seed2_tools\phase_b\ssh_log' + '\\'
SYSTEMS = ('20261006', '20261007', '20261008')
POLICIES = ('S-PI-med', 'S-PI-mean')
GROUPS = {'top20': '位移最高五分组', '10': '10 格', '11': '11 格'}


def sha(name):
    return hashlib.sha256((HERE / name).read_bytes()).hexdigest()


def capture(raw, regex):
    return re.search(regex, raw, re.M).group(1)


def row(*cells):
    return '| ' + ' | '.join(map(str, cells)) + ' |'


def header(*cols):
    return [row(*cols), row(*(['---'] * len(cols)))]


def number(x, precision='.8f'):
    if x is None:
        return 'NA'
    if x in ('Infinity', '-Infinity'):
        return x.replace('Infinity', '∞')
    return format(x, precision)


def main(receipt, access_id):
    result = json.loads((HERE / 'RESULTS_CL900.json').read_text(encoding='utf-8'))
    raw = receipt.read_text(encoding='utf-8')
    terminal = receipt.parent.name.split('_', 1)[0]
    elapsed = capture(raw, r'^\s*Elapsed \(wall clock\) time \(h:mm:ss or m:ss\): (\S+)$')
    rss = capture(raw, r'Maximum resident set size \(kbytes\): (\d+)')
    start, end = (capture(raw, rf'^{k}=(\S+)$') for k in ('started', 'done'))
    opts = result['options']
    summaries = {**result['systems'], '三系统平均': result['average']}
    lines = [
        '# CL900 未修正基线的超比例收益与登记带', '',
        '级别 1 - 开发集描述量，可按绑定输入重算。', 'Action: none', '',
        '## 定义', '',
        'A 为策略出手窗口，U_w 为 CL247 存档兑现收益，d_w 为 CL891 存档 d_0，α_w 为 v1.2 Dev 的窗口权重。对组 G，π_G 为组与出手集合的权重和之比，σ_G 为两者的权重乘位移之和的比。V_w = U_w·1[w∈G] − σ_G·U_w·1[w∈A]。[C01][C02][C03]', '',
        '各系统与各策略分别取出手窗口位移的线性 80% 分点，相等归较低组。另按 CL891 的 10、11 格分别汇总。以全部 2,915 窗口走 agg3，以默认城市层和重抽索引作带，组外值记为 0。各系统的 σ_G 与 π_G 按常数处理。[C01][C02][C03]', '',
        f'三系统平均的窗口数和贡献为算术平均，π_G、σ_G 与收益/位移均为平均分子除以平均分母。三系统平均的 V 来自三个系统各自计算的 V 日序列逐日平均。登记带使用 {opts["replicates"]:,} 次重抽和种子 {opts["seed"]}。半宽为上下端点差的一半。[C01][C02][C03][N01]', '',
        '## 计数与贡献', '',
    ]
    for p in POLICIES:
        lines += [f'### {p}', '', *header('系统', '组', '窗口数', 'π_G', 'σ_G', '组贡献 mm', '出手贡献 mm', 'V mm', '带下端 mm', '带上端 mm', '半宽 mm', '组收益/位移', '出手收益/位移')]
        for s, strategies in summaries.items():
            for group, label in GROUPS.items():
                r = strategies[p][group]
                v = r['V']
                lines.append(row(s, label, number(r['n'], '.3f') if s == '三系统平均' else r['n'],
                                 number(r['pi'], '.6%'), number(r['sigma'], '.6%'),
                                 number(r['group_U_mm']), number(r['acted_U_mm']),
                                 *(number(v[k]) for k in ('point_mm', 'low_mm', 'high_mm', 'halfwidth_mm')),
                                 number(r['group_gain_per_mm']), number(r['acted_gain_per_mm'])))
        lines += ['']

    lines += ['## 超过位移的收益计数', '',
              '计数条件为出手窗口中 ∣U_w∣ > d_w + 1e-6 mm。[C01][C02]', '',
              *header('系统', '策略', '观察超出数', '出手总数')]
    for s in SYSTEMS:
        for p in POLICIES:
            r = result['geometry_check'][s][p]
            lines.append(row(s, p, r['observed_exceedances'], r['acted_windows']))
    lines += ['', '## 验收', '',
              '- Q1。入口、CL894 所调用的辅助定义与远端绑定函数的禁止项，观察为空、期望为空。插入一处真值对象构造的替身被检出。计算访问 CL247 和 CL891 存档及 Dev 特征，未打开真值、解锁文件或标签表，未构造 Reporter。[C02][C03][C04][N01]',
              '- Q2。以 CL247 存档为出手贡献的期望，逐点绝对误差限为 1e-9 mm。完整的重抽索引观察与期望 SHA 见结果 JSON。[C01][C02][C05]', '',
              *header('系统', '策略', '量', '观察 mm', '期望 mm', '绝对误差 mm', '索引 SHA 观察 / 期望')]
    for s in (*SYSTEMS, 'average'):
        for p in POLICIES:
            q2 = result['Q2'][s][p]
            ix = q2['bootstrap_index_sha256']
            for key in ('value', 'low', 'high'):
                r = q2[key]
                lines.append(row(s, p, key, number(r['observed'], '.12f'), number(r['expected'], '.12f'), number(r['error_mm'], '.4g'),
                                 f"{ix['observed'][:12]}… / {ix['expected'][:12]}…"))
    lines += ['', 'Q3 的期望为 CL891 第五位移组及两格的窗口数与 U；Q4 的闭合期望为组贡献减 σ_G 乘出手贡献。两者数值误差限均为 1e-9 mm。[C01][C02][C06]', '',
              *header('系统', '策略', '组', 'Q3 n 观察/期望', 'Q3 U 观察/期望 mm', 'Q3 误差 mm', 'Q4 V 观察/期望 mm', 'Q4 误差 mm')]
    for s in SYSTEMS:
        for p in POLICIES:
            for group, label in GROUPS.items():
                q3 = result['Q3'][s][p][group]
                a, b = q3['U_mm'], result['Q4'][s]['policies'][p]['V_closure_mm'][group]
                lines.append(row(s, p, label, f"{q3['n']['observed']}/{q3['n']['expected']}", triplet(a),
                                 number(a['error_mm'], '.4g'), triplet(b), number(b['error_mm'], '.4g')))
    lines += ['', *header('系统', '策略', 'Q4 CL247 行 观察/期望', '顺序差异 观察/期望', 'Q4 CL891 出手 观察/期望', '缺少 / 多出 / 重复（期望均 0）')]
    for s in SYSTEMS:
        q = result['Q4'][s]['CL247_rows']
        for p in POLICIES:
            m = result['Q4'][s]['policies'][p]['CL891_membership']
            lines.append(row(s, p, f"{q['observed_rows']}/{q['expected_rows']}", f"{q['mismatches']}/0",
                             f"{m['observed']}/{m['expected']}", f"{m['missing']} / {m['extra']} / {m['duplicates']}"))

    lines += ['', '## 执行、访问与前提清单', '',
              '- 本机 15 项绑定与派发摘要通过。241 于 20:45:55（台北）核对三份代码摘要，均相符。#5646 记录总内存 125 GiB、可用 88 GiB、交换空间 0；GPU 0 与 1 分别为 11107/32607 MiB（100%）与 20551/32607 MiB（28%）。[C01][C07][N01]',
              f'- #5648 在 241 专用新子目录 `/home/thsxw/cl131/cl887_flip_overlap/cl900` 上传并核对六个指定输入及两个执行脚本。CPU 采用 `nice -n 19`，数值线程设为 1。#{terminal} 记录开始 {start}、结束 {end}、退出码 0、用时 {elapsed}、峰值 RSS {rss} kB。开发集访问日志追加第 {access_id} 条。[C08][C09][N01]',
              '- `RESULTS_CL900.json` 的本机与远端摘要一致。`ACCEPTANCE_PLAN.md` 的摘要在替身与实跑前记录。`records/synthetic.txt` 保存替身的观察与期望输出。[C02][C04][C09][C10][C11]', '',
              *header('角色', '文件或范围', '对应内容'),
              row('前提', 'CL900 派发及回执、CL889 和 CL895 裁定、核对纪律 v4、ENVIRONMENT', '定义、授权与验收范围'),
              row('前提', 'CL894 报告及 preread_resolution.py，绑定 v1.2 core.py、report.py、stat_inference.py，241 Dev 特征输入', '既有带路径、行序与窗口权重'),
              row('前提', '本机与远端的 CL247 三个 PER_WINDOW 文件、SUMMARY.json、CL891 逐窗文件与结果 JSON', '收益、位移、组别及存档参照'),
              row('前提', 'SSH #5646、#5648、#5649 各自的 request.txt、stdout.txt、stderr.txt、meta.json', '读数、上传、运行、终态和取回'),
              row('前提', '计算脚本和辅助脚本、验收计划、替身回执和 RESULTS_CL900.json', '计算与验收结果'),
              row('背景', '开发集访问日志第 64、65 条', '访问先例及本次登记'),
              row('工具', 'research-core、SSH 包装器、前置/部署/取回/成稿脚本、提交检查 v5', '操作与留档'),
              row('未打开', '开发集真值、标签表与解锁文件', '派发限制'), '',
              'Codex 手工扫描范围为本会话命令、补丁与 SSH #5646、#5648、#5649 请求定义。远端写入限 CL900 新子目录。无删除、推送或向任何进程发信号。本机写入在任务 exec、包装器日志和派发要求追加的开发集访问日志。未使用子代理。[C01][C08][C09][N01]', '',
              '```claims',
              r'C01 | sha | T5\cl900_excess_over_displacement_bands\DISPATCH_CL900_EXCESS_OVER_DISPLACEMENT_BANDS.md | 0b5035816bd76dac6f3bcbbfed5ea99d18f0189229376760cb4304ba74e3ef75',
              f'C02 | sha | {PREFIX}RESULTS_CL900.json | {sha("RESULTS_CL900.json")}',
              f'C03 | sha | {PREFIX}excess_displacement.py | aa927fb18827f8171be10287d8483adbb57a75df514bb148523c57f039ba3384',
              f'C04 | sha | {PREFIX}records\\synthetic.txt | 78c6f40433b7363a5727c55324c6090177337d92faba795553209650dffb72d8',
              r'C05 | sha | T5\cl247_bias_audit_native_rerank\results\real\out\SUMMARY.json | fa78d9fda529a4f5e709f156696712abba6bd14fb72835e96de590d112465bdc',
              r'C06 | sha | T5\cl891_gain_by_flip_cell\exec\RESULTS_CL891.json | 5e5639ec78d06b3e4bfbed3e45ddb5bc8d867f0aebcb93cf81ce59464a9afa0a',
              rf'C07 | output | {SSH}5646_10.4.42.241\stdout.txt | regex ^2026-12-04T20:45:55\+08:00$ | exactly 1',
              rf'C08 | output | {SSH}5648_10.4.42.241\stdout.txt | regex ^started supervisor pid 1872820$ | exactly 1',
              rf'C09 | output | {SSH}{terminal}_10.4.42.241\stdout.txt | regex ^rc=0$ | exactly 1',
              f'C10 | sha | {PREFIX}ACCEPTANCE_PLAN.md | f8cec7de941ed82c5f48aadd0f331e44a50a76e25552a8ed474e1af87d3295f7',
              f'C11 | sha | {PREFIX}check_plan.py | 02b93820e4b3f0350306808060cc7ca8fdd219d3990008bb0a6e6c586c9731b0',
              'N01 | nocode | 运行记录、报告约定与访问登记', '```']
    with (HERE / 'REPORT_CL900.md').open('x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')


def triplet(check):
    return '/'.join(number(check[key], '.12f') for key in ('observed', 'expected'))


if __name__ == '__main__':
    main(Path(sys.argv[1]), int(sys.argv[2]))
