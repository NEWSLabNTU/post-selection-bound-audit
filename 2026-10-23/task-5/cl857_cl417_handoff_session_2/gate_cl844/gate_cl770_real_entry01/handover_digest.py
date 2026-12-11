import hashlib,json
from pathlib import Path
root=Path(__file__).resolve().parent
out=[]
for name,suffix in [('GATE_CL770_TARGET_CPU_01','_3'),('SUPPLEMENT_CL770_PRODUCTION_BINDING_PREP_01','')]:
 p=root/(name+'.md');r=root/('CLAIMS_'+name+suffix+'.txt')
 h=hashlib.sha256(p.read_bytes()).hexdigest();lines=r.read_text(encoding='utf-8-sig').splitlines()
 assert lines[-1]=='RESULT: PASS'
 assert lines[1]=='draft sha256 after fill: '+h
 assert '{{NOW}}' not in p.read_text(encoding='utf8')
 out.append({'path':str(p),'sha256':h,'receipt':str(r)})
print(json.dumps(out,ensure_ascii=False,indent=2))
