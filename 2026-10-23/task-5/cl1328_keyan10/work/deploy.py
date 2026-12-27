from base28 import *
import base64
old=N/'cpu'
k=R/'cpu28'
m=json.loads(t(old/'MANIFEST.json'))
out=io.BytesIO()
patch=[]
with zipfile.ZipFile(out,'w') as z:
 for name,v in sorted(m.items()):
  src=old/name
  assert h(src)==v
  data=src.read_bytes()
  if name=='wf24/control24.py':data=(R/'control24.py').read_bytes()
  if name in ('wf24/site24.py','wf24/hook24.py'):
   u=t(src).replace('WF_CPU_CL1327','WF_CPU_CL1328')
   if name.endswith('site24.py'):
    u=change(u,'def cpu_unused():',"""def cpu_unused():
    vacant([HOME/'WF_CPU_CL1327'/'state'/k for k in ('CPU.event','CPU.registration.json','CPU.claim','CPU.HOLD','CPU.parent27','CPU.accept27','CPU.recipient27','CPU.exit27')])""")
   data=u.encode()
   patch.append(diff(t(src),u,name))
  put(k/name,data)
  m[name]=sha(data)
  z.writestr(zipfile.ZipInfo(name),data,compress_type=zipfile.ZIP_DEFLATED)
 put(k/'MANIFEST.json',wire(m))
 z.writestr(zipfile.ZipInfo('MANIFEST.json'),wire(m))
put(k/'CPU28.zip',out.getvalue())
u=change(t(old/'install27.py').replace('WF_CPU_CL1327','WF_CPU_CL1328'),'    t.stage_tree()','    check(t.verify_tree()==t.c.CODE)')
put(k/'install28.py',u)
patch.append(diff(t(old/'install27.py'),u,'install28.py'))
s=t(old/'inactive27.sh').replace('WF_CPU_CL1327','WF_CPU_CL1328').replace('install27','install28')
s=change(s,'"$C.entry27" ','')
s=change(s,'for p in ','test -d "$C.entry27" && test ! -L "$C.entry27"\nfor p in /home/thsxw/WF_CPU_CL1327/state/CPU.{event,registration.json,claim,HOLD,parent27,accept27,recipient27,exit27} ')
for name,new,tag in [('install27.py','install28.py','INSTALLER24'),('CPU27.zip','CPU28.zip','STAGE24')]:
 a=s.index('\n',s.index("'"+tag+"'"))+1
 b=s.index('\n'+tag+'\n',a)
 assert base64.b64decode(s[a:b])==(old/name).read_bytes()
 s=s[:a]+base64.b64encode((k/new).read_bytes()).decode()+s[b:]
 s=change(s,h(old/name),h(k/new))
s=change(s,h(old/'MANIFEST.json'),h(k/'MANIFEST.json'))
put(k/'inactive28.sh',s)
put(R/'install.diff',''.join(patch))
for v in (k/'inactive28.sh',k/'MANIFEST.json',R/'install.diff'):print(v.name,h(v))
