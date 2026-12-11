import hashlib
import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
PREFIX = r'T5\cl949_heldout_v1_1_scripts\exec' + '\\'
LOG = r'T5\cl131_post_seed2_tools\phase_b\ssh_log' + '\\'
R1 = json.loads((HERE / 'R1.json').read_text(encoding='utf-8'))
P1, R2 = [json.loads(line) for line in (HERE / 'records/R2_local.jsonl').read_text(encoding='utf-8').splitlines()]


def sha(name):
    return hashlib.sha256((HERE / name).read_bytes()).hexdigest()


def row(*values):
    return '| ' + ' | '.join(map(str, values)) + ' |'


def header(*columns):
    return [row(*columns), row(*(['---'] * len(columns)))]


def pair(c):
    if 'error' not in c:
        return f'{c["observed"]} / {c["expected"]}'
    return f'{c["observed"]:.12f} / {c["expected"]:.12f}'


def main():
    r2 = R2['checks']
    runtime = (HERE / 'records/R2_local.runtime.txt').read_text(encoding='utf-8-sig')
    local_elapsed = re.search(r'elapsed=(\S+) rc=0', runtime).group(1)
    base = ['# CL949 留出登记 v1.1 脚本与演练交付', '',
            '级别 1 - 脚本及可复跑演练。', 'Action: none', '',
            '## 管辖与边界', '',
            '按 CL949 与 CL950 v2，四个生产文件覆盖 M1–M5。`INTERFACE.md` 列输入、格式、调用顺序及标签前边界；验收计划登记生产和演练脚本 SHA-256。交付范围为脚本与演练，R1 使用开发集存档，R2 使用合成数据。未连接 7b 入口、未读取标签或留出集。[C01][C02][C03][C04][N01]', '',
            'M5 日级入口与冻结 v1.0 §4.2 的引用相符。v1.0 引用的历史报告器按派发 C10 的 SHA 校验 `stat_inference.py`，本次 241 唯读核对与该版本一致。双向聚类按 v1.0 §4.3：车辆、日期、车日分量分别修正；新增双带量的最大修正分量不大于零时记聚类带不可用。[C05][C06][C07][C08][N01]', '',
            '## R1 与 P2 开发集对账', '',
            '未修正基线 S-PI-med 的位移最高组。数字均是观察 / CL900 期望。贡献、V′ 与日级带端点单位为 mm，几何容差为 1e-6 mm。[C02][C09]', '',
            *header('系统', '窗数', 'π′', 'σ′', '组贡献', '出手贡献', 'V′', '日带下端', '日带上端')]
    for s, c in R1['comparisons'].items():
        base.append(row(s, *(pair(c[k]) for k in ('n', 'pi', 'sigma', 'group_U', 'acted_U', 'point_mm', 'low_mm', 'high_mm'))))
    base += ['', *header('系统', '组收益/位移', '出手收益/位移', '重抽索引观察 / 期望', '聚类带可用状态与原因', '第一条约束违反数 观察/期望')]
    for s, c in R1['comparisons'].items():
        cl = R1['cluster'][s]
        geom = R1['first_constraint'].get(s)
        base.append(row(s, *(pair(c[k]) for k in ('group_per_mm', 'acted_per_mm')),
                        f"{c['bootstrap_sha256']['observed'][:12]}… / {c['bootstrap_sha256']['expected'][:12]}…",
                        '可用，原因空' if cl['usable'] else ' / '.join(cl['reasons']), pair(geom) if geom else '三系统分别检查'))
    values = [c[k]['error'] for c in R1['comparisons'].values() for k in ('group_U','acted_U','point_mm','low_mm','high_mm')]
    ratios = [c[k]['error'] for c in R1['comparisons'].values() for k in ('pi','sigma','group_per_mm','acted_per_mm')]
    base += ['', f'贡献、点值和日带端点的最大绝对差为 {max(values):.5g} mm，容差 1e-9 mm。份额与效率对照的最大绝对差为 {max(ratios):.5g}，容差 1e-12。各层级完整摘要见 `R1.json`。改用窗口等权及将等于分点的窗口归上组，均被替身对照检出。[C02][C09][C10]', '',
             *header('平均行量', 'v1.1 登记口径', 'R1 CL900 对照口径', 'CL900 期望')]
    formal, legacy = R1['v1_1_average'], R1['CL900_average_ratios']
    base.append(row('窗口数', ' / '.join(str(c['windows']) for c in formal['counts']), R1['comparisons']['average']['n']['observed'], R1['comparisons']['average']['n']['expected']))
    for k in ('pi', 'sigma', 'group_per_mm', 'acted_per_mm'):
        base.append(row(k, f'{formal[k]:.15f}', f'{legacy[k]:.15f}', f'{R1["comparisons"]["average"][k]["expected"]:.15f}'))

    base += ['', '## R2 验收与边界', '',
             'P1 源码扫描禁项观察为空、期望为空，插入真值对象构造的替身返回该调用。241 首轮扫描了 v1.2 实际代码，修正后的本机替身复用相同统计摘要；Dev 所用定义与 v1.2 对照依据 CL895。[C06][C10][C11][N01]', '',
             *header('核对', '通过情形观察 / 期望', '故障情形观察 / 期望')]
    names = {'1': '反向取同样大小的小位移组', '2': '在 N6 弃权窗给 S 误加非零步', '3': '一个假组置入 A 外窗口',
             '4': '用窗等权替代录制权重', '5': '选中动作误取相邻行', '7': 'V″ 误用 σ′'}
    for k, label in names.items():
        base.append(row(k, f'{r2[k]["valid"]} / True', f'{label}，{r2[k]["mutated"]} / False'))
    normal, zero = r2['6']['observed'], r2['6']['zero_denominator']
    base += ['', f'第 3 项同序重算 {r2["3"]["draws"]} 组，成员逐组相同。空 A 时第 1–3 项观察均为通过，期望均为通过。第 6 项有 {normal["draws"]} 次抽取、{normal["finite_bands"]} 条有限带，其中不含 0 的比例 {normal["excludes_zero_fraction"]:.2%}。零分母替身有 {zero["draws"]} 次抽取、{zero["finite_bands"]} 条有限带，比例观察 NA、期望 NA。[C02][C10]', '',
             'P4 可读边界在正常和全弃权两份替身上均为单一布尔位；stdout、stderr 分别观察 0 字节、期望 0 字节，私有件字段与计划一致。对已存公开回执的单项反例加入成员数字段，布尔接口核对观察失败、期望失败。[C03][C10][C15][C16][N01]', '',
             'P5 三项共用一份相同签名的索引束，完整摘要记录在 `records/R2_local.jsonl`。独立流首束与程序束相同，先推进的替身随机流产生不同摘要。最大修正分量为零时聚类带观察不可用、期望不可用，原因是最大修正分量非正。[C07][C10]', '',
             'P6 开发集第一条约束的违反数三系统均为 0。合成两条约束在 1e-6 mm 容差下为 0 / 0，动作错一行时为 1 / 0。三个算式的观察与期望如下，逐项容差 1e-9 mm。[C01][C09][C10]', '',
             *header('合成量', '观察（mm）', '期望（mm）', '绝对差（mm）')]
    for k, d in r2['7']['values'].items():
        base.append(row(k, f'{d["observed"]:.12f}', f'{d["expected"]:.12f}', f'{abs(d["observed"]-d["expected"]):.4g}'))
    base += ['', '## 执行记录与前提清单', '',
             f'- 241 资源及绑定查询 SSH #5657。#5658 上传绑定存档到新目录并开启首轮；#5659 的 R2 退出码为 1，原因为替身读取了错误比例字段名。生产模块不改，修正版仅校正字段名，原回执保留。含重传的重试由自动审批拒绝。修正 R2 改在本机仅用合成数据完成，耗时 {local_elapsed}，退出码 0。[C10][C11][C12][N01]',
             '- SSH #5660 以 241 已存在的输入单独启动 R1。#5661 核进度；#5662 取回退出码 0，墙钟 31.69 秒，峰值常驻内存 179804 kB，结果本机／远端摘要相符。开发集访问日志追加第 66 条。[C09][C13][C14][N01]', '',
             *header('角色', '文件和范围', '用途'),
             row('前提', 'CL949、CL950 与回执、停止记录、v4 核对纪律、CL889/CL895', '范围、故障处置、R1 与 R2 验收口径'),
             row('前提', 'v1.1 版本页和补充、v1.0 §1、§4、§11 及 Stage 2 §218、§247', '组定义、私有件、两种带、统计入口'),
             row('前提', 'CL900 原报告、计算入口、结果、统计加载器；241 特征与冻结 v1.2 代码', 'R1 参照、窗口排序、权重和带'),
             row('前提', '241 专用目录的三份 CL247 逐窗存档、CL891 逐窗位移与 CL900 JSON', 'R1 开发集来源'),
             row('前提', 'SSH #5657、#5658、#5659、#5660、#5661、#5662 的 request、stdout、stderr、meta', '资源、输入身份、失败与终态'),
             row('前提', '生产脚本、接口、两份验收计划、R1.json、R2_local.jsonl', '脚本身份和观察与期望量'),
             row('工具', 'research-core、SSH 包装器、前置／部署／单独启动／读回／成稿脚本、提交检查 v5', '运行及记录'),
             row('未打开', '留出数据、清单、动作、结果、真值、标签表和解锁文件', '派发约束'), '',
             'Codex 手工扫描本会话命令和补丁、所列 SSH 请求定义。写入限本机任务目录、包装器日志和派发要求的访问日志追加，以及 241 任务新目录。在执行前置或演练时没有操作其他进程。未使用子代理。[C01][C11][C13][N01]', '',
             '```claims',
             r'C01 | sha | T5\cl949_heldout_v1_1_scripts\DISPATCH_CL949_HELDOUT_V1_1_SCRIPTS.md | 613dc5a4a7d40fa95926d73d4f548daf2babea305969609a2137344dfd0e7c6f',
             r'C02 | sha | T5\cl950_keyan2_supplement_cl949_r1_p3\SUPPLEMENT_CL950_TO_CL949_R1_AND_P3_v2.md | 6975eac835b558d57bb6471d3500d93f7a6b0dd7ddeaef09e2d5dec6396f73b0',
             f'C03 | sha | {PREFIX}INTERFACE.md | {sha("INTERFACE.md")}',
             f'C04 | sha | {PREFIX}ACCEPTANCE_PLAN.md | 1427bf73ae18b2e676ed8e8331b12294fba6282df7d16bd61f95bbe84bc36674',
             r'C05 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 103 | contains "cl162_policy_pipeline_code/code/cl162/report.py"',
             r'C06 | sha | T5\cl895_cl894_ruling_core_binding\RULING_CL895_CL894_CORE_BINDING.md | c5373ff00ca4670c5c5bf5bd7228d152c46a7af7dd8442a2bbb8e6fd3205dddb',
             r'C07 | sha | T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py | f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df',
             rf'C08 | output | {LOG}5657_10.4.42.241\stdout.txt | regex ^f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df  .*/stat_inference\.py$ | exactly 1',
             f'C09 | sha | {PREFIX}R1.json | 2f5be56b3cf6c4811b959b43f76adf174b748bb12ccc4167b1194d7432cc6646',
             f'C10 | sha | {PREFIX}records\\R2_local.jsonl | 12fa5c7180245edcd30df81906773931208d367e9ca86e0d37bbf2484612afb1',
             rf'C11 | output | {LOG}5659_10.4.42.241\stdout.txt | regex ^KeyError: .fraction.$ | exactly 1',
             f'C12 | sha | {PREFIX}ACCEPTANCE_PLAN_R2_REPAIR.md | 269da3f56d676cf933f5a3e765b6e18182c9e1bbdd009fb1b2188c030774c941',
             rf'C13 | output | {LOG}5660_10.4.42.241\stdout.txt | regex ^started R1 supervisor pid 986430$ | exactly 1',
             rf'C14 | output | {LOG}5662_10.4.42.241\stdout.txt | regex ^rc=0$ | exactly 1',
             f'C15 | sha | {PREFIX}check_boundary_receipt.py | 91b462024644fcab311040649f67e886d90a08c152749bcc69bbfe5163e2d1e2',
             f'C16 | sha | {PREFIX}records\\P4.txt | cc3a0887eb1d664ec0a540061c48ea014022b59e076d7392a27aab18ca294030',
             'N01 | nocode | 运行、访问与交付记录', '```']
    with (HERE / 'REPORT_CL949.md').open('x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(base) + '\n')


if __name__ == '__main__':
    main()
