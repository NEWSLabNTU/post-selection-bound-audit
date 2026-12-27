from context5 import *
import ast
n=3299254;f=[int(row('YS21',i).split()[3]) for i in (15,16)]
z=[('reserve_per_disk','disk0_min','disk0_max','feasible_continuous_only','target0','target1','margin0','margin1','combined_margin_before_window_fit')]
for reserve in [30000000000,24000000000]:
 b=[x-reserve-400000000-3*5858*4095 for x in f]
 b[0]-=1050000000
 c0,c1=[x//17535 for x in b]
 a=(n+c0-c1)//2
 feasible=c0>=n-c1
 z.append((reserve,n-c1,c0,feasible,*((a,n-a,b[0]-a*17535,b[1]-(n-a)*17535) if feasible else ('NA',)*4),sum(b)-17535*n))
tab('dense/DISK_0236.tsv',z)
t=[('site','timestamp_local_evidence','command','observation','note')]
for h,a,b,m in [(241,'YS16','YS15','YS17'),(241,'YS34','YS33','YS35'),(243,'YS19','YS18','YS20'),(118,'YS25','YS21','YS21'),(142,'YS26','YS22','YS22'),(133,'YS27','YS23','YS23'),(139,'YS28','YS24','YS24')]:
 clock=json.loads(identify(m).read_text())['start'] if m!=b else row(m,1).split()[0]
 t.append((h,clock,a+' 1-'+str(len(doc(a)))+' '+sha(identify(a)),b+' 1-'+str(len(doc(b)))+' '+sha(identify(b)),'same original read-only scope; raw logs retained at T5 only'))
tab('site/OBS.tsv',t)
t=[('file','sha256','lines','scope')]
for d in ('dense','auto','wayformer','wf142','readers'):
 for p in sorted((R/d).rglob('*.py')):
    ast.parse(p.read_text('utf8'))
    t.append((p.relative_to(R).as_posix(),sha(p),len(lines(p)),'AST parsed only; no import, data access, run or release'))
tab('STATIC.tsv',t)
print(len(t)-1)
print('Cl1304 indices',len(readtsv(identify('ZA03'))))
