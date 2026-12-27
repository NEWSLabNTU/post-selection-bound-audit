"""Metadata-only resource arithmetic. No application imports."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'work'))
from base import *
r=list(csv.DictReader(doc('G04'),delimiter='\t'))[-1]
s,w,e,c,b,t=map(lambda k:int(r[k]),'full_single_rows windows replaceable unique_multi combo_batches single_wall_s'.split())
u=s+c
extra=3*e
a=[('quantity','units','formula','value','qualification')]
def add(key,unit,f,v,q):a.append((key,unit,f,v,q))
for k,lines_ in [('single ledger',(13,17,21)),('history cache',(25,)),('old action outputs',(34,35,36))]:
    add(k,'B','A21 '+str(lines_),sum(int(row('A21',i).split()[-1]) for i in lines_),'historical inventory, no access')
add('prelabel','B','A27 L11–13',sum(int(row('A27',i).split()[4]) for i in (11,12,13)),'historical, not re-opened')
add('O single calls','batches','ceil(s/128)..floor((s+127*w)/128)',f'{(s+127)//128}..{(s+127*w)//128}','unobserved per-window split')
for name,num in [('O',u),('U min',u),('U max',u+extra),('O+U max',2*u+extra)]:
    add(name,'actions','single + combos + any new U',num,'scope')
    add(name,'B','(6*60*5+6)*4 per action',num*7224,'uncompressed stream; not retained')
add('HOU Top1 one seed','B','3*3139908*30*2*8',3*(s//3)*480,'RAM excluding source, feature and indexing overhead')
add('H+O fixed+U fixed+U+O natural','B','5 variants * 5 arms * 30*2*8 * w',5*5*480*w,'RAM maximum, O natural may be undefined')
add('audit frame integers per comparison','B','5*30*8*w',5*30*8*w,'if uint64 representable, stream and discard')
add('restricted pair digest/index','B','(u+extra)*96',(u+extra)*96,'candidate, input hash + canonical id hash + placement block reference/flags')
add('restricted decision summaries','B','8192*w',8192*w,'planning allowance, actual schema not yet serialized')
add('combined planning allowance','B','pair index + summaries + 128 MiB logs',96*(u+extra)+8192*w+128*2**20,'not measured, no new raw predictions persisted')
for unit,old in [(1,10),(5,10),(10,20),(20,40)]:
    for x in (0,extra):
        h=(1000*t+b*old+(u+x)*unit)/3600000
        add('scenario B1=%d Ocombo=%d extra=%d'%(unit,old,x),'card h','(14721000+9439*oc+(9446433+x)*B1)/3600000',round(h,6),'excludes incremental staging, identity checks, transfers, CPU, confirmation')
add('delta per ms U','card h/ms','u/3600000',u/3600000,'excluding new keys')
add('delta per ms O+U','card h/ms','2*u/3600000',2*u/3600000,'illustrative additional per row handling')
table('auto/BUDGET.tsv',a)
for row_ in a[1:]:print(row_[0],row_[3])
