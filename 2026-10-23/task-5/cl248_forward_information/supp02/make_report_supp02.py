"""Render REPORT_CL248_SUPP02.md from supp02/results/out/SUPP02.json; append access-log entry 37."""
import hashlib
import json
import os

D = os.path.dirname(os.path.abspath(__file__))
TOP = os.path.dirname(D)
LOG = os.path.join(TOP, '..', 'cl149_seed2_usability_gate', 'DEV_TRUTH_ACCESS_LOG.md')
SYS = ('20261006', '20261007', '20261008')
GROUPS = [
    ('1', '额外前向相对 S0 原生模态', ['CG|F3 - CG|F1', 'CG|F2 - CG|F1', 'S|F3 - S|F1', 'S|F2 - S|F1', 'C|F3 - C|F1']),
    ('2', '相对耦合调参的 F0', ['CG|F1 - CGc|F0', 'S|F1 - Sc|F0', 'S|F3 - Sc|F0', 'CG|F3 - CGc|F0']),
    ('3', '耦合调参下的执行器与门槛', ['CGc|F0 - Cc|F0', 'Sc|F0 - CGc|F0']),
    ('4', '跨用法', ['CG|F1 - S|F3', 'CG|F1 - Sc|F0']),
]


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def q(x):
    v = x['value']
    b = x.get('band') or {}
    bs = '[%.3f, %.3f]' % (b['low'], b['high']) if b.get('usable') else '不可用'
    return '%.3f %s' % (v, bs)


def main():
    S = json.load(open(os.path.join(D, 'results', 'out', 'SUPP02.json'), encoding='utf-8'))
    CK = json.load(open(os.path.join(D, 'results', 'out', 'SUPP02_CHECKS.json'), encoding='utf-8'))
    P = S['pairs']
    o = []
    w = o.append
    w('# REPORT_CL248_SUPP02：由已存的逐窗总收益补算的配对差（事后追加）\n')
    w('**事后追加**：本报告的 13 组配对差与集中度，是审查方看过 CL248 结果之后提出的，不是规格 v1.1（`c9493dc0…`）的主量。没有改任何定义，没有重新调参，没有重跑 CL248；CL248 的报告与输出未改。\n')
    w('- 派发 `PROMPT_CL248_SUPPLEMENT_02_posthoc_pairs.md`，本机实测 `35ec3ac518e4167595e00b8d371cc5836ce84c8a3fb172eec67ad1451df8ab0e`，与用户消息一致。执行方 Claude Code（做 CL248 的同一会话），2026-11-18 00:1x–00:3x（+08:00）。没有使用多代理编排。')
    w('- 本报告只给数字与核对，不解读。单位 mm。')
    w('- **没有读真值**：没有构造 `H5Truth`，没有调用 `check_split`，没有打开 dev H5。**也没有打开标签表**，理由见第 3 节。')
    w('- 241 只写新建目录 `/home/thsxw/cl131/cl248_fwdinfo/supp02/`（启动脚本先 `test -e` 确认不存在）。只用 CPU：`nice -n 19`，线程 4；先 `nvidia-smi`；没有碰任何进程，没有用 `sudo`。只连 241，SSH 经 `phase_b/ssh_log.py`（BatchMode，密钥），本补充只用 #401 一次调用（部署、运行、取回）。')
    w('- 输入路径说明：派发写的是 `cl248_fwdinfo/v2/real/out/`。CL248 真实运行的输出实际在 `cl248_fwdinfo/real/out/`，`v2/` 只放代码。三个文件以 `SHA256SUMS_CL248.txt` 中的 SHA 认定，运行前逐个核对，全部一致。\n')
    w('## 1. 配对差（13 组）\n')
    w('每个系统：`cl244_run.paired(rep, ua, ub)` = `rep.mean_q(ua − ub)`（逐窗差 → 三级聚合 → 逐日序列 → 名义 98.75% 带）。三系统平均：`rep.average`，即逐日三系统平均序列再做带。与 CL248 同一代码。\n')
    w('| 组 | 配对差 | 三系统平均 | ' + ' | '.join(SYS) + ' |')
    w('|---|---|---|' + '---|' * len(SYS))
    for g, title, labs in GROUPS:
        for lab in labs:
            w('| %s（%s） | %s | %s | %s |' % (g, title, lab.replace('|', '\\|'), q(P['average'][lab]['1_U']),
                                             ' | '.join(q(P['systems'][s][lab]['1_U']) for s in SYS)))
    w('\n列名照 CL248 `PER_WINDOW_TOTALS_s*.csv`：`C|Fj`、`CG|Fj`、`S|Fj` 为解耦调参的各臂；`Cc|F0`、`CGc|F0`、`Sc|F0` 为 F0 在 CL245 耦合调参下的附报臂。\n')
    w('## 2. 集中度（只用 `CG|F1 − baseline` 的逐窗差）\n')
    w('每窗的"贡献" = 三级聚合权重 α_w（v1.2 `Dev.alpha`）× 逐窗差。某天的贡献 = 该天各窗贡献之和，全部天的贡献之和即三级均值。去掉若干天后的值，是在其余天上做三级均值（各天的日值不变，日等权，与 `agg3(dev, d, keep)` 相同）。不列窗口或天的标识，不给带。\n')
    w('| 量 | ' + ' | '.join(SYS) + ' |')
    w('|---|' + '---|' * len(SYS))
    C = S['concentration']
    for key, lab, fmt in (('windows_nonzero', '差值非零的窗口数', '%d'), ('days_with_nonzero', '含非零差值的天数', '%d'),
                          ('days_with_positive_contribution', '贡献为正的天数', '%d'),
                          ('top5_days_share_of_positive_contribution', '正贡献最大的 5 天占全部正贡献的比例', '%.4f'),
                          ('U_increment_all_days', '三级均值（全部 40 天；= CL248 的 CG(F1) − C-med）', '%.3f'),
                          ('U_increment_without_top1_days', '去掉贡献最大的 1 天之后的三级均值', '%.3f'),
                          ('U_increment_without_top3_days', '去掉贡献最大的 3 天之后的三级均值', '%.3f')):
        w('| %s | %s |' % (lab, ' | '.join(fmt % C[s][key] for s in SYS)))
    w('')
    w('## 3. 自检与核对\n')
    sc = CK['self_check_vs_CL248_primary_endpoints']
    w('- **自检（派发要求）**：本脚本重算的 `S|F3 − S|F0`、`CG|F3 − CG|F0`，与 CL248 `SUMMARY.json`（`63dd90e6…`）的两个主终点比较。三个系统与三系统平均、点值与带（含 se、q、分位数、重抽索引 SHA 等全部字段）**%d / %d 逐位一致**，没有触发停止条件。' % (sum(1 for v in sc.values() if v), len(sc)))
    w('- `window_id` 顺序：三个文件都与 v1.2 `dev.window_id` 逐个相同。')
    w('- **不打开标签表的依据**：')
    w('  - v1.2 `report.Reporter` 只在 `__init__` 中读标签数组 `D`、`Gdel`，用来预算 H、W、H^del；此外只在 `policy`、`rswap`、`strata_table`、`p8`、`bstar` 等方法中读 `lab`。')
    w('  - 本补充调用的 `mean_q`、`band`、`average` 只用 `dev`（`agg3`、`day_city`、`day_names`）、`stat_inference` 模块与 `Options`。')
    w('  - 因此用形状相同的全零数组代替标签表构造 `Reporter`。所得聚合与带与 CL248 相同，上面的自检逐位一致即为验证。')
    w('  - 没有经 `load_env` 调用 `open_label_table`，也没有使用解锁文件。')
    w('- 输入核对：v1.2 `core.py`、`report.py`、`stat_inference.py`，CL248 部署中的 `cl244_run.py`，CL248 `SUMMARY.json` 与三个逐窗文件，SHA 全部与预期一致（`results/out/SUPP02_CHECKS.json`）。')
    w('- 运行：rc = 0，用时 1:26，峰值常驻内存 141,000 kB。\n')
    w('## 4. 访问记录\n')
    w('派发只要求在打开标签表时追加条目。本补充没有打开标签表，也没有读真值。但读入的逐窗总收益是由 dev 真值算出的量，所以照以往没有读真值的条目（如第 14、15 条）的做法，在 `DEV_TRUTH_ACCESS_LOG.md` 追加**第 37 条**作记录（见下）。\n')
    w('## 5. 文件\n')
    w('- `REPORT_CL248_SUPP02.md`（本报告）、`SHA256SUMS_CL248_SUPP02.txt`；')
    w('- `supp02/cl248_supp02.py`（计算脚本）、`supp02/config_supp02.json`、`supp02/deploy_supp02.tar`、`supp02/make_report_supp02.py`（由 JSON 机械生成本报告）；')
    w('- `supp02/results/`：`out/SUPP02.json`、`out/SUPP02_CHECKS.json`、运行日志、计时与 rc；`remote/s_supp02.sh` 与取回的原始 base64。')
    w('- 241 `/home/thsxw/cl131/cl248_fwdinfo/supp02/` 保留同样的文件。')
    rp = os.path.join(TOP, 'REPORT_CL248_SUPP02.md')
    open(rp, 'w', encoding='utf-8', newline='\n').write('\n'.join(o) + '\n')
    entry = '''
## 第 37 条（CL248 补充 02：事后配对差，只读已存的逐窗总收益；未读真值，未打开标签表）

- 用途：CL248 补充 02：事后配对差（派发 `PROMPT_CL248_SUPPLEMENT_02_posthoc_pairs.md` `35ec3ac5…ab0e`）。**没有读取真值**：没有构造 `H5Truth`，没有调用 `check_split`，没有打开 dev H5；**没有打开标签表**（`Reporter` 以全零替代数组构造，理由见报告第 3 节）。
- 读取对象：CL248 真实运行留在 241 的 `cl248_fwdinfo/real/out/PER_WINDOW_TOTALS_s{20261006,20261007,20261008}.csv`（`14f7ec3e…` / `08a18f67…` / `c2734c4f…`）与 `SUMMARY.json`（`63dd90e6…`，只用于自检）。这些逐窗总收益是由 dev 真值算出的量，所以记作一次查看。
- 时间：2026-11-18 00:20–00:23（+08:00，241 时钟），ssh_log #401（部署、运行、取回同一次调用），rc = 0。
- 查看的内容（2026-11-18 约 00:25，本机时钟）：`SUPP02.json`（13 组配对差与集中度聚合量）、`SUPP02_CHECKS.json`（自检 8 / 8 逐位一致）。由 `T5\\cl248_forward_information\\REPORT_CL248_SUPP02.md` 列出。
'''
    s = open(LOG, encoding='utf-8').read()
    if '## 第 37 条' in s:
        raise SystemExit('entry 37 already exists')
    open(LOG, 'w', encoding='utf-8', newline='\n').write(s.rstrip('\n') + '\n' + entry)
    files = []
    for root, _, fs in os.walk(TOP):
        for f_ in fs:
            p = os.path.join(root, f_)
            rel = os.path.relpath(p, TOP).replace('\\', '/')
            if (rel.startswith('supp02/') and '__pycache__' not in rel) or rel in ('REPORT_CL248_SUPP02.md', 'remote/s_supp02.sh', 'remote/supp02.b64.raw', 'remote/supp02.err'):
                files.append(rel)
    lines = ['%s *./%s' % (sha(os.path.join(TOP, r)), r) for r in sorted(files)]
    lines.append('# DEV_TRUTH_ACCESS_LOG.md after entry 37: %s' % sha(LOG))
    open(os.path.join(TOP, 'SHA256SUMS_CL248_SUPP02.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')
    print(sha(rp))


if __name__ == '__main__':
    main()
