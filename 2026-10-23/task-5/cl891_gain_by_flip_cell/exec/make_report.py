import hashlib
import json
import re
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
PREFIX = r'T5\cl891_gain_by_flip_cell\exec' + '\\'
SSH = r'T5\cl131_post_seed2_tools\phase_b\ssh_log' + '\\'
CELLS = ('11', '10', '01', '00')
METRICS = ('U', 'U_switch', 'U_within')
POLICIES = ('S-PI-med', 'S-PI-mean')


def sha(name):
    return hashlib.sha256((HERE / name).read_bytes()).hexdigest()


def capture(raw, regex):
    return re.search(regex, raw, re.M).group(1)


def row(*cells):
    return '| ' + ' | '.join(map(str, cells)) + ' |'


def header(*cols):
    return [row(*cols), row(*(['---'] * len(cols)))]


def number(value, fmt='.8f'):
    return 'NA' if value is None else format(value, fmt)


def pct(value):
    return number(value, '.5%')


def main(receipt, access_id, ssh_ids):
    data = json.loads((HERE / 'RESULTS_CL891.json').read_text(encoding='utf-8'))
    systems = data['systems']
    including_average = {**systems, '三系统平均': data['system_mean']}
    raw = receipt.read_text(encoding='utf-8')
    terminal = receipt.parent.name.split('_', 1)[0]
    elapsed = capture(raw, r'^\s*Elapsed \(wall clock\) time \(h:mm:ss or m:ss\): (\S+)$')
    rss = capture(raw, r'Maximum resident set size \(kbytes\): (\d+)')
    start = capture(raw, r'^started=(\S+)$')
    end = capture(raw, r'^done=(\S+)$')
    lines = [
        '# CL891 按翻模态四格与位移五组分解兑现收益', '',
        '级别 1 - 开发集描述量，可按绑定输入重算。', 'Action: none', '',
        '## 定义', '',
        '以 S0 最高概率模态 k0 为基准，A 表示所选动作的 Top-1 距离最近的 S0 原生模态 m 与 k0 不同，B 表示所选动作最高概率编号 kB 与 k0 不同。各均按最小编号处理并列。d_m、d_0、d_B 是该 Top-1 到 S0 的 m、k0、kB 模态的前 30 帧 x、y ADE，单位 mm。四格 `11`、`10`、`01`、`00` 分别表示两个定义都翻、只 A、只 B、都不翻。[C01][C02]', '',
        '窗口权重为全体车辆日数、当天录制数、该录制窗口数之积的倒数，使用全部 2,915 个评估窗口。四格和位移组贡献为组内权重乘以逐窗量之和，组外记 0。Dsw、Din 与 U_w 来自已存 CL247 逐窗表。[C01][C02]', '',
        '每个系统和策略分别以出手窗口的 d_0 计算线性 20%、40%、60%、80% 分点；等于分点的窗口归较低组。上下界由最小值、分点和最大值给出。三系统平均行对对应组的窗口数、权重、贡献和分组界分别取算术平均。比例用平均分子除以平均分母。NA 表示分母为零。[C01][C02][N01]', '',
        '## 四格收益', '',
        *header('系统', '策略', '格', '窗口数', '出手权重占比', 'U_w（mm）', 'Dsw（mm）', 'Din（mm）', 'U_w 占比'),
    ]
    for system, results in including_average.items():
        for policy in POLICIES:
            for c in CELLS:
                r = results[policy]['cells'][c]
                lines.append(row(system, policy, c, number(r['n'], '.3f') if system == '三系统平均' else r['n'],
                                 pct(r['acted_weight_share']), *(number(r[m]) for m in METRICS), pct(r['U_share'])))
    lines += ['', '## 位移五组', '',
              *header('系统', '策略', '组', '窗口数', '下界 mm', '上界 mm', 'U_w（mm）', 'U_w 占比', *CELLS)]
    for system, results in including_average.items():
        for policy in POLICIES:
            for j, r in enumerate(results[policy]['quintiles'], 1):
                counts = [r['n'], *(r['cells'][c] for c in CELLS)]
                formatted = [number(n, '.3f') for n in counts] if system == '三系统平均' else counts
                lines.append(row(system, policy, j, formatted[0], number(r['lower_mm']), number(r['upper_mm']),
                                 number(r['U']), pct(r['U_share']), *formatted[1:]))
    lines += ['', '## 验收', '',
              '- Q1。计算脚本和导入的 CL887 读取模块的禁项均为观察 `[]`、期望 `[]`。给任一模块增加禁用调用，替身均返回该调用。程序输入调用点指向已绑定的逐窗、汇总、窗口索引和账本文件。逐窗交付字段经取回脚本核对，见 `WINDOWS_CL891.csv`。[C03][C04][C05][C06][N01]', '',
              *header('系统', '策略', 'Q2 量', '观察（mm）', 'CL247 期望（mm）', '绝对误差（mm）', '容差（mm）')]
    for system, results in systems.items():
        for policy in POLICIES:
            for metric in METRICS:
                r = results[policy]['checks']['Q2'][metric]
                lines.append(row(system, policy, metric, number(r['observed'], '.12f'), number(r['expected'], '.12f'),
                                 number(r['error_mm'], '.4g'), number(r['tolerance_mm'], '.1g')))
    lines += ['', 'Q3 的四格顺序为 11、10、01、00，参照来自 CL887。Q4 比较出手总数与两种分组总数，收益对账的容差为 1e-9 mm。[C02][C07]', '',
              *header('系统', '策略', 'Q3 观察', 'Q3 期望', 'Q4 四格数', 'Q4 五组数', 'Q4 期望出手数', 'Q4 五组 U_w', 'Q4 四格 U_w', 'Q4 绝对误差')]
    for system, results in systems.items():
        for policy in POLICIES:
            c = results[policy]['checks']
            q4 = c['Q4']
            lines.append(row(system, policy, *(' / '.join(str(c['Q3'][key][i]) for i in CELLS) for key in ('observed', 'expected')),
                             q4['cell_n'], q4['quintile_n'], q4['expected_n'], number(q4['U']['observed'], '.12f'),
                             number(q4['U']['expected'], '.12f'), number(q4['U']['error_mm'], '.4g')))
    lines += ['', '## 执行、产物与访问记录', '',
              '- 原派发与旁置 CLAIMS 摘要相符、回执末行为 PASS。本机 11 项摘要和执行绑定均相符，未见与派发理由矛盾的证据。SSH #5579 重核 13 项远端输入摘要，全部与绑定值相符。241 于 18:28:57 台北时间有 125 GiB 总内存、77 GiB 可用，无交换空间。GPU 0 为 11972/32607 MiB、利用率 100%，GPU 1 为 20551/32607 MiB、利用率 39%。[C01][C08][N01]',
              f'- SSH #5580 启动 `/home/thsxw/cl131/cl887_flip_overlap/cl891` 的新进程，CPU，`nice -n 19`，数值线程 1。#{terminal} 记录开始 {start}、结束 {end}、退出码 0、墙钟 {elapsed}、峰值 RSS {rss} kB。逐窗输入读取记录追加于开发集访问日志第 {access_id} 条。没有真值读取。[C09][C10][N01]',
              '- `RESULTS_CL891.json` 为机器可读结果，`WINDOWS_CL891.csv` 为逐窗标识、格和三项距离。两个文件的本机摘要与远端一致。取回检查覆盖字段、唯一窗口键与系统×策略×四格的行数。[C02][C06][C10][N01]',
              '- `gain_by_flip_cell.py` 是计算入口，`count_overlap_r2.py` 与 CL887 已验收版本逐字相同。`ACCEPTANCE_PLAN.md` 记录 Q1 至 Q4 的期望与反例，摘要于首次替身和生产执行前读出。`records/synthetic.txt` 留有逐项观察值和期望值。[C03][C04][C05][C11]', '',
              '## 前提清单', '',
              *header('角色', '文件或范围', '对应内容'),
              row('前提', 'CL891 派发及 CLAIMS、核对纪律 v4、ENVIRONMENT、CL889 裁定', '范围、访问、可执行条件与验收'),
              row('前提', 'CL887 派发 r2、结果报告、已验收计算脚本、RESULTS_CL887.json', 'A/B 定义、行绑定、分片读取、Q3 参照与输入摘要'),
              row('前提', 'CL247 SUMMARY.json 与三个 PER_WINDOW CSV 的绑定副本和 241 文件', '本机摘要及汇总结构；241 用作 Q2 参照及逐窗收益和所选行来源'),
              row('前提', '241 三个账本的 HEADER.json、LEDGER.jsonl 和其中定位的 w/*.npz；特征目录的 eval_windows.csv、windows_index.csv、index_oi.npy', '窗口日和录制、行索引、预测。分片逐窗校验 SHA'),
              row('前提', '计算脚本、验收计划、records/synthetic.txt、RESULTS_CL891.json、WINDOWS_CL891.csv', '实算与交付验收'),
              row('前提', f'SSH {ssh_ids} 的 request.txt、stdout.txt、stderr.txt、meta.json', '原始命令、时间、资源、进度、终态、取回'),
              row('背景', '开发集访问日志第 62 条和本次新增条目', '访问记录先例和本次查阅'),
              row('工具', 'research-core、SSH 包装器、preflight.sh、deploy.sh、readback.sh、取回和成稿脚本、提交检查 v5', '运行、传输、检查和留档'),
              row('未打开', '开发集 H5、真值对象、解锁文件和标签表', '受派发约束'), '',
              f'Codex 手工扫描覆盖本会话命令及补丁、SSH {ssh_ids} 请求原文。远端写入限 CL891 新子目录。没有删除目标、对外推送或向进程发信号。本机写入在任务 exec、包装器自身日志目录、派发要求追加的开发集访问日志。子代理使用数为 0。[C01][C09][N01]', '', '```claims',
              r'C01 | sha | T5\cl891_gain_by_flip_cell\DISPATCH_CL891_GAIN_BY_FLIP_CELL.md | bb02a029af2ef7a7fb7ff3d170438e22ce00aa492d8c9e2d42b3fb4e6849e7f1',
              f'C02 | sha | {PREFIX}RESULTS_CL891.json | {sha("RESULTS_CL891.json")}',
              f'C03 | sha | {PREFIX}gain_by_flip_cell.py | a564ac9a08e919c1f59e1c801f24df50d7534496f7f6166afbfa43e0b35c7200',
              f'C04 | sha | {PREFIX}count_overlap_r2.py | 4174ed2ef40abea80bb04ebd6af9ec14a08c0e52aadf38ee1b5fc9b1b46588c7',
              f'C05 | sha | {PREFIX}records\\synthetic.txt | 440296afb82dd6d208c6d2f578d88416d4b7db3036191885057fe296636f3c7c',
              f'C06 | sha | {PREFIX}WINDOWS_CL891.csv | {sha("WINDOWS_CL891.csv")}',
              r'C07 | sha | T5\cl887_flip_definition_overlap_count\exec\RESULTS_CL887.json | 7a401191eda5417f59a59c6d480bece55e73bd08a382fceaafb546a0742be210',
              rf'C08 | output | {SSH}5579_10.4.42.241\stdout.txt | regex ^2026-12-04T18:28:57\+08:00$ | exactly 1',
              rf'C09 | output | {SSH}5580_10.4.42.241\stdout.txt | regex ^started supervisor pid 2541578$ | exactly 1',
              rf'C10 | output | {SSH}{terminal}_10.4.42.241\stdout.txt | regex ^rc=0$ | exactly 1',
              f'C11 | sha | {PREFIX}ACCEPTANCE_PLAN.md | f341caa04dbbb826f6ada684b1ed6601b68df14aaa641809614fd2145955c0ce',
              'N01 | nocode | 操作范围、交付约定及执行记录', '```']
    with (HERE / 'REPORT_CL891.md').open('x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')


if __name__ == '__main__':
    main(Path(sys.argv[1]), int(sys.argv[2]), sys.argv[3])
