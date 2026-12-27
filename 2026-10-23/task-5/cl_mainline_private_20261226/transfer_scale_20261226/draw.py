from pathlib import Path
from hashlib import sha256
from html import escape
import xml.etree.ElementTree as ET
import re
work=Path(__file__).resolve().parent
data=(work/'records'/'values.txt').read_bytes()
expect='dfbec399805d364a19ce3ef384813520efa64b2d0eb9a2a68d053c1a6552c12c'
print('input observed',sha256(data).hexdigest(),'expected',expect)
assert sha256(data).hexdigest()==expect
from decimal import Decimal as D, ROUND_HALF_UP
s=data.decode('utf-8').splitlines()
groups={}
for t in s:
    if t.startswith('MODEL '):m=t[6:];groups[m]=[]
    if t.startswith('H from M |'):f=D(t.split()[-8])
    if t.startswith('U | V |'):v=D(t.split()[-6]);groups[m].append((v,f))
    if t.startswith('S minus donor all'):groups[m].append(tuple(map(D,t.split()[-6:-3])))
    if t.startswith(('S minus CG,','S minus N6,')):groups[m].append(tuple(map(D,t.split()[-5:-2])))
order=['AutoBot','Wayformer','NDPNet']
print('row count observed',list(groups),[len(g) for g in groups.values()],'expected',order,[4]*3)
assert list(groups)==order and all(len(g)==4 for g in groups.values())
els=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1520 844" width="1520" height="844" role="img" aria-labelledby="ttl desc"><title id="ttl">同一组模型的两项比较</title><desc id="desc">左侧是看见未来的两种原生评分，右侧是从校准出发的三种策略配对差。每个面板内同一刻度。</desc><rect width="1520" height="844" fill="#fcfcf8"/><g font-family="Microsoft YaHei UI, Microsoft YaHei, Noto Sans CJK SC, Arial, sans-serif">']
def text(x,y,t,color='#16364a',size=19,bold=400,a='start'):
    els.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{bold}" fill="{color}" text-anchor="{a}">{escape(str(t))}</text>')
def line(x,y,u,v,c='#d2dce1',w=1):
    els.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{c}" stroke-width="{w}"/>')
def circle(x,y,r,c):
    els.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
ink='#16364a'; grey='#516879';green='#006952';orange='#a04a21';blue='#225bad'
def fmt(x):return str(x.quantize(D('.001'),rounding=ROUND_HALF_UP)).replace('-','−')
text(42,51,'换对象的价值，取决于拿什么作比较',ink,33,700)
text(44,89,'WOMD   /   5,858 个场景等权   /   每个模型三次拟合   /   3 秒 Top-1 ADE 改善，单位 mm',grey,20)
line(42,110,1482,110,ink,1.7)
text(42,155,'①   看过未来后，赢家换一次训练还能用吗？',ink,25,700)
text(42,190,'原生起点。均匀抽一次后可撤销，照搬则按原键执行。',grey,18)
text(738,155,'②   在作决定时，本窗菜单比哪些对照好？',ink,25,700)
text(738,190,'校准起点。点为 S 减对照，横线为各自的 95% 配对带。',grey,18)
line(704,130,704,720)
x1=lambda x:174+float(x)*10.3
x2=lambda x:914+float(x)*33
for t in (0,10,20,30,40):
    line(x1(t),245,x1(t),699);text(x1(t),232,t,grey,16,400,'middle')
for t in (-1,0,2,4,6,8,9):
    line(x2(t),245,x2(t),699,ink if t==0 else '#dae2e4',1.6 if t==0 else 1)
    text(x2(t),232,str(t).replace('-','−'),grey,16,400,'middle')
text(1480,232,'点差  [下端, 上端]',grey,16,400,'end')
for no,m in enumerate(order):
    cy=316+no*151
    q=groups[m]
    text(43,cy-38,m,ink,21,700)
    for j,(label,col,v) in enumerate(zip(('单抽可撤销','异颗照搬'),(orange,green),q[0])):
        y=cy+j*39
        text(43,y+6,label,grey,18)
        line(x1(0),y,x1(v),y,col,9)
        text(x1(v)+12,y+7,fmt(v),col,19,700)
    for j,(label,col,(mid,low,high)) in enumerate(zip(('借菜单','整段 CG','主轴 N6'),(green,blue,orange),q[1:])):
        y=cy-36+39*j
        assert low<=mid<=high and -1<=low and high<=9
        text(738,y+6,label,grey,18)
        line(x2(low),y,x2(high),y,col,3.6)
        for e in [low,high]:line(x2(e),y-6,x2(e),y+6,col,2)
        circle(x2(mid),y,6,col)
        text(1480,y+6,fmt(mid)+'  ['+fmt(low)+', '+fmt(high)+']',col,18,600,'end')
    print('plot direct read',m,q)
    if no<2:line(42,cy+78,1482,cy+78)
line(42,721,1482,721,ink,1.7)
text(43,762,'左图只报点值，照搬为六个异颗方向的平均。右图正值有利于 S，三组成对比较没有合成一条同时带。',ink,20,600)
text(43,801,'两图的起点、可用信息与横轴不同。数据来自科研（11）加深第一批表丙、第二批表 A 和表 E。仅供本机内部讨论。',grey,18)
els.append('</g></svg>')
b=('\n'.join(els)+'\n').encode('utf-8')
ET.fromstring(b)
with (work/'two_questions.svg').open('xb') as out:out.write(b)
print('XML parsed, output sha256',sha256(b).hexdigest())
print('RESULT: PASS')