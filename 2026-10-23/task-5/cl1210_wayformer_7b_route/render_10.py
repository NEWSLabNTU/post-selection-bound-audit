from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor as C
from pathlib import Path
import re,hashlib
root=Path(__file__).resolve().parent
out=root/'output/pdf';out.mkdir(parents=True,exist_ok=True)
(root/'tmp/pdfs').mkdir(parents=True,exist_ok=True)
p=root/'NOTE_CL1210_WAYFORMER_7B_ROUTE.md'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='29d59e149fa95bce0d66bc82a8a762852e279654b3923279d775f80f3aa9acf8'
s=p.read_text(encoding='utf-8').split('条款定位')[0]
sec=[[re.sub(r'\[[CN]\d+\]','',v).strip() for v in t.strip().split('\n\n')] for t in s.split('## ')[1:]]
for f,g in [('r','msyh'),('b','msyhbd')]:fm.registerFont(TTFont(f,'C:/Windows/Fonts/'+g+'.ttc',subfontIndex=0))
w,h=A4
cn=canvas.Canvas(str(out/'CL1210.pdf'),pagesize=A4,invariant=True)
cn.setTitle('CL1210 | Wayformer nuPlan 留出集 7b 如何通过')
def label(x,y,v,a=10,b='r',c='#1B3543'):
 cn.setFont(b,a);cn.setFillColor(C(c));cn.drawString(x,h-y,v)
def rule(y,c='#cee0df'):
 cn.setStrokeColor(C(c));cn.setLineWidth(0.6);cn.line(34,h-y,w-34,h-y)
def lines(s,size):
 a=''
 for g in re.findall(r'[a-zA-Z0-9_:/\.]+|.',s):
  if fm.stringWidth(a+g,'r',size)>w-80 and g not in '。，、）！？；”》」' and not a.endswith(('「','（','《')):
   yield a.rstrip()
   a=''
  a+=g
 if a.strip():yield a
for sz in [11.5,11.35,11.25,11.1,11,10.9,10.8,10.6,10.4]:
 n=sum(len(list(lines(v,sz))) for t,*b in sec for v in b)
 lead=min(18.5,(779-98-4*34-9*5)/n)
 if lead>=sz*1.38:break
print(n,sz,lead)
cn.setFillColor(C('#103A45'));cn.rect(0,h-90,w,90,stroke=0,fill=1)
label(34,23,'科研（9）    /    CL1210      •      2026.12.14    台北',9,'b','#9DDED5')
label(400,23,'仅签 A 项    /    B、C 未获授权',9,'b','#FFE3AC')
label(34,53,'Wayformer nuPlan 留出集 7b 如何通过',20,'b','#FFFFFF')
label(34,76,'未决访问若无法核清，第 13 项不能签。GPU1 空闲也不能启动留出前向。',11,'b','#F2F7FA')
y=98
for j,(t,*b) in enumerate(sec):
 if j:rule(y)
 label(34,y+18,t,12.2,'b','#086A68')
 y+=34
 for v in b:
  for l in lines(v,sz):
   label(38,y,l,sz);y+=lead
  y+=5
print(y)
rule(788)
label(34,805,'依据    CL1206 r4 A 项   /   冻结方案第 330–349、355–371 行   /   CL704 第 27–30 行   /   CL1207B',8.4,'b','#426570')
label(34,822,'资料截至 12 月 14 日 21:16 的卡况快照。完整证据索引与文档检查回执见 CL1210 同名说明。',8.4,'r','#426570')
label(536,822,'1 / 1',8.4,'b','#426570')
cn.showPage();cn.save()
