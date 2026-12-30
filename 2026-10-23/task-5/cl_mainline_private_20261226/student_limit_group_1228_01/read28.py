from pathlib import Path
import json,hashlib
refs=[["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\CLAIMS_HANDOFF_STUDENT_28C.txt","8aa1993f31c7694e78311f8883d9d9df994e6977994701e2bb19d064097b9c69"],["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\HANDOFF_STUDENT_28C.md","f5bfe271efb69412b6cd7d34485f1ea5668e77272fead6187f86b8aa55309975"]]
def read(p,h):
 b=Path(p).read_bytes()
 k=hashlib.sha256(b).hexdigest()
 print(p,'observed',k,'expected',h)
 assert k==h
 return b.decode('utf-8-sig')
q=json.loads(read(*["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\records\\result28c.json","322cf54240a3fb12a97276fb3d66be2ad9f1799d1b63c48d660deac77601f2a3"]))
def show(z,depth=0):
 if depth>3: return
 if isinstance(z,dict):
  if depth==0:print(list(z))
  for k,v in z.items():
   if isinstance(v,dict) and depth<=2:print(' '*depth,k,list(v.keys())[:25]); show(v,depth+1)
   elif isinstance(v,(str,float,int)) and len(str(v))<50: print(' '*depth,k,v)
   elif isinstance(v,list) and len(v)<=4: print(' '*depth,k,str(v)[:175])
show(q)
print('RESULT: PASS')