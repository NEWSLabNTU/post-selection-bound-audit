from base27 import *
from buildreport26 import lines,bands,desc
from subprocess import run
import re
f=N/'cpu_parent'
k=N/'dense'
a=N/'cpu'
dd=d.parent/'cl1327_dense'
m=mt/'cl1327_mt'
keys={'J':J,'JV':JV,'M':P/'AUTOBOT_MAIN.tsv','S':P/'AUTOBOT_SWINGS.tsv','W':F/'r3/LAYOUT.json','ORDER':O/'event26.json','RR':O/'registrar_r3.py','RV':Z/'rv.txt','BR':F/'r3/bridge26.py','INIT':Z/'rv0.txt','CPU':a/'MANIFEST.json','CC':a/'wf24/control24.py','CP':Z/'cpupass.txt','CI':Z/'cpu_initial.txt','PA':f/'issuer27.py','PR':f/'receive27.py','CR':Z/'recpass.txt','PV':Z/'issuerpass.txt','COLD':f/'stage.sh','X':Z/'checked27.txt','TH':dd/'timing27_01.txt','XY':dd/'refit_xy/compare_xy27_01.txt','PRIOR':dd/'refit_cost27_01.txt','H':Z/'hp_site.txt','HR':Z/'hp_review.txt','HX':Y/'hp/disk26.py','MT':Z/'mt.txt','F7':mt/'cl1312_139/c1312017_139.out','MP':m/'OVERLAY.tsv','MN':m/'main.py','MM':m/'three.py','NN':mt/'cl1324_mt/fitted/native.py','DH':k/'OVERLAY_r2.json','TIM':k/'k6r3/series19.py','DT':k/'k6r3/capture19.py','RVX':Z/'xyreview.txt','DC':k/'k6r3/refit19.py','FX':k/'k6r3/fixed19.py','DA':k/'authority24.py','R1':U/'budget21_r2.py','TR':P/'dense/t1_prepared/entry24_isolated.py'}
keys.update({'Q'+str(n):j(n) for n in range(1,28)})
for i in range(9754,9766):
 raw=authenticated(i)
 keys['L'+str(i)]=log(i)
 keys['R'+str(i)]=log(i,'meta.json')
 if i==9765:
  for path in [f/'issuer27.py',f/'receive27.py']:assert h(path).encode() in raw
used={}
def ref(m):
 z=''
 for i in m[1].split():
  f=keys[i].resolve()
  z+='['+used.setdefault(f,'C%03d'%(len(used)+1))+']'
 return z
body=t(Z/('body27'+sys.argv[1]+'.txt')).replace('@POINTS@','\n'.join(lines)).replace('@BANDS@','\n'.join(bands)).replace('@SIDE@','\n'.join(desc))
s=re.sub(r'\{([A-Z0-9 ]+)\}',ref,'# CL1327 · 五模型论文读数与今晚接续 {J JV}\nTier 3 - Protect the one-time read and preserve the paired evidence.\nAction: none\n\n科研（10） · '+datetime.datetime.now().astimezone().strftime('%Y-%m-%d %H:%M')+' 台北 · CL635 research-core 与 research-analysis · v6 {Q26 Q27}\n\n'+body)
s+='\n\n'+chr(96)*3+'claims\n'+'\n'.join(f'{v} | sha | T5\\{f.relative_to(T)} | {h(f)}' for f,v in used.items())+'\n'+chr(96)*3+'\n'
out=N/('SUMMARY_CL1327_'+sys.argv[1]+'.md')
put(out,s)
print('draft',out.name,h(out))
code=run([sys.executable,'-B','cl958_reviewer_tools_v6/r3/gate_all.py',str(out),'--t5',str(T),'--expect-sha',h(out)]).returncode
if code:sys.exit(code)
fullcheck(out)
print('receipt',h(out.with_name('CLAIMS_'+out.stem+'.txt')))
