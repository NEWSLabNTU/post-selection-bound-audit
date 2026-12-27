"""Internal only. Regenerate from the audited local summaries, no additional data."""
from pathlib import Path
from hashlib import sha256
from PIL import Image,ImageDraw,ImageFont
import re,sys
here=Path(__file__).resolve().parent
def get(p,h):
    b=p.read_bytes()
    assert sha256(b).hexdigest()==h
    return b.decode('utf-8-sig').splitlines()
old=get(here.parent/'cl_mainline_five_models_20261222\\COMPARE.txt','53cfaa19494edb67897d4a04b54845b6a3676dbe24a718d750f6ae66ec6d61fc')
dt=get(here/'REVIEW.txt','dfc373ea50c0421697143503dce0f3c30aeee4fa0d0672d3f414fa4917dc8038')
def interval(s,k):
    l,h=re.findall(r'\[([-.\d]+), *([-.\d]+)\]',s)[k]
    return float(l),float(h)
def other(label,i,n):
    q=old[i-1].split()
    return (label,float(q[4]),float(q[6]),*[interval(old[i-1+idx],1) for idx in n])
rows=[other('AutoBot',28,[1]),other('Wayformer',31,[1]),('DenseTNT  *',float(dt[9].split()[-2].split('[')[0]),float(dt[2].split()[-2]),interval(dt[9],3)),other('AutoBot  ·  日',34,[1]),other('AutoBot  ·  聚类',34,[3])]
v=dt[107].split()[-7:]
vals=[float(dt[i-1].split()[-2].split('[')[0]) if i<40 else float(dt[i-1].split()[-1].split('[')[0]) for i in [11,8,43,44]]
vals.insert(2,float(v[2]))
ink='#162d42';dim='#456076';blue='#116677';orange='#ae441c';plum='#675598';line='#ccd8df';pale='#f2f6f8'
s=2;W,H=1570,740
im=Image.new('RGB',(s*W,s*H),'white');d=ImageDraw.Draw(im)
def px(*a):return tuple(round(x*s) for x in a)
def txt(x,y,text,size=19,col=ink,strong=False,anchor='lm'):
    f=ImageFont.truetype('C:/Windows/Fonts/msyh'+('bd' if strong else '')+'.ttc',size*s)
    d.text(px(x,y),text,font=f,fill=col,anchor=anchor)
def rule(x1,y1,x2,y2,c=line,l=1):d.line(px(x1,y1,x2,y2),c,round(s*l))
def rect(x,y,r,b,c):d.rectangle(px(x,y,r,b),c)
txt(38,42,'三种 WOMD 结果，三种方向判断',32,ink,True)
txt(1530,44,'五模型审计    /    12.22    /    仅限内部',18,dim,False,'rm')
rule(38,81,1530,81,ink,2)
txt(38,124,'A    换对象相对直接修正的改善  W2',24,ink,True)
txt(38,162,'正值支持 S，负值支持 N6。短竖线标出本格的正向参照 Δ。',18,dim)
txt(916,124,'B    DenseTNT 相对折外校准的改善',24,ink,True)
txt(916,162,'相同场景与起点，三颗平均。条形只表示点值。',18,dim)
rule(884,105,884,627,line,1)
X=lambda x:230+(x+6.4)*39.4
Y=[253,323,393,495,565]
for tick in range(-6,7,2):
    x=X(tick);rule(x,217,x,594,dim if tick==0 else pale,1.5 if tick==0 else 1)
    txt(x,617,str(tick).replace('-','−'),17,dim,False,'mm')
txt(834,617,'mm',17,dim,False,'rm')
txt(38,205,'WOMD   /   95%',16,dim,True);txt(38,449,'nuPlan 留出   /   98.75%',16,dim,True)
for yy,rr in zip(Y,rows):
    name,p,delta,(a,b)=rr;c=orange if b<0 else (blue if a>0 else dim)
    txt(38,yy,name,19,ink,True)
    rule(X(delta),yy-17,X(delta),yy+17,plum,4)
    rule(X(a),yy,X(b),yy,c,4)
    for x in (X(a),X(b)):rule(x,yy-8,x,yy+8,c,3)
    d.ellipse(px(X(p)-8,yy-8,X(p)+8,yy+8),fill=c,outline='white',width=2*s)
    txt(837,yy,(f'{p:+.3f}').replace('-','−'),22,c,True,'rm')
rule(230,446,837,446,line)
txt(916,205,'WOMD   /   DenseTNT  *',16,dim,True)
for j,(name,val) in enumerate(zip(('S','N6','三输出事后择优','C(F0)','CG(F0)'),vals)):
    yy=253+78*j;c=[orange,blue,plum,ink,ink][j]
    txt(916,yy,name,19,ink,True);rect(1077,yy-13,1077+6.6*val,yy+13,c)
    txt(1527,yy,f'{val:.3f}',21,c,True,'rm')
for tick in range(0,51,10):
    txt(1077+6.6*tick,617,str(tick),17,dim,False,'mm')
txt(1527,617,'mm',17,dim,False,'rm')
rule(38,647,1530,647)
txt(38,676,'*  DenseTNT 采用 K6 限定例外。A 为各自原区间，nuPlan 两行对应同一个点。没有跨格合并。',18,dim)
txt(38,711,'B 的事后择优只准在校准、已定 N6 和已定 S 三个输出间选。该值没有配对带，也不限制完整菜单。',18,dim)
with (here/'evidence.png').open('xb') as f:im.resize((W,H),Image.Resampling.LANCZOS).save(f,format='PNG')
