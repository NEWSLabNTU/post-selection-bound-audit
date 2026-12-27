from ctx10 import *
import re
def decision(name,desc,body,operation=None):
 text='# CL1310 | '+desc+' [C001]\nTier 2 - A duplicate would waste GPU time. Stop on failure or conflict.\nAction: '+('run T5\\cl1310_keyan10\\'+identify(operation).name if operation else 'none')+'\n\n{{NOW}} 台北 · 科研（10） · CL635 research-core 与 research-analysis · v6 {H91 H92}\n\n'+body
 keys=['ZZ01']
 def tag(m):
    ret=''
    for k in m[1].split():
        if k not in keys:keys.append(k)
        ret+='[C%03d]'%(keys.index(k)+1)
    return ret
 text=re.sub(r'\{([A-Z]{1,2}\d\d(?: [A-Z]{1,2}\d\d)*)\}',tag,text)
 if operation:
    access=identify('ZZ03').read_text('utf8').split(chr(96)*3+'access')[1].split(chr(96)*3)[0]
    text+='\n\n'+chr(96)*3+'access'+access+'READ | 241 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/20261006\n'+chr(96)*3
 lines=['C%03d | %s | T5\\%s | %s'%(i,'exec' if k==operation else 'sha',identify(k).relative_to(T),sha(identify(k))) for i,k in enumerate(keys,1)]
 if operation:lines.append('C090 | plan | CL1310.MTR06.same-C.NAS-must-match')
 f=D/(name+'.md')
 with f.open('x',encoding='utf8',newline='\n') as o:o.write(text+'\n\n'+chr(96)*3+'claims\n'+'\n'.join(lines)+'\n'+chr(96)*3+'\n')
 print(name,sha(f))
