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
p=root/'SUPPLEMENT_CL1214_CL1210_EVIDENCE_AND_1220.md'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='948f7f9b3dac836207f36278490bc4830da72fe8cf8596382f4e33aae6b4bb69'
s=p.read_text(encoding='utf-8').split('条款定位')[0]
sec=[[re.sub(r'\[[CN]\d+\]','',v).strip() for v in t.strip().split('\n\n')] for t in s.split('## ')[1:]]
for f,g in [('r','msyh'),('b','msyhbd')]:fm.registerFont(TTFont(f,'C:/Windows/Fonts/'+g+'.ttc',subfontIndex=0))
w,h=A4
cn=canvas.Canvas(str(out/'CL1214.pdf'),pagesize=A4,invariant=True)
cn.setTitle('CL1214 | Wayformer 未决访问　证据、权限与工期')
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
for sz in [11.3,11.1,10.9,10.7,10.5,10.4,10.25,10.1,10,9.9,9.8,9.7,9.6,9.5]:
 n=sum(len(list(lines(v,sz))) for t,*b in sec for v in b)
 lead=min(18.3,(779-98-4*34-9*5)/n)
 if lead>=sz*1.38:break
print(n,sz,lead)
cn.setFillColor(C('#103A45'));cn.rect(0,h-90,w,90,stroke=0,fill=1)
label(34,23,'科研（9）    /    CL1214      •      2026.12.14    台北',9,'b','#9DDED5')
label(400,23,'CL1210 补页    /    仅拟方案',9,'b','#FFE3AC')
label(34,53,'Wayformer 未决访问　证据、权限与工期',20,'b','#FFFFFF')
label(34,76,'先分清 H5 字节、读者和实际取窗。没有完整证据，维持待核和停线。',11,'b','#F2F7FA')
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
label(34,805,'依据    CL1206 r4 A 项   /   冻结方案第 330–349、355–371 行   /   CL704 第 27–32 行   /   CL1206C',8.4,'b','#426570')
label(34,822,'按台北时间 12 月 21 日 00:00 倒排。未查任何真实访问记录，未试读或预约。',8.4,'r','#426570')
label(536,822,'1 / 1',8.4,'b','#426570')
cn.showPage();cn.save()
