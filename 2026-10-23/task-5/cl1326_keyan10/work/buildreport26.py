from base26 import *
import csv
k=Y/'dense'
F=Y/'first'
B=W/'B2'
Z=Y/'firstB'
keys={'G':G,'V':V,'M':P/'AUTOBOT_MAIN.tsv','S':P/'AUTOBOT_SWINGS.tsv','H':X/'host26.txt','CL':X/'cl253first.txt','HR':X/'quota_review26.txt','HP':T/'cl1326_hp_origin/quota26.py','MT':X/'mt26.txt','MO':mt/'cl1312_139/c1312016_139.out','QX':X/'quant26r2_01.txt','O':Y/'coordB2/event26.json','BP':B/'bridge26.py','SP':Y/'coordB2/registrar.py','CH':B/'changes.diff','AR':X/'rvB.txt','AM':X/'mtB.txt','DI':X/'cpu_review26.txt','CO':Z/'wf24/control24.py','CF':Z/'MANIFEST.json','IF':F/'first.diff','TS':X/'clock_review26.txt','CA':k/'k6r3/capture19.py','CK':k/'k6r3/series19.py','CG':k/'authority24.py','CD':k/'delta.diff','CS':k/'OVERLAY.json','T1':D/'t1_prepared/entry24_isolated.py','TR':D/'t1_prepared/registrar24_isolated.py','DF':U/'k6r3/refit19.py','BK':U/'k6r3/bank19.py','QA':U/'k6r3/series19.py','BT':U/'budget21_r2.py'}
keys.update({'Q'+str(i):g(i) for i in range(1,31)})
keys.update({'L'+str(n):log(n) for n in range(9705,9780)})
keys.update({'R'+str(n):log(n,'meta.json') for n in range(9705,9780)})
keys.update({p.stem.upper():p for p in X.glob('*.txt') if '_' not in p.stem})
def tab(p):return list(csv.reader(t(p).splitlines(),delimiter='\t'))[1:]
def fmt(s):return ('%+.3f'%float(s)).replace('-','−') if s else '—'
r=tab(keys['M'])
lines=[]
for i in range(0,len(r),8):
 group=r[i:i+8];name,member=group[0][:2]
 assert [v[2] for v in group]==['B','W3','B-W3','W4','B+W4','W2','W1','B+W1']
 lines.append('| '+name+' '+(member[-2:] if member.isdigit() else '合并')+' | '+' | '.join(fmt(v[3]) for v in group)+' | {M} |')
bands=[]
for v in r:
 if v[1] in ('pool','average') and v[4]:
  bands.append('| '+v[0]+' '+v[2]+' | '+fmt(v[5])+' 至 '+fmt(v[6])+' | '+(fmt(v[8])+' 至 '+fmt(v[9]) if v[7] else '—')+' | {M} |')
def swings(v):
 assert abs(float(v[3])-float(v[4])-float(v[5]))<1e-10
 return '| '+(v[2][-2:] if v[2].isdigit() else '等权')+' | '+' | '.join(fmt(v[i]) for i in (6,7,8,9,4,5,10,11,12))+' | {S} |'
desc=list(map(swings,tab(keys['S'])))
