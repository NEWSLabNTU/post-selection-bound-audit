from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.style import WD_STYLE_TYPE
from pathlib import Path


OUT_DIR = Path(__file__).resolve().parent
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT = OUT_DIR / "Fixed_Budget_Agent_Selection_Chinese_Speaking_Script_20261005.docx"

NAVY = "10283D"
TEAL = "18A7A2"
TEAL_LIGHT = "DDF4F1"
ORANGE_LIGHT = "FFF0D9"
GRAY = "EEF3F6"
MID = "5D7182"
BLACK = "000000"


def set_cell_shading(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = tcPr.find(qn('w:shd'))
    if shd is None:
        shd = OxmlElement('w:shd')
        tcPr.append(shd)
    shd.set(qn('w:fill'), fill)


def set_cell_margins(cell, top=100, start=140, bottom=100, end=140):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcMar = tcPr.first_child_found_in('w:tcMar')
    if tcMar is None:
        tcMar = OxmlElement('w:tcMar')
        tcPr.append(tcMar)
    for m, v in [('top', top), ('start', start), ('bottom', bottom), ('end', end)]:
        node = tcMar.find(qn(f'w:{m}'))
        if node is None:
            node = OxmlElement(f'w:{m}')
            tcMar.append(node)
        node.set(qn('w:w'), str(v))
        node.set(qn('w:type'), 'dxa')


def set_cell_border(cell, **kwargs):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = tcPr.first_child_found_in('w:tcBorders')
    if tcBorders is None:
        tcBorders = OxmlElement('w:tcBorders')
        tcPr.append(tcBorders)
    for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        if edge in kwargs:
            tag = 'w:{}'.format(edge)
            element = tcBorders.find(qn(tag))
            if element is None:
                element = OxmlElement(tag)
                tcBorders.append(element)
            for key in ['val', 'sz', 'space', 'color']:
                if key in kwargs[edge]:
                    element.set(qn('w:{}'.format(key)), str(kwargs[edge][key]))


def set_font(run, name='Microsoft YaHei', size=11, bold=False, color=BLACK, italic=False):
    run.font.name = name
    run._element.rPr.rFonts.set(qn('w:eastAsia'), name)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = RGBColor.from_string(color)


def add_text(p, text, size=11, bold=False, color=BLACK, italic=False):
    r = p.add_run(text)
    set_font(r, size=size, bold=bold, color=color, italic=italic)
    return r


def add_para(doc, text='', style=None, before=0, after=6, line=1.28, first_indent=False):
    p = doc.add_paragraph(style=style)
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = line
    if first_indent:
        p.paragraph_format.first_line_indent = Inches(0.28)
    if text:
        add_text(p, text)
    return p


def add_callout(doc, label, text, fill=TEAL_LIGHT):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True
    cell = table.cell(0, 0)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    set_cell_shading(cell, fill)
    set_cell_margins(cell, top=120, start=180, bottom=120, end=180)
    set_cell_border(cell, top={'val':'nil'}, bottom={'val':'nil'}, left={'val':'nil'}, right={'val':'nil'})
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.25
    add_text(p, label + '  ', size=11, bold=True, color=NAVY)
    add_text(p, text, size=11, color=BLACK)
    doc.add_paragraph().paragraph_format.space_after = Pt(1)


def add_slide_section(doc, number, title, purpose, script, key_points=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(3)
    add_text(p, f'{number:02d}  {title}', size=15, bold=True, color=BLACK)
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(5)
    add_text(p, '这一页要传达：', size=10.5, bold=True, color=TEAL)
    add_text(p, purpose, size=10.5, color=BLACK)
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.35
    add_text(p, script, size=11.2, color=BLACK)
    if key_points:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(2)
        add_text(p, '讲解时强调：', size=10.5, bold=True, color=TEAL)
        for item in key_points:
            bp = doc.add_paragraph(style='List Bullet')
            bp.paragraph_format.left_indent = Inches(0.22)
            bp.paragraph_format.space_after = Pt(1)
            bp.paragraph_format.line_spacing = 1.2
            add_text(bp, item, size=10.5, color=BLACK)


doc = Document()
section = doc.sections[0]
section.top_margin = Inches(0.62)
section.bottom_margin = Inches(0.62)
section.left_margin = Inches(0.78)
section.right_margin = Inches(0.78)

styles = doc.styles
normal = styles['Normal']
normal.font.name = 'Microsoft YaHei'
normal._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft YaHei')
normal.font.size = Pt(11)
normal.font.color.rgb = RGBColor.from_string(BLACK)
normal.paragraph_format.space_after = Pt(6)
normal.paragraph_format.line_spacing = 1.28

for style_name, size, color in [('Title', 24, BLACK), ('Heading 1', 16, BLACK), ('Heading 2', 13, BLACK)]:
    st = styles[style_name]
    st.font.name = 'Microsoft YaHei'
    st._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft YaHei')
    st.font.size = Pt(size)
    st.font.bold = True
    st.font.color.rgb = RGBColor.from_string(color)

if 'Small Note' not in styles:
    st = styles.add_style('Small Note', WD_STYLE_TYPE.PARAGRAPH)
    st.font.name = 'Microsoft YaHei'
    st._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft YaHei')
    st.font.size = Pt(9.5)
    st.font.color.rgb = RGBColor.from_string(MID)

# Header and footer
header = section.header
hp = header.paragraphs[0]
hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
add_text(hp, 'Fixed Budget Agent Selection  |  Group Meeting Script', size=8.5, color=MID)
footer = section.footer
fp = footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
add_text(fp, 'Chinese speaking script · 5 October 2026', size=8.5, color=MID)

# Cover
p = doc.add_paragraph(style='Title')
p.paragraph_format.space_after = Pt(6)
add_text(p, '固定预算 Agent 选择研究汇报讲解稿', size=24, bold=True, color=BLACK)
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(16)
add_text(p, '对应英文PPT：Fixed Budget Agent Selection in Trajectory Prediction', size=12.5, color=MID)
add_callout(doc, '汇报主线', '我们先证明固定预算下确实存在 oracle headroom，再检验这个空间能否被部署时信息稳定利用，最后讨论是否推进轻量一次替换 selector。', TEAL_LIGHT)
add_para(doc, '建议时长：8–12分钟。汇报时不要把 oracle 改善直接说成可部署收益，也不要把当前未确认的迁移效应说成不存在。', after=10)

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(8)
p.paragraph_format.space_after = Pt(4)
add_text(p, '开场白', size=14, bold=True, color=BLACK)
add_para(doc, '“今天我汇报固定预算 Agent 选择这条线目前得到的完整证据。我们的核心问题不是简单问某个车辆是不是重要，而是分三层问：固定大小的输入集合有没有改善空间；部署前能不能用历史信息找到有利替换；一个模型或随机种子找到的动作，能不能迁移到另一个模型、种子或新日志。”', after=8)

add_slide_section(
    doc, 1, '研究问题',
    '让听众先理解三个层次，避免把 oracle 结果、selector 结果和迁移结果混在一起。',
    '“这一页是整场汇报的框架。第一层是 oracle headroom：如果允许看未来，并在固定预算下重新组合输入，ADE 能不能下降。第二层是 pre-deployment selection：不看未来，只凭历史和当前可获得的信息，能不能提前判断哪一个 swap 有用。第三层是 transferability：即使一个 checkpoint 找到了好动作，这个动作对另一个 checkpoint、另一个随机种子或另一个架构是不是也有效。后面的所有实验都对应这三个问题中的某一层。”',
    ['oracle headroom 是机会空间，不等于部署收益。', 'selector 必须只使用部署时信息。', '迁移性需要单独检验，不能由单模型 oracle 结果推出。']
)

add_slide_section(
    doc, 2, '实验约束',
    '说明所有实验如何在同一个固定预算和原生 ADE 定义下比较。',
    '“我们固定 Top-K 大小 K=18，保持 ego、地图、历史、模型权重和归一化处理不变。r=1 表示一个换出、一个换入；r=2 表示两个换出、两个换入。评价指标是原生 SkillFormer 的 30 步 ego XY ADE，均值按场景等权计算，并用父日志做 bootstrap。mini 主要承担早期探索，Val-v1.1 用于独立日志、随机种子和后续 selector 的探索性评价。”',
    ['所有合法候选来自同一场景、同一时刻。', 'Val100 已经被观察和用于开发，因此不称为新的独立测试集。', '最终结论必须回到 native SkillFormer replay。']
)

add_slide_section(
    doc, 3, 'Oracle headroom',
    '说明为什么我们确认了改善空间，但没有把它过度解释为真实 Agent 价值。',
    '“在 NuPlan-mini 上，原始 Top-K 的平均 ADE 是 0.2716 米，r=1 oracle 降到 0.1806 米，平均下降约 33.55%。在有有效 r=2 搜索域的 217 个场景中，r=2 oracle 进一步降到 0.1474 米，比 r=1 还多出 0.0332 米，而且 213 个场景继续改善。这说明固定预算下重新组合输入确实存在很大的模型条件改善空间。但这里的动作是在观察未来之后从大量组合中挑出来的，所以它是 opportunity measurement，不是可以直接部署的 selector，也不能单独证明某个车辆具有因果意义上的重要性。”',
    ['“oracle”是搜索上限或机会空间，不是在线策略。', '搜索域越大，取到极值的机会也越大。', 'r=1 和 r=2 的 headroom 都需要与可利用性分开讨论。']
)

add_slide_section(
    doc, 4, '历史信息探针',
    '说明部署时可得信息中确实有一些信号，但尚未形成稳定的 Top-K 净收益。',
    '“我们随后检验能不能从历史信息中学习这些动作。Rank-only 的平均收益只有 0.000410 米，线性 probe 是 0.004907 米，固定容量的非线性 probe 是 0.004678 米。非线性 probe 相对随机替换的额外收益是 0.006395 米，描述性区间不跨零；但它相对原始 Top-K 的区间是 [-0.001043, +0.009987]，跨过零。因此比较准确的结论是：历史特征包含有限信号，非线性 probe 在某些对照下优于随机，但当前受限 probe 尚未证明能稳定改善原始 Top-K。”',
    ['不能把“优于随机”直接等同于“优于当前系统”。', '区间跨零表示当前检验没有确认稳定非零效应，不表示效应一定为零。', '这轮实验检验的是受限 probe，不是所有 selector 都不可行。']
)

add_slide_section(
    doc, 5, '迁移性',
    '说明早期正向迁移没有稳定复现，同时保留弱排序信号和不确定性。',
    '“迁移结果最能说明为什么不能直接把一次漂亮结果写成通用方法。mini 的 50 场景探索中，v3 到 v2 的 Top-5% 动作收益是 +0.0242 米，区间为正；但在新的 100 个独立父日志上，同一协议的收益变成 -0.0030 米，区间跨零。两者之间仍有较弱的排序相关，Spearman 均值约为 +0.0846，但这个相关性不足以带来稳定净收益。受控 seed 实验中，六个方向有四个绝对收益为正、两个区间跨零；在新的 20 个日志上，六个 U 区间都跨零，只有三个 E 区间呈描述性正向。因此我们应说‘可靠迁移尚未确立’，而不是说迁移效应已经被证明不存在。”',
    ['mini 正向结果没有在新日志上稳定复现。', '跨架构、跨 checkpoint 和跨 seed 的强结论都没有得到确认。', 'U 与 E 必须同时报告，不能只挑正向指标。']
)

add_slide_section(
    doc, 6, 'Val r=2 seed20261003',
    '把最新 r=2 结果放在正确边界内：它是机制性自诊断，不是部署 selector 结果。',
    '“最新的 Val r=2 seed20261003 结果中，96 个场景具有有效 r=2 搜索域，r=2 相对 r=1 的额外累计收益为 0.0412 米。更有意思的是，用 r=1 响应构造的一阶分数 M，对 r=2 响应的全域 Spearman 是 0.969，未拟合 R² 是 0.880。这说明对这个模型和这个 seed，一阶响应包含大量预测二阶响应的信息。但 M 使用了未来导出的 r=1 gain，这个结果仍然是 future-derived 的单 seed 自诊断，不能被表述为部署时可用的 selector，也不能单凭它宣称存在真实物理交互。”',
    ['它支持“r=2 组合响应具有一阶可预测结构”的诊断观察。', '它没有完成跨 seed 的确认。', 'ADE 范数非线性，因此残差不能直接解释为因果交互。']
)

add_slide_section(
    doc, 7, '证据地图',
    '给出当前最稳妥的一句话结论。',
    '“把证据放在一起，最强的结论是：固定预算输入组合存在稳定可观察的 oracle headroom。较弱的结论是：历史信息中有有限信号，某些迁移方向有弱相关或描述性正向。尚未成立的结论包括：真实通用 Agent 价值已经被识别、一个 selector 能稳定产生净收益、或者跨模型跨日志迁移可靠。我们现在能严谨支持的总括句是：oracle headroom 作为诊断对象是真实存在的，但它的可靠利用性尚未确立。”',
    ['观察到、未确认和未检验要分开写。', '不要把负结果扩大为“所有 selector 都不可行”。', '不要把单 seed 的机制结果升级为通用结论。']
)

add_slide_section(
    doc, 8, '讨论选项',
    '向组会提出两个清晰、可作决策的后续方向。',
    '“最后是需要组里讨论的两个方向。Option A 是收敛为诊断论文，围绕 oracle headroom 与 reliable exploitability 的分离来组织现有证据。Option B 是做一个轻量的一次替换 selector：冻结 SkillFormer、VAE 和归一化参数；用历史信息预测每个候选车辆的短期 skill；对所有合法 r=1 动作预测收益；只有预测收益超过阈值才执行一次 swap，否则保留原 Top-K。然后在 Val100 上按父日志做五折 OOF，对比 skill、history 和 CV 三组 selector，最后回放原生 SkillFormer，报告真实 ADE 收益、相对随机的额外收益、覆盖率和延迟。这里的 Val100 是探索性开发面板，未来摘要必须由历史信息预测，不能使用真实未来标签。对应的实现包已经准备为 skill_future_selector_v1。”',
    ['Option A 不依赖 selector 成功。', 'Option B 是受限、可验证的一次 swap 方法，不是通用关键 Agent 声明。', '最终判断以 native replay 为准，而不是只看 selector 的预测损失。']
)

add_callout(doc, '收尾建议', '“我希望今天先确认研究问题和主线，再决定把后续资源投入诊断论文，还是投入这个边界清楚的轻量 selector。无论选择哪条，当前证据都不支持把 oracle headroom 直接写成可靠部署收益。”', ORANGE_LIGHT)

add_para(doc, '汇报结束后如果老师追问“这项工作有什么用”，可以回答：我们已经把固定预算下的改善空间、可学习性和可迁移性拆开测量，明确指出哪些收益是 oracle 机会、哪些还没有被部署信息稳定兑现。这为后续 selector 设计提供了边界，也避免直接把搜索上限误写成可部署性能。', before=8, after=0)

doc.core_properties.title = '固定预算 Agent 选择研究汇报讲解稿'
doc.core_properties.subject = '对应英文汇报PPT的中文讲解稿'
doc.core_properties.author = 'Research update'
doc.save(OUT)
print(OUT)
