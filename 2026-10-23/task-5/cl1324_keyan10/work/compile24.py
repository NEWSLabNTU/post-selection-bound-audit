from c24 import *
import csv,io
from math import fsum
fullcheck(F)
sys.path[:0]=[str(P),str(p23)]
import paper24
def save(name,body):
 with (P/name).open('x',encoding='utf8',newline='') as f:f.write(body)
 print(name,h(P/name))
def lines(f):return list(csv.reader(io.StringIO(t(f)),delimiter='\t'))[1:]
auto=paper24.tabulate(t(q(29)))
r=list(csv.reader(io.StringIO(auto),delimiter='\t'))[1:]
assert [i[2] for i in r]==['20261006','20261007','20261008','mean']
for j in range(3,len(r[0])):
 assert abs(fsum(float(x[j]) for x in r[:-1])/3-float(r[-1][j]))<1e-9
for a,b in zip(r,t(q(35)).splitlines()[2:6]):
 assert [a[2]]+['%.9f'%float(v) for v in a[3:6]+a[13:]+[a[12]]]==b.split()
ref=q(30).with_name('REPORT_TABLE_r2.md')
f,u=claims(ref)['C012']
assert h(f)==u
history=json.loads(t(f))
idx=q(30).with_name('INDEX_TABLE.tsv')
for _,path,_,dig in lines(idx):
 if Path(path).name in ['DETAIL.tsv','BOTH.tsv','BANDS.tsv']:assert h(Path(path))==dig
bands={(v[0],v[1],v[2]):v for v in lines(q(30))}
main=[['域','种子','对照','点值_mm','带1','下1','上1','带2','下2','上2','判读或限制','原件']]
def row(site,member,k,point,band=None,note='',source=''):
 main.append([site,member,k,point,*(['']*6 if band is None else band),note,source])
for a in r:
 key='pool' if a[2]=='mean' else a[2]
 if key=='pool':
  for k,v in [('B',history['arms_pooled']['C-eval-S0']),('W3',history['endpoints']['W3']),('B-W3',history['descriptive']['C-eval-C-train']),('W4',history['endpoints']['W4']),('B+W4',None),('W2',history['endpoints']['W2']),('W1',history['endpoints']['W1']),('B+W1',None)]:
   if v is None:
    s=history['arms_pooled']['C-eval-S0']['point']+history['endpoints'][k[2:]]['point']
    row('WOMD',key,k,s,note='同支持算术点，未见原配对带',source='CL1303 BOTH')
   else:
    band=['95%',*v['A95']]+(['AF',*v['AF']] if 'AF' in v else ['']*3)
    row('WOMD',key,k,v['point'],band,v.get('state','描述'),'CL989 READINGS')
  continue
 # Full-denominator S-C from the prior contribution identity, not an S-vs-N6 subset.
 w1=float(bands['WOMD',key,'C_A S-C'][3]); w2=float(a[3])
 for k in ('B','W3','B-W3','W4','B+W4','W2','W1','B+W1'):
  pts={'W1':w1,'W2':a[3],'W4':w1-w2}
  row('WOMD',key,k,pts.get(k,''),note={'W1':'沿 S-C 全分母贡献恒等式，未借用贡献带','W2':'未舍入原点','W4':'W1 减 W2，同支持派生点'}.get(k,'既有主表未列，留缺'),source='CL1303 BANDS + CL1323 WOMD')
for k in ('W1','W2','W4'):
 cells=[float(a[3]) for a in main if a[2]==k]
 assert abs(fsum(cells[:-1])/3-cells[-1])<1e-9
for key,data in [(a[0],a) for a in lines(idx.with_name('DETAIL.tsv'))]+[('average',lines(idx.with_name('BOTH.tsv'))[1])]:
 for k,i,b in [('B',5,None),('W3',None,None),('B-W3',None,None),('W4',6,'N6-C-med'),('B+W4',8,None),('W2',7,'S-N6'),('W1',10,'S-C-med'),('B+W1',9,None)]:
  v=bands['nuPlan held-out',key,b] if b else None
  if v:assert v[3]==data[i]
  row('nuPlan held-out',key,k,data[i] if i else '',v[4:10] if v else None,v[10] if v else ('原生点，无原带' if i else '该域未设此项'),'CL1303 DETAIL, BOTH, BANDS')
dst=io.StringIO();csv.writer(dst,delimiter='\t',lineterminator='\n').writerows(main)
save('AUTOBOT_MAIN.tsv',dst.getvalue())
save('AUTOBOT_SWINGS.tsv',auto)
