from context9 import *
D=T/'cl1310_keyan10'
new('ZZ01',D/'OWNER_CL1310.txt')
new('ZZ02',D/'resume.sh')
def addlog(tag,i,n):
 batch(tag,i,ssh/(str(n)+'_10.4.42.241'),'stdout.txt request.txt meta.json stderr.txt')
addlog('ZI',0,9541)
addlog('ZI',4,9542)
addlog('ZI',8,9543)
def checklog(i,n,script):
 import json,hashlib
 root=ssh/(str(n)+'_10.4.42.241')
 r=json.loads((root/'meta.json').read_bytes())
 assert r['rc']==0 and r['n']==n and r['host']=='10.4.42.241'
 assert (root/'request.txt').read_text('utf8')==script.read_text('utf8')
 assert r['request_sha256']==hashlib.sha256(script.read_text('utf8').encode()).hexdigest()
 for s in ['stdout','stderr']:assert r[s+'_sha256']==sha(root/(s+'.txt'))
def report(name,title,body,script=None):
 keys=[]
 def resolve(m):
  result=''
  for k in m[1].split():
   if k not in keys:keys.append(k)
   result+='[C%03d]'%(keys.index(k)+1)
  return result
 msg='# CL1310 | '+title+' {ZZ01 YU04}\nTier 2 - A duplicate would waste GPU time. Hold the affected stage on conflict.\nAction: '+('run T5\\cl1310_keyan10\\resume.sh' if script else 'none')+'\n\n科研（10） · {{NOW}} 台北 · CL635 research-core 与 research-analysis · v6 {H91 H92}\n\n'+body
 if script:msg+='\n\n'+'\n'.join(doc('YU05')[22:34]).replace('WRITE | pc | T5\\cl1286_mtr06_highest_certificate\\*','READ | pc | T5\\cl1310_keyan10\nWRITE | pc | T5\\cl1310_keyan10\\*')+'\n'
 msg=re.sub(r'\{([A-Z]{2}\d\d(?: [A-Z]{2}\d\d)*)\}',resolve,msg)
 claims=['C%03d | %s | T5\\%s | %s'%(i,'exec' if script and k=='ZZ02' else 'sha',identify(k).relative_to(T),sha(identify(k))) for i,k in enumerate(keys,1)]
 f=D/(name+'.md')
 with f.open('x',encoding='utf8',newline='\n') as w:w.write(msg+'\n\n'+chr(96)*3+'claims\n'+'\n'.join(claims)+'\n'+chr(96)*3+'\n')
 print(name,sha(f))

for n in range(9544,9550):addlog('ZI',(n-9541)*4,n)
batch("ZZ",3,D,"RESUME_CL1310_r2.md CLAIMS_RESUME_CL1310_r2.txt inspect.sh site.sh status.sh progress.sh nas.sh mount_check.sh continue_after_mount.sh")
batch("ZN",0,T/'cl722_mtr_trial_dispatch','SUPPLEMENT_09_CL722_WOMD_VIA_OWNER_MOUNT.md CLAIMS_SUPPLEMENT_09_CL722_WOMD_VIA_OWNER_MOUNT.txt')
batch("ZW",80,wf,'collection.HOLD PC_RESUME_3143.json collect_after_3143.py receipt_3143.json')
new("ZW84",identify('ZW26').parents[1]/'3142_10.2.15.142/stderr.txt')
new("ZW85",identify('ZW26').parents[1]/'3143_10.2.15.142/stdout.txt')

addlog('ZI',36,9550)
new('ZZ12',D/'work/make_resume.py')
new('ZZ13',D/'work/msg_wf10b.json')
new('ZZ14',D/'work/msg_wf10.json')
new('ZZ15',D/'work/ctx10.py')

addlog('ZI',40,9551)
batch('ZN',2,D,'NAS_RESUME_CL1310.md CLAIMS_NAS_RESUME_CL1310.txt')
batch('ZW',86,identify('ZW26').parents[1]/'3146_10.2.15.142','stdout.txt meta.json')
new('ZW88',identify('ZW84').parent/'meta.json')

for n in range(9553,9557):addlog("ZB",(n-9553)*4,n)
batch("ZB",16,D,"OWNER_AFTER_MOUNT.txt resume_boot1732.sh progress_boot1732.sh")

batch('ZB',19,D,'BOOT1732_CL1310.md CLAIMS_BOOT1732_CL1310.txt')
for n in range(9557,9560):addlog('ZL',(n-9557)*4,n)

for n in range(9560,9565):addlog('ZL',(n-9557)*4,n)

for n in range(9565,9573):addlog('ZL',(n-9557)*4,n)
batch("ZF",0,D,"failure_gpu.sh driver_state.sh cu_status.sh driver_readonly.sh")

addlog('ZL',64,9573)

for n in range(9574,9579):addlog("ZS",(n-9574)*4,n)
batch("ZS",20,D,"OWNER_BOOT1842.txt card1842.sh run86_share.sh resume1842.sh progress1842.sh share.diff work/build1842.py GPU_STATUS_CL1310.md CLAIMS_GPU_STATUS_CL1310.txt")

batch('ZS',29,D,'SHARE_CL1310.md CLAIMS_SHARE_CL1310.txt')
for n in range(9579,9582):addlog('ZP',4*(n-9579),n)
batch('ZX',0,wf,'PC_RESUME_3203.json collect_after_3203.py receipt_3205.json')
new('ZX03',identify('ZW26').parents[1]/'3205_10.2.15.142/stdout.txt')

for n in range(9582,9588):addlog("ZP",4*(n-9579),n)

for n in range(9588,9594):addlog("ZP",4*(n-9579),n)

for n in range(9594,9602):addlog("ZP",4*(n-9579),n)

addlog("ZP",92,9602)
