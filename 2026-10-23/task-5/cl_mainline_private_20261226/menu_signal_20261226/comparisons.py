from pathlib import Path
import hashlib,xml.etree.ElementTree as ET
from html import escape
here=Path(__file__).resolve().parent
src=(here/'records'/'matching.txt').read_bytes()
observed=hashlib.sha256(src).hexdigest()
expect='440c832837cd540cb360d07b22b6bed46120c35d7081f33c4375ea5fc1fd4aa2'
print('matching SHA observed',observed,'expected',expect)
if observed!=expect: raise ValueError('source')
rows=src.decode('utf-8').splitlines()
order=('AutoBot','Wayformer','NDPNet')
vals={};pair={}
for ix,s in enumerate(rows):
    if s.startswith('BEST SOURCE'):
        k=s.split()[2]
        q,c,f=map(float,rows[ix+1].split()[-3:])
        vals[k]=(f,q,c)
    if s.startswith('ORDER ') and '5,858' in s:
        k=s.split()[1]
        pair[k]=(float(rows[ix-3].split()[-2]), float(s.split('uniformAll ')[1].split()[0]))
print('models observed',sorted(vals),sorted(pair),'expected',sorted(order),['AutoBot','NDPNet'])
assert set(vals)==set(order) and set(pair)=={'AutoBot','NDPNet'}
# First panel percentages are ratios of equally averaged amounts, all same 5858 cases. Second uses mm.
g=['<svg xmlns="http://www.w3.org/2000/svg" width="1176" height="824" viewBox="0 0 1176 824" role="img" aria-labelledby="t d">','<title id="t">照搬赢家、共用动作和事前选择</title>','<desc id="d">上半部用金额之比比较三种看过未来的规则，下半部比较 S 所选动作在原生菜单上的价值和随机一抽允许撤销的价值。</desc>',"""<style>text{font-family:'Segoe UI','Microsoft YaHei UI','Noto Sans CJK SC',sans-serif;font-variant-numeric:tabular-nums}</style>""",'<rect width="1176" height="824" fill="#faf9f5"/>']
ink='#142d3b';tone='#425868';teal='#00695c';rose='#ae4429';blue='#315b94';rule='#c9d4d4'
def txt(x,y,s,sz=18,c=ink,w=400,a='start'):
    g.append(f'<text x="{x}" y="{y}" font-size="{sz}" fill="{c}" font-weight="{w}" text-anchor="{a}">{escape(str(s))}</text>')
def ln(x,y,z,v,col=rule,width=1):
    g.append(f'<line x1="{x}" y1="{y}" x2="{z}" y2="{v}" stroke="{col}" stroke-width="{width}"/>')
def mark(i,x,y):
    col=(rose,blue,teal)[i]
    if i==0:g.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{col}"/>')
    elif i==1:g.append(f'<path d="M{x},{y-9} l9,9 -9,9 -9,-9Z" fill="{col}"/>')
    else:g.append(f'<rect x="{x-7}" y="{y-7}" width="14" height="14" rx="1" fill="{col}"/>')
def axis(maxv,top,bottom,suf):
    for i in range(6):
        x=204+177*i;ln(x,top,x,bottom)
        txt(x,top-11,str(i*maxv//5)+suf,16,tone,400,'middle')
def band(k,vs,y,scale,ids,fmt):
    txt(48,y+6,k,21,ink,600)
    xx=[204+885*v/scale for v in vs]
    ln(min(xx),y,max(xx),y,'#9eafb6',3)
    for i,x,v in zip(ids,xx,vs):
        mark(i,x,y)
        txt(x,y-16,fmt(v),18,(rose,blue,teal)[i],650,'middle')
    print(k,'values',vs,'marker x',xx,'expected in [204,1089]')
    assert min(xx)>=204 and max(xx)<=1089
txt(48,43,'WOMD   /   五模型审计中的可比子集     •     5,858 窗等权     •     三次拟合等权',17,tone,600)
txt(48,89,'同一动作能保留多少事后改善？',32,ink,700)
txt(48,122,'三种规则都已看到未来。分母是各颗分别择优的平均金额。',19,tone)
for i,(x,s) in enumerate(((57,'照搬另一颗的赢家  F / H'),(394,'固定最佳来源，含自用  Q / H'),(793,'逐窗共同择优  C* / H'))):
    mark(i,x,162);txt(x+19,168,s,18,ink,550)
axis(100,219,400,'%')
for a,k in enumerate(order):
    band(k,vals[k],259+64*a,100,(0,1,2),lambda v:f'{v:.1f}%')
txt(48,435,'上图先平均金额再相除。逐方向计算保留率再平均的 T 另见正文。',17,tone)
ln(48,459,1128,459)
txt(48,506,'原生菜单上，实际选择能超过一次随机提案加完美撤销吗？',27,ink,700)
for i,x,s in ((0,57,'全体窗随机抽一项，事后允许撤销'),(2,556,'S 的实选动作，关门窗记零')):
    mark(i,x,548);txt(x+19,554,s,18,ink,550)
axis(20,608,737,'')
txt(1127,597,'mm',16,tone)
for a,k in enumerate(('AutoBot','NDPNet')):
    band(k,pair[k],649+72*a,20,(0,2),lambda v:f'{v:.3f}')
txt(48,774,'下图将所选动作放回原生菜单计分。没有校准平移。Wayformer 缺实选动作键。',17,tone)
txt(48,802,'均为已收表的描述点值，两图的对照与单位不同。没有据此估计可学习比例。',17,tone)
out=('\n'.join(g+['</svg>',''])).encode('utf-8')
root=ET.fromstring(out)
print('root observed',root.tag,'expected SVG')
assert root.tag.endswith('}svg')
f=here/'comparisons.svg'
with f.open('xb') as st:st.write(out)
print('svg SHA',hashlib.sha256(out).hexdigest(),'bytes',len(out))
print('RESULT: PASS')