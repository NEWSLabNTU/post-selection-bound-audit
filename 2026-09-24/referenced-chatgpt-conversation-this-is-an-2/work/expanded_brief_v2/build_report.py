from pathlib import Path
import json, math, re, html
from html.parser import HTMLParser
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import ttfonts
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, Table, TableStyle

ROOT=Path(__file__).resolve().parents[2]
BUILD=Path(__file__).resolve().parent
OUT=ROOT/'outputs/shi_jerry_brief_v2'
OUT.mkdir(parents=True,exist_ok=True)
PDF=OUT/'固定Agent预算研究_完整阶段汇报_20261002.pdf'
_make_cmap=ttfonts.makeToUnicodeCMap
def utf16_cmap(fontname,subset):
    cmap=_make_cmap(fontname,subset)
    # Supplementary math alphabets must use UTF-16 surrogate pairs in PDF CMaps.
    return re.sub(r'(<[0-9A-F]{2}>\s+)<([0-9A-F]{5,6})>',
        lambda m:m[1]+'<'+chr(int(m[2],16)).encode('utf-16-be').hex().upper()+'>',cmap)
ttfonts.makeToUnicodeCMap=utf16_cmap
pdfmetrics.registerFont(TTFont('CN','C:/Windows/Fonts/msyh.ttc'))
pdfmetrics.registerFont(TTFont('CNB','C:/Windows/Fonts/msyhbd.ttc'))
pdfmetrics.registerFont(TTFont('Math','C:/Windows/Fonts/cambria.ttc',subfontIndex=1))
pdfmetrics.registerFontFamily('CN',normal='CN',bold='CNB',italic='CN',boldItalic='CNB')
NAVY=colors.HexColor('#16384C'); TEAL=colors.HexColor('#147E89')
INK=colors.HexColor('#233A49'); MUTED=colors.HexColor('#61727F')
RULE=colors.HexColor('#D8E2E7'); PALE=colors.HexColor('#F0F6F8')
ORANGE=colors.HexColor('#BC6F36'); WHITE=colors.white
W,H=A4; LEFT=43; RIGHT=W-43; CW=RIGHT-LEFT
BODY=ParagraphStyle('body',fontName='CN',fontSize=11,leading=17.7,textColor=INK,wordWrap='CJK',spaceAfter=0)
SMALL=ParagraphStyle('small',parent=BODY,fontSize=8.8,leading=12.7,textColor=MUTED)
CELL=ParagraphStyle('cell',parent=BODY,fontSize=9.7,leading=14.2)
HEAD=ParagraphStyle('thead',parent=CELL,fontName='CNB',textColor=WHITE)
MATH=ParagraphStyle('math',fontName='Math',fontSize=13.3,leading=23,textColor=NAVY,alignment=1)
def rich(text):
    text=re.sub(r'<(?!/?(?:b|i|font|sub|super|br|para|span)(?:\s|>|/))','&lt;',str(text))
    sub=str.maketrans('₀₁₂₃₄₅₆₇₈₉ₛᵣᵢₒ','0123456789srio')
    sup=str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺','0123456789-+')
    text=re.sub('[₀₁₂₃₄₅₆₇₈₉ₛᵣᵢₒ]+',lambda m:'<sub>'+m[0].translate(sub)+'</sub>',text)
    text=re.sub('[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+',lambda m:'<super>'+m[0].translate(sup)+'</super>',text)
    text=re.sub('[A-Za-z][\u0302\u0304]',lambda m:'<font name="Math">'+m[0]+'</font>',text)
    text=re.sub('[ℋ↔∖⊆⊤⌈⌉𝒜𝒯]',lambda m:'<font name="Math">'+m[0]+'</font>',text)
    return text

# Native vector math. Scripts use measured boxes, including nested limits,
# instead of a paragraph's fixed baseline. All formula glyphs remain vector.
class MathBox:
    def __init__(self,w,up,down,draw):self.w,self.up,self.down,self.draw=w,up,down,draw
def mt(text,size=14):
    w=pdfmetrics.stringWidth(text,'Math',size)
    def draw(c,x,y):c.setFont('Math',size);c.drawString(x,y,text)
    return MathBox(w,size*.78,size*.22,draw)
def mr(items):
    w=sum(i.w for i in items);up=max([i.up for i in items]or[0]);down=max([i.down for i in items]or[0])
    def draw(c,x,y):
        for i in items:i.draw(c,x,y);x+=i.w
    return MathBox(w,up,down,draw)
def ms(base,sub=None,sup=None):
    sw=max(sub.w if sub else 0,sup.w if sup else 0)
    sy=-max(4.2,base.down+1);uy=base.up*.65+2
    def draw(c,x,y):
        base.draw(c,x,y)
        if sub:sub.draw(c,x+base.w+.5,y+sy)
        if sup:sup.draw(c,x+base.w+.5,y+uy)
    return MathBox(base.w+sw+.6,max(base.up,uy+sup.up if sup else 0),max(base.down,-sy+sub.down if sub else 0),draw)
def mf(a,b):
    w=max(a.w,b.w)+7;ay=4+a.down+4;by=4-b.up-4
    def draw(c,x,y):
        a.draw(c,x+(w-a.w)/2,y+ay);b.draw(c,x+(w-b.w)/2,y+by)
        c.setLineWidth(.55);c.line(x,y+4,x+w,y+4)
    return MathBox(w,ay+a.up,-by+b.down,draw)
class MathParse(HTMLParser):
    def __init__(self):super().__init__(convert_charrefs=True);self.root=[];self.stack=[self.root]
    def handle_starttag(self,tag,attrs):
        if tag=='br':self.stack[-1].append(('br',[]));return
        if tag in ('sub','super'):
            n=(tag,[]);self.stack[-1].append(n);self.stack.append(n[1])
    def handle_endtag(self,tag):
        if tag in ('sub','super'):self.stack.pop()
    def handle_data(self,data):self.stack[-1].append(('text',data))
def mathrow(nodes,size=14):
    items=[];j=0
    while j<len(nodes):
        tag,value=nodes[j]
        if tag=='text':
            # Typeset the frequently used 1/T as a true fraction.
            bits=value.split('(1/T)')
            for k,bit in enumerate(bits):
                if k:items.append(mf(mt('1',size*.72),mt('T',size*.72)))
                if bit:items.append(mt(bit,size))
        elif tag in ('sub','super'):
            sub=sup=None
            if tag=='sub':sub=mathrow(value,size*.67)
            else:sup=mathrow(value,size*.67)
            if j+1<len(nodes) and nodes[j+1][0] in ('sub','super') and nodes[j+1][0]!=tag:
                j+=1;t,v=nodes[j]
                if t=='sub':sub=mathrow(v,size*.67)
                else:sup=mathrow(v,size*.67)
            base=items.pop() if items else mt('',size)
            items.append(ms(base,sub,sup))
        j+=1
    return mr(items)

def load(path): return json.loads((ROOT/path).read_text(encoding='utf-8-sig'))
cut=load('outputs/cutoff_full106_analysis/summary.json')
old=load('output/route1_pilot_record_v1/data/structure_summary_v1_1.json')
new=load('work/confirmation_received_v1/tables/summary.json')
p1=load('output/route1_pilot_record_v1/data/p1_recovered_excerpt.json')
p2=load('output/route1_pilot_record_v1/data/p2_summary.json')

class Report:
    def __init__(self):
        self.c=canvas.Canvas(str(PDF),pagesize=A4,pageCompression=1)
        self.c.setTitle('固定Agent预算研究：完整阶段汇报')
        self.c.setAuthor('研究阶段汇报')
        self.c.setSubject('实验目的、方法、完整关键结果及证据边界；截至2026-10-02')
        self.n=0; self.y=0; self.records=[]; self.ops=[]
    def page(self,group,title,subtitle='',source=''):
        if self.n: self.end()
        self.n+=1; self.source=source; self.title=title
        c=self.c; c.setFillColor(NAVY);c.rect(0,H-9,W,9,fill=1,stroke=0)
        c.setFillColor(TEAL);c.setFont('CNB',9.5);c.drawString(LEFT,H-36,group)
        c.setFillColor(NAVY);c.setFont('CNB',22);c.drawString(LEFT,H-71,title)
        self.y=H-92
        if subtitle: self.p(subtitle,'small',after=11)
        c.bookmarkPage(f'p{self.n}');c.addOutlineEntry(title,f'p{self.n}',0,False)
        self.records.append({'page':self.n,'group':group,'title':title,'source':source})
    def check(self,h):
        if self.y-h<62: raise RuntimeError(f'Page {self.n} overflow: {self.title}, y={self.y:.1f}, h={h:.1f}')
    def p(self,text,style='body',after=9):
        ps={'body':BODY,'small':SMALL,'cell':CELL}[style]
        para=Paragraph(rich(text),ps);_,h=para.wrap(CW,1000);self.check(h)
        para.drawOn(self.c,LEFT,self.y-h);self.y-=h+after
    def h(self,title):
        self.check(26);self.c.setFillColor(TEAL);self.c.setFont('CNB',12)
        self.c.drawString(LEFT,self.y-14,title);self.y-=26
    def gap(self,v=5):self.y-=v
    def formula(self,text,caption=None):
        parser=MathParse();parser.feed(text)
        parts=[[]]
        for v in parser.root:
            if v[0]=='br':parts.append([])
            else:parts[-1].append(v)
        lines=[mathrow(p) for p in parts]
        maxw=max(l.w for l in lines);scale=min(1,(CW-24)/maxw)
        h=sum((l.up+l.down+10)*scale for l in lines)-5
        boxh=h+20
        self.check(boxh);self.c.setFillColor(PALE);self.c.roundRect(LEFT,self.y-boxh,CW,boxh,5,fill=1,stroke=0)
        pos=self.y-10
        for l in lines:
            baseline=pos-l.up*scale
            self.c.saveState();self.c.translate(LEFT+(CW-l.w*scale)/2,baseline);self.c.scale(scale,scale);self.c.setFillColor(NAVY);l.draw(self.c,0,0);self.c.restoreState()
            pos=baseline-l.down*scale-10*scale
        self.y-=boxh+10
        if caption:self.p(caption,'small',after=9)
    def table(self,headers,rows,widths=None,size=9.25):
        widths=[CW*v/sum(widths) for v in (widths or [1]*len(headers))]
        sty=ParagraphStyle('localcell',parent=CELL,fontSize=size,leading=size*1.43)
        data=[[Paragraph(rich(v),HEAD) for v in headers]]
        data += [[Paragraph(rich(v),sty) for v in row] for row in rows]
        t=Table(data,colWidths=widths,hAlign='LEFT')
        styles=[('BACKGROUND',(0,0),(-1,0),NAVY),('VALIGN',(0,0),(-1,-1),'MIDDLE'),
          ('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),
          ('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),
          ('LINEBELOW',(0,0),(-1,0),.5,NAVY),('LINEBELOW',(0,1),(-1,-1),.4,RULE)]
        for i in range(1,len(data)):
            if i%2==0:styles.append(('BACKGROUND',(0,i),(-1,i),PALE))
        t.setStyle(TableStyle(styles));_,h=t.wrap(CW,1000);self.check(h)
        t.drawOn(self.c,LEFT,self.y-h);self.y-=h+12
    def callout(self,title,text):
        a=Paragraph(rich(title),ParagraphStyle('ct',parent=BODY,fontName='CNB',textColor=TEAL))
        b=Paragraph(rich(text),BODY);_,ha=a.wrap(CW-25,1000);_,hb=b.wrap(CW-25,1000)
        h=ha+hb+23;self.check(h);c=self.c
        c.setFillColor(PALE);c.roundRect(LEFT,self.y-h,CW,h,5,stroke=0,fill=1)
        c.setFillColor(TEAL);c.rect(LEFT,self.y-h,3,h,stroke=0,fill=1)
        a.drawOn(c,LEFT+12,self.y-ha-8);b.drawOn(c,LEFT+12,self.y-ha-hb-13)
        self.y-=h+12
    def bars(self,labels,values,maxv=0.30,title='平均 ADE / m',height=160):
        self.check(height);c=self.c;top=self.y;left=LEFT+118;right=RIGHT-35;span=right-left
        c.setFont('CN',8.5);c.setFillColor(MUTED);c.drawString(left,top-12,title)
        n=len(values); row=(height-40)/n
        for j,(lab,v) in enumerate(zip(labels,values)):
            y=top-30-j*row
            c.setFillColor(INK);c.setFont('CN',9.5);c.drawRightString(left-12,y-9,lab)
            c.setFillColor(NAVY if j==0 else TEAL);c.rect(left,y-15,span*v/maxv,15,stroke=0,fill=1)
            c.setFont('CN',8.8);c.setFillColor(INK);c.drawString(left+span*v/maxv+5,y-11,f'{v:.6f}')
        self.y-=height+8
    def forest(self,rows,lo,hi,title='收益 / m；横线为描述性 95% 区间',height=170):
        self.check(height);c=self.c;top=self.y;xl=LEFT+135;xr=RIGHT-10;span=xr-xl
        scale=lambda v:xl+(v-lo)/(hi-lo)*span
        c.setFont('CN',8.3);c.setFillColor(MUTED);c.drawString(LEFT,top-10,title)
        c.setStrokeColor(RULE);c.setLineWidth(.7)
        c.line(scale(0),top-22,scale(0),top-height+21)
        rowh=(height-54)/len(rows)
        for j,(lab,v,a,b) in enumerate(rows):
            y=top-36-j*rowh
            c.setFillColor(INK);c.setFont('CN',9.2);c.drawRightString(xl-12,y-3,lab)
            c.setStrokeColor(TEAL);c.setLineWidth(1.5);c.line(scale(a),y,scale(b),y)
            c.line(scale(a),y-3,scale(a),y+3);c.line(scale(b),y-3,scale(b),y+3)
            c.setFillColor(NAVY);c.circle(scale(v),y,3,stroke=0,fill=1)
        c.setStrokeColor(RULE);c.line(xl,top-height+19,xr,top-height+19)
        for v in [lo,0 if lo<0<hi else (lo+hi)/2,hi]:
            c.setFillColor(MUTED);c.setFont('CN',8.2);c.drawCentredString(scale(v),top-height+5,f'{v:+.3f}')
        self.y-=height+8
    def end(self):
        c=self.c;c.setStrokeColor(RULE);c.setLineWidth(.5);c.line(LEFT,49,RIGHT,49)
        if self.source:
            p=Paragraph('数据来源：'+self.source,ParagraphStyle('foot',parent=SMALL,fontSize=6.9,leading=9.2))
            _,h=p.wrap(CW-26,100);p.drawOn(c,LEFT,44-h)
        c.setFont('CN',8);c.setFillColor(MUTED);c.drawRightString(RIGHT,28,f'{self.n:02d}')
        self.ops.append({'page':self.n,'remaining_space_pt':round(self.y-62,2)})
        c.showPage()
    def finish(self):
        self.end();self.c.save()
        (BUILD/'page_manifest.json').write_text(json.dumps({'pdf':str(PDF),'pages':self.records,'layout':self.ops},ensure_ascii=False,indent=2),encoding='utf-8')
        print(json.dumps({'pdf':str(PDF),'pages':self.n},ensure_ascii=False))

r=Report()
# 01
r.page('阶段研究汇报 · 2026-10-02','固定 Agent 预算研究','实验目的、诊断方法、关键数据与证据边界 | 供施教授、Jerry 讨论',source='已核验的 r1/r2、cutoff、Level3E、路线一 pilot 及独立新日志确认结果；来源索引见末页。')
r.p('本阶段研究的问题是：<b>在邻车输入数量固定时，改变输入组成能够获得多大的事后改善空间；这些改善能否从历史信息提前识别，并能否迁移到其他 checkpoint 或预测模型？</b>')
r.p('汇报按“目的与设计 → 结果数据 → 验证内容与边界”展开。当前实验直接研究固定预算下的组成变化；截至本报告，没有完成新的学习式 selector，也没有作出论文方向的最终决定。')
r.h('三层问题与当前证据')
r.table(['问题','已完成检验','目前可支持的判断'],[
['改善空间有多大？','SkillFormer v3 完整 r=1/r=2；重复、排列及 cutoff 校验','有可观的模型条件 oracle 空间；不等于部署收益或模型无关 agent 价值。'],
['历史信息能否利用？','按完整日志分组的线性与固定非线性探针','稳定优于原 Top-K 未确认；非线性相对随机有探索性支持。'],
['有益组成能否迁移？','50 场景共享面板探索；100 新日志同协议确认','同架构的 Top-5% 正向实际收益未复现；弱排序关联保留。跨架构收益未确认。']],[1.05,1.65,2.25])
r.callout('阅读时必须区分','oracle 最优值、历史探针的留出收益、跨模型迁移收益是三个不同对象。本文给出各自分母、候选范围和评价口径，不能用其中一个替代另一个。')
r.h('报告范围')
r.p('原诊断与探索来自 NuPlan-mini-v1.1；独立确认来自 NuPlan-Val-v1.1 的新录制日志。三个预测 checkpoint 和 VAE 按用户确认均为 mini-only 训练；确认阶段没有重新训练模型。')
r.p('未完成的 r≥3、机制与 legacy 分析在后文单列为“已有设计、尚无完整结果”，不混入已完成证据。','small')
r.p('阅读导航：正文第1–31页；附录第32–38页。PDF书签可按实验直接跳转。','small')

# 02
r.page('01 · 证据总览','实验链与样本范围','每一行对应后文的目的、方法、结果和解释。',source='候选池、cutoff_full106 summary、Level3E summary、pilot panel、confirmation panel 与核验记录。')
r.table(['实验','证据范围 / 分母','核心比较'],[
['完整 r=1','NuPlan-mini-v1.1；221 可替换场景','距离 Top-K 对完整单替换 oracle；107,478 合法动作'],
['重复与 ordering','同 221 场景；两种固定 membership','baseline / r1 最优组成各 20 次邻车排列'],
['r=2 cutoff40','NuPlan-mini-v1.1；217 场景','同一 cutoff40 内 r≤1 与 r≤2'],
['cutoff sensitivity','12 pilot → 全部 106 个 N>40；整合 217','40 / 60 / full；最终 full r2 共 18,810,126 组合'],
['历史探针与误选分析','NuPlan-mini-v1.1；221 场景 / 40 父日志','rank-only、线性、固定非线性对 Top-K / 随机'],
['划分与候选构建核查','NuPlan-mini-v1.1；当前缓存与9候选日志','来源交集、原生builder及goal-filter单因素控制'],
['P1 / P2 共享面板','NuPlan-mini-v1.1；50 场景 / 40 父日志','同架构 checkpoint、直接轨迹模型的敏感性与 Top1 迁移'],
['Top-5% 结构分析','同一 50 场景探索面板','实际收益 U、相对随机 E、全动作排序相关 ρ'],
['独立日志确认','NuPlan-Val-v1.1；100 场景 / 100 新父日志','固定 v3→v2、v3→直接 Wayformer；同一 Top-5% 协议']],[1.1,2.05,2.3],size=9)
r.h('不同分母为何不能混用')
r.p('265 是已有 mini 场景缓存的规模，并非整个 mini 数据集或模型训练样本数。221 满足 N>K，可做一次替换；217 满足 N≥K+2，可做二次替换。106、47 分别是实际受 cutoff40、cutoff60 限制的场景。')
r.p('50 场景探索面板已覆盖全部 40 个可替换场景父日志；从同一 mini 再抽场景不能自动形成日志独立确认。新确认使用与已知 mini / 已观察日志无重叠的新父日志。')

# 03
r.page('02 · 统一诊断方法','固定什么，改变什么','先定义合法候选与评价目标，再谈改善空间。',source='原 candidate-pool 协议、diagnostic harness、P1/P2 output contract 与 confirmation replay。')
r.table(['项目','统一约束'],[
['模型','冻结 checkpoint；SkillFormer 的 VAE 解码器同步冻结'],
['输入预算','K=18 个邻车；ego 固定，共 19 个 agent 行'],
['时间窗口','历史 20 帧；未来 30 帧'],
['候选池 Cₛ','原处理链中、最终 Top-K 之前的 eligible 邻车池；Nₛ=|Cₛ|'],
['固定输入','ego、地图、标签、历史张量语义；原类型筛选、有效性、padding、mask 和候选上限'],
['变化变量','K 个邻车的 membership；每个合法 subset 沿用唯一 canonical distance ordering'],
['评价目标','单条 / 原生最高分 ego XY 轨迹 ADE；辅以 FDE 与 miss（FDE>2 m）']],[1,3.5])
r.h('统一误差目标')
r.formula('J<sub>m,s</sub>(S) = (1/T) ∑<sub>t=1</sub><super>T</super> ‖ŷ<sub>m,s,t</sub>(S) − y<sub>s,t</sub>‖<sub>2</sub>',
          'm 为冻结模型，s 为场景，T=30。未来真实轨迹只用于事后评分或监督标签。')
r.p('SkillFormer 对每个 subset 输出一条轨迹；直接 Wayformer 使用原生最高分轨迹的 XY 评分。旧文件中的 minADE / minFDE 字段名不表示本实验采用 minADE@6。')
r.callout('结论对象','诊断测量的是当前冻结模型、候选规则和误差目标下的输入组成效应。eligible pool 不是所有原始 actors；oracle 也不是所有 K-subset 的全局最优解。')

# 04
r.page('02 · 统一诊断方法','合法替换与 oracle 的含义','累计“至多 r 次”与恰好 r 次 shell 分开定义。',source='原诊断设计与 full r1/r2 实现；阈值与数值校验记录。')
r.formula('ℋ<sub>r,s</sub> = {S ⊆ C<sub>s</sub> : |S|=K, |S∖S<sub>0,s</sub>|=r}<br/>|ℋ<sub>r,s</sub>| = C(K,r) C(N<sub>s</sub>−K,r)',
          'S₀ 为距离 Top-K；C(n,r) 为组合数。恰好 r 次替换等于换出 r 个、换入 r 个不同邻车。')
r.formula('Ω<sub>r,s</sub> = ℋ<sub>0,s</sub> ∪ ⋯ ∪ ℋ<sub>r,s</sub><br/>J<sub>r,s</sub><super>oracle</super> = min<sub>S∈Ω<sub>r,s</sub></sub> J<sub>m,s</sub>(S)<br/>G<sub>r,s</sub> = J<sub>m,s</sub>(S<sub>0,s</sub>) − J<sub>r,s</sub><super>oracle</super>',
          '累计 oracle 包含保留 baseline。本文 G₁/G₂ 均采用这一口径。')
r.formula('D<sub>s</sub>(o,i) = J<sub>0,s</sub> − J<sub>m,s</sub>((S<sub>0,s</sub>∖{o})∪{i})<br/>M<sub>s</sub> = K(N<sub>s</sub>−K),   G<sub>1,s</sub> = max(0, max<sub>o,i</sub> D<sub>s</sub>(o,i))')
r.h('构造保证与需要测量的量')
r.p('允许保留 baseline 保证 Gᵣ≥0；嵌套搜索集合保证 G₂−G₁≥0。严格正改善的覆盖率、幅度和动作分布仍须测量，但从大量动作取极值本身就可能得到较大 oracle 改善。')
r.callout('不能跳过的逻辑','“有较大事后空间”不能直接推出“存在可部署选择信号”。r2 继续改善不能单独证明非加性协同、真实 agent 价值或因果交互；需要另检验历史可用性和迁移。')
r.p('原诊断 ε=10⁻⁶ m，并检查10⁻⁵敏感性。probe / transfer 改善与恶化计数以10⁻⁵ m为描述门槛；probe行动阈值为0，Top-5%迁移不加正gain gate。阈值不是跨硬件误差保证。','small')

# 05
r.page('03 · 完整 r=1','目的与设计：一次替换空间','同时报告 oracle 幅度和所有动作分布，避免只看最优值。',source='SkillFormer_R1_results/scenes.csv、selected_trajectory_metrics.csv、ordering_overview.json。')
r.h('要验证的问题')
r.p('在固定 18 个邻车、冻结 v3 和相同历史输入下，原距离 Top-K 是否遗漏了该模型误差更低的合法组成？一次换入 / 换出能带来多大改善？有益动作是孤立极值，还是存在较大覆盖？')
r.h('实际执行的方式')
r.p('对 221 个 N>K 场景完整枚举 K(N−K) 个单替换，合计 107,478 动作。每个 canonical baseline 重复 3 次；未来真实轨迹只用于评分，不用于动作生成。')
r.table(['候选池人口','场景数','是否纳入 r=1 主均值'],[
['N<K','41','否；不足预算，沿用 padding 等原处理'],
['N=K','3','否；没有 outside 候选'],
['N>K','221','是；完整单替换矩阵'],
['总缓存','265','N 范围 0–96；不是训练样本数']],[1.05,0.65,2.4])
r.formula('P<sub>s</sub>(q) = (1/M<sub>s</sub>) ∑<sub>o,i</sub> 1{D<sub>s</sub>(o,i) &gt; max(ε,qJ<sub>0,s</sub>)}',
          'q=0、0.5%、1%、2%。密度同时给场景等权和按动作加权结果。')
r.h('为什么附带 FDE / miss')
r.p('所有辅助指标使用 ADE 选出的同一个 subset，不另按 FDE / miss 挑最优。这样可以检查 ADE 改善是否伴随其他轨迹指标变化，同时保留逐场景反例。')
r.callout('验证范围','完整矩阵排除了有限搜索没找到更好动作的误差；它没有校正多动作取极值，也没有证明事前可识别这些有益动作。')

# 06
r.page('03 · 完整 r=1','结果：幅度、覆盖与长尾','同一 221 个可替换场景；主要统计场景等权。',source='r1 scenes.csv 与 selected_trajectory_metrics.csv；按 N>K 重算，未采用含 224 场景的旧聚合行。')
r.table(['指标','距离 Top-K','full r≤1 oracle'],[
['平均 ADE / m','0.271582','0.180469'],
['平均 FDE / m','0.770802','0.504432'],
['miss（FDE>2 m）','17/221（7.69%）','12/221（5.43%）']],[1.55,1.35,1.45])
r.table(['G₁ 分布 / m','数值','覆盖 / 其他描述','数值'],[
['均值','0.091113','G₁>10⁻⁶ m','220/221'],
['中位数','0.054849','G₁>max(10⁻⁶,2%J₀)','217/221'],
['25% / 75% 分位','0.012910 / 0.115846','逐场景 G₁/J₀ 均值','33.2009%'],
['90% / 95% 分位','0.197602 / 0.350737','逐场景 G₁/J₀ 中位','27.5764%'],
['最小 / 最大','0 / 0.808649','最大 10 场景 gain 占比','26.9257%']],[1.15,1.25,1.65,1.1],size=8.6)
r.h('数据说明什么')
r.p('平均 ADE 之比下降 33.55%；中位 G₁=0.05485 m，说明均值不是只由一个场景造成。不过收益有明显长尾，不能用均值代表每个场景。')
r.p('ADE 所选 subset 的 FDE 在 204 场景改善、16 场景恶化、1 场景近零；不能说所有轨迹指标在每个场景都改善。')
r.callout('严格解释','观察到较广泛且较大的模型条件 oracle 改善空间。这里不是部署收益，也未证明这些动作反映模型无关的重要邻车。')
r.p('“平均 ADE 之比下降”=1−mean(J方法)/mean(J₀)，与 mean(G₁/J₀) 是不同统计量；本页分别标注。','small')

# 07
r.page('03 · 完整 r=1','结果：有益动作并非只有 argmax','密度回答覆盖；随机期望同时考虑改善与恶化幅度。',source='r1 scenes.csv 的 density fields 与 Level3E 完整 D 矩阵。')
r.table(['相对门槛 q','有益动作数<br/>/107,478','动作加权<br/>密度','场景等权<br/>密度均值','场景密度<br/>中位数'],[
['0','56,518','52.5856%','51.5260%','51.2821%'],
['0.5%','51,489','47.9065%','47.7472%','48.2906%'],
['1%','48,144','44.7943%','44.8870%','44.5946%'],
['2%','42,430','39.4778%','40.0820%','38.3838%']],[0.9,1.15,1,1.1,1],size=9)
r.p('实际门槛为max(ε,qJ₀)，ε=10⁻⁶ m。大候选池包含更多动作，所以动作加权密度与场景等权密度不相同。')
r.formula('R<sub>s</sub> = (1/M<sub>s</sub>) ∑<sub>o,i</sub> D<sub>s</sub>(o,i)',
          'Rₛ 为从完整合法单替换 shell 均匀抽取一个动作的精确期望，不是 best-of-B。')
r.table(['同一 221 场景','平均 gain / m','对应平均 ADE / m'],[
['full r1 oracle','+0.091113','0.180469'],
['均匀随机一次替换期望','−0.001716','0.273298'],
['保留距离 Top-K','0','0.271582']],[2,1,1.4])
r.callout('数据的联合含义','很多动作可改善，并不意味着“任意换一次”净收益为正。正负幅度共同决定期望。oracle 与随机差距提出了识别动作的问题，但这仍不是极值偏差已经被排除的证明。')
r.h('确实验证了什么')
r.p('完整矩阵给出模型对各个替换的响应、覆盖与幅度。后续历史 probe 和迁移实验直接复用这些响应检验事前识别与跨模型可用性，而不是把 density 当作 selector 可行性的答案。')

# 08
r.page('04 · 数值与排列校验','组成效应的控制检验','固定 membership，只改变排列；独立于 oracle 动作选择。',source='ordering_overview.json；r1/r2 baseline 重复与跨硬件重放核验记录。')
r.h('目的与方式')
r.p('检验主要差异是否来自邻车 token 排列或数值不稳定。每场景分别固定 baseline、r1 最优两种 membership；ego 不动，邻车随机排列 20 次。canonical 输入各重复 3 次并与已存结果核对。')
r.formula('O<sub>s</sub>(S) = max<sub>π∈Π<sub>s</sub></sub> |J<sub>s</sub>(S;π) − J<sub>s</sub>(S;π<sub>0</sub>)|')
r.table(['固定子集<br/>各 221 场景','O 中位 / m','O 第95分位 / m','最大 O / m','O>10⁻⁶<br/>场景数'],[
['baseline','8.0466×10⁻⁷','3.0100×10⁻⁶','4.4703×10⁻⁶','102'],
['r1 最优','5.9605×10⁻⁷','2.4885×10⁻⁶','3.8445×10⁻⁶','84']],[1.3,1.15,1.3,1.2,0.8],size=8.6)
r.table(['其他核验','结果'],[
['canonical 重复范围','0'],
['canonical 重放与已存结果最大差','0'],
['220个 G₁>10⁻⁶ 场景中 O≥G₁','两类子集均为 0/220'],
['full106 补跑 cross baseline / G₁ / matrix 最大差','1.7583×10⁻⁶ / 7.1526×10⁻⁷ / 4.7982×10⁻⁶ m']],[1.9,2.3],size=9)
r.callout('结果解释','检测到微小非零排列差，不能称严格排列不变。但其 10⁻⁶ m 量级不足以解释本批次平均 0.0911 m 的 G₁。结论限当前实现、模型和数值环境。')
r.h('随机搜索对照的区别')
r.p('均匀随机一次的 Rₛ 用于评价“选一个动作”。完整 r2 的无放回 matched-budget 随机若预算覆盖全 shell，best-of-B 必然等于 exact 最优；该对照不能证明 exact 比随机搜索更有效。')

# 09
r.page('05 · r=2','目的与设计：扩展至两次替换','先在同一候选域比較，再处理 cutoff 对参考值的影响。',source='r2_analysis/r2_summary.json、r2_analysis_report.md；cutoff_full106 合并核验。')
r.h('要验证的问题')
r.p('完整单替换最优是否已耗尽当前模型的局部事后改善空间？允许同时换入 / 换出两个邻车后，累计最优值是否继续下降？')
r.formula('Δ<sub>2,s</sub>(c) = G<sub>2,s</sub>(c) − G<sub>1,s</sub>(c)<br/>|ℋ<sub>2,s</sub>(c)| = C(18,2) C(min(N<sub>s</sub>,c)−18,2)',
          'c 为换入候选的原始距离 rank 上限；full 采用完整 eligible pool。')
r.table(['实际执行阶段','场景','完整 r=2 shell 数','意义'],[
['cutoff40 exact','217','5,146,155','同域 r1(40) / r2(40)'],
['60 / full 补全','106 个 N>40','full 17,410,329','12 pilot + 剩余 94 完成'],
['完整 full 合并','217','18,810,126','另 111 个 N≤40 原本已完整']],[1.25,1.1,1.25,1.7],size=8.9)
r.p('以上是二替换 shell 的组合数，不是全部历史任务的总推理次数。累计 oracle 还保留 baseline 和 r1，因此搜索集合嵌套。全部报告的 r2 是 exact，不是 beam。')
r.callout('与未完成 r≥3 的区别','r≥3 的近似搜索属于原设计后续层级，尚无完成结果。本报告不画未运行的 Gᵣ 曲线，也不将 r2 的 exact 结论推广至更大的替换次数。')
r.h('这个设计能与不能回答的事')
r.p('能测量一次替换之外的事后空间；不能仅由 Δ₂>0 推出非加性交互。搜索空间扩大本来允许最优值改善，机制解释需要另行证据。')

# 10
r.page('05 · r=2','结果：同域 cutoff40 与 full','明确区别候选截断误差和替换次数。',source='r2_summary.json（40 域）；cutoff_full106 summary.json（最终 full 域）。')
r.table(['同一 217 场景','J₀ / m','J₁ / m','J₂ / m','J₂ 相对 J₁<br/>均值 ADE 降幅'],[
['cutoff40','0.272252','0.184811','0.152937','17.2468%'],
['full eligible','0.272252','0.180593','0.147394','18.3835%']],[1.25,1,1,1,1.35],size=9)
r.table(['额外收益 Δ₂','cutoff40','full eligible'],[
['均值 / 中位 / m','0.031874 / 0.014766','0.033199 / 0.015059'],
['>10⁻⁵ m','213/217','213/217'],
['>max(10⁻⁵,2%J₀)','197/217','198/217'],
['>1 cm','122/217','124/217'],
['最终双替换 / 单替换','213 / 4','213 / 4']],[1.45,1.45,1.55],size=9.15)
r.bars(['距离 Top-K','full r≤1','full r≤2'],[.272251795286,.180593050471,.147393680208],maxv=.32,height=132)
r.callout('能支持的结论','一次替换不穷尽这批场景的模型条件事后空间；full r≤2 将平均 ADE 比 baseline 降低 45.86%。这不是学习式 selector 的实际收益，也不证明协同机制。')
r.p('旧“200 改善 / 13 恶化 / 4 平”比较的是 r2(40) 对 r1(full)，候选域不同。它不能用于描述 full r2 对 full r1；后者为 213 改善、4 近零。','small')

# 11
r.page('06 · rank cutoff sensitivity','设计与完成：12 pilot → 全 106','候选范围改变的是 oracle 参考，不能提前把 rank40 当精确边界。',source='cutoff_analysis/cutoff_summary.json；cutoff_full106_analysis/summary.json。')
r.h('目的与选择方式')
r.p('检验距离 rank 截断是否遗漏有益组成。217 个双替换可行场景中，111 个 N≤40 已完整；106 个 N>40 才实际受40限制。pilot 按 N=41–60、61–80、81+ 三层各固定随机选 4 场景，不使用 gain 选面板。')
r.table(['阶段','场景数','J₂(40) / m','J₂(60) / m','J₂(full) / m'],[
['等层 pilot','12','0.126627','0.114918','0.111761'],
['最终受40限制总体','106','0.147081','0.137120','0.135733'],
['最终全可行场景','217','0.152937','0.148071','0.147394']],[1.5,.65,1,1,1],size=9)
r.p('12 pilot 的 full 比40均值 ADE 下降 11.74%；最终106为 7.72%。两者样本构成不同，不能把 pilot 的等层均值当作106总体估计。剩余94已完成，最终主结果使用全106。')
r.table(['106 场景增量','均值 / m','中位 / m','>10⁻⁵','>2%J₀'],[
['60 − 40 的 gain','0.009962','0.000500','61/106','39/106'],
['full − 40 的 gain','0.011348','0.000675','65/106','43/106'],
['full − 60 的 gain','0.001386','0','21/106','7/106']],[1.6,1,1,.85,.85],size=8.9)
r.callout('结果解释','40 的遗漏有实际影响，但幅度偏斜：full−40 均值 0.01135 m、中位仅 0.000675 m，最大单场景贡献约32.8%。删除该场景后均值仍约0.00770 m；这仅是描述，不用于选择性删样本。')

# 12
r.page('06 · rank cutoff sensitivity','结果：60 未完全饱和','以实际被 cutoff 限制的场景为分母。',source='cutoff_full106_analysis/summary.json：Ngt60、strata、all217。')
r.table(['N>40 分层','n','J₂(40)','J₂(60)','J₂(full)','full−40<br/>>10⁻⁵'],[
['41–60','59','0.133419','0.122065','0.122065','28/59'],
['61–80','24','0.208257','0.202925','0.201667','19/24'],
['81+','23','0.118294','0.107073','0.101995','18/23']],[.9,.45,.8,.8,.8,1.2],size=8.8)
r.h('60 的真实敏感性分母：47 个 N>60')
r.table(['统计量','结果'],[
['平均 J₂(60) → full / m','0.156019 → 0.152892'],
['full−60 gain 均值 / 中位 / m','0.003127 / 0'],
['full 继续改善 >10⁻⁵ m','21/47'],
['继续改善 >max(10⁻⁵,2%J₀)','7/47'],
['平均 ADE 之比下降','2.0042%']],[1.9,1.55])
r.p('另外59个 41–60 场景的 full=60 是因为集合相同，不能把它们算作“60已经饱和”的证据。全217的 full−60 均值 0.000677 m 被不受截断影响的场景稀释；47分母才直接回答60是否遗漏。')
r.callout('验证内容与边界','40 相比 full 遗漏更明显；60 遗漏较少，但没有完全饱和。full r2 因此用于最终 oracle 参考。该结论不自动要求部署 selector 遍历全部 eligible pool。')
r.h('辅助轨迹指标的范围')
r.p('在217场景的已有记录中，baseline / full r1 / r2(40) 的 FDE 为 0.768735 / 0.502809 / 0.425701 m，miss 为17 / 12 / 8。r2(40) 对 full r1 的 FDE 为177改善、36恶化、4近零；候选域不同，未冒充 full r2 辅助结果。')

# 13
r.page('07 · 历史信息选择可行性','目的与设计：从 oracle 到留出选择','未来只形成监督标签；动作必须由历史特征决定。',source='Level3E audit v1.2、level3e_summary.json、原 fit 协议与输入审计。')
r.h('要验证的问题')
r.p('看到未来后能够选到好动作，是否能仅凭部署时已知的信息提前选出它？检验原 Top-K 之外的净实际收益，而非只解释事后 gain 与 future physical features 的关系。')
r.table(['协议项','实际设定'],[
['样本与标签','221 场景；107,478 完整 r1 gain 标签'],
['历史特征','88 维：5 排名 / 数量，64 pair 内容 / 差值，19 场景 / ego 汇总'],
['输入可得性','历史位置、估计速度、距离、类型、有效比例、朝向 / 跨度；无 future'],
['外层划分','40 完整父日志五折：45 / 44 / 44 / 44 / 44 场景'],
['拟合约束','训练折标准化；场景总权重相同；ridge λ=0.01，阈值0'],
['对照','保留 Top-K、完整 shell 均匀一次随机期望、仅5维 rank-only']],[1.05,3.4],size=9.25)
r.formula('L<sub>s</sub>(w,b) = (1/M<sub>s</sub>) ∑<sub>a∈𝒜<sub>s</sub></sub> (D<sub>s</sub>(a)−w<super>⊤</super>z<sub>s</sub>(a)−b)<super>2</super><br/>min<sub>w,b</sub> (1/|𝒯|) ∑<sub>s∈𝒯</sub> L<sub>s</sub>(w,b) + 0.01‖w‖<sub>2</sub><super>2</super>',
          '𝒜ₛ 为与单替换 subset 一一对应的(o,i)动作集合，|𝒜ₛ|=Mₛ。')
r.p('留出场景选择预测 gain 最大的合法动作；若最大预测值≤0，则保留 baseline。动作冻结后再查真实 D 评分。相同父日志的 DB 分片不跨折，避免把分片当独立记录。')
r.callout('独立性边界','probe 按日志留出不等于预测器训练样本独立已经认证。历史预测器 / VAE 的逐样本训练 manifest 没有完全恢复；本轮探针结果属于探索。')

# 14
r.page('07 · 历史信息选择可行性','结果：线性与 rank-only','221 场景等权；保留 baseline 的 gain 记为0。',source='level3e_summary.json、selected_actions；level3e_results_report.md。')
r.table(['方法','平均 ADE / m','平均 gain / m','均值 ADE<br/>之比改善'],[
['距离 Top-K','0.271582','0','0'],
['均匀随机一次期望','0.273298','−0.001716','−0.6320%'],
['rank-only','0.271172','+0.000410','+0.1510%'],
['历史线性','0.266675','+0.004907','+1.8067%'],
['full r1 oracle','0.180469','+0.091113','+33.5491%']],[1.5,1.1,1.1,1.1],size=9)
r.table(['比较','平均差 / m','描述性 95% 区间 / m'],[
['线性 − Top-K','+0.004907','[−0.005016, +0.013005]'],
['线性 − 随机','+0.006623','[−0.001892, +0.014381]'],
['线性 − rank-only','+0.004497','[−0.006070, +0.014499]'],
['rank-only − Top-K','+0.000410','[−0.004709, +0.005271]']],[1.35,1.05,2])
r.table(['10⁻⁵ m 门槛','线性','rank-only'],[
['改善 / 恶化','128 / 88','86 / 83'],
['保留 / 执行但近零','5 / 0','50 / 2'],
['改善 >2%J₀','101','55']],[1.6,1.2,1.2],size=9.2)
r.callout('准确分析','线性均值有弱正向趋势，但对 Top-K、随机、rank-only 的区间均跨0，稳定优势未确认。其净均值约为 oracle 净均值的5.39%，不能将大 oracle 空间直接兑现为可部署收益。')
r.p('区间按40父日志、2000次重采样固定 OOF 决策；不重新拟合，不包含全部训练不确定性。跨0不是效应等于0，更不是所有 selector 不可行。','small')

# 15
r.page('08 · 有限误选分析','探针为何需要进一步对照','只读现有 OOF 动作，不调阈值、不删失败场景。',source='level3e_error_analysis/error_analysis_report.md；已保存 OOF 动作及完整 D 矩阵。')
r.h('目的与结果')
r.p('定位线性 probe 的失败类型，为受限容量对照提出可检验问题。216个执行动作的平均预测 gain=0.024582 m，实际=0.005020 m；选中动作集预测 / 真实 Pearson=−0.08354。这不是全部动作的预测相关性。')
r.table(['按选中预测值四分位<br/>每组 54 场景','平均预测 / m','平均真实 / m','改善 / 恶化'],[
['最低','0.009552','+0.008693','30 / 24'],
['第二','0.019062','−0.002017','33 / 21'],
['第三','0.027848','+0.016153','35 / 19'],
['最高','0.041865','−0.002748','30 / 24']],[1.8,1,1,1])
r.table(['误选结构','已观察结果'],[
['88 恶化动作损失幅度总和','2.524536 m；128改善收益总和3.608911 m'],
['损失集中','最大2 / 10动作占22.15% / 52.39%；最大2父日志占47.11%'],
['固定换出，另选换入','88失败中68仍存在正动作'],
['固定换入，另选换出','88失败中75仍存在正动作']],[1.3,2.6],size=9)
r.p('同一父日志内6个恶化锚点的总时间跨度仅1.2003秒；不能把它们当6个独立失败，也不能事后删除。失败不能简单归结为“没有 headroom”或某个 outside agent 一律无价值。')
r.callout('可以提出的问题，不能下的结论','线性分数中的纯场景项在同场景候选比较时相消，不能改变排序；这提示容量限制，但并未证明它导致失败。预测值最高组真实收益反而为负，不支持仅提高阈值就更安全。')

# 16
r.page('09 · 固定容量非线性对照','设计与结果：只改变特征映射','同一标签、88特征、父日志划分、λ与选择阈值。',source='level3e_nonlinear_summary.json、selected_actions；nonlinear_results_report.md。')
r.formula('ψ(z) = [z ; tanh(W<super>⊤</super>z+b)],   D̂ = w<super>⊤</super>ψ(z)+c',
          '128个固定随机 tanh 单元拼接88线性特征；仅输出 ridge 拟合，共216个斜率加截距。')
r.p('隐层随机权重与种子固定，λ=0.01、阈值0；不调容量、种子或阈值。原特征及映射后标准化仅在训练折估计。这不是全参数训练网络，也不代表全部非线性 selector。')
r.table(['同一 221 场景','历史线性','固定非线性'],[
['平均 ADE / m','0.266675','0.266903'],
['平均 gain / m','0.004907','0.004678'],
['均值 ADE 之比改善','1.8067%','1.7226%'],
['改善 / 恶化 / 保留','128 / 88 / 5','127 / 94 / 0'],
['改善 >2%J₀','101','112'],
['改善幅度 / 恶化幅度总和 / m','3.608911 / 2.524536','3.210578 / 2.176654']],[1.8,1.3,1.4],size=9)
r.table(['非线性比较','平均差 / m','描述性95%区间 / m'],[
['非线性 − Top-K','+0.004678','[−0.001043, +0.009987]'],
['非线性 − 随机','+0.006395','[+0.001535, +0.010861]'],
['非线性 − 线性','−0.000228','[−0.007625, +0.007774]']],[1.4,1.05,2.1])
r.callout('结果说明','没有确认非线性优于线性或稳定优于 Top-K。相对随机的区间不跨0，存在探索性正向证据；随机本身平均恶化，所以这不替代对原 Top-K 的检验。')

# 17
r.page('09 · 固定容量非线性对照','联合解释：有弱信号，尚无稳定净改善','保留对随机的正结果，同时报告方法与折间差异。',source='线性 / 非线性 OOF selected_actions 与 summary；按固定五折重算。')
r.forest([('线性 − Top-K',.004906677,-.005015954,.013004504),('非线性 − Top-K',.004678389,-.001042924,.009986610),('非线性 − 随机',.006394839,.001534602,.010861093)],-.008,.016,height=159)
r.table(['折（场景数）','线性 mean gain / m','非线性 mean gain / m'],[
['1（45）','+0.007743','+0.009783'],
['2（44）','+0.006794','+0.004426'],
['3（44）','+0.006267','+0.005022'],
['4（44）','+0.007666','−0.002778'],
['5（44）','−0.004000','+0.006824']],[1.2,1.6,1.7])
r.p('非线性对线性在99场景更好、108更差、14近零；仅14场景选择同一动作。线性恶化转为非线性改善32场景，反向34场景。超过2%改善数量增多，不代表整体净均值提高。')
r.callout('这组实验验证了什么','这两种固定受限方法未稳定兑现 Top-K 之外的净收益；固定非线性历史可得信息探针相对随机有探索性支持。由于特征也含rank/数量，不能据此单独确认额外历史物理特征的贡献。')
r.p('非线性对照是在同批误选分析后增加；这些区间是对固定 OOF 结果的描述性重采样，不是新的独立确认，也不覆盖反复分析与全部重训练不确定性。','small')

# 18
r.page('10 · 路线一共享 pilot','目的、面板与模型契约','A 的好组成对 B 是否也好？先做共享面板探索。',source='route1_pilot_record_v1/data：panel、models、原设计、P1/P2协议、output contract review。')
r.h('两个 pilot 共享的科学问题')
r.p('P1 检验同架构 v3↔v2 的局部有益替换能否迁移；P2 接入直接轨迹 Wayformer，检验跨架构迁移并比较组成敏感性。两个 pilot 共用50场景、40父日志，避免模型间面板不同。')
r.table(['控制项','实际协议'],[
['面板选择','不使用 gain / loss 选面板；mini 50场景覆盖40/40父日志'],
['预算','K=18；完整 r1；每模型23,094合法动作'],
['共享输入','候选池字节 / token / ordering / ego / 地图 / 目标保持一致'],
['模型 A / B','SkillFormer v3、SkillFormer v2；直接轨迹 Wayformer version_0'],
['输出评分','native ego XY；单条 SkillFormer / 直接模型原生最高分轨迹'],
['不改变的资产','冻结 checkpoint、VAE、运行语义；不为 pilot 重新训练']],[1.1,3.45])
r.p('直接 Wayformer 原生输出形状为 [1,1,30,5]，取前两 XY 通道；共享输入为[19,20,9]。其原生预算为19邻车加ego共20行，本实验共同19行是固定预算干预域，不是原生20行 baseline 复现。')
r.callout('对照边界','同架构不同 checkpoint 不自动等于独立随机种子的训练 run。v3 与直接模型的基线精度、训练和头结构不同；敏感性归一化也不能消除这些混杂，不能据此把差异归因于 skill-latent。')
r.p('P1/P2 曾因v3配置快照字段不一致而停止；审计确认是P2新增记录字段，共有配置值、源资产及gain矩阵一致后才合并，未绕过检查。','small')

# 19
r.page('10 · 路线一 P1','Top1 设计与同架构探索结果','源模型看未来选最优；目标模型只评价同一个动作。',source='p1_recovered_excerpt.json：历史工具输出恢复记录；不是原始 JSON 字节快照。')
r.formula('𝒜<sub>s</sub> = {(o,i): o∈S<sub>0,s</sub>, i∈C<sub>s</sub>∖S<sub>0,s</sub>}<br/>a<sub>A,s</sub><super>*</super> = argmax<sub>a∈𝒜<sub>s</sub></sub> D<sub>A,s</sub>(a)<br/>T<sub>A→B,s</sub> = D<sub>B,s</sub>(a<sub>A,s</sub><super>*</super>)',
          '源最优 gain≤10⁻⁵ m时保留baseline；本50面板源模型均有正空间。目标不再重选。')
r.table(['方向','平均 T / m','描述性95%区间 / m'],[
['v3 → v2','+0.026138','[+0.009372, +0.046505]'],
['v2 → v3','+0.035613','[+0.008671, +0.071216]']],[1.15,1.1,2.2])
r.h('需要与随机对照一起看')
r.p('均匀随机参照使用目标模型完整 gain 矩阵的均值；条件对照固定源动作的一侧，仅随机另一侧。它们检验迁移收益是否来自换入或换出的边际选择。详细控制量见后文补充表。')
r.callout('可支持的判断','在这个已观察的 mini 面板上，同架构两方向的 Top1 米制平均收益为正，描述性区间不跨0。这是可进一步检验的探索性信号；不证明跨新日志可复现、可部署或模型无关的真实组成价值。')
r.h('为什么不能与后来的 U 直接比较')
r.p('Top1 T 来自单个源最优动作；Top-5% U 是源最优一组动作在目标上的均值。选择协议不同。独立确认的直接新旧比较使用旧面板已有的 Top-5% 结果，而不是将此页 T 换成 U。')
r.p('P1原数字从已留存历史工具输出恢复，来源强度低于完整原始字节快照；后续同协议 Top-5% 与独立确认有原始 JSON / CSV 可重新计算。','small')

# 20
r.page('10 · 路线一 P2','敏感性对照：描述性差异','原生直接轨迹头与 skill-latent 模型，仍需保留精度混杂。',source='p2_summary.json：models、normalized_sensitivity_contrasts；p2_sensitivity_per_scene.csv。')
r.table(['共享 50 场景','SkillFormer v3','直接 Wayformer'],[
['baseline 平均 ADE / m','0.357680','1.041871'],
['自身 mean G₁ / m','0.104993','0.175027'],
['mean(G₁/J₀)','31.150%','20.920%'],
['场景等权有益 swap 比例','51.805%','49.594%']],[1.55,1.25,1.3])
r.formula('H<sub>m</sub> = mean<sub>s</sub>(G<sub>1,m,s</sub>/J<sub>0,m,s</sub>)<br/>H<sub>v3</sub> − H<sub>direct</sub> = 0.102305',
          '即10.2305个百分点；配对日志重采样描述性95%区间：[1.987, 18.115]个百分点。')
r.h('绝对与相对指标为何不同')
r.p('直接模型绝对 oracle gain 更大，但其 baseline ADE 也更大；逐场景归一化后 v3 的平均比例更高。两个口径各回答不同问题，不能选择较好看的一个声称机制已被确认。')
r.callout('这个实验没有构成的证明','不是严格匹配训练条件、基线精度和头结构的机制消融。归一化差异可以报告，但不能归因于 skill-latent 放大了组合敏感性；不同 checkpoint 的训练充分性等混杂仍存在。')
r.h('与迁移实验的对应')
r.p('自身 G₁ 回答“本模型能找到更好的组成”；跨模型 T / U 回答“另一模型找到的好组成是否也对本模型有效”。自身空间较大并不必然意味着可迁移。')

# 21
r.page('10 · 路线一 P2','Top1 跨架构结果与单边控制','所有控制以目标模型完整矩阵精确平均。',source='p2_summary.json：directions（all、descriptive_ci95）；p2_transfer_summary.csv。')
r.table(['Top1 迁移','平均 T / m','95%区间 / m','改善 / 恶化 / 近零'],[
['v3 → direct','−0.000489','[−0.036160, +0.038942]','22 / 27 / 1'],
['direct → v3','−0.001445','[−0.009870, +0.007968]','22 / 27 / 1']],[1.3,1,1.9,1.3],size=8.85)
r.formula('R<sub>B,s</sub><super>out</super> = mean<sub>i</sub>D<sub>B,s</sub>(o<sub>A</sub><super>*</super>,i),<br/>R<sub>B,s</sub><super>in</super> = mean<sub>o</sub>D<sub>B,s</sub>(o,i<sub>A</sub><super>*</super>)',
          '固定源选的换出 / 换入对象，随机另一侧；分别查看完整动作相对单边选择的额外收益。')
r.table(['平均差 / m','v3 → direct','direct → v3'],[
['T − 全 shell 均匀随机','+0.002758','+0.001353'],
['T − 固定换出、随机换入','+0.019387','+0.000221'],
['T − 固定换入、随机换出','−0.017916','+0.001468']],[1.8,1.2,1.2])
r.p('v3→direct 的两个单边差区间分别为 [−0.001105, +0.042740]、[−0.042498, −0.000705] m；后者描述了相对该条件对照的负差，不等于证明某一类 agent 没有因果价值。')
r.callout('结果解释','跨架构 Top1 的实际净收益未确认；区间跨0不能写成效应为0。条件对照显示换出 / 换入边际贡献的复杂性，但不是因果分解，也不是已找到可部署策略。')

# 22
r.page('11 · Top-5% 结构分析','目的与指标：排序能否转为收益','从单个最优动作扩展为源 Top-5% 的目标平均响应。',source='structure_summary_v1_1.json 的 protocol；confirmation summary 同一 Top-5% 协议。')
r.h('要验证的问题')
r.p('跨模型的 gain 排序是否相关？源模型认为较好的动作集合，在目标上的实际净收益与相对随机额外收益是否可靠？这些不是同一个问题。')
r.formula('q<sub>s</sub> = max(1,⌈0.05M<sub>s</sub>⌉),   Q<sub>A,s</sub> = Top<sub>q<sub>s</sub></sub>{D<sub>A,s</sub>(a)}<br/>U<sub>A→B,s</sub> = (1/q<sub>s</sub>) ∑<sub>a∈Q<sub>A,s</sub></sub> D<sub>B,s</sub>(a)')
r.formula('R<sub>B,s</sub> = (1/M<sub>s</sub>) ∑<sub>a∈𝒜<sub>s</sub></sub> D<sub>B,s</sub>(a)<br/>E<sub>A→B,s</sub> = U<sub>A→B,s</sub> − R<sub>B,s</sub><br/>ρ<sub>s</sub> = Spearman(D<sub>A,s</sub>, D<sub>B,s</sub>)')
r.table(['指标','回答什么','不能替代什么'],[
['U','目标上相对保留 Top-K 的实际平均 gain','不能只看 E 就说部署净改善'],
['E','比目标均匀随机一次更好的额外 gain','随机均值负时，E正仍可能U负'],
['ρ','完整 shell 动作响应的排序相关','弱相关不保证尾部选择取得净收益']],[.65,2.2,2.3])
r.callout('选择协议的准确含义','源排序使用真实未来，是 oracle-assisted 迁移诊断。U 等价于从源 Top-5% 均匀选一个动作的目标期望；不是同时执行所有动作，也不允许目标从集合内再次挑最优。')
r.p('完整非 noop shell；没有正收益 gate；tie-break固定；目标盲。50场景与100场景的可比主结果采用相同协议，旧探索和新确认不合并。','small')

# 23
r.page('11 · Top-5% 结构分析','探索结果：同架构与跨架构分列','50 场景 / 40 父日志；场景等权、2000日志重采样。',source='structure_summary_v1_1.json：directions、paired_target_contrast；structure_per_scene.csv。')
r.table(['方向 / 指标','均值','描述性95%区间'],[
['v3→v2：U / m','+0.024174','[+0.005690, +0.048104]'],
['v3→v2：E / m','+0.023101','[+0.006003, +0.046794]'],
['v3→v2：ρ','+0.122745','[+0.026505, +0.226606]'],
['v3→direct：U / m','+0.001263','[−0.034143, +0.036994]'],
['v3→direct：E / m','+0.004510','[−0.026891, +0.031771]'],
['v3→direct：ρ','+0.021028','[−0.057274, +0.102361]']],[1.8,1,2])
r.h('归一化与目标配对差异')
r.p('旧逐场景 U/J₀ 均值：v2=−0.0693%，direct=−11.9445%，两区间均跨0。米制正均值不能被扩展成所有相对收益口径都可靠。')
r.p('目标配对差 mean(Ev2/J₀v2 − Edirect/J₀direct)=+13.2002 个百分点，区间 [−1.9471, +36.5755] 跨0。不能凭一个目标区间不跨0、另一个跨0断言二者差异已成立。')
r.callout('可支持的探索结论','同架构存在米制 Top-5% 正向实际收益与弱排序关联；跨架构收益未确认。但这只是已观察 mini 面板，不是独立日志复现，也不是部署 selector。')
r.h('与后续确认的关系')
r.p('新确认固定相同三个 checkpoint，以 v3 为源，分别评价 v2 和 direct 两目标；保持完整 r1 与 Top-5% 主协议。下一节检验此页的探索信号能否在新日志重现。')

# Completed data/engineering checks explain why another mini panel was not certified.
r.page('12 · 数据条件核查','可用划分：当前文件与历史来源','这项核查不是 selector 训练或 predictor 推理结果。',source='selector_split_audit_v1.json / v2.json；当前cache与VAE数组审计。')
r.h('目的与方法')
r.p('检查 mini 中是否还有未在已观察缓存与诊断出现的完整日志，可用于独立原型评价。只读盘点数据库、可找到的train / val缓存，按场景种子token与完整录制日志求交集；同时记录VAE轨迹数组匹配。')
r.table(['核查对象','实测数据','准确含义'],[
['数据库 / 诊断','64 DB / 52录制；诊断265场景 / 42录制','诊断缓存不是整个mini或训练规模'],
['v1 → v2 可见缓存','v1只找到1个；v2共3个','文件可见范围扩大，未恢复历史绑定manifest'],
['两个当前train缓存','各1195条；分别43 / 42录制','不能由文件名断定checkpoint实际读取'],
['与265诊断种子token交集','Wayformer缓存125；SkillFormer缓存152','种子token交集不等于实际iteration锚点身份'],
['与诊断录制交集','Wayformer42；SkillFormer41','原mini不能直接认证为训练独立测试'],
['未见候选录制','v1为10 → v2为9','仅候选；干净测试认证为null，不是9']],[1.25,1.55,1.9],size=9)
r.p('当前VAE数组 shape=1460×30×2；按label字节匹配 SkillFormer train1195条、val265条、Wayformer train480条。轨迹相同不证明样本身份或某个checkpoint曾暴露该样本，静止等情况可出现相同轨迹。')
r.callout('来源结论','需要区分当前文件内容、实际运行输出、研究者对历史训练范围的确认。没有将这些材料拼成逐样本训练来源认证；原mini probe与pilot仍按探索解释。')

r.page('12 · 数据条件核查','原生候选构建：空输出的控制','有场景类型 tag 不等于原过滤链产出有效可替换样本。',source='candidate_availability_v1.json、builder_diagnosis.json；同源builder单因素控制。')
r.h('目的与方式')
r.p('对剩余9候选日志沿用原场景类型、历史处理与goal过滤，检查原生builder可输出多少样本。输出为空后仅关闭goal-validity过滤作控制，其余类型列表、无总quota、非shuffle、iteration=0等相同。')
r.table(['检查','结果','验证内容'],[
['SQL原类型盘点','9269 tagged token','有tag，未证明完整历史 / 地图 / 未来有效'],
['原生goal filter开启','0场景、0有效可替换锚点','本次未建立可运行的新mini原型面板'],
['只关闭goal filter','7213唯一token；来自7/9录制','零输出与当前goal-validity过滤相关'],
['是否接纳filter-off为新测试总体','否；明确标记诊断控制','没有为获得结果改变主总体'],
['predictor推理 / selector训练','均未进行','这是工程 / 数据条件核查']],[1.25,1.35,2.05],size=9.25)
r.h('与后续确认的对应')
r.p('剩余日志既未认证训练来源，又在原过滤设置下没有可用场景，因此这轮核查没有给出新的干净mini测试集。后续从Val排除全部52个已知mini父日志，接受100个新父日志，回答独立日志复现问题。')
r.callout('不能从该控制推出什么','关闭filter后有样本，不等于这些样本已符合原研究总体，也不代表selector训练成功。它定位了构建器限制，没有测量agent价值或模型收益。')

# 24
r.page('13 · 独立新日志确认','设计：独立于已观察 mini 日志','固定模型与分析协议；不重新训练、不用结果筛选新面板。',source='confirmation inventory/candidate_plan、panel、models、replay_gate、input_audit、verification.json。')
r.table(['流程','实际执行 / 冻结约束'],[
['数据范围','NuPlan-Val-v1.1：1381 DB 片段；排除52已知mini / 已观察父日志'],
['候选计划','只读 metadata 后132个新父日志；事前固定候选顺序'],
['native eligibility','沿用原输入处理链，只按输入完整性与可替换性接受'],
['冻结面板','100 场景 / 100 新父日志；N=19–88；不按 gain / loss 选择'],
['模型与动作','固定 v3 源；v2 / direct 目标；33,624 r1 动作 / 模型'],
['主分析','Top-5% U / E / ρ；场景等权；2000新父日志 bootstrap'],
['配对分析','两个目标使用同一抽样索引；旧探索结果不并入确认']],[1.05,3.6],size=9)
r.h('旧场景重放 gate')
r.table(['模型','最大重放误差 / m','结论'],[
['SkillFormer v3','7.6368×10⁻⁸','通过'],
['SkillFormer v2','1.0431×10⁻⁷','通过'],
['直接 Wayformer','2.6455×10⁻⁸','通过']],[1.25,1.3,1])
r.p('三模型各100/100场景、33,624/33,624动作通过结果与输入核验；合计100,872合法单替换。重放保证本轮运行与旧冻结参照一致，不证明模型训练充分或一般化到其他数据集。')
r.callout('独立性的准确表述','新面板具有相对已知 mini / 已观察记录的父日志独立性。它仍属于同一 nuPlan 数据集；训练来源按用户确认是 mini-only，逐样本历史 manifest 未完全恢复。')

# 25
r.page('13 · 独立新日志确认','结果背景：每个模型自身空间','自身 oracle 与跨模型选择效果分别报告。',source='confirmation summary.json / per_scene.csv；与旧50面板同域 baseline 对照。')
r.table(['新100场景模型','baseline<br/>平均ADE / m','自身 mean<br/>G₁ / m','自身 Top-5%<br/>mean gain / m'],[
['SkillFormer v3','0.516351','0.127058','0.110433'],
['SkillFormer v2','0.509556','0.087414','0.072078'],
['直接 Wayformer','0.849793','0.128758','0.104378']],[1.6,1.15,1.05,1.2],size=9.1)
r.p('每个模型自身100/100场景 G₁>10⁻⁵ m。它重复观察到当前模型条件的 oracle 空间，并不等于多动作极值效应已排除，也不说明能够跨模型利用。')
r.table(['baseline 平均 ADE / m','旧50探索','新100确认','变化方向'],[
['v3','0.357680','0.516351','更高'],
['v2','0.396858','0.509556','更高'],
['direct','1.041871','0.849793','更低']],[1.7,1,1,.85])
r.h('背景事实的正确用途')
r.p('v3/v2 在新面板的 baseline 误差升高；直接模型反而下降。两面板构成不同，不能写“三模型都变差”，也不能将这个变化直接解释为 OOD 导致迁移失败。')
r.callout('需要检验的关键差距','各模型都能用自身未来评分找到更好动作；问题是源 v3 的好动作在目标上是否仍产生实际净改善。这需要下一页 U / E，而不是本页 G₁ 给答案。')

# 26
r.page('13 · 独立新日志确认','主结果：U、E 与排序相关','同协议 Top-5%；每个方向 100 场景。',source='confirmation tables/summary.json、confirmation_per_scene.csv；本地重算全部主量与2000 bootstrap一致。')
r.table(['方向 / 指标','均值','描述性95%区间'],[
['v3→v2：U / m','−0.003035','[−0.011791, +0.005500]'],
['v3→v2：E / m','−0.001082','[−0.009955, +0.007487]'],
['v3→v2：ρ','+0.084616','[+0.019938, +0.147783]'],
['v3→direct：U / m','−0.001388','[−0.018562, +0.017713]'],
['v3→direct：E / m','+0.006289','[−0.005035, +0.018363]'],
['v3→direct：ρ','+0.021781','[−0.037239, +0.081867]']],[1.8,1,2],size=9)
r.table(['辅助量','v3→v2','v3→direct'],[
['U 改善 / 恶化场景','47 / 53','49 / 51'],
['完整 shell 随机期望 R / m','−0.001953','−0.007677'],
['Top-5% 对应目标平均 ADE / m','0.512590','0.851182']],[1.8,1.15,1.2])
r.callout('直接回答验证目标','旧探索中同架构的正向实际收益 U 与相对随机 E，在100新日志上未得到可靠复现。v3→v2 的弱排序关联仍可观察，但它没有转化为可靠的 Top-5% 实际净收益。跨架构的 U / E / ρ 均未确认。')
r.p('“未确认”不是“效应等于0”。E 的正均值也不能取代 U：direct 随机期望更负，所以源选择可以比随机更好，同时仍比保留原 Top-K 略差。','small')

# 27
r.page('13 · 独立新日志确认','相对误差与目标配对差异','分开均值之比、逐场景归一化及配对检验。',source='confirmation summary.json：directions 与 paired_target_contrast；相同 bootstrap 抽样计划。')
r.formula('Ū/ J̄<sub>0,B</sub>  ≠  mean<sub>s</sub>(U<sub>s</sub>/J<sub>0,B,s</sub>)',
          '前者按绝对误差规模影响总体结果；后者让小基线误差场景的相对变化也占同一场景权重。')
r.table(['逐场景归一化均值','v3→v2','v3→direct'],[
['U/J₀','−4.7710%','−3.7648%'],
['95%区间','[−8.7967%, −1.1533%]','[−8.0526%, −0.7531%]'],
['E/J₀','−0.1666%','+0.8779%'],
['95%区间','[−3.5025%, +3.0326%]','[−0.6276%, +2.6258%]'],
['米制均值之比 Ū/J̄₀','−0.5956%','−0.1634%']],[1.55,1.5,1.65],size=9)
r.table(['目标配对差：v2 − direct','均值','95%区间'],[
['完整动作 ρ','+0.062834','[−0.023900, +0.143366]'],
['逐场景 U/J₀，百分点','−1.0062','[−5.9325, +4.5277]'],
['逐场景 E/J₀，百分点','−1.0444','[−4.7306, +2.5032]']],[2.1,.85,1.7],size=9)
r.callout('联合解释','逐场景相对实际收益均值在两个目标上为负且区间不跨0；米制 U 区间跨0。它们并不矛盾，关注不同加权口径。两个目标的配对差均跨0，不能声称同架构迁移显著强于跨架构。')
r.p('所有区间是固定模型 / 固定面板结果的父日志描述性重采样；不自动控制所有多指标分析、训练来源或模型选择不确定性。','small')

# 28
r.page('14 · 探索与确认对照','同协议下实际迁移收益未复现','避免将 Top1 pilot 与 Top-5% 确认混作“协议升级”。',source='structure_summary_v1_1.json 与 confirmation summary.json；旧 / 新面板独立展示。')
r.forest([('v3→v2：旧50',.024174156,.005690003,.048104378),('v3→v2：新100',-.003034782,-.011791372,.005499720),('v3→direct：旧50',.001263089,-.034142919,.036993766),('v3→direct：新100',-.001388384,-.018561917,.017712952)],-.04,.055,title='Top-5% 实际收益 U / m；旧探索与新确认分开',height=189)
r.table(['指标','v3→v2：旧 → 新','v3→direct：旧 → 新'],[
['U / m','+0.024174 → −0.003035','+0.001263 → −0.001388'],
['E / m','+0.023101 → −0.001082','+0.004510 → +0.006289'],
['ρ','+0.122745 → +0.084616','+0.021028 → +0.021781']],[.75,2,2.1])
r.h('辅助 Top1 检查没有改变主结论')
r.p('新100场景 v3→v2 Top1 T=−0.006836 m，区间 [−0.019180, +0.004665]；v3→direct T=+0.008653 m，区间 [−0.015626, +0.040054]。两者均跨0；这是辅助指标，不替代 Top-5% 主终点。')
r.callout('最准确的叙述','同一 Top-5% 协议下，v3→v2 的米制正向迁移收益未在独立新日志上复现；其弱排序关联仍保留。当前没有足够证据把 oracle 空间称为可迁移的实际选择收益。')

# 29
r.page('15 · 综合结论','证据分别支撑到哪里','观察到、未确认、未检验三个层次不互相替代。',source='本文逐项原始结果核查；已完成范围见实验总览。')
r.table(['研究问题','证据支持','不能推出'],[
['固定预算空间','v3完整r1/r2的模型条件 oracle 空间较大；新面板三模型也观察到自身空间','真实 agent 价值；极值效应已被排除；部署前可选'],
['扩大替换范围','full r2比full r1仍有0.033199m额外均值收益；cutoff40有遗漏','非加性协同；模型已学到真实因果交互'],
['历史信息利用','两受限probe对Top-K稳定优势未确认；非线性对随机有探索性支持','所有selector失败；历史信息完全无信号'],
['同架构迁移','探索Top-5%米制收益未复现；弱ρ两轮保留','可靠部署净收益；模型无关的共同最优组成'],
['跨架构迁移','当前checkpoint、面板与协议下净收益未确认','效应为0；不同架构必然不能迁移'],
['机制与泛化','同一nuPlan中新日志确认；严格运行一致性核查','跨数据集泛化；skill-latent因果机制已证明']],[1.05,2.4,2.1],size=8.9)
r.h('下一步需要进一步讨论')
r.p('已有材料可以支持讨论这条证据链的科学价值、论文问题定位，以及是否继续算法改进。当前报告不将诊断论文作为已拍板方向，也不将有限方法的未确认结果当作改方向的必然依据。')
r.callout('一句话概括','本阶段把“存在 oracle 空间”“历史可预测”“跨模型可迁移”分开检验。前者被较完整描述，后两者尚未形成可靠、可部署的收益证据；仍应限定在现有数据和具体 checkpoint。')

# 30
r.page('附录 A · 原设计的其余层级','已有设计，尚无完整结果','保留设计全貌；不把设计或工程准备包装成实验发现。',source='selection-headroom-diagnostic 新版设计；各结果包的实际完成范围。')
r.table(['项目','目的与方法','截至本报告状态'],[
['r≥3 近似搜索','固定预算扩大替换次数，比较近似搜索与matched best-of-B随机','未完成；本报告没有G₃等结果'],
['结构列置换','以outside-agent整列置换保持K个换出关系，检验identity/特征配对关联','无完整主结果'],
['rank-controlled physical','控制场景、换出对象与rank；分析历史/未来物理特征解释','无完整主结果；future仅用于机制解释'],
['legacy convergence','旧heuristic作为描述变量，与新headroom、场景层级交叉分析','无独立最终主结果'],
['历史可用性（新增3E）','日志分组的受限历史预测与动作选择','线性、误选分析、固定非线性已完成']],[1.1,2.2,1.5],size=9)
r.formula('R<sub>B,s</sub><super>best</super> = max<sub>b=1,…,B</sub> D<sub>s</sub>(S<sub>b</sub>),<br/>B<sub>search</sub> = B<sub>random</sub>',
          '有限预算 best-of-B 随机与均匀随机一次的 Rₛ 是不同对象；完整 exact 覆盖全 shell 时，两种 best 必然相同。')
r.formula('D<sub>s</sub>(o,i) = α<sub>s</sub> + γ<sub>o</sub> + f(rank<sub>i</sub>) + β<super>⊤</super>X<sub>i</sub> + ε<sub>s,o,i</sub>',
          '这是原 rank-controlled 分析的目标形式，不是本报告已拟合得到的机制证据。')
r.p('结构列置换检验的原假设是场景内 Xᵢ 与 D(:,i) 的配对可交换；legacy 分析的目标是 Corr(G₁, legacy score)。未来特征不部署可得，旧heuristic不是新实验的真值。')

# 31
r.page('附录 B · 12 场景 sensitivity pilot','逐场景完整数据','pilot 用于检验截断遗漏；最终总体以106结果为准。',source='cutoff sensitivity 原12场景结果与用户回传完整校验输出。')
pilot=[['046061c6955f5d76__0','.265757941','.265757941','.000000000'],['10e80b2079e156a7__0','.042289156','.042289156','.000000000'],['13b93b0c326b5345__0','.256035939','.276886232','.020850293'],['1d9827fbfe4b5638__0','.071644425','.071644425','.000000000'],['2fec1febf5b3566f__0','.598250732','.598250732','.000000000'],['471c1f5d75cb5799__0','.194891974','.194891974','.000000000'],['4e835c779c645d4f__0','.122967508','.123100977','.000133470'],['7c69fc519e7a5c61__0','.264393300','.264393300','.000000000'],['9dd7827815cc5f7a__0','.006380877','.006380877','.000000000'],['addd5c39d8c7528f__0','.025088232','.025327805','.000239573'],['b76f669dbc6d562d__0','.161502436','.178159326','.016656891'],['c9d9ff1bd858575e__0','.009570120','.009570120','.000000000']]
r.table(['scene ID','G₂(60) / m','G₂(full) / m','full−60 / m'],pilot,[1.9,1.05,1.05,1.05],size=8.4)
r.p('12/12完成且通过校验。4个场景在60之后仍改善；它们属于8个N>60场景中的4个。另4个N≤60场景的60与full集合相同，不能把其零差当作饱和证据。')
r.p('本表 G₂ 是相对各自 baseline 的累计 oracle gain；主文 J₂ 是最终 ADE。二者不可混用。同场景 full−60 的 gain 差等于 J₂(60)−J₂(full)。')
r.callout('用途边界','这些数据说明继续扩大候选范围值得测量，不能单独概括106总体。最终的 full106与整合217数据已完整纳入主文。')

# 32
r.page('附录 C · Top1控制完整表','随机与单边固定对照的完整区间','共享50场景、40父日志；全部描述性95%区间。',source='p1_recovered_excerpt.json（历史输出恢复）；p2_summary.json（原始字节快照）。')
r.table(['方向','比较','均值 / m','95%区间 / m'],[
['v3→v2','T−全shell随机','+0.025064','[+0.009200,+0.046344]'],
['v3→v2','T−固定out随机in','+0.006881','[−0.000205,+0.013541]'],
['v3→v2','T−固定in随机out','+0.016555','[−0.001808,+0.044172]'],
['v2→v3','T−全shell随机','+0.038410','[+0.013060,+0.070579]'],
['v2→v3','T−固定out随机in','+0.021794','[−0.000301,+0.054053]'],
['v2→v3','T−固定in随机out','+0.014823','[+0.001497,+0.032097]'],
['v3→direct','T−全shell随机','+0.002758','[−0.030966,+0.034644]'],
['v3→direct','T−固定out随机in','+0.019387','[−0.001105,+0.042740]'],
['v3→direct','T−固定in随机out','−0.017916','[−0.042498,−0.000705]'],
['direct→v3','T−全shell随机','+0.001353','[−0.011884,+0.015095]'],
['direct→v3','T−固定out随机in','+0.000221','[−0.007762,+0.007785]'],
['direct→v3','T−固定in随机out','+0.001468','[−0.011998,+0.016177]']],[1,1.6,1,1.9],size=8.8)
r.p('P1两方向相对均匀随机的额外收益有探索性支持，但固定out随机in差异两区间跨0。v2→v3的固定in随机out差异为正；v3→direct对应差异为负。完整保留不同对照，不能挑一项解释为已证明的incoming价值。')
r.callout('解释范围','条件随机只是在目标响应矩阵中固定动作一侧；它不随机化现实agent存在与因果关系，不能当作真实agent归因。')

r.page('附录 D · Top1尺度与保留率','共享 pilot 的完整辅助口径','精确动作一致不等于收益迁移；平均比例与两均值之比分开。',source='P1恢复片段、P2 summary：aggregate_retention、relative reduction、action agreement。')
r.formula('Q<sub>A→B</sub> = (∑<sub>s</sub>T<sub>A→B,s</sub>)/(∑<sub>s</sub>G<sub>1,B,s</sub>)',
          'Q是整体目标oracle空间保留率，不裁到[0,1]；不是平均逐场景 T/G₁。')
r.table(['方向','T / m<br/>目标baseline→迁移后ADE','改善 / 恶化<br/>精确动作一致'],[
['v3→v2','+0.026138<br/>0.396858 → 0.370720','30/20；3/50'],
['v2→v3','+0.035613<br/>0.357680 → 0.322067','33/17；3/50'],
['v3→direct','−0.000489<br/>1.041871 → 1.042360','22/27/1近零；0/50'],
['direct→v3','−0.001445<br/>0.357680 → 0.359125','22/27/1近零；0/50']],[1.1,2.2,1.5],size=9.1)
r.table(['方向','均值ADE降幅<br/>[95%区间]','Q保留率<br/>[95%区间]','mean(T/J₀)'],[
['v3→v2','6.586%<br/>[2.508,12.517]%','29.240%<br/>[12.731,44.776]%','1.937%'],
['v2→v3','9.957%<br/>[2.679,20.067]%','33.919%<br/>[9.991,55.224]%','7.449%'],
['v3→direct','−0.047%<br/>[−3.584,3.797]%','−0.279%<br/>[−23.211,21.444]%','−10.168%'],
['direct→v3','−0.404%<br/>[−2.842,2.379]%','−1.376%<br/>[−9.940,8.584]%','0.310%']],[1.1,1.6,1.65,1.15],size=8.9)
r.p('同架构精确最优动作仅3/50一致，米制收益仍可为正。跨架构逐场景比例与米制均值之比也可方向不同；这些是不同加权对象，不表示数据不一致。','small')

r.page('附录 E · Top-5%探索完整表','旧面板相对收益与配对差','补充主文米制结果；不选择性省略负向或跨零口径。',source='structure_summary_v1_1.json：逐场景归一化与paired_target_contrast。')
r.table(['旧50场景指标','v3→v2','v3→direct'],[
['mean(U/J₀)','−0.069%<br/>[−5.834,+5.662]%','−11.945%<br/>[−36.371,+3.567]%'],
['mean(E/J₀)','+3.504%<br/>[−1.116,+8.932]%','−9.696%<br/>[−31.993,+3.264]%'],
['U 改善 / 恶化 / 近零','28 / 22 / 0','21 / 28 / 1']],[1.4,1.6,1.65],size=9.3)
r.table(['旧目标配对差 v2−direct','均值','95%区间'],[
['ρ差','+0.101716','[−0.031591,+0.250067]'],
['U/J₀差，百分点','+11.875231','[−5.651319,+37.910350]'],
['E/J₀差，百分点','+13.200243','[−1.947070,+36.575519]']],[2.05,1,1.9])
r.p('源Top-5%共有1177动作。无缺失、常量gain向量、近零归一化分母或边界tie分割；不是通过删样本得到上述区间。')
r.callout('分析','旧v3→v2米制 U/E 的正结果与逐场景归一化区间跨0同时成立。两个目标配对差也未确认，不能凭单独区间不同判断迁移能力有显著差异。')

r.page('附录 F · 新确认辅助终点','Top1 与自身分布补充','主确认仍为 Top-5%；不改主终点、不新增前向。',source='confirmation summary.json 中辅助Top1、自身oracle和baseline分布。')
r.table(['新100场景 Top1','v3→v2','v3→direct'],[
['T / m [95%区间]','−0.006836<br/>[−0.019180,+0.004665]','+0.008653<br/>[−0.015626,+0.040054]'],
['T−随机 / m [95%区间]','−0.004883<br/>[−0.017209,+0.006740]','+0.016331<br/>[−0.005470,+0.043061]'],
['mean(T/J₀) [95%区间]','−4.170%<br/>[−8.414,−0.420]%','−1.490%<br/>[−4.500,+1.375]%']],[1.5,1.65,1.7],size=9.2)
r.p('direct的辅助Top1米制点估计为正而区间跨0；不能把所有跨架构点估计都称为负，也不能据此宣布确认成功。v2的逐场景归一化Top1为负，仍须与米制口径分开。')
r.table(['新100场景模型','baseline中位 / m','自身 mean G₁ / m'],[
['v3','0.391079','0.127058'],
['v2','0.416588','0.087414'],
['direct','0.654182','0.128758']],[1.35,1.5,1.5])
r.p('Top-5% U中位：v2=−0.000432 m，direct=−0.000043 m。E>10⁻⁵ m的场景分别57/100、62/100，不能取代对基线净收益U的主检验。')
r.callout('边界','不同辅助端点可能方向不同，完整报告比统一写“迁移为零”更准确。所有自身最优与源选择仍依赖未来真值，是诊断对象而非部署算法。')

r.page('附录 G · 来源与核验','结果可追溯性与报告口径','本报告不改写原始结果；只重组、补齐与纠正分析。',source='各分析目录、原始 JSON / CSV、备份 SHA256 与 confirmation verification.json。')
r.table(['来源索引','主要数据与核验'],[
['原 r1 / ordering','SkillFormer_R1_results/scenes.csv、selected_trajectory_metrics.csv；ordering_overview.json'],
['r2 cutoff40','r2_analysis/r2_summary.json；原217场景备份 SHA 前缀 8d10d97b7bf3'],
['cutoff full106','cutoff_full106_analysis/summary.json；备份 SHA 前缀 ab6ac333495f'],
['历史线性 / 误选','level3e_summary.json、selected_actions；level3e_error_analysis'],
['固定非线性','level3e_nonlinear_summary.json、selected_actions'],
['P1 / P2 与结构','route1_pilot_record_v1/data；P1恢复片段来源明确披露'],
['独立确认','confirmation_received_v1/tables；300逐场景结果、动作轴、池哈希与bootstrap重算一致']],[1.35,3.2],size=9)
r.h('独立确认备份指纹')
r.p('confirmation_results_backup_v1.tar.gz<br/>SHA256: <font size="8">17e82b8d2e8167467eb41c7f8c309c9192c6cc267100c17293956e2a989e1046</font>','small')
r.p('确认结果包包含记录的资产指纹和重放证据，没有原权重字节。本地核验了记录、矩阵、动作、指标和抽样一致性，不声称在本地重新加载全部权重。')
r.h('全报告的口径保护')
r.p('分别标注221 / 217 / 106 / 47 / 50 / 100；分别标注米制均值、均值ADE之比与逐场景比例均值；Top1与Top-5%不混用；已完成、探索、独立确认及尚未完成不混用。')
r.callout('解释精度','区间跨0表示当前结果未确认可靠非零效应，不表示效应不存在。重复观察 oracle 覆盖不表示其实际价值已被验证。关于训练范围的用户确认不等于逐样本来源证明。')

r.finish()
