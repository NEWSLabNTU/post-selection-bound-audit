from base28 import *
import re
def doc(name,body,extra):
 keys={'Q'+str(i):q(i) for i in range(1,26)}
 keys.update({'A':A,'AV':A.with_name('CLAIMS_'+A.stem+'.txt'),'W':N/'cpu/wf24/WF_AB_DRAFT.json','M':N/'cpu/MANIFEST.json','CR':Z/'recpass.txt','CP':Z/'cpupass.txt','IR':Z/'issuerpass.txt','DI':R/'delta.diff','RC':R/'final28.src','CT':R/'control24.py','RV':L/'review.txt'})
 keys.update(extra)
 used={}
 def ref(m):
  z=''
  for i in m[1].split():
   f=keys[i].resolve()
   z+='['+used.setdefault(f,'C%03d'%(len(used)+1))+']'
  return z
 s=re.sub(r'\{([A-Z0-9 ]+)\}',ref,body.replace('@NOW@',datetime.datetime.now().astimezone().strftime('%Y-%m-%d %H:%M')))
 s+='\n\n'+chr(96)*3+'claims\n'+'\n'.join(f'{v} | sha | T5\\{f.relative_to(T)} | {h(f)}' for f,v in used.items())+'\n'+chr(96)*3+'\n'
 out=B/(name+'.md')
 put(out,s);print(out,h(out))
