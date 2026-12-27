from c16 import *
from subprocess import run
def build(name,title,body,other=None):
 fullcheck(F)
 keys={'F':F,'FR':R,'N':N,'R':R,'B':T/'cl1308_keyan10/mtr/BINDINGS.tsv','SK':T/'cl1203_keyan9_scheduling_and_receipts/research-core.md','SA':T/'cl1203_keyan9_scheduling_and_receipts/research-analysis.md'}
 keys.update({str(i):p(i) for i in range(1,41)})
 for k in []:
  x,d=claims(p(8))[k];assert h(x)==d;keys['W'+k[1:]]=x
 assert h(keys['B'])=='9bcc1d57cc7d5b704651687eb2eae8ba33bf601d972384db406d50621ed57600'
 keys.update({'Q'+str(i):claims(F)['C%02d'%i][0] for i in [i for i in range(1,35) if i not in (31,33)]})
 keys.update(other or {})
 used={}
 def ref(m):
  z=''
  for i in m[1].split():
   f=keys[i]
   if isinstance(f,str):f=P/f
   f=f.resolve()
   v=used.setdefault(f,'C%03d'%(len(used)+1))
   z+='['+v+']'
  return z
 text=re.sub(r'\{([A-Z0-9 ]+)\}',ref,'# CL1316 · '+title+' {F FR}\nTier 3 - Unverified evidence could invalidate a one-time comparison. Preserve originals and hold the affected stage.\nAction: none\n\n科研（10） · @NOW@ 台北 · CL635 research-core 与 research-analysis · v6 {SK SA}\n\n'+body).replace('@NOW@','{{NOW}}')
 if name=='PLAN_PUSH_CL1312_r2':
  text=text.replace('Action: none','Action: push register_r2.py ['+used[W/'register_r2.py']+']')
 text+='\n\n'+chr(96)*3+'claims\n'+'\n'.join(f'{v} | '+('exec' if name=='PLAN_PUSH_CL1312_r2' and f==W/'register_r2.py' else 'sha')+f' | T5\\{f.relative_to(T)} | {h(f)}' for f,v in used.items())+'\n'+chr(96)*3+'\n'
 out=P/(name+'.md')
 with out.open('x',encoding='utf8',newline='\n') as o:o.write(text)
 q=run([sys.executable,'-B',str(T/'cl958_reviewer_tools_v6/r3/gate_all.py'),str(out),'--t5',str(T),'--expect-sha',h(out)],capture_output=True)
 (P/"work"/(name+'.log')).write_bytes(q.stdout+q.stderr)
 print((q.stdout+q.stderr).decode('utf8',errors='replace')[-730:]);print(h(out))
 if q.returncode:sys.exit(q.returncode)
