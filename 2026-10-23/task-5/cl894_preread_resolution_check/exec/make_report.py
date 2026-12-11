import hashlib
import json
import re
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
PREFIX = r'T5\cl894_preread_resolution_check\exec' + '\\'
SSH = r'T5\cl131_post_seed2_tools\phase_b\ssh_log' + '\\'
SYSTEMS = ('20261006', '20261007', '20261008')
F = ('0.20', '0.12', '0.02')
LABELS = {'random': '等概率', 'magnitude': '按 |x_w| 抽取'}


def sha(name):
    return hashlib.sha256((HERE / name).read_bytes()).hexdigest()


def capture(raw, regex):
    return re.search(regex, raw, re.M).group(1)


def row(*cells):
    return '| ' + ' | '.join(map(str, cells)).replace('|x_w|', '∣x_w∣') + ' |'


def header(*cols):
    return [row(*cols), row(*(['---'] * len(cols)))]


def number(x, precision='.8f'):
    return '∞' if x == 'Infinity' else format(x, precision)


def triplet(values, keys):
    return ' / '.join(number(values[k]) for k in keys)


def main(receipt, access_id, ssh_ids):
    data = json.loads((HERE / 'RESULTS_CL894.json').read_text(encoding='utf-8'))
    raw = receipt.read_text(encoding='utf-8')
    terminal = receipt.parent.name.split('_', 1)[0]
    elapsed = capture(raw, r'^\s*Elapsed \(wall clock\) time \(h:mm:ss or m:ss\): (\S+)$')
    rss = capture(raw, r'Maximum resident set size \(kbytes\): (\d+)')
    start, end = (capture(raw, rf'^{k}=(\S+)$') for k in ('started', 'done'))
    opts = data['options']
    lines = [
        '# CL894 读取前解析度测算', '',
        '级别 1 - 开发集已存量与假分组测算，可重算。', 'Action: none', '',
        '## 定义', '',
        '逐窗增量 x_w 为 CL259 存档中 S(F0) 相对 N6(F0) 的总收益差。A 取 S(F0) 出手窗口。G 为 A 中抽出的组，π_G 为 G 的窗口权重和除以 A 的窗口权重和。E_w = x_w·1[w∈G] − π_G·x_w·1[w∈A]，M_w = 2·x_w·1[w∈G] − x_w·1[w∈A]，T_w = x_w·1[w∈A]，X_w = x_w·1[w∉A]。[C01][C02]', '',
        f'窗口权重取 v1.2 `Dev.alpha`。在全部 2,915 个评估窗口上经 `agg3` 聚合为日序列。以默认城市层、{opts["replicates"]:,} 次重抽和种子 {opts["seed"]} 计算登记带；跨系统日序列逐日平均后作带。半宽为上、下端点之差的一半。[C01][C03][C04]', '',
        '每个系统独立抽取 round(f·|A|) 个窗口，每种造法、每个 f 各 200 次。不放回抽样，等概率或以 ∣x_w∣ 作权重。随机数使用 default_rng，种子数组为 [20261204, 系统编号, 造法序号, f 的序号, 次序号]，后三项从 0 起算。百分位采用线性插值。[C01][C04][N01]', '',
        '## 出手窗口与固定量', '',
        *header('系统', 'A 窗口数', 'A 权重和', 'A 内 x_w 非零窗口数'),
    ]
    for s in SYSTEMS:
        c = data['cohort'][s]
        lines.append(row(s, c['acted_windows'], number(c['acted_weight'], '.12f'), c['nonzero_x_in_acted']))
    lines += ['', *header('固定量半宽（mm）', *SYSTEMS, '三系统平均')]
    for n in ('T', 'X'):
        lines.append(row(n, *(number(data['fixed_halfwidth_mm'][n][s]) for s in (*SYSTEMS, 'average'))))
    lines += ['', '## 假分组半宽', '',
              *header('造法', 'f', '量', '三系统平均 P5 / 中位数 / P95（mm）', *(s + ' 中位数' for s in SYSTEMS))]
    for method, label in LABELS.items():
        for f in F:
            for n in ('E', 'M'):
                r = data['samples'][method][f]['metrics'][n]
                lines.append(row(label, f, n, triplet(r['average_halfwidth_mm'], ('p05', 'median', 'p95')),
                                 *(number(r['system_median_halfwidth_mm'][s]) for s in SYSTEMS)))
    lines += ['', '## 等概率假分组', '', *header('f', '量', '三系统平均的带不含 0 次数', '占比')]
    for f in F:
        for n in ('E', 'M'):
            r = data['samples']['random'][f]['metrics'][n]['average_band_excludes_zero']
            lines.append(row(f, n, f"{r['count']} / {r['denominator']}", number(r['fraction'], '.2%')))
    lines += ['', '## 按幅度假分组', '',
              '以收益幅度作为抽样权重所得到的三系统平均点值参照，单位 mm。[C01][C03]', '',
              *header('f', '量', '点值均值', 'P5', 'P95')]
    for f in F:
        for n in ('E', 'M'):
            r = data['samples']['magnitude'][f]['metrics'][n]['average_point_mm']
            lines.append(row(f, n, *(number(r[k]) for k in ('mean', 'p05', 'p95'))))

    lines += ['', '## 核对', '',
              '- Q1。入口及实际使用的代码定义扫描，禁止项观察 `[]`、期望 `[]`；加入一处真值对象调用的反例被检出。实际调用为 `Dev` 的特征输入、`agg3`、`Options` 和绑定统计模块。输入含存档收益和特征，不含真实位移分组或动作格。未构造 Reporter、未打开真值、解锁文件或标签表。[C02][C04][C05][N01]',
              '- Q2。未分组 K6 增量的 value、low、high 与 CL259 存档对账，绝对误差上限 1e-9 mm。重抽索引的观察和期望完整 SHA 均在 JSON 的 Q2 中。[C01][C03][C06]', '',
              *header('系统', '量', '观察值（mm）', 'CL259 期望（mm）', '绝对误差（mm）', '重抽索引摘要比较')]
    for s in (*SYSTEMS, 'average'):
        q = data['Q2'][s]
        ix = q['bootstrap_index_sha256']
        for k in ('value', 'low', 'high'):
            v = q[k]
            lines.append(row(s, k, number(v['observed'], '.12f'), number(v['expected'], '.12f'),
                             number(v['error_mm'], '.4g'), f"{ix['observed'][:12]}… / {ix['expected'][:12]}…"))
    lines += ['', 'Q3 顺序与 Dev 窗口表逐行比较。Q4 日序列闭合误差上限 1e-9 mm；组大小由下表各系统的 f 与出手窗口数确定。每个系统核对 1,200 次初始抽组。[C01][C03][C04]', '',
              *header('系统', 'Q3 行数 观察/期望', 'Q3 顺序差异 观察/期望', 'Q4 日数', 'Q4 日最大误差（mm）', 'Q4 初始抽组 观察/期望', '越出 A / 大小不符（期望 0 / 0）')]
    for s in SYSTEMS:
        q3, q4 = data['Q3'][s], data['Q4'][s]
        lines.append(row(s, f'{q3["observed_rows"]} / {q3["expected_rows"]}', f'{q3["mismatches"]} / 0', q4['days'],
                         number(q4['daily_max_error_mm']['observed'], '.4g'), f'{q4["groups_checked"]} / 1200',
                         f'{q4["out_of_A_members"]} / {q4["size_mismatches"]}'))
    lines += ['', 'Q5 重算每场景前五次，抽组成员与各系统及三系统平均的 E、M 半宽逐位比较。首次与重算的完整摘要见 JSON 的 Q5。[C01][C03][C04]', '',
              *header('造法', 'f', *(s + ' 组大小' for s in SYSTEMS), 'Q5 重放相同 观察/期望', '首次 / 重放摘要')]
    for method, label in LABELS.items():
        for f in F:
            sizes = data['samples'][method][f]['group_sizes']
            r = data['Q5'][method][f]
            lines.append(row(label, f, *(sizes[s] for s in SYSTEMS), f"{r['members_and_halfwidth_equal']} / {r['expected_equal']}",
                             f"{r['original_sha256'][:12]}… / {r['replayed_sha256'][:12]}…"))

    lines += ['', '## 执行、访问与前提', '',
              '- 初版 CL894 将本机 v1.0 `core.py` 与 241 v1.2 路径绑定到一起，SSH #5603 实测摘要有差异，当时于上传前停下。CL895 改绑为 CL259 原真实配置所用 v1.2 摘要，沿用 #5603 唯读核对。[C01][C02][C07][C08][N01]',
              f'- SSH #5607 在 241 新建 `/home/thsxw/cl131/cl887_flip_overlap/cl894`，上传四份 CL259 输入并核对摘要。使用 CPU、`nice -n 19`、数值线程设为 1。#{terminal} 的终态为开始 {start}、结束 {end}、退出码 0、墙钟 {elapsed}、峰值常驻内存 {rss} kB。开发集访问日志追加第 {access_id} 条。[C09][C10][N01]',
              '- `RESULTS_CL894.json` 为摘要一致的可读结果。`preread_resolution.py` 为计算入口，`check_plan.py` 为替身检查，`ACCEPTANCE_PLAN.md` 的摘要在首次替身和实跑前记录。[C03][C04][C05][C11][C12]', '',
              *header('角色', '文件或范围', '对应内容'),
              row('前提', 'CL894 派发与回执、CL895 裁定与回执、CL889 裁定、核对纪律 v4、ENVIRONMENT', '定义、授权、核对、停止及绑定更正'),
              row('前提', 'CL891 报告、CL894 未通过的初次前置记录、CL259 真实运行配置', '任务依据、初次停止及 v1.2 绑定'),
              row('前提', '本机和 241 专用子目录的三个 CL259 PER_WINDOW 文件与 SUMMARY.json', '逐窗增量与 Q2 参照，本机完成文件摘要与汇总结构核对 [C01][C06]'),
              row('前提', '本机代码副本和 241 v1.2 下的 cl162/core.py、cl162/report.py、inputs/stat_inference.py；241 特征目录 Dev 输入', '窗口与日权重、默认参数、统计注册入口'),
              row('前提', f'SSH {ssh_ids} 的 request.txt、stdout.txt、stderr.txt、meta.json', '唯读前置、上传、命令、进度、终态及取回原文'),
              row('前提', 'preread_resolution.py、ACCEPTANCE_PLAN.md、check_plan.py、records/synthetic.txt、RESULTS_CL894.json', '执行与验收数值'),
              row('背景', '开发集访问日志的 CL891 先例及本次条目', '只读已有结果登记'),
              row('工具', 'research-core、SSH 包装器、前置/部署/读回/成稿脚本、提交检查 v5', '执行、留档与检查'),
              row('未打开', '开发集真值、解锁文件、标签表及真实翻模态或位移逐窗文件', '派发限制'), '',
              f'Codex 手工扫描覆盖本会话命令、补丁和 SSH {ssh_ids} 的请求定义。远端写入限 CL894 新子目录，无删除、推送、外部进程信号。计算及记录写入本机 exec、SSH 包装器日志和派发要求追加的开发集访问日志。未使用子代理。[C02][C09][N01]', '',
              '```claims',
              r'C01 | sha | T5\cl894_preread_resolution_check\DISPATCH_CL894_PREREAD_RESOLUTION_CHECK.md | 11df17139359123cb49a87eaee214654c8fe5e646c356c85c7a96c5e91e6c706',
              r'C02 | sha | T5\cl895_cl894_ruling_core_binding\RULING_CL895_CL894_CORE_BINDING.md | c5373ff00ca4670c5c5bf5bd7228d152c46a7af7dd8442a2bbb8e6fd3205dddb',
              f'C03 | sha | {PREFIX}RESULTS_CL894.json | {sha("RESULTS_CL894.json")}',
              f'C04 | sha | {PREFIX}preread_resolution.py | 55805c2e72b11ce01a4cd48d49d7e6536678b6dd542b378eda09fbe77eb11e5d',
              f'C05 | sha | {PREFIX}records\\synthetic.txt | fb0fe05ac73396b155f4c251ec938889ad9b6ca5226a2f1b1e09559be76cf58f',
              r'C06 | sha | T5\cl259_direction_prior_selection_controls\results\real\out\SUMMARY.json | 937d30047be19ca1a91f6667b22bad515cd0ce3e533841651dec1338ad50361b',
              f'C07 | sha | {PREFIX}STOP_CL894_REMOTE_CORE_DIGEST.md | c171afbe276eccbbf3050de3def68b6e71f8b96de3282358005795a97f4fd8c4',
              r'C08 | output | T5\cl259_direction_prior_selection_controls\code\config_real.json | regex 933547dfeb81e5cd035ca8416772cae0f255fd37bece3e6b106a4d9cad1b6a60 | exactly 1',
              rf'C09 | output | {SSH}5607_10.4.42.241\stdout.txt | regex ^started supervisor pid 3870712$ | exactly 1',
              rf'C10 | output | {SSH}{terminal}_10.4.42.241\stdout.txt | regex ^rc=0$ | exactly 1',
              f'C11 | sha | {PREFIX}ACCEPTANCE_PLAN.md | ee5aab118db86fe2686e67782c4e3d35e2c4f7407d1d8cb4212c492add93daaf',
              f'C12 | sha | {PREFIX}check_plan.py | db4fec029cc92367565d1892486f80fc7b47240629dbc32c357f4243c1b97f0e',
              'N01 | nocode | 累计操作、报告约定及访问登记', '```']
    with (HERE / 'REPORT_CL894.md').open('x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')


if __name__ == '__main__':
    main(Path(sys.argv[1]), int(sys.argv[2]), sys.argv[3])
