from base27 import *
import io,base64
g=Y/'firstC'
k=N/'cpu'
out=io.BytesIO()
pins=json.loads(t(k/'MANIFEST.json'))
assert h(k/'MANIFEST.json') in t(Z/'cpupass.txt')
with zipfile.ZipFile(out,'w') as z:
 for name,v in sorted(dict(pins,**{'MANIFEST.json':h(k/'MANIFEST.json')}).items()):
  assert h(k/name)==v
  z.writestr(zipfile.ZipInfo(name),(k/name).read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
put(k/'install27.py',change(t(g/'install26.py'),'WF_CPU_CL1326','WF_CPU_CL1327'))
put(k/'CPU27.zip',out.getvalue())
s=t(g/'inactive26.sh').replace('WF_CPU_CL1326','WF_CPU_CL1327').replace('install26','install27').replace('$C.entry26','$C.entry27')
s=change(s,'for p in "$I"', 'for p in /home/thsxw/WF_CPU_CL1326/state/CPU.{event,registration.json,claim,HOLD} "$I"')
for name,new,tag in [('install26.py','install27.py','INSTALLER24'),('CPU26.zip','CPU27.zip','STAGE24')]:
 a=s.index('\n',s.index("'"+tag+"'"))+1
 b=s.index('\n'+tag+'\n',a)
 assert base64.b64decode(s[a:b])==(g/name).read_bytes()
 s=s[:a]+base64.b64encode((k/new).read_bytes()).decode()+s[b:]
 s=change(s,h(g/name),h(k/new))
s=change(s,h(g/'MANIFEST.json'),h(k/'MANIFEST.json'))
put(k/'inactive27.sh',s)
print(h(k/'inactive27.sh'))
