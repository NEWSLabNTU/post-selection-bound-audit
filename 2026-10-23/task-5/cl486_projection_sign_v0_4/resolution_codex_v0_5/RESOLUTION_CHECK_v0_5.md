# CL486-b 投影正负号登记 v0.5 解决核对

**结论：改后可冻结。** 开发集六个区间、供体计数公式及三值符号的总变差定义均成立。冻结前须修正 TV 的效果量解释，并消除 S1 展示与故障处理等分支的歧义。下列改文供修订候选稿使用。正式冻结仍按候选稿的冻结前锚点、核心及运行版本绑定、负责人批准确切字节和外部时间戳执行。

核对对象为 `cedef5600eb819505cf8fe7c2ef7e7a699b9d0f1e7f61c3d81762cd26ecc9fd9`。派发文件及其指定的七份输入均先核对原始字节。本次仅使用本地文本、已存汇总和合成数组。未访问服务器、账本或任何真值，未启动站点读取器或两步锚点。交付目录只含本报告和脚本。

## 上一轮解决表

编号对应 v0.4 核对报告末尾的八条必改及两条建议。判断对象是登记文本，实施及将来的站点验收另有截止条件。

| 原项 | 判断 | v0.5 位置 | 理由 |
|---|---|---|---|
| 必改 1　本窗 J 与零投影 | 已解决 | §2、§3.2、§8.1 | L 保留严格负号。两类均有支持时，本窗 J、亏损零率及 L_supported 均取同一批动作，三者等式成立。只有亏损时 L_supported 可有值，J 的增益率无分母。 |
| 必改 2　三值符号与阈值理由 | 部分 | §0、§3.2、§4 E、§7 | TV 覆盖零类差异，放弃 ±0.10 判据，E 只比较匹配支持上的两个数值。§3.2 对 TV 与平衡准确率提升的数量关系有两种互相矛盾的说法，见必改 A。 |
| 必改 3　两个 q 的分母 | 已解决 | §2、§3.2、§3.8 | p 的逐颗恒等式用全主格 q_full，供体 A 用 q_supported，两者分别重抽。两条 p 线的换算限于逐颗 q_full = 1/2。 |
| 必改 4　0 mm 检查后果 | 已解决 | §0、§3.3、§3.6 | 只有列明的同轨迹对 1 mm 增益侧故障能据此扣留。0 mm 报浮点计数及未命中数。确认句和披露仍有一个独立的精度限定问题，见必改 E。 |
| 必改 5　B 的总括句和 E 的门 | 已解决 | §4 B、E | B 的否定总括须两站都有读法且均低于线。E 依赖本站 L 确认及所有可解读种子的供体可评价性。L 未确认不构成供体失败，也没有新的供体判档。 |
| 必改 6　重抽覆盖门及不同窗口清单 | 已解决 | §3.2、§3.8 | 1% 门只在原样本判一次。清单不同时逐颗从同一站点种子序列重新初始化，按各自 n 给边际区间，配对均值区间 NA。零分母不重抽。原样本超门后哪些点数还可填表另见必改 D。 |
| 必改 7　缺失传播与读数放行 | 部分 | §1.9、§2、§3.1、§3.5、§3.8、§5 S1、§8.5–8.6 | 空支持、非有限值不减总体、自检失败、S1 双摘要不合、宿主故障和锚点阻断均有规则。§1.9 的受影响格与 §8.6 的模块级 NA 边界仍可给出不同结果，见必改 C。 |
| 必改 8　S1 种子口径 | 部分 | §2、§3.8、§4、§5 S1 | 13:08 裁定选择宿主过门集合，两颗可以合并，未采用上轮建议的“三颗全过”。门和分母已解决。两颗时的全展示标注、单颗时的合并输出仍须写全，见必改 B。 |
| 建议 1　重复窗与小格反推 | 已解决 | §3.8、§4、§5 S1、§8.1、§8.4 | 计数按抽中次数累加，支持按不同窗口计。写出前压制可反推小格的复制分量、跨种子组合及区间。S1 合成端到端验收包含重复窗，宿主规格第 439 行以不同支持场景为单位。 |
| 建议 2　有序 ID 摘要分帧 | 已解决 | §3.8、§5 S1 | 每个 ID 先写无符号 64 位小端 UTF-8 字节长度，再写原字节，按 UTF-8 字节序连接。这样 [a, bc] 与 [ab, c] 编码不同。供体抽号摘要另用有符号小端 int64，空窗二十个 −1。 |

## 第 36 轮逐项对照

| 审查方取舍 | v0.5 位置 | 核对结果 |
|---|---|---|
| 采纳 Codex 的三值 TV，逐颗并报三个有符号差，保留 J = Δ₊ | §3 标题、§3.2、§3.8、§4 E | 统计量、方向和区间落实。半绝对值和等于最大绝对差，正文的平衡准确率解释见必改 A。 |
| 不采纳 Fable 的 J⁺、J⁻ 双带及阈值 | §3.2、§4 E、§7 | 落实。两个非零类的差同为 −0.10 时，零类差为 +0.20，TV 会检出。没有区间全部在带内或任一在带外的通过、失败分支，也无需沿用 Fable 对失败分支的多重性论证。 |
| 采纳定量比较，撤回 0.10 线，不写“信息很少” | §3.2、§4 E、§7 | 落实。E 报共同支持上的供体、本窗 TV 均值及各自种子范围，表报区间。主判据仍是 L。 |
| 采纳站点 L 门与逐颗报数，不采纳 Codex 的逐颗 L ≥ 0.80 门 | §2、§3 标题、§4、§5 | 落实。站点 L 可确认而某颗低于 0.80，触发种子限定。所有可解读种子仍须满足供体可评价条件才写 E，归档种子不进入均值。 |
| 沿用 v0.4 的窗口重抽，不采纳缺类重抽 | §3.8 | 落实。全合格窗为抽样框，1,000 次，固定原供体，线性百分位，未定义复制使对应区间 NA。未引入 Codex Q2 的 10,000 次、仅支持窗、同时带或重抽方案。 |
| 披露此前已知的开发范围、无零假设、锚点才给实值 | §0、§7、§8.5 | 落实。三个区间均向外取整，修正了问询包第二颗内缩下界以及回答中按最近三位小数表述的端点。 |
| 披露曾考虑 0.05 换算 0.10，最后无阈值，开发集不算该检验 | §7 | 部分。撤回的 0.10、原参照有误、最终做法及开发集身份均写明。指定披露的原容差数值 **0.05** 遗漏，见必改 F。 |
| 在供体支持上计算 J_own、TV_own，另报 L_supported、Z_own,loss；不采纳跨支持的 J_own ≥ 全体 L | §3.2、§6、§8.1 | 落实。空池窗可改变亏损构成，本窗比较和供体比较共用支持。全主格 L 保留空池窗动作。 |
| 并报 TPR_d、FPR_d 与 L，指出本窗 J 的增益一侧由几何关系保证 | §2、§3.2、§8.1 | 落实。增益侧 TPR_own 为 1，亏损中的负与零共同贡献 J_own。供体不享有此保证。 |
| 写明坐标系与逐帧配对 | §1.2、§9 | 落实。UniTraj 变换、WOMD 规格与 CL474 点积的证据分述于下。 |
| 空池超过 1% 不写 E | §3.2、§3.8、§4 E、§6 | 句子门落实。分母是该颗全部合格窗口，恰好 1% 可过，超过即不写 E。描述数的准出边界见必改 D。 |
| 保留 S1、S2 的真实确认身份；不沿用“两站模型和数据集都不同”的论据 | §0、§4、§5、§7 | 落实。S2 与开发集均为 AutoBot、nuPlan，录制不同。S3 与 S2 共用留出录制，S4 复用开发样本。 |
| 13:08 裁定的 S1 宿主种子规则 | §2、§3.8、§4、§5 S1 | 合并资格落实，展示和单颗区间另见必改 B。 |

READING 核对表第 1–2 项记录咨询交付及请求溯源，未要求写入候选正文。两份回答均已按派发摘要核对。第 3–12 项涉及的公式、取整、坐标和不采纳理由均已在上表对照。

## S1 的种子、读法及展示

规格第 169 行的 007 门以配对均值 J(S0)−J(CV) 的 95% 上限为准。上限有限且严格小于零才通过，等于零或 NA 均失败。`items18.py:224-230` 实现同一判定。联合读取器用三颗的宿主布尔状态确定 passers。规格第 59 行还要求等齐三份种子状态并核准身份与总体绑定；缺失宿主状态记录不能当作收到了一份失败记录。

| 过门数 | 宿主允许的新增分析输出 | 候选稿的落点 |
|---:|---|---|
| 3 | 三颗等权，按支持、压制及自检决定发布 | §2、§5 一致。 |
| 2 | 仅两颗等权。所有展示这些合并结果的位置标“三颗登记种子中两颗通过”。另一颗保留可发布的归档数。 | §4 B 有英文标注，表、单独展示的区间及句 E 没有同样的强制条款。 |
| 1 | 仅过门种子本身的数值和可发布的逐颗区间。合并量、合并区间和站点读法均无，E 不写。 | §5 禁止读法和 E，§3.8 的同摘要一般分支仍可把单颗区间重复发布为站点均值区间。 |
| 0 | 报门结果；合并量 NA，无站点读法或 E。 | §5 写明站点 NA。§4 同时要求失败种子的可发布值带归档标记。 |

`readings.py:105-112` 还要求至少两颗过门且通过小格检查才可合并，归档身份在同一段定义。第 89–97 行给出 0/1/2/3 颗状态文字。候选稿 §3.8、§4、§5 已继承写出前压制。宿主对象是合并分析；种子层面的供体 Δ_s 与宿主的跨种子 Δ_W 是不同的量。

## 机器核对结果

脚本逐字节核对候选稿的 **11 个完整 SHA-256 和 1 个旧版前缀**。另按派发核对派发件及七个输入。§1 的新核心摘要为冻结时待绑定项。候选稿的 **12 个代码行段**（含裸行号和逗号续段）、WOMD 明文的第 59 行、007 行记录和任务指定的附加定位均附原文。§5 S2 的 §1.5 是节内第 5 条，另打印其所在第 27 行。脚本首次运行完成，未改脚本、比较项、容差或预期值以通过核对。

### 开发集

| 种子 | 整数规则给出的 L 两端（约） | §0 的 L 闭区间 | Q5 的 J 两端（约，假设供体无零投影） | §0 的 J 闭区间 |
|---|---|---|---|---|
| 20261006 | 0.921533660276，0.923070198444 | [0.9215, 0.9231] | 0.023481943825，0.042604248623 | [0.023, 0.043] |
| 20261007 | 0.915719947160，0.918532391249 | [0.9157, 0.9186] | 0.004627917217，0.037843704776 | [0.004, 0.038] |
| 20261008 | 0.913092846537，0.915029888984 | [0.9130, 0.9151] | 0.022949602585，0.044726729291 | [0.022, 0.045] |

从 `metrics.min6.delete.sign.1.all` 的动作数 N、命中率 h 与多数率 M 恢复 H = round(Nh)、B = round(NM)。把 P = B 及 P = N−B 分别代入 (H−P)/(N−P)。每颗的两个候选端点均在向外四位的区间内。对切换子集另算的候选覆盖约 0.1003 至 0.2711，与 §0 的近似描述相符。

Q5 取 m = 1−M，A 为动作等权的供体一致率，多数类贡献 x 满足 max(0,A−m) ≤ x ≤ min(M,A)。无零投影时 J = x/M + (A−x)/m − 1。三颗均有 M > m，故下界取最大的 x。脚本把 JSON 存储的小数读作精确分数，再以每动作 20 抽恢复整数计数独立核一遍。两种计算的三位外取整端点完全相同。分数原值见输出；这里没有据汇总认定实际增益多数方向或实际零率。

### 三式与坐标系

- **A。** 直接命中数是“增益中正号抽数 + 亏损中负号抽数”。每动作 20 抽，两类均非空时除以总抽数，得 q_supported·TPR_d + (1−q_supported)·(1−FPR_d−Z_d,loss)。零号在两类都不命中。
- **TV。** 两组三值概率分别和为 1，故三个 Δ 之和为零。正差之和与负差绝对值之和相等；三类中必有一侧至多一项非零，因而 TV = ½Σ|Δ_s| = max_s|Δ_s|。逐符号选择条件频率较高的一类，最优平衡准确率为 ½Σ max(P_s,Q_s) = (1+TV)/2。9,240 对整数计数表逐式通过。
- **J_own。** 在相同支持上，增益的本窗正率为 1。亏损三类计数相加等于亏损数，因此 J_own = 1−FPR_own = L_supported + Z_own,loss。脚本枚举十个亏损的全部 66 种三类计数组合。
- **坐标系。** UniTraj 从目标智能体当前时刻取中心状态（第 667 行），未来轨迹以中心位置及第 6 列朝向变换，再选取目标轨迹为 center_gt_trajs（585–598）。变换先减中心位置，再以负中心朝向旋转 xy（676–698）。WOMD 规格第 52 行规定预测和真值共用 anchor-heading 坐标。CL240 第 3–4 行只说明预测器输出坐标系；CL474 驱动第 141–143 行按相同帧 t 和轴 k 点乘，未再旋转。这些证据支持 §1.2 的计算约定；实际各站账本沿用相同变换仍是 §9 列出的逐站发布绑定事项。

## 影响数字或可写结论的问题与改文

### 必改

**A · 科学 · §3.2，第 122 行。** 文本把 TV 称为平衡准确率高于随机猜测的幅度，紧接的等式却给出一半的幅度。TV = 0.10 对应最优平衡准确率 55%，高出随机猜测 **5 个百分点**。建议改为：“For a rule observing one projection sign under equal class priors, optimal balanced accuracy is (1 + TV)/2. Its absolute improvement over chance is TV/2.” 无须调整 TV 的数值或句 E 的报告量。

**B · 工程 · §3.8、§4 B/E、§5 S1。** 两颗过门时，B 有标注而 E 和表可被单独引用；一颗过门时，其摘要自然与自身相同，通用区间算法会产生一个宿主不允许的“合并”区间。建议增写：“S1 有至少两颗过门方可产生站点均值、均值区间及读法。恰两颗时，所有展示其合并结果的表、区间和句子均附宿主标注‘三颗登记种子中两颗通过’（英文稿给出对应译文）。仅一颗时，只填该颗可发布的点值和逐颗区间，合并字段 NA。若其值因空支持、压制或故障不可发布，B 只报过门数及可发布的原因。零颗时报告门结果与合并 NA。” 主量仍须满足 §2 的支持条件。

**C · 工程 · §1.9、§3.5、§5 S1、§8.6。** §1.9 把非有限输入的影响限于依赖它的格；§8.6 把它与模块异常并列后说模块的格为 NA。例如仅供体方向所需的输入非有限，保留本窗 L 和使新增模块全部 NA 会给出不同的站点读法。次量的均值也须明确，可解读种子某一格 NA 不等于该种子退出门集合。建议增写：“可定位的非有限输入、空支持、压制均按依赖格传播，保留原总体；均值需全部可解读种子的该量，任一缺失即该均值及依赖项 NA。仅无法隔离的新增模块故障使该次调用的全部新增格 NA。主格计数自检失败依 §8.6 扣留本站读法；S1 双摘要不符按 §5 扣留本附录的 S1 格。宿主故障与锚点失败各按原条款。” 这也固定了不允许用剩余种子的分位数顶替某个缺失种子的情况。

**D · 工程 · §3.2、§3.8、§4 E。** 若 100 个合格窗口有两个空池，其余窗口仍有足够增益和亏损，E 明确不能写。§3.2 将种子记为不可评价，§4 却要求在表中报告其供体值；§3.8 又以点估计是否可用决定是否给区间。把 1% 门用作点值可用性的门，会额外抹去可计算的点和区间。上一轮建议和第 36 轮取舍均把 1% 作为句 E 的门。建议增写：“超过 1% 时，在原样本标记该颗不具备句 E 资格；分母与准出条件满足的描述点及区间仍按 §3.2、§3.8 报告。各格只按自身所需支持、故障及压制规则置 NA。” 同时明确，“仅因某次复制缺类而导致区间 NA 时，在表注明原因，句 E 的点估计资格由原样本判定；压制依 §4 优先。”

**E · 科学 · §2 确认句、§3.1 固定说明、§7。** §0 的证明限定为精确算术，§3.3 也允许 0 mm 浮点误差，面向读者的独立成句却无条件写“负投影一定有害”。合成的同轨迹对在实数域 D = g = 0，绑定代码对 min6 和 Top-1 均返回 D = +4.55×10⁻¹³ mm、g = −5.92×10⁻¹⁴ mm。该动作不进入 1 mm 主格，但符合句中的“负投影”。建议统一加限定：“For the paired own-window trajectories, D ≤ g in exact arithmetic, so an exactly negative projection implies a harmful deletion.” §3.1 将保证也限定为同轨迹对的精确算术。这样不改变任一命中数或 1 mm 故障门。

**F · 科学 · §7。** 审查方明确要求披露曾考虑把一致率容差 **0.05** 换算为正率差容差 **0.10**。目前只报后一数字，读者无法得知历史上考虑换算的原始量级。建议改为：“We considered translating an earlier 0.05 agreement tolerance into a 0.10 tolerance on the donor positive-rate difference under balanced prevalence and no zero projections. The earlier benchmark was mis-specified. We registered a descriptive three-sign comparison without a donor threshold.” 保留上下文中事先知悉开发界和开发样本身份的披露。

### 建议

**工程 · §5 S1 的替身验收。** 在已有的失败种子、重复窗和压制用例上，补验收会改变发布数的组合。两颗过门且可发布时，同时断言 B、E 和合并表均有两颗标记；同一用例只留一颗过门时，断言有逐颗区间而所有合并字段为 NA；两颗过门但支持场景数 ≤4 时，断言写出器先执行宿主压制。建议在现有端到端验收条目末尾加入这三组预期输出。

## 附录一　可复算脚本

在 T5 根目录运行 `python -B cl486_projection_sign_v0_4/resolution_codex_v0_5/check_resolution.py`。独立文件为 [check_resolution.py](./check_resolution.py)。

```python
"""Offline review of CL486 v0.5. Run with python -B. Standard output only."""
import hashlib
import itertools
import json
import math
import os
import re
import sys
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
V = ROOT / "cl486_projection_sign_v0_4"
C = ROOT / "cl474_projection_sign_deletion_minade6"
CORE = C / "code/cl474_core.py"
RUN = C / "code/cl474_run.py"
K = ROOT / "cl240_placebo_truth_and_round2/code/cl240_core.py"
W = ROOT / "cl436_womd_reader_implementation/code/womdr"
SPEC = ROOT / "cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md"
BASE = ROOT / "cl117_port_entry/rev11/tests/real_chain/unitraj/datasets/base_dataset.py"
HELD = ROOT / "cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md"
WAY = ROOT / "cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md"
RESULT = C / "RESULTS_CL474.json"
DISPATCH = V / "DISPATCH_CODEX_RESOLUTION_CHECK_v0_5.md"
CAND = V / "ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_5_CANDIDATE.md"
OLD = V / "ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_4_CANDIDATE.md"
LAST = V / "resolution_codex/RESOLUTION_CHECK_v0_4.md"
CODEX = V / "round36_codex/RESPONSE_ROUND36.md"
FABLE = V / "round36_fable52/RESPONSE_ROUND36.md"


def require(ok, item):
    if not ok:
        raise SystemExit("MISMATCH: " + str(item))


def digest(path, expected):
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    print(path.relative_to(ROOT).as_posix(), "expected", expected, "actual", actual)
    require(actual.startswith(expected) and len(expected) in (8, 64), path)


def hashes():
    digest(DISPATCH, "1356a64e1d8ca2f06f2f3bf0e025c3a66ebb55636d0a59a593215d5a94ce017f")
    request = DISPATCH.read_text("utf-8")
    targets = re.findall(r"`(cl486_[^`]+)` — `([a-f0-9]{64})`", request)
    require(len(targets) == 7, "dispatch inventory")
    for name, expected in targets:
        digest(ROOT / name.replace(chr(92), "/"), expected)
    doc = CAND.read_text("utf-8")
    files = [LAST, CODEX, FABLE, CORE, RUN, C / "code/report.py", K, SPEC, HELD, WAY, RESULT]
    values = re.findall(r"\b[0-9a-f]{64}\b", doc)
    require(len(values) == len(files), "candidate SHA inventory")
    for path, value in zip(files, values):
        digest(path, value)
    prefix, = re.findall(r"`([a-f0-9]+)…`", doc)
    digest(OLD, prefix)
    print("PASS dispatch + 7 inputs; candidate 11 full digests + 1 prefix")
    return doc


def excerpt(path, first, last, tokens=()):
    lines = path.read_text("utf-8").splitlines()
    require(1 <= first <= last <= len(lines), (path, first, last))
    print(f"{path.relative_to(ROOT).as_posix()}:{first}-{last}")
    for n in range(first, last + 1):
        print(f"{n:3} | {lines[n - 1]}")
    selected = "\n".join(lines[first - 1:last])
    require(all(token in selected for token in tokens), (path, first, tokens))


def citations(doc):
    files = {p.name: p for p in (CORE, RUN, W / "seed_main.py", W / "item12.py")}
    expected = [(CORE, 11, 16), (CORE, 19, 38), (RUN, 138, 138), (CORE, 70, 79),
                (CORE, 108, 111), (CORE, 113, 124), (CORE, 28, 28), (RUN, 129, 130),
                (W / "seed_main.py", 285, 291), (W / "item12.py", 54, 58),
                (W / "item12.py", 71, 73), (W / "item12.py", 89, 91)]
    seen = []
    for n, line in enumerate(doc.splitlines(), 1):
        for name, spans in re.findall(r"`(?:(?:womdr/)?([\w.]+\.py))?:([0-9, -]+)`", line):
            path = files[name] if name else CORE
            for span in spans.split(", "):
                bounds = list(map(int, span.split("-")))
                print(f"candidate line {n}")
                excerpt(path, bounds[0], bounds[-1])
                seen.append((path, bounds[0], bounds[-1]))
    require(seen == expected, "candidate code citations")
    print("PASS 12 candidate code spans; prose locators and additional evidence follow")
    excerpt(SPEC, 59, 59, ("exactly two", "wherever", "With one", "With zero"))
    excerpt(SPEC, 169, 169, ("007", "finite upper 95% limit <0", "upper=0"))
    excerpt(HELD, 27, 27)
    excerpt(W / "items18.py", 224, 230, ("math.isfinite(ci[1])", "ci[1] < 0"))
    excerpt(W / "joint_main.py", 207, 212, ("passers =",))
    excerpt(W / "readings.py", 89, 97, ("LIT_TWO_OF_THREE", "no pool"))
    excerpt(W / "readings.py", 105, 112, ("npass >= 2 and not small", "archived"))
    excerpt(W / "common.py", 42, 42)
    excerpt(SPEC, 439, 439, ("distinct supporting",))
    excerpt(BASE, 664, 668, ("obj_trajs_full[obj_idx, current_time_index]",))
    excerpt(BASE, 585, 598, ("transform_trajs_to_center_coords", "center_objects[:, 6]", "center_gt_trajs ="))
    excerpt(BASE, 676, 698, ("-= center_xyz", "rotate_points_along_z", "angle=-center_heading"))
    excerpt(SPEC, 52, 52, ("common anchor-heading coordinates",))
    excerpt(K, 3, 4, ("output frame of the predictor",))
    excerpt(RUN, 139, 145, ("directions[", "np.einsum", "mtk,rtk->mr"))


def enclosure(exact, printed, digits):
    lo, hi = min(exact), max(exact)
    scale = 10 ** digits
    bounds = tuple(map(F, printed))
    snapped = (F(math.floor(scale * lo), scale), F(math.ceil(scale * hi), scale))
    require(bounds == snapped and bounds[0] <= lo <= hi <= bounds[1], (exact, printed))
    print(f"  exact [{lo}, {hi}] ~ [{float(lo):.12f}, {float(hi):.12f}]")
    print(f"  PASS outward at {digits} decimals and contains both: {printed}")


def development(doc):
    def intervals(label):
        line, = [ln for ln in doc.splitlines() if label in ln]
        pairs = re.findall(r"\[(0\.\d+), (0\.\d+)\]", line)
        require(len(pairs) == 3, label)
        return pairs

    l_bounds = intervals("L lies in")
    j_bounds = intervals("the donor positive-rate difference J (section 3.2)")
    seeds = json.loads(RESULT.read_text("utf-8"), parse_float=F)["seeds"]
    require(sorted(seeds) == ["20261006", "20261007", "20261008"], "seed IDs")
    for i, seed in enumerate(sorted(seeds)):
        groups = seeds[seed]["metrics"]["min6"]["delete"]["sign"]["1"]
        for split in ("all", "switch"):
            cell = groups[split]
            n, rates = cell["actions"], cell["action"]
            h, b = (round(n * rates[key]) for key in ("hit", "majority"))
            loss_rates = [F(h - p, n - p) for p in (b, n - b)]
            require(all(0 <= rate <= 1 for rate in loss_rates), (seed, split))
            print(seed, split, f"N={n} H={h} B={b} P={b} or {n-b}", "candidate L", *map(str, loss_rates))
            if split == "all":
                enclosure(loss_rates, l_bounds[i], 4)
        rates = groups["all"]["action"]
        n = groups["all"]["actions"]
        # Q5 as stated, using the exact stored decimal representations.
        # Also check the discrete count reconstruction at 20 draws/action.
        majority = rates["majority"]
        agreement = rates["donor"]
        print(seed, "stored M, A", majority, agreement)
        for mode, M, A in (("Q5 stored decimals", majority, agreement),
                           ("Q5 count reconstruction", F(round(n*majority), n),
                            F(round(20*n*agreement), 20*n))):
            m = 1 - M
            require(0 < m <= M < 1 and 0 <= A <= 1, (M, A))
            x_lo, x_hi = max(0, A-m), min(M, A)
            limits = [x/M + (A-x)/m - 1 for x in (x_hi, x_lo)]
            print(" ", mode, "x_min", x_lo, "x_max", x_hi)
            enclosure(limits, j_bounds[i], 3)


def triples(total):
    for pos in range(total + 1):
        for zero in range(total + 1 - pos):
            yield (pos, zero, total - pos - zero)


def identities():
    # One supported gain, two supported losses with 20 draws per action.
    n_gain, n_loss = 20, 40
    gain_tables = list(triples(n_gain))
    loss_tables = list(triples(n_loss))
    q = F(n_gain, n_gain + n_loss)
    # Pair every gain composition with all pure loss classes and mixed loss
    # compositions. Every cell has a direct draw-count interpretation.
    count = 0
    for gains, losses in itertools.product(gain_tables, loss_tables[::23] + [(0, n_loss, 0), (n_loss, 0, 0)]):
        gain = [F(x, n_gain) for x in gains]
        loss = [F(x, n_loss) for x in losses]
        delta = [g-l for g, l in zip(gain, loss)]
        tv = sum(map(abs, delta)) / 2
        agreement = F(gains[0] + losses[2], n_gain + n_loss)
        require(agreement == q*gain[0] + (1-q)*(1-loss[0]-loss[1]), (gains, losses, "A"))
        require(sum(delta) == 0 and tv == max(map(abs, delta)), (gains, losses, "TV"))
        best = sum(max(g, l) for g, l in zip(gain, loss)) / 2
        require(best == (1+tv)/2 and best-F(1, 2) == tv/2, (gains, losses, "BA"))
        count += 1
    print("PASS direct matches vs A; half-L1 vs max; optimal BA vs (1+TV)/2:", count, "table pairs")
    own = list(triples(10))
    for pos, zero, neg in own:
        require(1-F(pos, 10) == F(neg, 10)+F(zero, 10), ("J_own", pos, zero, neg))
    print("PASS J_own direct (all gains positive) vs L_supported + Z_own,loss:", len(own), "loss tables")
    print("Gain (+,0,-)=(11,0,9)/20; loss=(9,0,11)/20: TV=0.10, BA=0.55, BA-0.50=0.05")


def near_zero_example():
    # Only the two digest-checked arithmetic modules; all arrays synthetic.
    sys.path[:0] = [str(CORE.parent), str(K.parent)]
    import numpy as np
    import cl474_core as core
    require(Path(core.__file__).resolve() == CORE and Path(core.C.__file__).resolve() == K, "arithmetic imports")
    b = np.repeat((2.**(np.arange(30) % 10)/64)[:, None], 2, axis=1)
    a = b[np.random.default_rng(7).permutation(30)]
    traj = np.repeat(np.stack([b, a])[:, None], 6, axis=1).astype(np.float32)
    _, fields = core.window_fields(traj, np.ones((2, 6)), np.zeros((30, 2)), 0)
    print("Synthetic frame permutation; exact D=g=0; NumPy", np.__version__)
    for mode in ("min6", "top1"):
        d, delta, _, u = fields[mode]
        print(mode, "observed D, g (mm)", d[1], core.project(delta, u)[1])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    require(sys.dont_write_bytecode, "run with python -B")
    print("Python", sys.version.split()[0], os.name)
    candidate = hashes()
    citations(candidate)
    development(candidate)
    identities()
    near_zero_example()
    print("End of offline checks.")
```

## 附录二　完整标准输出

```text
Python 3.9.13 nt
cl486_projection_sign_v0_4/DISPATCH_CODEX_RESOLUTION_CHECK_v0_5.md expected 1356a64e1d8ca2f06f2f3bf0e025c3a66ebb55636d0a59a593215d5a94ce017f actual 1356a64e1d8ca2f06f2f3bf0e025c3a66ebb55636d0a59a593215d5a94ce017f
cl486_projection_sign_v0_4/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_5_CANDIDATE.md expected cedef5600eb819505cf8fe7c2ef7e7a699b9d0f1e7f61c3d81762cd26ecc9fd9 actual cedef5600eb819505cf8fe7c2ef7e7a699b9d0f1e7f61c3d81762cd26ecc9fd9
cl486_projection_sign_v0_4/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_4_CANDIDATE.md expected 3d77787173988488404200130110f7fd3db87b5de1fc7329df240e600810b137 actual 3d77787173988488404200130110f7fd3db87b5de1fc7329df240e600810b137
cl486_projection_sign_v0_4/resolution_codex/RESOLUTION_CHECK_v0_4.md expected fb434151b64a6b077c3ff9f3b5bb08a01ef685be2f7f2a3543f747566b30def0 actual fb434151b64a6b077c3ff9f3b5bb08a01ef685be2f7f2a3543f747566b30def0
cl486_projection_sign_v0_4/round36_codex/RESPONSE_ROUND36.md expected 4a9ab4472793472c4bef1716d787cb25bf4a247304fce87ef7cf6ed618bc83c7 actual 4a9ab4472793472c4bef1716d787cb25bf4a247304fce87ef7cf6ed618bc83c7
cl486_projection_sign_v0_4/round36_fable52/RESPONSE_ROUND36.md expected f3570107a321c55e671bb0ab4dff672d38fbec5196cf9fd45739c50ded33b521 actual f3570107a321c55e671bb0ab4dff672d38fbec5196cf9fd45739c50ded33b521
cl486_projection_sign_v0_4/READING_ROUND36.md expected cd2bf33b52fb7ff5fe4757c9c6d4b7f2e49446c8dee9a9973c034be14d5a7bd0 actual cd2bf33b52fb7ff5fe4757c9c6d4b7f2e49446c8dee9a9973c034be14d5a7bd0
cl486_projection_sign_v0_4/RULINGS_2026-11-22_1308_donor_and_womd_seeds.md expected 2a5d88fd9e0f552401548356d79096ee588635b685824730dffb4ebe01321696 actual 2a5d88fd9e0f552401548356d79096ee588635b685824730dffb4ebe01321696
cl486_projection_sign_v0_4/resolution_codex/RESOLUTION_CHECK_v0_4.md expected fb434151b64a6b077c3ff9f3b5bb08a01ef685be2f7f2a3543f747566b30def0 actual fb434151b64a6b077c3ff9f3b5bb08a01ef685be2f7f2a3543f747566b30def0
cl486_projection_sign_v0_4/round36_codex/RESPONSE_ROUND36.md expected 4a9ab4472793472c4bef1716d787cb25bf4a247304fce87ef7cf6ed618bc83c7 actual 4a9ab4472793472c4bef1716d787cb25bf4a247304fce87ef7cf6ed618bc83c7
cl486_projection_sign_v0_4/round36_fable52/RESPONSE_ROUND36.md expected f3570107a321c55e671bb0ab4dff672d38fbec5196cf9fd45739c50ded33b521 actual f3570107a321c55e671bb0ab4dff672d38fbec5196cf9fd45739c50ded33b521
cl474_projection_sign_deletion_minade6/code/cl474_core.py expected 5998c8fea6c6321c06d7ebbfe775d28458dcb8f6d9c884dc8778f84e4e73a945 actual 5998c8fea6c6321c06d7ebbfe775d28458dcb8f6d9c884dc8778f84e4e73a945
cl474_projection_sign_deletion_minade6/code/cl474_run.py expected ecffbba36cf000580bf5c6461407c726c95e28ca765dffe5fbbe441d6bd98d99 actual ecffbba36cf000580bf5c6461407c726c95e28ca765dffe5fbbe441d6bd98d99
cl474_projection_sign_deletion_minade6/code/report.py expected 34279ffde13ccb558a286e07bd0abf2dcc77f72b272b8d301ac02c42fadee844 actual 34279ffde13ccb558a286e07bd0abf2dcc77f72b272b8d301ac02c42fadee844
cl240_placebo_truth_and_round2/code/cl240_core.py expected 00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40 actual 00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40
cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md expected 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12 actual 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md expected 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87 actual 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md expected 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e actual 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
cl474_projection_sign_deletion_minade6/RESULTS_CL474.json expected 4fa917fe0523a4f93749ca15b776fff0f546777e92559ecc2431d83ec6e27ba1 actual 4fa917fe0523a4f93749ca15b776fff0f546777e92559ecc2431d83ec6e27ba1
cl486_projection_sign_v0_4/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_4_CANDIDATE.md expected 3d777871 actual 3d77787173988488404200130110f7fd3db87b5de1fc7329df240e600810b137
PASS dispatch + 7 inputs; candidate 11 full digests + 1 prefix
candidate line 56
cl474_projection_sign_deletion_minade6/code/cl474_core.py:11-16
 11 | def best_mode(ade, top):
 12 |     # An exact tie that includes the probability winner retains that winner.
 13 |     # All other ties use the lowest index among the ADE minimizers.
 14 |     first = np.argmin(ade, axis=1)
 15 |     row = np.arange(len(ade))
 16 |     return np.where(ade[row, top] == ade[row, first], top, first)
candidate line 57
cl474_projection_sign_deletion_minade6/code/cl474_core.py:19-38
 19 | def window_fields(traj, probs, y, s0):
 20 |     xy = np.asarray(traj[:, :, :30, :2], dtype=np.float64)
 21 |     top_xy, top = C.top1_xy(traj, probs)
 22 |     ade = C.ade_mm(xy, y)
 23 |     best = best_mode(ade, top)
 24 |     rows = np.arange(len(xy))
 25 |     winner = xy[rows, best]
 26 |     fixed = xy[:, best[s0]]
 27 |     gain6 = ade[s0, best[s0]] - ade[rows, best]
 28 |     motion = 1000. * np.linalg.norm(xy - xy[s0], axis=-1).mean(axis=-1).mean(axis=-1)
 29 |     fields = {
 30 |         "top1": (C.gains(top_xy, s0, y), top_xy - top_xy[s0], top != top[s0], unit(top_xy[s0] - y)),
 31 |         "min6": (gain6, winner - winner[s0], best != best[s0], unit(winner[s0] - y)),
 32 |         "fixed6": (gain6, fixed - fixed[s0], best != best[s0], unit(winner[s0] - y)),
 33 |     }
 34 |     return motion, fields
 35 | 
 36 | 
 37 | def project(delta, direction):
 38 |     return -1000. * np.einsum("mtk,tk->m", delta, direction) / C.SCORE_FRAMES
candidate line 62
cl474_projection_sign_deletion_minade6/code/cl474_run.py:138-138
138 |         if int(wq[w]["L_w"]) >= 1:
candidate line 94
cl474_projection_sign_deletion_minade6/code/cl474_core.py:70-79
 70 |     def add(self, d, g, donors, mask):
 71 |         if not np.any(mask):
 72 |             return
 73 |         signs = np.sign(d[mask])
 74 |         values = np.array([(signs == np.sign(g[mask])).sum(), (signs > 0).sum(),
 75 |                            (signs[:, None] == np.sign(donors[mask])).sum() / C.R_DONOR])
 76 |         self.total += values
 77 |         self.window_sum += values / len(signs)
 78 |         self.windows += 1
 79 |         self.n += len(signs)
candidate line 94
cl474_projection_sign_deletion_minade6/code/cl474_core.py:108-111
108 |         for cut in (0, 1):
109 |             keep = np.abs(d) > cut
110 |             for part, mask in [("all", keep), ("stay", keep & ~switch), ("switch", keep & switch)]:
111 |                 self.sign[str(cut), part].add(d, g, donors, mask)
candidate line 153
cl474_projection_sign_deletion_minade6/code/cl474_core.py:113-124
113 |     def finish(self):
114 |         d, g, m = (map(np.concatenate, zip(*self.parts)) if self.parts else (np.array([]),) * 3)
115 |         out = dict(actions=len(d), windows=self.windows, top_windows=self.best_n,
116 |                    top_agreement=self.best_hits / self.best_n if self.best_n else None,
117 |                    switch_rate=self.switched / len(d) if len(d) else None,
118 |                    pooled=pooled_spearman(d, g), magnitude_motion=pooled_spearman(np.abs(d), m),
119 |                    sign_motion=pooled_spearman(np.sign(d), m))
120 |         for key, values in self.corr.items():
121 |             out[key] = dict(summary(values), n=len(values), excluded=self.windows-len(values),
122 |                             too_few=self.too_few, constant=self.windows-self.too_few-len(values))
123 |         out["sign"] = {c: {p: self.sign[c, p].finish() for p in ("all", "stay", "switch")} for c in ("0", "1")}
124 |         return out
candidate line 154
cl474_projection_sign_deletion_minade6/code/cl474_core.py:28-28
 28 |     motion = 1000. * np.linalg.norm(xy - xy[s0], axis=-1).mean(axis=-1).mean(axis=-1)
candidate line 206
cl474_projection_sign_deletion_minade6/code/cl474_run.py:129-130
129 |         if len(pool) == 0:
130 |             raise RuntimeError("empty CL240 donor pool")
candidate line 214
cl436_womd_reader_implementation/code/womdr/seed_main.py:285-291
285 |         seed_ctx = {'seed': seed, 'final': final, 'compact': compact, 'scenes': scenes, 'truth': truth, 'M': M, 'D': D,
286 |                     'mapping': mapping, 'metas': metas, 'cache': cache, 'ES': ES, 'SC': SC, 'SCORING': SCORING,
287 |                     'cfg': cfg, 'W': W, 'gate': gate, 'aggregates': aggregates, 'extra': extra, 'stage0': stage0_by,
288 |                     'rows18': rows18}
289 |         for h in hooks:
290 |             stage = h.name
291 |             h.run(seed_ctx)
candidate line 214
cl436_womd_reader_implementation/code/womdr/item12.py:54-58
 54 |         ledger = IN.Ledger(dict(cfg['ledgers'][str(seed)], cache_index_sha256=cfg['cache']['index_sha256']),
 55 |                            ctx['cache'], seed)
 56 |         Y0s, E, M6s, K0s, probs0, Ys, kinds = [], [], [], [], [], [], []
 57 |         for w in final:
 58 |             arrays, _ = ledger.load(w)
candidate line 215
cl436_womd_reader_implementation/code/womdr/item12.py:71-73
 71 |         J0 = np.array([float(C.ade_mm(Y0[i], Y0[i] - E[i])) for i in range(n)])
 72 |         tiers = [C.speed_tier(x) for x in v0]
 73 |         pools = C.donor_pools(tiers, list(range(n)), J0, list(final))
candidate line 215
cl436_womd_reader_implementation/code/womdr/item12.py:89-91
 89 |             if len(pools[i]):
 90 |                 rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261118, 12, sidx, int(lex[w])])))
 91 |                 dons = pools[i][rng.integers(0, len(pools[i]), size=C.R_DONOR)]
PASS 12 candidate code spans; prose locators and additional evidence follow
cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md:59-59
 59 | 1. Await three seed status records. Validate all fine-grained identities and common population/draw bindings. Census the three usability gates, name each missing pair. Archive failed seeds. With exactly two passers use both for eligible pooled analyses and put “三颗登记种子中两颗通过” wherever those results are shown. With one, report its numbers only, no pool/Δ/state or §7 readings. With zero, gate outcomes plus NA pooled quantities; items 9/10 readings inapplicable, other readings NA. Apply eligibility for each forecast before checking its dependencies. A:388–397; W:107.
cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md:169-169
169 | | 007 · 2 · Usability | B:66,78; W:89 | Paired mean of J(S0)−J(CV), mm. Pass iff finite upper 95% limit <0. Report n, point, both limits and Boolean | Paired CV-supported final scenes per seed | Original native J, CV J | F95 | F; NA or upper=0 fails gate | CL197 → formal | Scalar / draws |
cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md:27-27
 27 | **1.5　数据边界与先后**　dev 暴露工作须先完成，7b 获批前不读取、不列出 confirmation 数据或结果；此次起草亦不打开切分清单。sealed 始终禁读禁列。获批后按 11.21 在受保护的写入与资格环节构建 H5、独立对键并核对评分掩码，之后才做无标签前向及账本。动作进程只接收获准的决策时输入、安全键与资格标志，不能读取写入器物化的未来轨迹、目标、误差或评分标签；用冻结参数生成策略动作和 P_diff 分数，连同参照选择、P_diff 切点与归格、各系统 M2 供体映射及各自 SHA-256、跨系统共同窗口／动作身份核查、各车日暴露标志、两尺度历史命中键及标签前计数一并封存；之后才接入标签，只读一次。留出集不用于拟合、调参或选策略。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:440；POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:209〕〔裁定：11-17 00:31 记录第 3 条；11-19 21:26 记录第 4 条；11-19 15:46 记录第 26 轮第 3 问〕 〔裁定：11-20 10:47 记录〕〔定义：F29:117–135；F29:420–444；F29:555–566〕
cl436_womd_reader_implementation/code/womdr/items18.py:224-230
224 | def usability_gate(stats):
225 |     """Item 2 (row 007): pass iff the finite upper 95% limit of model_minus_CV is strictly below zero."""
226 |     s = stats.get('model_minus_CV') or {}
227 |     ci = s.get('ci95')
228 |     passed = bool(ci is not None and ci[1] is not None and math.isfinite(ci[1]) and ci[1] < 0)
229 |     return {'n': s.get('n', 0), 'point': s.get('mean'), 'low': ci[0] if ci else None, 'high': ci[1] if ci else None,
230 |             'pass': passed}
cl436_womd_reader_implementation/code/womdr/joint_main.py:207-212
207 |         gates = {s: bool(agg[s]['gate']['pass']) for s in SEEDS}
208 |         passers = [s for s in SEEDS if gates[s]]
209 |         census = {'gates': {str(s): gates[s] for s in SEEDS}, 'passing': passers, 'n_passing': len(passers),
210 |                   'missing_pairs': ['%d-%d' % p for p in PAIRS if not (p[0] in passers and p[1] in passers)],
211 |                   'archived_seeds': [s for s in SEEDS if s not in passers],
212 |                   'label': LIT_TWO_OF_THREE if len(passers) == 2 else None}
cl436_womd_reader_implementation/code/womdr/readings.py:89-97
 89 | def pass_status(npass):
 90 |     """Applicability of pooled quantities and section-7 readings by passer count (A:388-397; spec 59)."""
 91 |     if npass >= 3:
 92 |         return None
 93 |     if npass == 2:
 94 |         return LIT_TWO_OF_THREE
 95 |     if npass == 1:
 96 |         return 'NA: only one passing seed (numbers only; no pool, Delta_W, state or section-7 reading)'
 97 |     return 'NA: no passing seed'
cl436_womd_reader_implementation/code/womdr/readings.py:105-112
105 |     plabel = pass_status(npass)
106 |     small = n <= SUPPRESS_AT                   # joint-path pooled points and bands: suppressed before the first write
107 |     pool_ok = npass >= 2 and not small
108 |     if npass >= 2 and small:
109 |         plabel = 'suppressed_small_cell: <= 4 final scenes (spec 439)'
110 | 
111 |     def seed_status(s):
112 |         return 'descriptive' if s in passers else 'archived: usability gate failed (not interpreted)'
cl436_womd_reader_implementation/code/womdr/common.py:42-42
 42 | LIT_TWO_OF_THREE = '三颗登记种子中两颗通过'
cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md:439-439
439 | **Forbidden**: truth coordinates or reconstructable label arrays; raw future/frame masks beyond the single eligibility Boolean; per-frame errors, residuals, signed-error series or signed per-unit profile tables; forbidden small-cell quantiles including medians/HSM, extrema and bootstrap endpoints; any other unlisted payload. Never write predictions or label copies as new reader products. No new granular output off 241. Apply these rules to worker IPC, serializers, temporary files, staging, logs, error handlers, scratch, swap/spill and crash dumps. Count **distinct supporting scenes/records**, before any quantile writer. At ≤4 an addendum report cell gives only identifying/suppression metadata and count, including in internal report copies; registered C-train parameters are sealed inputs. Preserve frozen reporting rules subject to the disk prohibition on small-cell quantiles. A:335,409,557; W:111–115; X:50. Cross-seed pooling of two or three checkpoints does not make a cell a two- or three-scene cell.
cl117_port_entry/rev11/tests/real_chain/unitraj/datasets/base_dataset.py:664-668
664 |                 print(f'Warning: object type in data is not a selected type for scene_id={scene_id}')
665 |                 continue
666 | 
667 |             center_objects_list.append(obj_trajs_full[obj_idx, current_time_index])
668 |             track_index_to_predict_selected.append(obj_idx)
cl117_port_entry/rev11/tests/real_chain/unitraj/datasets/base_dataset.py:585-598
585 |         obj_trajs_future = self.transform_trajs_to_center_coords(
586 |             obj_trajs=obj_trajs_future,
587 |             center_xyz=center_objects[:, 0:3],
588 |             center_heading=center_objects[:, 6],
589 |             heading_index=6, rot_vel_index=[7, 8]
590 |         )
591 |         obj_trajs_future_state = obj_trajs_future[:, :, :, [0, 1, 7, 8]]  # (x, y, vx, vy)
592 |         obj_trajs_future_mask = obj_trajs_future[:, :, :, -1]
593 |         obj_trajs_future_state[obj_trajs_future_mask == 0] = 0
594 | 
595 |         center_obj_idxs = np.arange(len(track_index_to_predict))
596 |         center_gt_trajs = obj_trajs_future_state[center_obj_idxs, track_index_to_predict]
597 |         center_gt_trajs_mask = obj_trajs_future_mask[center_obj_idxs, track_index_to_predict]
598 |         center_gt_trajs[center_gt_trajs_mask == 0] = 0
cl117_port_entry/rev11/tests/real_chain/unitraj/datasets/base_dataset.py:676-698
676 |     def transform_trajs_to_center_coords(self, obj_trajs, center_xyz, center_heading, heading_index,
677 |                                          rot_vel_index=None):
678 |         """
679 |         Args:
680 |             obj_trajs (num_objects, num_timestamps, num_attrs):
681 |                 first three values of num_attrs are [x, y, z] or [x, y]
682 |             center_xyz (num_center_objects, 3 or 2): [x, y, z] or [x, y]
683 |             center_heading (num_center_objects):
684 |             heading_index: the index of heading angle in the num_attr-axis of obj_trajs
685 |         """
686 |         num_objects, num_timestamps, num_attrs = obj_trajs.shape
687 |         num_center_objects = center_xyz.shape[0]
688 |         assert center_xyz.shape[0] == center_heading.shape[0]
689 |         assert center_xyz.shape[1] in [3, 2]
690 | 
691 |         obj_trajs = np.tile(obj_trajs[None, :, :, :], (num_center_objects, 1, 1, 1))
692 |         obj_trajs[:, :, :, 0:center_xyz.shape[1]] -= center_xyz[:, None, None, :]
693 |         obj_trajs[:, :, :, 0:2] = common_utils.rotate_points_along_z(
694 |             points=obj_trajs[:, :, :, 0:2].reshape(num_center_objects, -1, 2),
695 |             angle=-center_heading
696 |         ).reshape(num_center_objects, num_objects, num_timestamps, 2)
697 | 
698 |         obj_trajs[:, :, :, heading_index] -= center_heading[:, None, None]
cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md:52-52
 52 | 4. Score the original native, legal deletion and replacement actions and the separate order controls. Top-1 = first maximum stored probability for that action. ADE is 1000 times mean Euclidean xy error over the valid first 30 future frames in metres in the common anchor-heading coordinates. Compute each action's signed gain J(own native)−J(action) in mm. Generate the minimal auxiliary mode/weighted/min ADE scalar projections for ordinary wrappers. Compute CV with the bound historical reference and the model-minus-CV paired gate; compute all frozen single-seed statistics including the annotation controls. Report each seed’s native E and the paired CV gate. The formal run computes no WOMD/nuPlan native-error ratio. Retain failed-seed error results for archive (B:65–78; Mask:7–12; W:38–42,63–65,89).
cl240_placebo_truth_and_round2/code/cl240_core.py:3-4
  3 | Notation (spec section 0).  For one window: Yhat[a] = Top-1-mode trajectory of action a (first 30 output frames, x/y, m,
  4 | output frame of the predictor); y0 = Yhat[S0]; y = truth (m).  e = y0 - y (native error field), delta_a = Yhat[a] - y0.
cl474_projection_sign_deletion_minade6/code/cl474_run.py:139-145
139 |             masks["legal_delete"] = masks["delete"]
140 |         for name, (d, delta, switched, direction) in fields.items():
141 |             donors = directions["top1" if name == "top1" else "min6"][draws]
142 |             g = K.project(delta, direction)
143 |             alt = -1000. * np.einsum("mtk,rtk->mr", delta, donors) / C.SCORE_FRAMES
144 |             for part, mask in masks.items():
145 |                 groups[name][part].add(d[mask], g[mask], motion[mask], switched[mask], alt[mask])
20261006 all N=22654 H=21774 B=11439 P=11439 or 11215 candidate L 2067/2243 10559/11439
  exact [2067/2243, 10559/11439] ~ [0.921533660276, 0.923070198444]
  PASS outward at 4 decimals and contains both: ('0.9215', '0.9231')
20261006 switch N=1312 H=747 B=684 P=684 or 628 candidate L 63/628 119/684
20261006 stored M, A 1262359848150437/2500000000000000 645711022336013/1250000000000000
  Q5 stored decimals x_min 53781892822463/2500000000000000 x_max 1262359848150437/2500000000000000
  exact [377431123657/16073248725319, 53781892822463/1262359848150437] ~ [0.023481943825, 0.042604248623]
  PASS outward at 3 decimals and contains both: ('0.023', '0.043')
  Q5 count reconstruction x_min 9747/453080 x_max 11439/22654
  exact [5267/224300, 1083/25420] ~ [0.023481943825, 0.042604248623]
  PASS outward at 3 decimals and contains both: ('0.023', '0.043')
20261007 all N=23102 H=22145 B=11747 P=11747 or 11355 candidate L 3466/3785 10790/11747
  exact [3466/3785, 10790/11747] ~ [0.915719947160, 0.918532391249]
  PASS outward at 4 decimals and contains both: ('0.9157', '0.9186')
20261007 switch N=1447 H=855 B=753 P=753 or 694 candidate L 51/347 161/753
20261007 stored M, A 50848411392953/100000000000000 2553794043805727/5000000000000000
  Q5 stored decimals x_min 96214613453377/5000000000000000 x_max 50848411392953/100000000000000
  exact [11373474158077/2457579430352350, 96214613453377/2542420569647650] ~ [0.004627917217, 0.037843704776]
  PASS outward at 3 decimals and contains both: ('0.004', '0.038')
  Q5 count reconstruction x_min 8891/462040 x_max 11747/23102
  exact [1051/227100, 523/13820] ~ [0.004627917217, 0.037843704776]
  PASS outward at 3 decimals and contains both: ('0.004', '0.038')
20261008 all N=23159 H=22164 B=11710 P=11710 or 11449 candidate L 10454/11449 2143/2342
  exact [10454/11449, 2143/2342] ~ [0.913092846537, 0.915029888984]
  PASS outward at 4 decimals and contains both: ('0.9130', '0.9151')
20261008 switch N=1411 H=876 B=734 P=734 or 677 candidate L 142/677 199/734
20261008 stored M, A 2528174791657671/5000000000000000 5169804395699293/10000000000000000
  Q5 stored decimals x_min 45230795802927/2000000000000000 x_max 2528174791657671/5000000000000000
  exact [113454812383951/4943650416684658, 75384659671545/1685449861105114] ~ [0.022949602585, 0.044726729291]
  PASS outward at 3 decimals and contains both: ('0.022', '0.045')
  Q5 count reconstruction x_min 2095/92636 x_max 11710/23159
  exact [1051/45796, 419/9368] ~ [0.022949602585, 0.044726729291]
  PASS outward at 3 decimals and contains both: ('0.022', '0.045')
PASS direct matches vs A; half-L1 vs max; optimal BA vs (1+TV)/2: 9240 table pairs
PASS J_own direct (all gains positive) vs L_supported + Z_own,loss: 66 loss tables
Gain (+,0,-)=(11,0,9)/20; loss=(9,0,11)/20: TV=0.10, BA=0.55, BA-0.50=0.05
Synthetic frame permutation; exact D=g=0; NumPy 2.0.2
min6 observed D, g (mm) 4.547473508864641e-13 -5.921189464667502e-14
top1 observed D, g (mm) 4.547473508864641e-13 -5.921189464667502e-14
End of offline checks.
```
