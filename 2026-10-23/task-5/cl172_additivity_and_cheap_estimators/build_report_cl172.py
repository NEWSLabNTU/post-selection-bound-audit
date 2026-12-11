"""Assemble REPORT_CL172.md (presentation only).  usage: python build_report_cl172.py TRUTH_LOG_SHA"""
import io
import json
import os
import sys
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_report_cl172 as MR                              # noqa: E402

R = os.path.join(HERE, 'results')
T = os.path.join(R, 'tables')


def J(p):
    return json.load(open(p, encoding='utf-8'))


rc = {s: J(os.path.join(T, 'RUN_CHECKS_%s.json' % s)) for s in ('s2', 's3')}
S = {s: MR.S(os.path.join(T, 'SUMMARY_%s.csv' % s)) for s in ('s2', 's3')}
sha = {}
for s in ('s2', 's3'):
    for line in open(os.path.join(R, '%s_r1.sha256' % s), encoding='utf-8'):
        h, f = line.split()
        sha[f] = h
ident = {s: open(os.path.join(R, '%s_r1.sha256' % s)).read() == open(os.path.join(R, '%s_r2.sha256' % s)).read() for s in ('s2', 's3')}
times = {}
for k in ('s2_r1', 's2_r2', 's3_r1', 's3_r2'):
    for line in open(os.path.join(R, k + '.time'), encoding='utf-8'):
        if 'Elapsed' in line:
            times[k] = line.split(': ')[-1].strip()

L = []
P = L.append
P('# REPORT CL172：窗内可加性（B7）与廉价估计器（B8：E-rand、E-add），种子 2 与种子 3')
P('')
P('**已登记的探索性分析，只报点值。** 本报告只给定义的出处、数字和核对结果。不写解释，不比较两颗种子，不评价可加性。只做 AutoBot（K = 14）。')
P('')
P('- 派发：用户消息中的 CL172 正文，本机副本为 `PROMPT_CL172_additivity_and_cheap_estimators.md`，SHA `740a6698bc06998cf83b5bdc6231adccff3775f78ccebb8e91500f1aadbbff08`。2026-11-14，+08:00。')
P('- 定义的出处（开工前核对 SHA，都一致）：')
P('  - 冻结稿 `REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md`，`9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`：乙部通用规定、B4（两个次要指标、模态切换）、B5（L_w 切点）、B7、B8；')
P('  - `ADDITIVITY_SPEC_DRAFT.md`，`7075d23c99cb925e6d6256375e07ae070d854652c57b8ac3ae4cb4933b03141b`，第 1–5 节。B7 指明覆盖的条款以冻结稿为准：权重改为三级聚合、不配区间、次要指标只用概率加权 ADE 与 minADE@6。')
P('- **不读真值。** 输入只有 CL169 的逐动作指标存储与两颗种子的窗口表。没有任何量需要重读真值。')
P('- 远程调用都经 `phase_b/ssh_log.py`（密钥，BatchMode），只连 241：#148 是抽样器测试，#152 部署并启动，#153 查询状态，#154 取回。中间缺的编号是其他会话的调用。')
P('- 只用 CPU：`CUDA_VISIBLE_DEVICES` 置空，`nice -n 19`，BLAS 单线程。部署前 `nvidia-smi` 显示两张卡都只有 Xorg。')
P('- **派发列出的停止条件都没有出现。** 登记稿、可加性草案与两份存储的 SHA 都一致；抽样器测试全部通过；对账全部通过；不需要读真值。')
P('')
P('## 0. 顺序与绑定')
P('')
P('1. **抽样器**：`cl172_sampler.py` `e4afc1bb0156cb2c395bb818ec3bb036c5ed1d3eedc1bf063f015c3712399d08`。')
P('   - 在合成输入上测试 6 项：同一输入两次抽到相同格子、行列连通、m 封顶、网格去重、子流种子与独立计算一致、十字设计恰为一行加一列。本机（numpy 2.0.2）与 241（numpy 2.2.6）都通过，golden fixture 两边相同。')
P('   - 之后写入 `SAMPLER_BINDING.md`（11:01）。**此前没有打开任何存储文件**；窗口表只读了 `window_id`、`L_w`、`n_occ`、`vehicle_day`、`recording_id` 几列。')
P('   - 之后抽样器没有再改，运行脚本每次使用前都核对它的 SHA。')
P('2. **拟合与指标代码**：`cl172_analysis.py` `%s`、`cl172_run.py` `%s`。合成表上的 12 项测试全部通过，含派发要求的三项：' % (
    '60965bf642cfe674b2268a7f3ab4c124f09b9b0658bae2557cbe2172f7ee6b0f', '33310765ebf7c760e2b43209b7cb0bfe3d36da2ecc7dd99a6413ca333a78c449'))
P('   - 纯可加的表：R² = 1，交互占比 = 0；')
P('   - 植入已知交互的表：SS_o、SS_i、SSE、R²、自由度校正的交互占比都等于手算值；')
P('   - E-rand 的期望命中率与 1,000 次抽样的频率：规则在测试前写定为 |频率 − p| ≤ 4·√(p(1−p)/1000)，p = 0 或 1 时要求相等；共 315 组（窗口 × M_w × t × m）全部通过。')
P('   - 另外 9 项测试覆盖：F 表恒等式、E-add 十字设计的插值、两种求解器一致、验证顺序与代价的手算例子、平均秩 Spearman、三级聚合、相关系数截断与分箱、合成存储的端到端运行。端到端运行检查两次结果逐字节相同，以及窗口表 H 改错时报错停止。')
P('   - 代码写完后做过一轮逐条对照冻结稿的复核，共 13 处确认的问题，都在接触真实数据之前改正，修正后测试重跑全部通过。这些问题是：标签与歧义清单的判断相反、分层缺项、相关系数舍入后超过 1 时漏出分箱、NaN 未触发停止等。')
P('3. **运行**（241，`/home/thsxw/cl131/cl172_additivity/run/`）：241 上先重跑全部测试，18 / 18 通过。')
P('   - 之后种子 2 并行运行两次，结果逐字节相同且对账通过后，才运行种子 3（同样两次）。两颗种子用同一份代码与抽样器。')
P('   - 用时：种子 2 %s、%s；种子 3 %s、%s；内存峰值约 1.7 GB。' % (times['s2_r1'], times['s2_r2'], times['s3_r1'], times['s3_r2']))
P('4. **真值访问记录**：没有读真值。按 CL160、CL168 的做法，把这次查看由 dev 标签算出的量记为 `T5\\cl149_seed2_usability_gate\\DEV_TRUTH_ACCESS_LOG.md` 第 14 条，新版本 SHA `%s`。' % sys.argv[1])
P('')
P('## 1. 输入核对与对账')
P('')
P('**存储的 SHA 链**：')
P('')
P('- `SHA256SUMS_CL169.txt` 记录了 `store_s2.sha256`（`b914f72a…`）与 `store_s3.sha256`（`3b9115c4…`）两个旁注文件的 SHA；')
P('- 这两个旁注文件里写着 npz 的全长 SHA；')
P('- 241 上的 `store_s2.npz` 与 `store_s3.npz` 实测为 `b229a8cd8ad3cf33bc39eef3a9ed88bee753c98b1adb090323409de367822a65` 与 `75d2963f483e697546784f0fb4e7f5b0d93caaa5c61625fd6dc9cb00030ecde0`；')
P('- 三层都一致。运行代码自己也对两份文件重算了 SHA，记入 `RUN_CHECKS_*.json`。')
P('')
P('**窗口表**：241 上的副本与派发所指的本机文件 SHA 相同：种子 2 是 `bb77c1e1…c767`（CL152），种子 3 是 `31e802aa…127d`（CL167）。')
P('')
P('**动作身份**：存储按账本动作顺序排列：先 S0，再 o = 1…n_occ 的删除，再按 o（槽位号）为主、i（原生候选顺序）为次的替换。格子 (r, c) 是账本第 1 + n_occ + r·L_w + c 个动作。逐窗核对：')
P('- 动作数 = 1 + n_occ + 14·L_w；')
P('- S0 的三个指标与窗口表相同；')
P('- 删除块的 H^del、H^{del,all} 与窗口表相同；')
P('- 边界替换的 D 出现在第 14 槽那一行；')
P('- 交叉核对：随机替换的均值与标准差、同模态 headroom、精确 argmax 的切换指示与窗口表一致。')
P('')
P('| 对账项（容差 1e-9 mm） | 种子 2 最大差 | 种子 3 最大差 |')
P('|---|---|---|')
for k, nm in (('H_top1', '全表最大值 → H_top1'), ('W_top1', '全表最小值 → W_top1'), ('H_pw', '概率加权 ADE 全表最大值 → H_pw'),
              ('H_min', 'minADE@6 全表最大值 → H_min'), ('W_pw', '概率加权 ADE 最小值 → W_pw'), ('W_min', 'minADE@6 最小值 → W_min'),
              ('S0_top1', 'S0 Top-1 ADE'), ('S0_pw', 'S0 概率加权 ADE'), ('S0_min', 'S0 minADE@6'), ('Hdel_top1', '删除块 → Hdel_top1'),
              ('Hdelall_top1', '删除块 → Hdelall_top1'), ('b_D_in_row_14', '边界替换 D 在第 14 槽那一行')):
    P('| %s | %r | %r |' % (nm, rc['s2']['reconcile_max_abs_diff_hard'][k], rc['s3']['reconcile_max_abs_diff_hard'][k]))
for k, nm in (('E_rand', '交叉核对：随机替换均值'), ('SD_rand', '交叉核对：随机替换标准差'), ('H_same', '交叉核对：同模态 headroom')):
    P('| %s | %r | %r |' % (nm, rc['s2']['layout_crosschecks_soft'][k], rc['s3']['layout_crosschecks_soft'][k]))
P('| 交叉核对：精确 argmax 切换指示与窗口表 s_star 不一致的窗口 | %d | %d |' % (
    rc['s2']['layout_crosschecks_soft']['s_star_mismatch_windows'], rc['s3']['layout_crosschecks_soft']['s_star_mismatch_windows']))
P('| 两次完整运行的结果文件逐字节相同 | %s | %s |' % ('是（4 / 4 个文件）' if ident['s2'] else '否', '是（4 / 4 个文件）' if ident['s3'] else '否'))
P('')
P('计数（两颗种子的窗口集合、L_w 相同）：')
P('')
P('| 项 | 种子 2 | 种子 3 |')
P('|---|---|---|')
for it, met in (('L_w >= 2', None), ('L_w >= 2, H_w > 0', 'top1'), ('L_w >= 2, H_w = 0', 'top1'), ('L_w >= 1, H_w > 0', 'top1'), ('L_w >= 1, H_w = 0', 'top1')):
    cells = []
    for s in ('s2', 's3'):
        r = S[s].g('counts', it, 'windows', **({'metric': met} if met else {}))
        cells.append('%s 个窗口，%s 个 recording，%s 个车辆日' % (r['value'], r['n_recordings'], r['n_days']))
    P('| %s | %s | %s |' % (it, cells[0], cells[1]))
for s in ('s2',):
    r = S[s].g('counts', 'all windows', 'windows')
P('| 全部窗口；L_w = 0；L_w = 1 | 2,915；460；23 | 2,915；460；23 |')
P('')
P('三级聚合（窗口 → recording → 车辆日，日等权）：每个量只在它有定义的窗口上做，相应的窗口数与天数列在各表；recording 数见 CSV 的 `n_recordings` 列。')
P('')
P('## 2. 遇到的歧义')
P('')
P('按派发的规则，只影响数值的歧义两种读法都算、都报告；下表标出判断更贴近原文的一种，正文各表用它。第二种读法的取值见第 4 节，全部取值在 `SUMMARY_*.csv` 中（`reading` 列）。歧义的完整清单、两种读法的定义与理由见 `census/SPEC_AND_AMBIGUITY_CENSUS.md` 与 `census/CENSUS_CRITIC.md`。')
P('')
AMB = [
    ('AMB-01', '草案 §4"落在各十分位区间的窗口份额"', '固定数值区间（[0,1] 上宽 0.1，另设 <0、>1；相关系数在 [−1,1] 上宽 0.2）', '经验十分位点（份额恒为 0.1，改报切点）', '1'),
    ('AMB-02', '分布统计（中位数、四分位距、最小值、区间份额）的权重', '三级聚合的窗口权重', '窗口等权', '1（弱）'),
    ('AMB-03', '"R²_w > 0.9 的窗口份额"', '指示量的三级聚合均值', '窗口数之比', '1'),
    ('AMB-04', 'B7 是否也在两个次要指标下做', '不做（次要指标只经 B8 (7)）', '做', '1'),
    ('AMB-05/06', '草案 §2 的量与按切换分层是否在 B7 范围内', '在（B7 采用草案 §1–5）', '只做派发目标列出的', '1'),
    ('AMB-07', 'B5"少于 30 个窗口或 5 天只报计数"是否适用', '照报，标注小层', '只报计数', '1'),
    ('AMB-08', 'B7 top-1 命中的窗口范围', '全部 L_w ≥ 2', '只 H_w > 0（最坏侧只 W_w > 0）', '1'),
    ('审查 4.2', 'H_w ≤ 0 时命中是否按弃权比较', '按格子比较', '两侧都弃权算命中', '1'),
    ('AMB-09', 'B7 最坏侧是否也报兑现比例', '只报命中', '也报 D(可加 argmin)/min D', '1'),
    ('AMB-10', '可加 argmax 的 D̂ ≤ 0 时', '照取该格子', '弃权记 0', '1'),
    ('AMB-11', 'F 表是否也报自由度校正的交互占比', '报', '只报普通分解', '1'),
    ('AMB-12', '切换分层：H_w = 0 归哪层；最坏侧、次要指标用哪个切换', 'H_w = 0 归不切换；都用 Top-1 精确 argmax 的切换', 'H_w = 0 单列一层；最坏侧用 argmin 的切换；次要指标用各自 argmax 的切换', '1'),
    ('审查 4.1', 'B8 (6) 两种分层是否交叉', '两个单向分层', '交叉 2×3', '1'),
    ('AMB-13', 'L_w = 1 的 23 个窗口是否进入 B8 (2)–(5)', '进入（E-add 在这些窗口抽中全部 14 格）', '只 L_w ≥ 2', 'E-rand：1；E-add：1（弱）'),
    ('AMB-14', 'E-add (1)"用全表的 D̂ 对 D"中的 D̂', '各设计抽样拟合后在全部格子上的 D̂', 'B7 全表拟合的 D̂', '1（复核意见认为字面也可读作 2）'),
    ('AMB-15', 'E-add 命中、兑现比例的集合', '拟合格子 ∪ 已验证格子', '只算已验证格子', '1'),
    ('AMB-16', 'E-add verified-recall 代价是否计入拟合前向', '计入', '只算验证前向', '1'),
    ('AMB-17', '兑现比例的分子是否截到 0', '不截', '截到 0', '1'),
    ('AMB-18', '最坏侧的窗口范围', 'W_w > 0', 'H_w > 0 且 W_w > 0', '1'),
    ('AMB-19', 'E-add 在次要指标下', '同一批格子对该指标重新拟合', '沿用 Top-1 的 D̂ 排序', '1'),
    ('AMB-20', 'E-rand 每次抽样的随机原语', '`rng.choice(M_w, m, replace=False)`', '`rng.permutation(M_w)[:m]`', '1（两者都在抽样器里绑定）'),
    ('AMB-21', '汇总表的预算轴', '六个名义标签，各窗口取各自的实际值', '去重后的实际值', '1（只影响呈现）'),
    ('AMB-22', '草案"与 E-rand 在相同总前向数下比较"', '不另做（B8 网格已固定）', '另算 E-rand 在 E-add 总前向数下的值', '1'),
    ('AMB-23', 'B8 (7) 是否分层', '不分层', '分层', '1（弱）'),
    ('AMB-25', 'B7 第 8 项伴随量的形式', 'mm，全部窗口的三级均值，只 Top-1', '与 H_w 之比', '1'),
    ('AMB-26', 'E-add 在非平衡设计上的解法', 'Σα = Σβ = 0 的最小二乘', '最小范数解', '原文两者都允许；正文用 1，报告两者的差异'),
    ('审查 4.4', 'E-add 最坏侧的并列顺序', '线性编号升序', '线性编号降序', '1'),
]
P('| 编号 | 出处 / 问题 | 读法 1 | 读法 2 | 更贴近原文 |')
P('|---|---|---|---|---|')
for a in AMB:
    P('| %s | %s | %s | %s | %s |' % a)
P('')
P('原文已经写定、不算歧义的：并列按 float64 精确相等判定；H、W 取截断后的形式；B7、B8 不做零扩展；Pearson 分母为 0 记 NA；网格的上取整用整数运算；三颗种子的平均留待第三颗种子（本任务只有两颗，且不比较）。')
P('')
P('## 3. 结果表（种子 2 在前，种子 3 在后，结构相同）')
P('')
P('**通用表注**')
P('')
P('- 收益 D = J(S0) − J(a)，单位 mm；全表是 14 × L_w 的替换表。份额、比值、相关系数无单位。')
P('- 汇总都是窗口 → recording → 车辆日的三级聚合（日等权），只在该量有定义的窗口上做；"窗口 / 日"是有定义的窗口数与天数。')
P('- 只报点值。下表只列到 3–4 位小数，全精度值见 CSV。')
P('- E-rand 与 E-add 选出并验证的最大值都称"验证过的下界"，不称 exact oracle。')
P('- 逐窗口的值见 `results/tables/PER_WINDOW_B7_*.csv` 与 `PER_WINDOW_B8_*.csv`。')
P('')
txt = open(os.path.join(R, 'tables.md'), encoding='utf-8').read()
main, alt = txt.split('## 第二种读法的取值（种子 2 在前，种子 3 在后）')
P(main.replace('## 种子2（20261007）', '### 种子 2（20261007）').replace('## 种子3（20261008）', '### 种子 3（20261008）')
      .replace('\n### 表 ', '\n#### 表 '))
P('## 4. 第二种读法的取值（种子 2 在前，种子 3 在后）')
P(alt)
P('## 5. 文件')
P('')
P('| 文件 | SHA-256 |')
P('|---|---|')
for f in ('SUMMARY_s2.csv', 'PER_WINDOW_B7_s2.csv', 'PER_WINDOW_B8_s2.csv', 'RUN_CHECKS_s2.json', 'SUMMARY_s3.csv', 'PER_WINDOW_B7_s3.csv',
          'PER_WINDOW_B8_s3.csv', 'RUN_CHECKS_s3.json'):
    P('| `results/tables/%s` | `%s` |' % (f, sha[f]))
P('')
P('- 代码：`cl172_sampler.py`（绑定）、`cl172_analysis.py`、`cl172_run.py`、`tests/test_cl172_sampler.py`、`tests/test_cl172_analysis.py`；表格排版 `make_report_cl172.py`、`build_report_cl172.py`（只排版，不计算）。')
P('- 部署包 `deploy_cl172.tar` `1efb005a…f753`；241 上 `run.sh` `69981c22…e49b`。')
P('- 第二次运行的结果留在 241（`s2_r2/`、`s3_r2/`），其 SHA 列表 `results/s2_r2.sha256`、`results/s3_r2.sha256` 已取回，与第一次相同。')
P('- 全部文件的 SHA 见 `SHA256SUMS_CL172.txt`，含 ssh_log #148、#152、#153、#154。')
P('')
P('## 6. 约束遵守')
P('')
P('- 只用 CPU，没有占用 GPU。没有动其他用户的进程，没有用 sudo，没有删除已有文件，没有往 /home 复制大数据：存储与窗口表都在原位只读，新文件只写在新目录 `/home/thsxw/cl131/cl172_additivity/` 和本机 `T5\\cl172_additivity_and_cheap_estimators\\`。')
P('- 没有读真值，没有读 confirmation 与 sealed，没有碰种子 1（243）。')
P('- 没有做 E-prox、E-sel、E-grad，没有做 Wayformer。没有比较两颗种子。没有做 B7、B8 与草案第 1–5 节以外的分析：第二种读法的计算是派发"歧义"一条要求的。')
P('- 结果出来后没有改定义，没有重跑。')
open(os.path.join(HERE, 'REPORT_CL172.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(L) + '\n')
print(len(L))
