"""Create a research record from frozen result snapshots; no model inference."""
import csv
import hashlib
import html
import json
import math
import shutil
from pathlib import Path

import numpy as np
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (Flowable, Image, PageBreak, Paragraph,
                              SimpleDocTemplate, Spacer, Table, TableStyle)

ROOT = Path(__file__).resolve().parents[1]
DOWNLOADS = Path('C:/Users/12254/Downloads')
OUT = ROOT / 'output/route1_pilot_record_v1'
OUT.mkdir(parents=True, exist_ok=True)
DATA = OUT / 'data'
DATA.mkdir(exist_ok=True)
TMP = ROOT / 'tmp/pdfs/route1_record'
TMP.mkdir(parents=True, exist_ok=True)

def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))

def read_csv(path):
    with Path(path).open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def write_json(path, obj):
    Path(path).write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding='utf-8')

snapshots = {
    'p2_summary.json': DOWNLOADS / 'summary.json',
    'p2_transfer_per_scene.csv': DOWNLOADS / 'transfer_per_scene.csv',
    'p2_transfer_summary.csv': DOWNLOADS / 'transfer_summary.csv',
    'p2_sensitivity_per_scene.csv': DOWNLOADS / 'sensitivity_per_scene.csv',
    'structure_summary_v1_1.json': DOWNLOADS / 'summary_diagnostic_transfer_structure_v1_1.json',
    'structure_per_scene.csv': DOWNLOADS / 'structure_per_scene.csv',
    'p1_recovered_excerpt.json': ROOT / 'work/route1_p1_recovered.json',
    'p1_p2_design_original.md': ROOT / 'outputs/transfer_pilots_v1/DESIGN.md',
    'p1_p2_protocol_v1.json': ROOT / 'outputs/transfer_pilots_v1/protocol.json',
    'wayformer_contract_review.json': ROOT / 'outputs/transfer_p2_verified_v1/p2_contract_review_v1.json',
    'models_p2_verified.json': ROOT / 'outputs/transfer_p2_verified_v1/models_p2_verified_v1.json',
}
for name, src in snapshots.items():
    assert src.is_file(), src
    shutil.copyfile(src, DATA / name)
p1 = read_json(DATA / 'p1_recovered_excerpt.json')
p2 = read_json(DATA / 'p2_summary.json')
structure = read_json(DATA / 'structure_summary_v1_1.json')
sr = read_csv(DATA / 'structure_per_scene.csv')
tr = read_csv(DATA / 'p2_transfer_per_scene.csv')
sens = read_csv(DATA / 'p2_sensitivity_per_scene.csv')
assert p1['panel_signature'] == p2['panel_signature'] == structure['panel_signature']
assert p1['scenes'] == p2['scenes'] == structure['scenes'] == 50
assert len(sr) == len(tr) == len(sens) == 100
assert len({r['group'] for r in sr}) == 40
for direction, stats in p2['directions'].items():
    source, target = direction.split('->')
    rows = [r for r in tr if r['source']==source and r['target']==target]
    assert len(rows)==50 and sum(int(r['swaps']) for r in rows)==23094
    for column, reported in [('T','mean_T'), ('target_baseline_ADE','mean_target_ADE'),
                             ('transferred_ADE','mean_transferred_ADE'), ('T_minus_uniform','mean_T_minus_uniform')]:
        assert math.isclose(np.mean([float(r[column]) for r in rows]), stats['all'][reported], abs_tol=1e-12)
for target in ['skillformer_v2','direct_wayformer']:
    rows=[r for r in sr if r['target']==target]
    for col, measurement in structure['directions']['skillformer_v3->'+target]['measures'].items():
        assert math.isclose(np.mean([float(r[col]) for r in rows]), measurement['mean'], abs_tol=1e-12)
assert math.isclose(p1['directions']['skillformer_v3->skillformer_v2']['all']['mean_T'],
                    structure['directions']['skillformer_v3->skillformer_v2']['measures']['top1_gain_m']['mean'], abs_tol=1e-15)

sensitivity = {}
for model in ['skillformer_v3','direct_wayformer']:
    rows=[r for r in sens if r['model']==model]
    assert len(rows)==50
    sensitivity[model] = {key: float(np.mean([float(r[col]) for r in rows])) for key,col in [
        ('baseline_ADE_m','J0'), ('G1_m','G1'), ('mean_G1_over_J0','G1_over_J0'),
        ('mean_beneficial_swap_fraction','beneficial_swap_fraction')]}
directions = []
for label, key, summary in [('v3 → v2','skillformer_v3->skillformer_v2',p1),
                            ('v2 → v3','skillformer_v2->skillformer_v3',p1),
                            ('v3 → Wayformer','skillformer_v3->direct_wayformer',p2),
                            ('Wayformer → v3','direct_wayformer->skillformer_v3',p2)]:
    directions.append((label, key, summary['directions'][key]))

def number(x, digits=5):
    return f'{x:.{digits}f}'

def interval(mean, ci, scale=1, digits=5):
    return f'{mean*scale:.{digits}f} [{ci[0]*scale:.{digits}f}, {ci[1]*scale:.{digits}f}]'

def direction_tables():
    first=[['迁移方向','目标 baseline ADE','迁移后 ADE','平均 T [95%区间]','改善 / 恶化 / 持平']]
    controls=[['方向','T - 均匀随机','T - 固定换出 / 随机换入','T - 固定换入 / 随机换出']]
    retention=[['方向','均值ADE相对下降','目标 headroom 保留 Q','精确最优动作一致']]
    for label,key,result in directions:
        a,c=result['all'],result['descriptive_ci95']
        first.append([label,number(a['mean_target_ADE']),number(a['mean_transferred_ADE']),
                      interval(a['mean_T'],c['mean_T']),f"{a['beneficial']} / {a['harmful']} / {a['numerical_tie']}"])
        controls.append([label]+[interval(a[k],c[k]) for k in ['mean_T_minus_uniform',
                'mean_T_minus_fixed_out_random_in','mean_T_minus_fixed_in_random_out']])
        retention.append([label, f"{100*a['relative_reduction_of_mean_ADE']:.2f}%",
                          f"{100*a['aggregate_retention']:.2f}%",f"{round(a['exact_action_agreement']*50)} / 50"])
    return first,controls,retention

primary_table,control_table,retention_table=direction_tables()
structure_rows=[['结构指标','v3 → v2','v3 → Wayformer']]
metric_specs=[('Spearman 排序相关','spearman',1,4),('Top-5% 平均收益 U，m','top5_gain_m',1,5),
              ('相对均匀随机额外收益 E，m','top5_excess_over_uniform_m',1,5),
              ('平均每场景 U / J₀，%','top5_gain_over_J0',100,2),
              ('平均每场景 E / J₀，%','top5_excess_over_uniform_over_J0',100,2)]
for title,metric,scale,digits in metric_specs:
    values=[]
    for target in ['skillformer_v2','direct_wayformer']:
        measure=structure['directions']['skillformer_v3->'+target]['measures'][metric]
        values.append(interval(measure['mean'], measure['descriptive_recording_bootstrap_ci95'],scale,digits))
    structure_rows.append([title]+values)
structure_rows.append(['改善 / 恶化 / 持平','28 / 22 / 0','21 / 28 / 1'])
paired_rows=[['v2 - Wayformer 的配对差值','均值 [95%区间]']]
for title,key,scale,digits in [('排序相关性差','spearman',1,4),
                             ('归一化收益差，百分点','top5_gain_over_J0',100,2),
                             ('归一化随机对照额外收益差，百分点','top5_excess_over_uniform_over_J0',100,2)]:
    m=structure['paired_target_contrast']['measures'][key]
    paired_rows.append([title,interval(m['mean'],m['descriptive_recording_bootstrap_ci95'],scale,digits)])

def md_table(rows):
    return '\n'.join(['| '+' | '.join(rows[0])+' |', '| '+' | '.join(['---']*len(rows[0]))+' |']+
                     ['| '+' | '.join(row)+' |' for row in rows[1:]])

md = r'''# 路线一：固定预算上下文迁移 Pilot 记录

记录日期：2026-10-01。范围：P1、P2 及 P2 后的结构迁移补充分析。本文记录已完成工作；不包含执行代码。

## 1. 问题与共同实验域

问题：模型 A 用真实未来轨迹识别出的较好邻车组合，在同一场景的冻结模型 B 上是否仍然有益？
从已核验的 221 个 N>K 场景中，以不读取收益的 recording round-robin 规则抽取 50 个场景；覆盖 40/40 个可用录制日志组。seed=20260930。每场景等权，按完整 timestamp+vehicle recording 将 DB segments 合并。
它描述固定面板，不是整个 221 场景总体的简单随机抽样估计。

共同约束：K=18 个邻车，ego 固定在第 0 行，共 19 行；历史 20 帧，未来 30 帧 XY；保留原非 Top-K 过滤、100-track cap、缺失帧表示、原始数值 ID；重组后按原距离全序排序。ego、map、坐标和预测目标不变。模型冻结，仅前向诊断。
每模型完整 r=1 壳共 23,094 个合法替换，不使用 rank cutoff。

\[
S_0=\operatorname{TopK}_{\mathrm{distance}}(\mathcal A_s),\quad
S_{o,i}=S_0\setminus\{o\}\cup\{i\},\quad M_s=18(N_s-18).
\]
\[
J_{s,m}(S)=\frac1{30}\sum_{t=1}^{30}\|\widehat y_{s,m,t}(S)-y_{s,t}\|_2,
\quad D_{s,m}(o,i)=J_{s,m}(S_0)-J_{s,m}(S_{o,i}).
\]

SkillFormer 为单轨迹。Wayformer 用模型 score 最高的模式，模式选择不读取 GT。共同目标是单轨迹/top-score ADE；不是原 Wayformer minADE@6。其原生预算为 19 个邻车+ego=20 行，本研究为共同 19 行输入干预，因此不是原生 baseline 复现。

## 2. P1/P2 单动作迁移设计

P1：已有 SkillFormer v3↔v2 checkpoint；P2：SkillFormer v3↔直接轨迹 Wayformer。v1 未参与完成结果。不同 version/epoch 不能当成独立随机训练种子。

\[
G_{1,m}=\max(0,\max_aD_{s,m}(a)),\quad D_{s,m}(\varnothing)=0.
\]
源模型最大收益超过 τ=10^{-5} m 时，取源收益最大动作；否则 no-op。精确 ties 按换出/换入 rank 的既定次序处理。
\[
a^*_{s,A}=\arg\max_a D_{s,A}(a)\ \text{(含预设 no-op 规则)},\qquad
T_{A\to B}(s)=D_{s,B}(a^*_{s,A}).
\]
T>τ 为改善，T<−τ 为恶化，其余数值持平；负值原样保留。四个方向的 50 场景均 source-active。

随机对照为完整合法壳的精确均值：μ_B=M_s^{-1}∑_{o,i}D_B(o,i)。固定换出/随机换入对照为该行均值；固定换入/随机换出为该列均值。源 no-op 场景的配对随机动作也为 no-op。
总体 headroom 保留 Q=∑T/∑G_{1,B}；均值 ADE 相对下降=∑T/∑J_{0,B}。不截断负迁移。
按完整录制日志配对重采样 2,000 次，报告描述性 percentile 95% 区间；不能将 swaps 当独立样本。
数值验收设计：baseline 重复 3 次，并重复最优、最差及最接近容差的干预；差异超过 τ 时停止。复用 v3 时须核验 checkpoint、VAE/stat、代码、候选池与动作重放。该验收设计不等于本归档包含全部原始重放记录。

## 3. 单动作迁移结果

单位 m；每方向 n=50。

__PRIMARY__

随机及条件对照的额外收益，m：

__CONTROL__

__RETENTION__

P1 的两个已有 checkpoint 有正的平均单动作迁移及随机对照额外收益。P2 的两个方向 T 和 T−均匀随机区间都跨零：跨该预测模型对的迁移收益尚未确立。0/50 最优动作一致也不能单独证明没有共享结构。
条件对照仅描述换出/换入效应。特别是 v3→Wayformer 的 T−固定换入/随机换出为负，说明源选换出对象在这个条件下没有优于随机；不能据此推导真实 agent 因果价值。

## 4. P2 附属组合敏感性

R_m(s)=G_{1,m}(s)/J_{s,m}(S_0)。以下是同面板、同目标的每场景等权结果：

__SENSITIVITY__

平均配对 R_v3−R_Wayformer=10.23 个百分点，95%描述性区间 [1.99,18.11]。两模型绝对精度不同，而且架构、head、训练与原生预算等因素未匹配；归一化不能把该差异归因于 skill-latent 机制。

## 5. P2 后结构迁移设计与结果

这是查看 P2 后固定的探索性补充，不是预注册确认。固定源模型为 P1 v3；目标分别为 v2 和 Wayformer，使用相同场景、动作壳和源选择。既有矩阵分析，无新增前向。
每场景 q_s=max(1,ceil(0.05M_s))，取 v3 收益最好的 q_s 个非 no-op 替换组成 Q_{s,A}。Top 比例固定 5%，不加正收益 gate，不按目标结果调参；精确 ties 采用 target-blind rank 顺序。共选择 1,177 个源动作。

\[
\rho_s=\operatorname{Spearman}(D_{s,A},D_{s,B}),\quad
U_{A\to B}(s)=\frac1{q_s}\sum_{a\in Q_{s,A}}D_{s,B}(a),\quad
E_{A\to B}(s)=U_{A\to B}(s)-\mu_{s,B}.
\]

Spearman 使用完整动作壳的精确 midrank。归一化为逐场景 U/J0、E/J0 再取均值；baseline≤10^{-5} m 时只置空归一化指标。本次没有排除场景、常数向量或 Top 边界 ties。

__STRUCTURE__

v3→v2 的排序相关性和绝对平均收益有弱正信号；归一化区间跨零。v3→Wayformer 的排序相关性和 Top-5% 收益尚不明确。

__PAIRED__

三个目标间配对差值区间都跨零。因此，不能由“v2 单独区间不跨零、Wayformer 单独区间跨零”声称同类模型迁移显著更强。

## 6. 数据含义与结论边界

平均绝对收益和平均场景相对收益衡量不同量：mean(U) 与 mean(U/J0) 不可互换，后者也不等于 mean(U)/mean(J0)。v2 的一个场景 baseline 为 0.01656 m、损失增加 0.01417 m，对应 85.6% 相对退化。该值仍高于分母阈值，按协议保留。

当前支持：在这个固定面板和这些既有 checkpoint 上，SkillFormer v2/v3 存在部分可迁移的组合收益信号；跨 Wayformer 的相应信号尚未获得明确支持。
当前不能支持：跨模型迁移边界已经被证明；发现模型无关的因果 agent value；skill-latent 放大敏感性；部署时 selector 可用或不可用。
源动作依赖未来 GT，目标评价仍使用同一个场景 GT。跨模型评价缓解只看源模型最大值的局限，却不构成未来信息完全独立的检验。单一 mini 数据、有限模型、训练来源与评估泛化局限全部保留。

## 7. 数据归档与核验范围

已保存当前上传 P2 和结构分析的 JSON/CSV 原字节快照及 SHA256 清单。当前 Downloads/summary.json 已为 P2；P1 双向汇总从历史原始文件读取的工具输出恢复，单独标注 recovered excerpt。它不是原 P1 文件字节快照，不声称原文件哈希。
P2 当前逐场景数据以及结构分析均值已复算。结构分析的完整分组 bootstrap 区间已在独立核验中复现。原始各模型 gain matrices、input_audit.json 和 P1 逐场景表没有收入本归档；源矩阵逐值相等及配置兼容性状态引用上传汇总的程序审计记录，不冒充本次独立原矩阵核验。

模型记录：SkillFormer v3 epoch64、v2 epoch52，共用指定 8D VAE；直接 Wayformer version0。详细模型配置与已审核输入/输出契约随 data/ 归档。
'''
sensitivity_rows=[['模型','Baseline ADE，m','平均 G₁，m','平均 G₁/J₀','有益替换比例均值']]
for model,label in [('skillformer_v3','SkillFormer v3'),('direct_wayformer','直接 Wayformer')]:
    x=sensitivity[model]
    sensitivity_rows.append([label,number(x['baseline_ADE_m']),number(x['G1_m']),
                             f"{100*x['mean_G1_over_J0']:.2f}%",f"{100*x['mean_beneficial_swap_fraction']:.2f}%"])
for token,rows in [('PRIMARY',primary_table),('CONTROL',control_table),('RETENTION',retention_table),
                   ('SENSITIVITY',sensitivity_rows),('STRUCTURE',structure_rows),('PAIRED',paired_rows)]:
    md=md.replace('__'+token+'__',md_table(rows))
(OUT/'路线一_Pilot实验记录.md').write_text(md,encoding='utf-8')

next_note = '''# 路线一：下一步研究判断

日期：2026-10-01；这是工作假设与有限确认计划，不是已成立的论文结论。

## 聚焦问题

固定邻车预算下，一个冻结预测器识别出的较好上下文替换，能否在另一个冻结预测器上继续改善预测，并优于均匀随机替换？
工作题目可暂记为“轨迹预测中固定预算上下文收益的跨预测器迁移”，英文工作名 Fixed-Budget Context Transfer in Motion Prediction。
这一问题直接延续已完成的 headroom、单动作迁移和 Top-5% 结构分析。可迁移性和模型依赖性都需要实测；不提前将结果写成迁移边界、普适 agent importance 或有效 selector。

## 下一步只做一次独立场景确认

先核查 checkpoint 与 VAE 的训练来源以及 full nuPlan 的可用日志。现有 50 场景已覆盖 40/40 日志组；同一 mini 里再换场景不构成日志独立确认。
若有满足条件的数据，在适当划分中选择与现有面板及能确认的训练日志不重叠的录制日志，以不读取模型收益的规则固定有限面板规模、样本身份和算力上限。尚未确认数据可用性，因此目前不指定不存在的场景清单。
复用现有 v3、v2、直接 Wayformer 和完整 r=1 前向框架。确认的主方向为 v3→v2、v3→Wayformer；反向单动作迁移保持为附属结果。

| 预先固定项目 | 确认内容 | 对课题的作用 |
| --- | --- | --- |
| 数据 | 新录制日志；先审计来源与划分，独立于当前已观察的面板 | 区分现面板偶然表现和新场景可复现表现 |
| 干预 | K=18、full eligible r=1，原排序与特征规则 | 与已有实验同域比较 |
| 源选择 | 同一 v3 源收益排序，固定 Top-5%=5%，无目标调参 | 直接确认已经观察到的结构迁移 |
| 主报告量 | 每目标 U、E=U−全壳均匀均值，单位 m，逐场景等权 | 同时检验相对 baseline 的改善和相对随机的选择价值 |
| 配套量 | 全壳 Spearman、U/J0、E/J0、两目标配对差值 | 衡量排序一致性、误差尺度与目标差异 |
| 不确定性 | 完整录制日志配对 bootstrap；两目标共同报告，不择优方向 | 保留依赖与比较不确定性 |

若某个目标在新面板上的 U、E 均有正向且足够精确的证据，可以发展“给定预测器之间的固定预算上下文迁移”这个较窄的诊断型论文问题。
若仍不明确，只记录证据强度不足；不改 Top 比例、不筛收益较好的场景、不把无显著结果当成已证明不存在。确认所需规模应结合已观察日志方差、预先明确的实际最小效应与算力预算确定，而不等于追求区间必须不跨零。
独立场景确认仍不能证明架构机制或跨独立训练种子稳定性。v2/v3 目前只是已有 checkpoint，可能共享初始化、训练数据、VAE 或续训过程；“version”不能代替随机种子来源审计。

## 文献定位

| 文献名称 | 与当前工作直接相关的内容 | 本研究需要明确的区别 |
| --- | --- | --- |
| You Mostly Walk Alone: Analyzing Feature Attribution in Trajectory Prediction | 以 Shapley 类归因分析历史与邻车贡献 | 固定基数交换动作、源选动作集在目标模型的实际预测收益 |
| Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction | 有益/有害邻车、插入/删除、多训练种子的归因一致性、多模型实验 | 固定 K，同一个 swap 或源选 Top-5% 动作集合的有符号性能迁移 |

这些区别是待论证的研究切口，不保证 novelty。泛称“邻车作用依赖模型”或“移除邻车改善预测”已有直接相关研究。

核查的原始文献：[You Mostly Walk Alone](https://arxiv.org/abs/2110.05304)；[Super Agents and Confounders](https://arxiv.org/html/2604.03463v1)。后者此处引用的是 2026-04-03 的 arXiv v1。
'''
(OUT/'下一步研究判断.md').write_text(next_note,encoding='utf-8')

pdfmetrics.registerFont(TTFont('CN','C:/Windows/Fonts/simhei.ttf'))
pdfmetrics.registerFont(TTFont('CNB','C:/Windows/Fonts/msyhbd.ttc',subfontIndex=0))
pdfmetrics.registerFont(TTFont('Math','C:/Windows/Fonts/cambria.ttc',subfontIndex=0))
pdfmetrics.registerFont(TTFont('Latin','C:/Windows/Fonts/calibri.ttf'))
NAVY=colors.HexColor('#173047')
TEAL=colors.HexColor('#1E7A79')
GOLD=colors.HexColor('#B6782D')
GRAY=colors.HexColor('#53606B')
PALE=colors.HexColor('#F0F5F7')
W,H=A4
CW=W-84
styles={
    'title':ParagraphStyle('title',fontName='CNB',fontSize=22,leading=30,textColor=NAVY,spaceAfter=7),
    'h1':ParagraphStyle('h1',fontName='CNB',fontSize=15,leading=22,textColor=NAVY,spaceAfter=8),
    'h2':ParagraphStyle('h2',fontName='CNB',fontSize=10.8,leading=16,textColor=TEAL,spaceBefore=10,spaceAfter=4),
    'body':ParagraphStyle('body',fontName='CN',fontSize=9.3,leading=14.8,wordWrap='CJK',spaceAfter=6,textColor=NAVY),
    'small':ParagraphStyle('small',fontName='CN',fontSize=8.0,leading=12.2,wordWrap='CJK',spaceAfter=5,textColor=GRAY),
    'cell':ParagraphStyle('cell',fontName='CN',fontSize=8.0,leading=11.8,wordWrap='CJK',textColor=NAVY),
    'head':ParagraphStyle('head',fontName='CNB',fontSize=8.0,leading=11.8,wordWrap='CJK',textColor=colors.white),
    'eq':ParagraphStyle('eq',fontName='Math',fontSize=12.0,leading=23,alignment=TA_CENTER,textColor=NAVY),
}
pdfmetrics.registerFontFamily('CN',normal='CN',bold='CNB',italic='CN',boldItalic='CNB')

def p(text,kind='body'):
    # SimHei lacks Unicode subscript digits and the bidirectional arrow.
    text=text.replace('₀','<sub>0</sub>').replace('₁','<sub>1</sub>')
    text=text.replace('↔','<font name="Math">↔</font>')
    return Paragraph(text,styles[kind])

def table(rows,widths=None):
    if widths is None:
        widths=[CW/len(rows[0])]*len(rows[0])
    parsed=[[p(html.escape(str(cell)).replace('\n','<br/>'),'head' if i==0 else 'cell') for cell in row] for i,row in enumerate(rows)]
    t=Table(parsed,colWidths=widths,hAlign='LEFT',repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),NAVY),
        ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,PALE]),
        ('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),7),
        ('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),7),
        ('BOTTOMPADDING',(0,0),(-1,-1),7),
        ('LINEBELOW',(0,-1),(-1,-1),.5,colors.HexColor('#CDDADD'))]))
    return t

def eq(*lines):
    # Keep all glyphs in the BMP for portable PDF ToUnicode maps.
    content='<br/>'.join(lines).replace('𝒜','A').replace('𝒬','Q')
    t=Table([[p(content,'eq')]],colWidths=[CW])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),PALE),
        ('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),
        ('BOX',(0,0),(-1,-1),.5,colors.HexColor('#D9E6E9'))]))
    return t

class IntervalPlot(Flowable):
    def __init__(self, rows, limits, label, height=160, left=143):
        Flowable.__init__(self)
        self.width=CW; self.height=height; self.rows=rows; self.limits=limits; self.label=label; self.left=left
    def draw(self):
        c=self.canv; xmin,xmax=self.limits
        xleft=self.left; xright=self.width-18
        xpos=lambda x:xleft+(x-xmin)/(xmax-xmin)*(xright-xleft)
        ybottom=30; ytop=self.height-21
        c.setFont('Latin',8);c.setFillColor(GRAY)
        c.drawString(0,self.height-8,self.label)
        for tick in np.arange(math.ceil(xmin/.02)*.02,xmax+.001,.02):
            x=xpos(tick);c.setStrokeColor(colors.HexColor('#E0E7EB'));c.setLineWidth(.45);c.line(x,ybottom,x,ytop)
            c.setFillColor(GRAY);c.drawCentredString(x,ybottom-13,f'{tick:.2f}')
        c.setDash(3,3);c.setStrokeColor(GRAY);c.line(xpos(0),ybottom,xpos(0),ytop);c.setDash()
        step=(ytop-ybottom)/max(len(self.rows),1)
        for i,(name,mean,ci,color) in enumerate(self.rows):
            y=ytop-step*(i+.5)
            c.setFont('Latin',9);c.setFillColor(NAVY);c.drawString(0,y-3,name)
            c.setStrokeColor(color);c.setLineWidth(1.8);c.line(xpos(ci[0]),y,xpos(ci[1]),y)
            for xx in ci:
                c.line(xpos(xx),y-3,xpos(xx),y+3)
            c.setFillColor(color);c.circle(xpos(mean),y,3,fill=1,stroke=0)

story=[]
def add(*items):story.extend(items)
def newpage(title):add(PageBreak(),p(title,'h1'))

add(p('路线一 · Pilot 实验记录','title'),p('固定预算上下文收益的跨 checkpoint 与跨预测器迁移','h2'),
    p('记录日期 2026-10-01  |  P1 + P2 + 结构迁移补充分析','small'))
add(p('01  研究问题与共同设计','h2'),
    p('一个冻结模型用真实未来轨迹识别出的较好邻车组合，在同一场景的另一个冻结模型上是否仍然有益？研究对象是<b>固定预算的组合效应迁移</b>，收益为正表示预测 ADE 降低。'),
    table([['共享场景','录制日志组','邻车预算','每模型完整单替换'],['50','40 / 40','18 + ego = 19 行','23,094']],
          [CW*.2,CW*.2,CW*.29,CW*.31]),Spacer(1,9),
    p('面板从 221 个 N&gt;K 场景中按不读取模型收益的日志 round-robin 规则选取，seed=20260930。完整 timestamp+vehicle recording 的 DB segments 合并。每场景等权；面板覆盖全部可用日志，但不是 221 场景总体的简单随机抽样。'))
add(eq('S<sub>0</sub> = TopK<sub>distance</sub>(𝒜<sub>s</sub>),　S<sub>o,i</sub> = (S<sub>0</sub> ∖ {o}) ∪ {i}',
       'M<sub>s</sub> = K(N<sub>s</sub> - K),　K = 18',
       'J<sub>s,m</sub>(S) = (1/30) ∑<sub>t=1</sub><super>30</super> ‖ŷ<sub>s,m,t</sub>(S) - y<sub>s,t</sub>‖<sub>2</sub>',
       'D<sub>s,m</sub>(o,i) = J<sub>s,m</sub>(S<sub>0</sub>) - J<sub>s,m</sub>(S<sub>o,i</sub>)'),Spacer(1,7))
add(p('共同干预约束','h2'),
    p('保留原非 Top-K 过滤、100-track cap、历史有效性、缺失帧表示和数值 ID。ego 固定第 0 行；替换后按原距离全序排列。ego 历史、地图、坐标及未来 30 帧 XY 目标不变。使用 full eligible pool 的完整 r=1 壳，无 rank cutoff；所有模型冻结。'),
    p('评价契约与模型来源','h2'),
    p('SkillFormer 为单轨迹；直接 Wayformer 取模型 score 最高的轨迹，模式选择不读取 GT。共同目标为单轨迹/top-score ADE。Wayformer 原生为 20 行，本实验使用共同 19 行，因此不是原生预算 baseline 或 minADE@6 的复现。'),
    table([['P1：跨 checkpoint','P2：跨预测模型'],['SkillFormer v3 ↔ v2\nv3 epoch 64；v2 epoch 52','SkillFormer v3 ↔ 直接 Wayformer\nWayformer version 0；共用场景与目标']], [CW/2,CW/2]),
    Spacer(1,8),p('v1 未参与完成结果。v2/v3 是两个已有 checkpoint；不同版本或 epoch 不等于独立随机训练种子。所有区间均是当前固定面板的探索性描述。','small'))

newpage('02  P1 / P2：单动作迁移')
add(p('设计目的：检验源模型找到的最佳固定预算替换，能否改善目标模型的同一 baseline，并优于随机动作。完整矩阵按 agent token 对齐，双向迁移直接读取目标矩阵。'),
    eq('G<sub>1,m</sub>(s) = max(0, max<sub>a</sub> D<sub>s,m</sub>(a)),　D<sub>s,m</sub>(∅) = 0',
       'a*<sub>s,A</sub> = arg max<sub>a</sub> D<sub>s,A</sub>(a),　T<sub>A→B</sub>(s) = D<sub>s,B</sub>(a*<sub>s,A</sub>)'),
    Spacer(1,6),p('决策容差 τ=10<super>-5</super> m。最大收益不超过 τ 时选 no-op，否则取源收益最大动作；精确 ties 按既定 rank 顺序。四方向全部场景均 source-active，负迁移原样保留。数值验收设计包括 baseline 重复 3 次和极值/近容差干预重放，差异超过 τ 停止。','small'),
    table(primary_table,[CW*.19,CW*.16,CW*.15,CW*.32,CW*.18]),Spacer(1,8),
    p('均值与 95% 描述性区间，单位 m。按完整录制日志配对 bootstrap 2,000 次；swaps 不作为独立样本。','small'))
plot_rows=[]
for i,(label,key,result) in enumerate(directions):
    names=['V3 → V2','V2 → V3','V3 → Wayformer','Wayformer → V3']
    plot_rows.append((names[i],result['all']['mean_T'],result['descriptive_ci95']['mean_T'],TEAL if i<2 else GOLD))
add(IntervalPlot(plot_rows,(-.05,.08),'Mean signed Top-1 transfer (m) and recording-bootstrap 95% interval',height=184),
    p('图 1  同 checkpoint 家族的点估计为正；跨 Wayformer 的两个方向区间跨零。该图显示每个模型对的迁移证据，不构成架构间因果比较。','small'),
    table(retention_table,[CW*.22,CW*.25,CW*.28,CW*.25]),Spacer(1,7),
    eq('R<sub>ADE</sub> = ∑<sub>s</sub>T<sub>s</sub> / ∑<sub>s</sub>J<sub>0,B,s</sub>,　Q = ∑<sub>s</sub>T<sub>s</sub> / ∑<sub>s</sub>G<sub>1,B,s</sub>'),
    p('R_ADE 为均值 ADE 的相对下降；Q 保留负值。0/50 的精确最优动作一致率不能单独证明没有共享收益结构。','small'))

newpage('03  随机对照与附属敏感性')
add(p('均匀单次替换对照使用目标完整动作壳的精确期望，没有随机抽样误差。固定换出/随机换入是 gain matrix 的行均值；固定换入/随机换出是列均值。它们用于描述移除效应和条件换入效应。'),
    eq('μ<sub>s,B</sub> = (1/M<sub>s</sub>) ∑<sub>o,i</sub>D<sub>s,B</sub>(o,i)',
       'E<super>transfer</super><sub>s</sub> = T<sub>A→B</sub>(s) - μ<sub>s,B</sub>'),Spacer(1,7),
    table(control_table,[CW*.19,CW*.27,CW*.27,CW*.27]),Spacer(1,8),
    p('P1 两个方向相对均匀随机均有正向描述性证据；P2 两方向的相应区间跨零。P2 的 v3→Wayformer 相对“固定换入/随机换出”额外收益为负；这是给定干预域内的条件描述，不等于发现某个邻车的真实因果价值。'),
    p('P2 附属组合敏感性','h2'),
    eq('R<sub>m</sub>(s) = G<sub>1,m</sub>(s) / J<sub>s,m</sub>(S<sub>0</sub>),　δR(s) = R<sub>v3</sub>(s) - R<sub>Wayformer</sub>(s)'),
    Spacer(1,7),table(sensitivity_rows,[CW*.23,CW*.20,CW*.19,CW*.19,CW*.19]),Spacer(1,8),
    p('同面板平均配对 δR 为 <b>10.23 个百分点</b>，95% 描述性区间 [1.99, 18.11]。原始 G₁ 与归一化 G₁/J₀ 回答不同问题：前者是绝对可改善空间，后者是相对于各自误差的改善空间。'),
    p('预设分层','h2'),
    p('按目标 baseline ADE 的 [0,0.1)、[0.1,0.2)、[0.2,0.4)、[0.4,+∞)，以及 N 的 [19,40)、[40,60)、[60,+∞) 分层。分层未参与面板抽样；完整分层数据保存在归档汇总中。'),
    p('解释边界','h2'),
    p('归一化不能消除模型绝对精度、训练阶段、训练目标、架构及原生预算等混杂。因此，该敏感性差异不证明 skill-latent head 的机制。即使 T 优于一个负收益随机对照，也必须同时查看 T 本身，才能判断是否改善 baseline。'))

newpage('04  收益排序与 Top-5% 结构迁移')
add(p('这是查看 P2 后固定的探索性补充。目的：检查共享结构是否存在于一批较好动作及整体排序中，而不只依赖某个最佳动作。固定共同源为 P1 的 v3 矩阵，目标为 v2 与 Wayformer；无需新增模型前向。'),
    eq('q<sub>s</sub> = max(1, ⌈0.05 M<sub>s</sub>⌉),　𝒬<sub>s,A</sub> = Top-q<sub>s</sub>(D<sub>s,A</sub>)',
       'ρ<sub>s</sub> = Spearman(D<sub>s,A</sub>, D<sub>s,B</sub>)',
       'U<sub>A→B</sub>(s) = (1/q<sub>s</sub>) ∑<sub>a∈𝒬<sub>s,A</sub></sub>D<sub>s,B</sub>(a),　E<sub>s</sub> = U<sub>s</sub> - μ<sub>s,B</sub>'),
    Spacer(1,6),p('完整非 no-op 壳中固定取 5%，无正收益 gate、无比例扫描；精确 ties 按 target-blind rank 排序。每目标使用同一组 1,177 个源动作。Spearman 采用精确 midrank。','small'),
    table(structure_rows,[CW*.39,CW*.305,CW*.305]),Spacer(1,8),
    p('每场景等权均值 [95%日志分组描述性区间]。U 表示源选较好动作在目标上的平均收益；U/J₀、E/J₀ 均逐场景归一化后再平均。baseline≤10<super>-5</super> m 时只置空相对指标；本次没有排除场景，也没有常数向量或 Top 边界 ties。','small'),
    IntervalPlot([(name,structure['directions'][key]['measures']['top5_gain_m']['mean'],
        structure['directions'][key]['measures']['top5_gain_m']['descriptive_recording_bootstrap_ci95'],color)
        for name,key,color in [('V3 → V2','skillformer_v3->skillformer_v2',TEAL),
                               ('V3 → Wayformer','skillformer_v3->direct_wayformer',GOLD)]],
        (-.04,.06),'Mean target gain of source Top-5% actions (m)',height=114),
    p('图 2  同一 v3 源动作集在两个目标上的平均收益。目标间差异另用下一页的配对统计评价。','small'),
    p('结构分析所增加的证据','h2'),
    p('v3→v2 的平均排序相关性约 0.123，属于弱对齐；绝对 Top-5% 收益及相对均匀随机额外收益为正。平均场景相对收益仍不明确。v3→Wayformer 的排序与 Top-5% 收益区间都跨零，尚未得到明确迁移支持。'),
    p('程序一致性记录','h2'),
    p('汇总记录 P1/P2 的 v3 源矩阵逐值相等、Top-5% 成员相同。先前 config 快照差异经审核为 P2 新增记录字段，保留共同字段与来源检查。此处引用程序审计记录；本次上传没有原始 gain matrices，未冒充独立矩阵复核。','small'))

newpage('05  配对比较、结论与归档')
add(p('两个目标的直接比较必须使用同场景配对差值。不能由“v2 的区间不跨零、Wayformer 的区间跨零”直接宣称目标间有明确差异。'),
    table(paired_rows,[CW*.55,CW*.45]),Spacer(1,8),
    p('全部配对差值区间跨零。因此，当前不能将同家族 checkpoint 的较强点估计写成已证明的跨模型迁移边界。'),
    p('绝对收益与相对收益','h2'),
    eq('mean(U<sub>s</sub>);　mean(U<sub>s</sub>/J<sub>0,s</sub>);　mean(U<sub>s</sub>)/mean(J<sub>0,s</sub>)'),
    Spacer(1,5),p('这三种量的定义与单位不同。v2 一个场景 baseline 为 0.01656 m，Top-5% 平均增加 0.01417 m 误差，对应 85.6% 相对退化；按固定协议保留。原始平均收益为正、平均场景相对收益接近零并不矛盾。'),
    p('目前可支持的结论','h2'),
    p('<b>在这个固定面板和两个既有 SkillFormer checkpoint 上，观察到部分可迁移的组合收益信号；跨直接 Wayformer 的相应信号尚未得到明确支持。</b>'),
    p('尚不能支持：模型无关的因果 agent value、已成立的跨模型迁移边界、skill-latent 机制，或部署时 selector 可行/不可行。源动作使用未来 GT，目标仍在同场景 GT 上评价；跨模型评价不等于未来信息完全独立检验。'),
    p('数据记录与核验范围','h2'),
    table([['资料','归档及核验状态'],
           ['P1 双向汇总','从历史原始文件读取的工具输出恢复。恢复摘录，不是原文件字节或原哈希；无当前 P1 逐场景表。'],
           ['P2 与结构结果','保存当前上传 JSON/CSV 的原字节快照与 SHA256；逐场景均值复算一致。结构分组 bootstrap 区间复现一致。'],
           ['未收入的原始资料','各模型完整 gain matrices、input_audit.json。有关源矩阵一致性的结论引用上传汇总程序记录。']],
          [CW*.25,CW*.75]),Spacer(1,8),
    p('本记录只覆盖路线一的已完成 pilot。原始设计、逐场景表、模型契约、恢复来源与清单随 data/ 归档；可编辑记录保留全部公式与精确统计来源。','small'))

def footer(canvas,doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor('#D9E3E8'));canvas.setLineWidth(.5)
    canvas.line(42,38,W-42,38)
    canvas.setFont('CN',7.4);canvas.setFillColor(GRAY)
    canvas.drawString(42,26,'路线一 Pilot 记录  |  探索性结果 · nuPlan-mini')
    canvas.setFont('Latin',8);canvas.drawRightString(W-42,26,f'{doc.page} / 5')
    canvas.restoreState()

pdf_path=OUT/'路线一_Pilot实验记录.pdf'
doc=SimpleDocTemplate(str(pdf_path),pagesize=A4,rightMargin=42,leftMargin=42,
                      topMargin=39,bottomMargin=51,title='路线一 Pilot 实验记录',author='Research record')
doc.build(story,onFirstPage=footer,onLaterPages=footer)

from pypdf import PdfReader
reader=PdfReader(str(pdf_path))
assert len(reader.pages)==5, f'Expected 5 pages, got {len(reader.pages)}'
extracted='\n'.join(page.extract_text() or '' for page in reader.pages)
assert all(token in extracted for token in ['23,094','1,177','0.02614','0.03561','0.1227','0.0210'])
(TMP/'extracted_text.txt').write_text(extracted,encoding='utf-8')
manifest = dict(record_version='1.0',record_date='2026-10-01',panel_signature=structure['panel_signature'],
    source_snapshots={name:dict(sha256=sha(DATA/name),bytes=(DATA/name).stat().st_size,
                              provenance='historical_tool_output_recovery' if name=='p1_recovered_excerpt.json' else 'file_snapshot')
                      for name in snapshots},
    verification=dict(shared_scenes=50,recording_groups=40,swaps_per_model=23094,
                      p2_current_scene_aggregation='pass',structure_current_scene_aggregation='pass',
                      p1_reverse_current_scene_aggregation='not_available',
                      original_raw_gain_matrices_available=False),
    report_pdf_sha256=sha(pdf_path), report_pdf_pages=len(reader.pages))
write_json(OUT/'归档清单.json',manifest)
write_json(OUT/'核心结果摘录.json',dict(p1_directions=p1['directions'],p1_provenance=p1['provenance'],
    p2_directions=p2['directions'],p2_sensitivity=sensitivity,
    structure_directions=structure['directions'],paired_target_contrast=structure['paired_target_contrast']))
plot_data=[]
for label,key,result in directions:
    plot_data.append(dict(phase='P1' if 'direct_wayformer' not in key else 'P2',metric='Top1_T',direction=key,
        mean=result['all']['mean_T'],ci_low=result['descriptive_ci95']['mean_T'][0],
        ci_high=result['descriptive_ci95']['mean_T'][1],unit='m',scenes=50,recording_groups=40))
for direction,result in structure['directions'].items():
    for metric in ['spearman','top5_gain_m','top5_excess_over_uniform_m','top5_gain_over_J0',
                   'top5_excess_over_uniform_over_J0']:
        m=result['measures'][metric]
        plot_data.append(dict(phase='post_P2_structure',metric=metric,direction=direction,mean=m['mean'],
            ci_low=m['descriptive_recording_bootstrap_ci95'][0],ci_high=m['descriptive_recording_bootstrap_ci95'][1],
            unit='m' if metric.endswith('_m') else 'dimensionless',scenes=50,recording_groups=40))
with (OUT/'核心图数据.csv').open('w',encoding='utf-8-sig',newline='') as stream:
    writer=csv.DictWriter(stream,fieldnames=list(plot_data[0]))
    writer.writeheader();writer.writerows(plot_data)
print(json.dumps(dict(pdf=str(pdf_path),pages=len(reader.pages),editable_record=str(OUT/'路线一_Pilot实验记录.md'),
    next_direction=str(OUT/'下一步研究判断.md'),snapshot_files=len(snapshots),data_checks='pass'),ensure_ascii=False,indent=2))
