from pathlib import Path
from io import BytesIO
from copy import deepcopy
from pypdf import PdfReader, PdfWriter, Transformation
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor, white

ROOT=Path(__file__).resolve().parents[2]
SOURCE=Path(r'C:\Users\12254\Desktop\selection-headroom-diagnostic.pdf')
OUT=ROOT/'output/pdf/selection-headroom-diagnostic-v2.pdf'
pdfmetrics.registerFont(TTFont('CN',r'C:\Windows\Fonts\msyh.ttc'))
pdfmetrics.registerFont(TTFont('CNB',r'C:\Windows\Fonts\msyhbd.ttc'))
W,H=594.95996,841.91998
INK=HexColor('#163d55')
style=ParagraphStyle('body',fontName='CN',fontSize=10,leading=17,textColor=HexColor('#253746'),wordWrap='CJK')
head=ParagraphStyle('head',parent=style,fontName='CNB',fontSize=12,leading=20,textColor=INK)

def layer(draw):
 b=BytesIO();c=canvas.Canvas(b,pagesize=(W,H));draw(c);c.save();b.seek(0)
 return PdfReader(b).pages[0]

def para(c,text,y,heading=False):
 for a,b in {'ₛ':'<sub>s</sub>','ₒ':'<sub>o</sub>','ᵢ':'<sub>i</sub>','₀':'<sub>0</sub>','₁':'<sub>1</sub>','₂':'<sub>2</sub>','₃':'<sub>3</sub>','∖':' 之外的 ','â':'a<super>*</super>'}.items():
  text=text.replace(a,b)
 p=Paragraph(text,head if heading else style)
 _,h=p.wrap(W-102,800);p.drawOn(c,51,y-h)
 return y-h-10

def title(c,text):
 c.setFillColor(INK);c.setFont('CNB',16);c.drawString(51,H-61,text)
 c.setStrokeColor(HexColor('#91aaba'));c.line(51,H-73,W-51,H-73)
 return H-94

def probe1(c):
 y=title(c,'15A. Level 3E：历史信息选择可行性检验')
 y=para(c,'15A.1 目的与边界',y,True)
 y=para(c,'检验完整 1-swap oracle 发现的改善空间，能否由部署时可获得的历史信息利用。本节从“事后存在更好的子集”推进到“能够提前选择有收益的替换”，不以解释所有物理机制或搜索全局最优为前提。',y)
 y=para(c,'SkillFormer 与 VAE 的参数、推理模式、评价目标和输入构造保持固定。仅训练独立的小型选择探针；该探针用于可行性检验，不作为最终 selector 方法的完整开发。',y)
 y=para(c,'15A.2 数据、变量与动作空间',y,True)
 y=para(c,'复用 Level 1 的完整收益矩阵 Dₛ(o,i)。s 为场景，o 为 baseline 内被换出的邻车，i 为 eligible pool 中 baseline 外的邻车。监督标签为 yₛ,ₒ,ᵢ = Dₛ(o,i) = Jₛ(S₀) − Jₛ(S₀ − {o} + {i})。',y)
 y=para(c,'保持 K 个可选择邻车及固定 ego；当前实现 K=18，模型总输入预算为 19 个 agent。无合法替换的场景保留 baseline，并单独记录，不作为可替换场景的训练样本。',y)
 y=para(c,'动作集合：Uₛ = {保留 S₀} ∪ {(o,i)：o ∈ S₀，i ∈ Aₛ 且 i 不属于 S₀}。所有替换均沿用原 distance ordering、padding 和 mask 约定。',y)
 y=para(c,'Xₛ,ₒ,ᵢ 仅包含有效历史轨迹派生的相对位置、速度、距离排名及必要的历史场景信息，同时描述换入和换出对象。真实未来轨迹、future physical features、实测收益、场景或 agent 的身份标识均不作为选择输入。',y)
 y=para(c,'15A.3 分组训练与留出评价',y,True)
 y=para(c,'按原始驾驶日志分组，确保同一场景的全部 swaps、同一日志中的相关场景不跨训练与评价组。先核实日志映射；不能用 swap 级随机划分替代分组。特征处理、归一化、超参数与保留 baseline 的阈值只在训练组内确定。',y)
 y=para(c,'使用预先固定的简单正则化收益预测模型 f<sub>φ</sub>(X)。训练时可按场景平衡样本权重，避免候选池大的场景主导拟合。未来轨迹只用于生成监督与评价标签，不参与留出场景上的动作选择。',y)
 assert y>40,y

def probe2(c):
 y=title(c,'15A. 历史信息选择可行性检验（续）')
 y=para(c,'15A.4 选择规则与真实收益',y,True)
 y=para(c,'对留出场景，根据预测收益排序所有合法 1-swap；仅当最高预测收益超过预先确定的阈值 τ 时执行该替换，否则保留 baseline。τ 由训练部分确定，或事先固定为 0，不使用留出场景的真实收益调整。',y)
 y=para(c,'âₛ = π<sub>φ</sub>(Xₛ<super>history</super>) ∈ Uₛ；　Δₛ = Jₛ(S₀) − Jₛ(S<sub>âₛ</sub>)。',y)
 y=para(c,'先固定动作 âₛ，再查询已保存的 Dₛ(o,i) 计算实际收益；保留 baseline 时 Δₛ=0。当前实现以固定 ego 的单条预测轨迹 ADE 为 J。由此无需重新进行大规模 oracle 前向推理。',y)
 y=para(c,'15A.5 对照、指标与不确定性',y,True)
 y=para(c,'对照一：原距离 Top-K（不替换，收益为 0）。对照二：不使用实测收益、在全部合法 1-swap 中均匀随机选择一次；其场景期望收益等于 Dₛ 全部元素的均值。本对照评价实际选择能力，不是第 12 节的 best-of-B random search。',y)
 y=para(c,'以场景为统计单位报告平均实际收益、所选动作的平均 ADE、改善比例、恶化比例和不替换比例。改善与恶化使用预先规定的数值容差及实用阈值。按日志组估计不确定性，不把同场景 swaps 当作独立样本。',y)
 y=para(c,'15A.6 结果解释与停止条件',y,True)
 y=para(c,'若留出场景上相对 baseline 和随机替换出现稳定的正平均收益，且收益并非由极少数场景支撑，则支持“部分 headroom 可由历史信息利用”，足以作为投入 selector 开发的直接可行性证据。',y)
 y=para(c,'简单探针未获得收益，不等于证明任何 selector 都不可行；但更深的 oracle 搜索不能替代可学习性证据。当前已反复分析的场景只支持探索性判断，最终方法仍需未参与开发的数据评价。',y)
 y=para(c,'本节依赖完整 Level 1 结果，不依赖 r≥3 搜索或未来物理特征分析先完成。保留原有机制分析，但不将所有解释性实验完成设为进入 selector 开发的必要条件。',y)
 assert y>40,y

reader=PdfReader(SOURCE)
pages=[]
for k in range(9):
 p=PdfReader(SOURCE).pages[k]
 if k==0:
  def edits(c):
   # Repair visibly broken source inequality; clarify the frozen-model constraint.
   c.setFillColor(white);c.rect(49,244,497,16,fill=1,stroke=0)
   c.setFillColor(INK);c.setFont('Times-Italic',11);c.drawString(51,249,'J(S) < J(S0).')
   c.setFillColor(white);c.rect(49,97,500,15,fill=1,stroke=0)
   c.setFillColor(HexColor('#253746'));c.setFont('CN',8.2)
   c.drawString(51,103,'SkillFormer 及 VAE 不训练、不微调；仅第 15A 节允许训练独立选择探针。')
  p.merge_page(layer(edits))
 if k==8:
  # Section 16 starts at about y=270; preserve section 15 above it.
  def hide(c):
   c.setFillColor(white);c.rect(0,25,W,241,fill=1,stroke=0)
  p.merge_page(layer(hide))
 pages.append(p)
pages += [layer(probe1),layer(probe2)]
# Move the original start of section 16 to the next page without changing its content.
p=PdfReader(SOURCE).pages[8]
def cut(c):
 c.setFillColor(white);c.rect(0,275,W,H-275,fill=1,stroke=0);c.rect(0,0,W,35,fill=1,stroke=0)
p.merge_page(layer(cut));p.add_transformation(Transformation().translate(0,500))
pages.append(p)
pages.append(deepcopy(reader.pages[9]))
p=deepcopy(reader.pages[10])
def ending(c):
 c.setFillColor(white);c.rect(0,30,W,622,fill=1,stroke=0)
 y=para(c,'18. 诊断证据与进入 selector 开发的依据',650,True)
 for h,t in [
 ('Question 1：是否存在固定预算内的改善空间？','依据 Level 1–2 的 G₁、G₂、G₃ 等结果，描述已搜索范围内的 model-conditioned oracle headroom；不将其直接解释为可部署收益。'),
 ('Question 2：收益具有怎样的分布与结构？','依据 beneficial swap ratio、随机对照、排序检查和结构置换检验，区分稀少最佳替换、普遍改善与特征关联。非负 oracle 增益本身不是显著性证据。'),
 ('Question 3：收益与未来物理信息是否相关？','依据第 15 节控制距离排名后的分析解释物理关联；不声称完全分离真实 agent value 与模型 OOD 敏感性。'),
 ('Question 4：历史信息能否指导有收益的选择？','依据新增第 15A 节的分组留出评价，检验仅凭历史信息作出的决策是否改善实际 ADE，并优于相应对照。'),
 ('研究决策','Oracle 结果提供改善空间的证据，历史信息选择检验提供可利用性的证据。二者共同支持进一步开发 selector；不要求穷尽所有机制解释。单模型、单数据集上的结果不自动支持跨模型或跨数据集泛化。')]:
  y=para(c,h,y,True);y=para(c,t,y)
 assert y>35,y
p.merge_page(layer(ending));pages.append(p)
writer=PdfWriter()
for i,p in enumerate(pages):
 def footer(c,i=i):
  c.setFillColor(white);c.rect(0,0,W,28,fill=1,stroke=0)
  c.setFillColor(HexColor('#546575'));c.setFont('CN',7)
  c.drawString(51,15,'修订版 v2 · 2026-09-29 · 新增历史信息选择可行性检验')
  c.drawRightString(W-51,15,f'{i+1} / {len(pages)}')
 p.merge_page(layer(footer));writer.add_page(p)
writer.add_metadata({'/Title':'Fixed-Budget Oracle Selection-Headroom Diagnostic — v2','/Subject':'新增 Level 3E 历史信息选择可行性检验'})
OUT.parent.mkdir(parents=True,exist_ok=True)
with OUT.open('wb') as f:writer.write(f)
print(OUT);print('pages',len(pages))
