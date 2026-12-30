from pathlib import Path
import json,hashlib
refs=[["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\CLAIMS_HANDOFF_STUDENT_28C.txt","8aa1993f31c7694e78311f8883d9d9df994e6977994701e2bb19d064097b9c69"],["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\HANDOFF_STUDENT_28C.md","f5bfe271efb69412b6cd7d34485f1ea5668e77272fead6187f86b8aa55309975"]]
def read(p,h):
 b=Path(p).read_bytes()
 k=hashlib.sha256(b).hexdigest()
 print(p,'observed',k,'expected',h)
 assert k==h
 return b.decode('utf-8-sig')
a=read(*refs[0])
print('last',a.strip().splitlines()[-1],'expect RESULT: PASS','report hash in receipt',refs[1][1] in a.lower(),'expect True')
assert a.strip().endswith('RESULT: PASS') and refs[1][1] in a.lower()
m=read(*refs[1])
for j,v in enumerate(m.splitlines(),1):
 if j<45 or 'result28c.json' in v: print(j,v)
print('RESULT: PASS')